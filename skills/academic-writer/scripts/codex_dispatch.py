#!/usr/bin/env python3
"""Dispatch Academic Writer's Codex roles through the authenticated Codex CLI.

No API-key setup, external workflow, automatic fallback, or project configuration
change. The CLI still sends content to its configured service. Use only with
user authorization. Role outputs are advice, not applied edits or proof.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import uuid

CONFIG = Path(__file__).resolve().parents[1] / "assets" / "roles.json"
ROLES = ("visualist", "scientist", "skeptic")
DEFAULT_MODEL = "gpt-6.2-sol"


def preflight(binary):
    path = shutil.which(binary)
    if not path:
        raise ValueError("Codex CLI not found: " + binary)
    path = str(Path(path).resolve())
    with tempfile.TemporaryDirectory(prefix="aw-doctor-") as work:
        version = subprocess.run([path, "--version"], cwd=work, capture_output=True,
                                 text=True, timeout=15, check=True).stdout.strip()
        help_text = subprocess.run([path, "exec", "--help"], cwd=work, capture_output=True,
                                   text=True, timeout=15, check=True).stdout
        required = ("--ignore-user-config", "--skip-git-repo-check", "--sandbox", "--json", "--output-last-message", "--model", "--config", "--cd")
        missing = [flag for flag in required if flag not in help_text]
        if missing:
            raise ValueError("CLI lacks required flags: " + ", ".join(missing))
        login = subprocess.run([path, "login", "status"], cwd=work, capture_output=True,
                               text=True, timeout=20)
        if login.returncode:
            raise ValueError("Codex login status unavailable or not authenticated; inspect locally")
    return path, version


def checked_path(value):
    path = Path(value).expanduser().resolve(strict=True)
    if any(part in (".maverick", ".codex", ".gemini") for part in path.parts):
        raise ValueError("Provide paper/research evidence, not another workflow or credential directory")
    return path


def dispatch(args, binary, version):
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    spec = config["roles"][args.role]
    if spec["provider"] != "codex" or (args.deep and "deep" not in spec):
        raise ValueError("Unsupported Codex role/pass")
    mode = "deep" if args.deep else "main"
    task = spec["deep"] if args.deep else spec
    effort = task["effort"]
    if effort not in ("high", "xhigh") or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", args.model):
        raise ValueError("Invalid explicit model/effort")
    root = checked_path(args.root)
    if not root.is_dir():
        raise ValueError("Paper root must be a directory")
    brief = checked_path(args.brief).read_bytes().decode("utf-8")
    if "\x00" in brief:
        raise ValueError("Invalid text brief")
    if not brief.strip():
        raise ValueError("Empty brief")
    sources = [str(checked_path(p)) for p in args.evidence]
    images = [str(checked_path(p)) for p in args.image]
    if any(not Path(p).is_file() or "," in p for p in images):
        raise ValueError("Each image must be a regular file without a comma in its path")
    if any(not Path(path).is_file() for path in sources):
        raise ValueError("Each evidence path must name a regular file")
    prompt = "\n\n".join(["Academic Writer only. You are a single independent, read-only specialist, not a project coordinator. Do not invoke other workflows, agents, or hooks. Use only the brief and explicitly supplied evidence. Do not write files, launch experiments, submit, or apply edits. Report actual source coverage and missing access. Return advisory findings.", config["shared"], spec["instructions"], task["instructions"] if args.deep else "", "Authorized evidence paths:\n" + "\n".join(sources + images), "Task and supplied material:\n" + brief])
    if spec.get("studio"):
        if args.model != spec["model"] or sources or images:
            raise ValueError("Expected the assigned text-only authorship route")
        prompt = config["authorship"] + "\n" + spec["instructions"] + "\n" + brief
    base = root / ".academic-writer"
    dest = base / "dispatch"
    for path in (base, dest):
        if path.is_symlink():
            raise ValueError("Refuse symlinked dispatch state")
        path.mkdir(mode=0o700, exist_ok=True)
    run = dest / (args.role + "-" + uuid.uuid4().hex)
    run.mkdir(mode=0o700)
    receipt = {"workflow": "academic-writer", "role": args.role, "pass": mode,
               "backend": "codex-cli", "provider": spec["provider"],
               "brief_sha256": hashlib.sha256(brief.encode("utf-8")).hexdigest(),
               "image_sha256": [hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in images],
               "requested_model": args.model, "requested_effort": effort,
               "reported_model": None, "reported_effort": None, "cli_version": version,
               "session_id": None, "status": "failed", "evidence": sources, "images": images}
    with tempfile.TemporaryDirectory(prefix="aw-codex-") as work:
        output = Path(work) / "result.txt"
        command = [binary, "exec", "--ignore-user-config", "--skip-git-repo-check", "--sandbox", "read-only", "--json", "--output-last-message", str(output), "-C", work, "-m", args.model, "-c", 'model_reasoning_effort="' + effort + '"', "-c", "project_doc_max_bytes=0", "-c", "features.hooks=false", "-c", "features.multi_agent=false", "-c", 'approval_policy="never"']
        for image in images:
            command.extend(["--image", image])
        command.append("-")
        receipt["argv"] = command
        # Reuse the current CLI login. Do not reset HOME or CODEX_HOME. No shell.
        # No automatic retry or provider substitution. Read-only is not a read allowlist.
        try:
            with (run / "events.jsonl").open("w", encoding="utf-8") as events, (run / "stderr.log").open("w", encoding="utf-8") as errors:
                child = subprocess.Popen(command, cwd=work, stdin=subprocess.PIPE, stdout=events,
                                         stderr=errors, text=True, encoding="utf-8", start_new_session=os.name == "posix")
                try:
                    child.communicate(prompt, timeout=args.timeout)
                except (subprocess.TimeoutExpired, KeyboardInterrupt):
                    if os.name == "posix":
                        try:
                            os.killpg(child.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    else:
                        child.kill()
                    child.wait()
                    raise ValueError("Codex run cancelled or timed out") from None
                receipt["exit_code"] = child.returncode
            completed = False
            failed = False
            for line in (run / "events.jsonl").read_text(encoding="utf-8").splitlines():
                event = json.loads(line)
                if not isinstance(event, dict):
                    raise ValueError("Malformed CLI event")
                kind = event.get("type")
                if kind == "thread.started":
                    if receipt["session_id"] is not None or completed:
                        raise ValueError("Expected one fresh Codex thread")
                    thread_id = event.get("thread_id")
                    if not isinstance(thread_id, str) or not thread_id.strip():
                        raise ValueError("Missing CLI thread ID")
                    receipt["session_id"] = thread_id
                    receipt["reported_model"] = event.get("model")
                    receipt["reported_effort"] = event.get("reasoning_effort")
                elif kind == "turn.completed":
                    if completed or not receipt["session_id"]:
                        raise ValueError("Unexpected CLI completion event")
                    completed = True
                elif kind in ("turn.failed", "error"):
                    failed = True
            if child.returncode or failed or not completed or not receipt["session_id"] or not output.is_file():
                raise ValueError("Incomplete Codex run; inspect receipt and logs, do not substitute a model")
            if receipt["reported_model"] not in (None, args.model) or receipt["reported_effort"] not in (None, effort):
                raise ValueError("CLI-reported route differs from requested route")
            if receipt["image_sha256"] != [hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in images]:
                raise ValueError("A supplied image changed during review")
            data = output.read_bytes()
            result = data.decode("utf-8")
            if not result.strip() or "\x00" in result:
                raise ValueError("Empty or invalid Codex result")
            (run / "result.md").write_bytes(data)
            receipt["output_sha256"] = hashlib.sha256(data).hexdigest()
            receipt["status"] = "completed_cli"
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            receipt["error"] = str(exc)
        finally:
            (run / "receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return receipt, run


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--codex-bin", default=os.environ.get("CODEX_BIN", "codex"))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="Check executable, supported flags and login; no model call")
    p = sub.add_parser("run", allow_abbrev=False, help="Run one independent role; no model fallback")
    p.add_argument("role", choices=ROLES)
    p.add_argument("--root", required=True)
    p.add_argument("--brief", required=True)
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--deep", action="store_true")
    p.add_argument("--evidence", action="append", default=[])
    p.add_argument("--image", action="append", default=[])
    p.add_argument("--timeout", type=int, default=900)
    p.add_argument("--authorized", action="store_true", help="Confirm authorization for this CLI service and evidence")
    args = parser.parse_args()
    try:
        if args.command == "run" and (not args.authorized or not 1 <= args.timeout <= 3600):
            raise ValueError("Run requires explicit --authorized and timeout of 1–3600 s")
        binary, version = preflight(args.codex_bin)
        if args.command == "doctor":
            print(json.dumps({"status": "cli_ready", "binary": binary, "version": version, "model_probe": "not_run"}))
            return 0
        receipt, run = dispatch(args, binary, version)
        print(json.dumps({**receipt, "record": str(run)}, ensure_ascii=False))
        return 0 if receipt["status"] == "completed_cli" else 2
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
