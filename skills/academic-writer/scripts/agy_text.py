"""Single-turn text dispatch through the authenticated AGY CLI. No fallback."""
import json
import subprocess
import tempfile

import routing


def parse_stream(job, stream):
    events = [json.loads(line) for line in stream.splitlines() if line.strip()]
    if events and events[-1].get('event')=='result' and events[-1].get('result',{}).get('status')!='SUCCESS':
        end = events[-1]['result']
        raise ValueError("Incomplete AGY session "+str(end.get("conversation_id",""))+": "+str(end.get("error","unknown"))[:250])
    if (not events or events[0].get("event") != "init" or events[-1].get("event") != "result"
            or any(e.get("event") != "step_update" or
                   e["step_update"]["step_type"] not in ("user_input", "agent_response")
                   for e in events[1:-1])):
        raise ValueError("Expected one clean text call without tools: " + str({e.get("step_update", {}).get("step_type", e.get("event")) for e in events}))
    result = events[-1]["result"]
    if (result.get("status") != "SUCCESS" or result.get("num_turns") != 1
            or result.get("conversation_id") != events[0].get("conversation_id")):
        raise ValueError("Incomplete AGY session: " + str(result.get("error", "unknown"))[:250])
    output = result["response"]
    receipt = dict(routing._binding(job, output), backend="native", mechanism="agy-stream",
                   session_id=result["conversation_id"], reported_model=events[0]["init"]["model"],
                   reported_effort=events[0]["init"].get("effort"), usage=result.get("usage"))
    errors = routing.validate(receipt, job["role"], job["pass"], job["model"], job["brief"], output)
    if errors:
        raise ValueError(", ".join(errors))
    return receipt, output


def execute(role, mode, model, brief, *, authorized=False, timeout=None):
    job = routing.request(role, mode, model, brief)
    if authorized is not True or job["provider"] != "gemini" or not model:
        raise ValueError("An authorized Gemini role and model are required")
    studio = json.loads(routing.roles.CONFIG.read_text())["roles"][role].get("studio")
    if timeout is None:
        timeout = 1200 if studio else 600
    command = ["agy", "--model", model, "--effort", job["effort"], "--disable-slash-commands",
               "--input-format", "stream-json", "--output-format", "stream-json",
               "--print-timeout", str(timeout) + "s", "--print", ""]
    prompt = ("Independent Academic Writer text-only assignment. No tools, files, outside "
              "context, delegation or other workflows. Return only what is requested.\n"
              + job["instructions"] + "\nAssignment and source data:\n" + brief)
    if studio:
        prompt = job["instructions"] + "\n" + brief
    packet = json.dumps({"event": "user", "message": {"content": prompt}}) + "\n"
    with tempfile.TemporaryDirectory(prefix="aw-text-") as work:
        result = subprocess.run(command, input=packet, text=True, cwd=work, timeout=timeout + 15,
                                capture_output=True, check=True)
    return parse_stream(job, result.stdout)
