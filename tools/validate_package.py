#!/usr/bin/env python3
"""Validate this package's structure, local links, metadata and Python syntax.

This is a static package check, not a test of writing quality or host activation.
Python 3.9+; standard library only. It does not alter the package.
"""

import ast
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def validate(root):
    errors = []
    skill = root / "skills" / "academic-writer"
    expected = skill / "SKILL.md"
    discovered = sorted((root / "skills").rglob("SKILL.md"))
    if discovered != [expected]:
        errors.append("Expected exactly one installable skills/academic-writer/SKILL.md")
    if not expected.is_file():
        return errors
    text = expected.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append("Missing frontmatter")
    else:
        fields = {}
        for line in match.group(1).splitlines():
            key, sep, value = line.partition(":")
            if not sep or key in fields:
                errors.append("Invalid or duplicate frontmatter field")
            fields[key] = value.strip()
        if set(fields) != {"name", "description"} or fields.get("name") != "academic-writer":
            errors.append("Unexpected frontmatter keys or skill name")
        try:
            description = json.loads(fields.get("description", ""))
            if not isinstance(description, str) or not 20 <= len(description) <= 1024:
                errors.append("Description must be a useful quoted string of at most 1024 characters")
        except (ValueError, TypeError):
            errors.append("This package uses a JSON-compatible quoted YAML description")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")
    metadata = skill / "agents" / "openai.yaml"
    if not metadata.is_file():
        errors.append("Missing agents/openai.yaml")
    else:
        ui = {}
        for name, raw in re.findall(r"^  (display_name|short_description|default_prompt): (.+)$", metadata.read_text(encoding="utf-8"), re.M):
            try:
                ui[name] = json.loads(raw)
            except ValueError:
                errors.append("Invalid quoted interface value: " + name)
        if set(ui) != {"display_name", "short_description", "default_prompt"}:
            errors.append("Missing UI interface fields")
        if not 25 <= len(ui.get("short_description", "")) <= 64:
            errors.append("UI short description must be 25–64 characters")
        if "$academic-writer" not in ui.get("default_prompt", ""):
            errors.append("Default prompt must mention $academic-writer")
    for path in sorted(root.rglob("*")):
        if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.relative_to(root).parts):
            continue
        if path.is_symlink():
            errors.append("Package symlink: " + str(path.relative_to(root)))
            continue
        if not path.is_file():
            continue
        if path.suffix == ".py":
            try:
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            except (SyntaxError, UnicodeError) as exc:
                errors.append(str(exc))
        if path.suffix == ".md":
            contents = path.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", contents):
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                destination = (path.parent / unquote(parsed.path)).resolve()
                if root.resolve() not in [destination, *destination.parents]:
                    errors.append("Local link leaves package: " + target)
                elif not destination.exists():
                    errors.append(str(path.relative_to(root)) + " has missing link: " + target)
    for required in ["LICENSE", "VERSION", "README.md", "README.en.md", "THIRD_PARTY_NOTICES.md"]:
        if not (root / required).is_file():
            errors.append("Missing " + required)
    for folder in ["references", "assets", "scripts"]:
        if not (skill / folder).is_dir():
            errors.append("Missing skill directory: " + folder)
    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print("ERROR: " + error, file=sys.stderr)
        return 1
    print("Package valid: one skill; local links, metadata and Python syntax checked.")
    print("No model behavior, citation accuracy or host discovery is certified by this check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
