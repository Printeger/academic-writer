"""Stage dispatch and receipt validation for Academic Writer.

Use request() for an independent host call, then validate() before importing
its native receipt. This checks local consistency, not remote identity.
execute() runs only an explicitly authorized CLI or adapter. It never chooses
a fallback. Preserve the session ID across imports for replay checks.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from types import SimpleNamespace

if __package__:
    from . import codex_dispatch, provider_api, role as roles
else:
    import codex_dispatch
    import provider_api
    import role as roles


BACKENDS = ("codex-cli", "adapter", "native")


def _identifier(value):
    return (isinstance(value, str) and bool(value.strip()) and
            value == value.strip() and value.isprintable())


def _text(value):
    return isinstance(value, str) and bool(value.strip()) and "\x00" not in value


def _digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def request(role, mode, model, brief):
    """Return a local preview. Only previews allow an unspecified model."""
    config = json.loads(roles.CONFIG.read_text(encoding="utf-8"))
    if not isinstance(role, str) or role not in config["roles"]:
        raise ValueError("unknown Academic Writer role")
    spec = config["roles"][role]
    if mode != "main" and (mode not in ("deep", "copyedit", "prose", "abstract") or mode not in spec):
        raise ValueError("unsupported pass for this role")
    if model is not None and not _identifier(model):
        raise ValueError("invalid route model")
    if not _text(brief):
        raise ValueError("a nonempty text brief is required")
    return roles.make_request(config, role, mode, model, brief)


def _binding(job, output):
    return {
        "workflow": "academic-writer", "role": job["role"], "pass": job["pass"],
        "provider": job["provider"], "requested_model": job["model"],
        "requested_effort": job["effort"], "status": "completed",
        "brief_sha256": _digest(job["brief"]), "output_sha256": _digest(output),
    }


def validate(receipt, role, mode, model, brief, output):
    """List mismatches. Caller checks session freshness against the project ledger.

    Native receipts attest the requested role, actual provider and a real
    session/invocation. Report unavailable model or effort explicitly as null.
    UTF-8 digests include terminal newlines. Do not reformat reviews on import.
    """
    if not isinstance(receipt, dict):
        return ["receipt must be an object"]
    if not _identifier(model):
        return ["missing or invalid requested model"]
    if not _text(output):
        return ["empty or invalid role output"]
    try:
        job = request(role, mode, model, brief)
        expected = _binding(job, output)
    except (OSError, ValueError) as exc:
        return [str(exc)]
    errors = ["missing or mismatched " + name for name, value in expected.items()
              if receipt.get(name) != value]
    backend = receipt.get("backend")
    if backend not in BACKENDS or (backend == "codex-cli" and job["provider"] != "codex"):
        errors.append("unsupported backend for assigned role")
    sid = receipt.get("session_id")
    if not _identifier(sid) or sid.casefold() in ("unknown", "none", "n/a", "null", "pending"):
        errors.append("real session or invocation ID required")
    if "reported_model" not in receipt or (
        receipt["reported_model"] is not None and
        not provider_api.model_matches(model, receipt["reported_model"])
    ):
        errors.append("missing or mismatched reported_model")
    if receipt.get("reported_effort", "") not in (None, job["effort"]):
        errors.append("missing or mismatched reported_effort")
    return errors


def _codex(job, root, images, timeout):
    if job["provider"] != "codex":
        raise ValueError("Codex CLI cannot serve this role")
    binary, version = codex_dispatch.preflight(os.environ.get("CODEX_BIN", "codex"))
    with tempfile.TemporaryDirectory(prefix="aw-brief-") as tmp:
        brief_path = Path(tmp) / "request.txt"
        brief_path.write_bytes(job["brief"].encode("utf-8"))
        args = SimpleNamespace(role=job["role"], deep=job["pass"] == "deep",
                               model=job["model"], root=root, brief=brief_path,
                               evidence=[], image=list(images), timeout=timeout)
        report, folder = codex_dispatch.dispatch(args, binary, version)
    if report["status"] != "completed_cli":
        raise ValueError("Codex dispatch incomplete. Inspect " + str(folder / "receipt.json"))
    output = (folder / "result.md").read_bytes().decode("utf-8")
    # Check the original CLI fields rather than replacing them with the plan.
    return {**report, "record": str(folder), "status": "completed"}, output


def execute(role, mode, model, brief, root, backend, *, adapter=None, images=(),
            timeout=900, authorized=False):
    """Run a single call and return (validated receipt, exact output text)."""
    if authorized is not True:
        raise ValueError("authorization for the selected service and material required")
    if not _identifier(model):
        raise ValueError("an explicit requested model is required")
    if type(timeout) is not int or not 1 <= timeout <= 3600:
        raise ValueError("timeout must be 1 to 3600 seconds")
    job = request(role, mode, model, brief)
    for name in roles.KEYS.values():
        key = os.environ.get(name)
        if key and (key in brief or key in model):
            raise ValueError("remove provider credentials from the request")
    try:
        if backend == "codex-cli":
            if adapter is not None:
                raise ValueError("do not combine Codex CLI with an adapter")
            receipt, output = _codex(job, root, images, timeout)
        elif backend == "adapter":
            if not adapter or images:
                raise ValueError("text route needs an explicit adapter and cannot take images")
            if timeout > 1800:
                raise ValueError("adapter timeout must not exceed 1800 seconds")
            report = roles.dispatch(Path(adapter), job, timeout)
            output = report["output"]
            receipt = {
                **_binding(job, output), "backend": backend,
                "session_id": report["session_id"], "session_source": report["session_source"],
                "reported_model": report.get("reported_model"),
                "reported_effort": report.get("effort") if report.get("effort_source") == "reported" else None,
            }
        else:
            raise ValueError("use request and validate for native host sessions")
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError("dispatch failed or unavailable. Check this route locally") from exc
    errors = validate(receipt, role, mode, model, brief, output)
    if errors:
        raise ValueError(", ".join(errors))
    return receipt, output
