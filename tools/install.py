#!/usr/bin/env python3
"""Install academic-writer without changing global configuration (Python 3.9+)."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
import tempfile


SKILL = "academic-writer"
MARKER = ".academic-writer-install.json"
MANAGER = "academic-writer-installer"


class InstallError(Exception):
    pass


def safe_path(path):
    path = Path(path).expanduser()
    if ".." in path.parts:
        raise InstallError("Parent traversal ('..') is not accepted: " + str(path))
    path = path.absolute()
    for part in [*reversed(path.parents), path]:
        if part.is_symlink():
            raise InstallError("Symbolic links are not accepted in installation paths: " + str(part))
        if part.exists() and not part.is_dir() and part != path:
            raise InstallError("An ancestor is not a directory: " + str(part))
    return path


def file_snapshot(root, ignore_marker=False):
    if root.is_symlink() or not root.is_dir():
        raise InstallError("Expected a plain directory: " + str(root))
    snapshot = {}
    directories = set()
    for base, dirnames, filenames in os.walk(root, followlinks=False):
        for name in dirnames:
            child = Path(base) / name
            if child.is_symlink():
                raise InstallError("Symbolic links are not supported: " + str(child))
            directories.add(child.relative_to(root).as_posix())
        for name in filenames:
            child = Path(base) / name
            relative = child.relative_to(root).as_posix()
            if child.is_symlink() or not child.is_file():
                raise InstallError("Only regular files may be installed: " + str(child))
            if relative == MARKER and ignore_marker:
                continue
            if relative == MARKER:
                raise InstallError("Source uses a reserved installer filename: " + relative)
            snapshot[relative] = hashlib.sha256(child.read_bytes()).hexdigest()
    return dict(sorted(snapshot.items())), directories


def valid_relative(name):
    if not isinstance(name, str) or not name or "\\" in name:
        return False
    path = PurePosixPath(name)
    return not path.is_absolute() and path.as_posix() == name and all(part not in ("", ".", "..") for part in path.parts)


def read_managed(target):
    marker = target / MARKER
    if marker.is_symlink() or not marker.is_file():
        raise InstallError("Refusing to overwrite an unmanaged installation: " + str(target))
    try:
        state = json.loads(marker.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise InstallError("Invalid installation state: " + str(marker)) from exc
    if not isinstance(state, dict) or state.get("schema") != 1 or state.get("manager") != MANAGER or state.get("skill") != SKILL:
        raise InstallError("Unrecognized installation state: " + str(marker))
    expected = state.get("files")
    if not isinstance(expected, dict) or "SKILL.md" not in expected:
        raise InstallError("Installation state has no valid file manifest.")
    for name, digest in expected.items():
        if not valid_relative(name) or name == MARKER or not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise InstallError("Unsafe or invalid entry in installation state.")
    actual, directories = file_snapshot(target, ignore_marker=True)
    if actual != expected:
        changed = sorted(set(actual) ^ set(expected) | {name for name in set(actual) & set(expected) if actual[name] != expected[name]})
        raise InstallError("User changes or untracked files detected; nothing overwritten: " + ", ".join(changed[:10]))
    managed_dirs = {parent.as_posix() for name in expected for parent in PurePosixPath(name).parents if parent.as_posix() != "."}
    if directories - managed_dirs:
        raise InstallError("Untracked directories detected; nothing overwritten: " + ", ".join(sorted(directories - managed_dirs)[:10]))
    return expected


def install(source, skills_dir, update=False, dry_run=False):
    source = safe_path(source)
    skills_dir = safe_path(skills_dir)
    target = safe_path(skills_dir / SKILL)
    if source == target or source in target.parents or target in source.parents:
        raise InstallError("Source and destination must not overlap.")
    files, _ = file_snapshot(source)
    if "SKILL.md" not in files:
        raise InstallError("Source is missing SKILL.md: " + str(source))
    previous = None
    if target.exists():
        if not target.is_dir():
            raise InstallError("Destination is not a directory: " + str(target))
        previous = read_managed(target)
        if previous == files:
            print("Already installed; all managed files match: " + str(target))
            return
        if not update:
            raise InstallError("A different managed version is installed. Use --update after reviewing the new version.")
    action = "Update" if previous is not None else "Install"
    if dry_run:
        print(action + " preview: " + str(len(files)) + " files -> " + str(target) + "; no files written.")
        return
    skills_dir.mkdir(parents=True, exist_ok=True)
    safe_path(skills_dir)
    lock = skills_dir / ".academic-writer-install.lock"
    try:
        lock_fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise InstallError("An installation lock exists. Check for another installer before removing: " + str(lock)) from exc
    os.close(lock_fd)
    try:
        with tempfile.TemporaryDirectory(prefix=".academic-writer-stage-", dir=str(skills_dir)) as temp:
            stage = Path(temp) / SKILL
            stage.mkdir()
            for name, expected_hash in files.items():
                origin = source / name
                if origin.is_symlink() or not origin.is_file():
                    raise InstallError("Source changed while staging: " + name)
                data = origin.read_bytes()
                if hashlib.sha256(data).hexdigest() != expected_hash:
                    raise InstallError("Source changed while staging: " + name)
                destination = stage / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(data)
            state = {"schema": 1, "manager": MANAGER, "skill": SKILL, "files": files}
            (stage / MARKER).write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            safe_path(target)
            if previous is None:
                if target.exists():
                    raise InstallError("Destination appeared during installation; nothing overwritten.")
                stage.rename(target)
            else:
                if not target.exists() or read_managed(target) != previous:
                    raise InstallError("Destination changed during installation; nothing overwritten.")
                backup = Path(temp) / "previous"
                target.rename(backup)
                try:
                    stage.rename(target)
                except OSError:
                    backup.rename(target)
                    raise
        print(action + " complete: " + str(len(files)) + " files -> " + str(target))
    finally:
        lock.unlink()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    destination = parser.add_mutually_exclusive_group()
    destination.add_argument("--user", action="store_true", help="Install to ~/.agents/skills (default)")
    destination.add_argument("--project", type=Path, metavar="PATH", help="Install to PATH/.agents/skills")
    destination.add_argument("--dest", type=Path, metavar="SKILLS_DIR", help="Install to a specific skills directory")
    parser.add_argument("--dry-run", action="store_true", help="Validate and report without writing anything")
    parser.add_argument("--update", action="store_true", help="Replace only an unmodified installation managed by this tool")
    args = parser.parse_args(argv)
    try:
        if args.project is not None:
            project = safe_path(args.project)
            if not project.is_dir():
                raise InstallError("Project directory does not exist: " + str(project))
            skills_dir = project / ".agents" / "skills"
        else:
            skills_dir = args.dest if args.dest is not None else Path.home() / ".agents" / "skills"
        source = Path(__file__).absolute().parents[1] / "skills" / SKILL
        install(source, skills_dir, update=args.update, dry_run=args.dry_run)
    except (InstallError, OSError) as exc:
        print("Install error: " + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
