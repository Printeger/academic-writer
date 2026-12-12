"""Opt-in UTF-8 JSON pipe for a single text-only role call. No tool use or retries.

Gemini generateContent: https://ai.google.dev/api/generate-content
OpenAI Responses: https://developers.openai.com/api/reference/resources/responses/methods/create
"""

import http.client
import json
import os
import re
import sys
from datetime import date


KEYS = {"gemini": "GEMINI_API_KEY", "codex": "OPENAI_API_KEY"}
ERRORS = {
    2: "Invalid role input.",
    3: "Selected API key missing or unusable.",
    4: "Provider rejected the request or returned a non-200 status.",
    5: "Provider connection failed or timed out.",
    6: "Invalid, incomplete, refused or unsafe provider response.",
    7: "Provider model or effort mismatch.",
}


class Failure(Exception):
    """Communicate fixed status codes without printing requests, secrets or service replies."""


def check(condition, code=6):
    if not condition:
        raise Failure(code)


def request_for(packet, key):
    model, effort = packet["model"], packet["effort"]
    instructions, brief = packet["instructions"], packet["brief"]
    if packet["provider"] == "gemini":
        path = "/v1beta/models/" + model + ":generateContent"
        body = {
            "systemInstruction": {"parts": [{"text": instructions}]},
            "contents": [{"role": "user", "parts": [{"text": brief}]}],
            "generationConfig": {
                "thinkingConfig": {"thinkingLevel": effort.upper(), "includeThoughts": False},
                "responseModalities": ["TEXT"],
            },
        }
        return "generativelanguage.googleapis.com", path, {"x-goog-api-key": key}, body
    body = {
        "model": model, "instructions": instructions, "input": brief,
        "reasoning": {"effort": effort}, "store": False, "tools": [],
    }
    return "api.openai.com", "/v1/responses", {"Authorization": "Bearer " + key}, body


def post(host, path, headers, body):
    # http.client does not follow redirects. Credentials never enter the URL.
    connection = http.client.HTTPSConnection(host, timeout=180)
    try:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        connection.request("POST", path, data, {"Content-Type": "application/json", **headers})
        response = connection.getresponse()
        check(response.status == 200, 4)
        return json.loads(response.read().decode("utf-8"))
    finally:
        connection.close()


def gemini_text(reply):
    check(not reply.get("promptFeedback", {}).get("blockReason"))
    candidate, = reply["candidates"]
    check(candidate["finishReason"] == "STOP")
    content = candidate["content"]
    check(content.get("role", "model") == "model")
    chunks = []
    for part in content["parts"]:
        if part.get("thought") is True:
            continue
        check(part.get("thought", False) is False and isinstance(part["text"], str))
        chunks.append(part["text"])
    return reply.get("modelVersion"), None, "".join(chunks)


def openai_text(reply):
    check(reply["status"] == "completed" and not reply.get("incomplete_details"))
    chunks = []
    for item in reply["output"]:
        if item["type"] == "reasoning":
            continue
        check(item["type"] == "message" and item["status"] == "completed")
        check(item["role"] == "assistant" and item["content"])
        if item.get("phase") == "commentary":
            continue
        check(item.get("phase") in (None, "final_answer"))
        for part in item["content"]:
            check(part["type"] == "output_text" and isinstance(part["text"], str))
            chunks.append(part["text"])
    return reply.get("model"), (reply.get("reasoning") or {}).get("effort"), "".join(chunks)


def model_matches(model, reported):
    if model == reported:
        return True
    if not isinstance(reported, str):
        return False
    match = re.fullmatch(re.escape(model) + r"-([0-9]{4}-[0-9]{2}-[0-9]{2})", reported)
    if not match:
        return False
    try:
        date.fromisoformat(match.group(1))
    except ValueError:
        return False
    return True


def run(packet):
    required = ("role", "pass", "provider", "model", "effort", "instructions", "brief")
    check(isinstance(packet, dict) and all(
        isinstance(packet.get(k), str) and packet[k].strip() for k in required
    ), 2)
    provider, model, effort = packet["provider"], packet["model"], packet["effort"]
    check(provider in KEYS and effort in ("medium", "high", "xhigh"), 2)
    check(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", model), 2)
    key = os.environ.get(KEYS[provider], "")
    check(re.fullmatch(r"[!-~]+", key), 3)
    check(all(key not in packet[k] for k in required), 2)
    reply = post(*request_for(packet, key))
    check(not reply.get("error"))
    reported, level, output = (gemini_text if provider == "gemini" else openai_text)(reply)
    check(model_matches(model, reported) and level in (None, effort), 7)
    check(output.strip() and key not in output and key not in reported)
    sid = reply.get("responseId" if provider == "gemini" else "id")
    if sid is not None:
        check(isinstance(sid, str) and sid.strip() and sid.isprintable() and key not in sid)
    return {
        **({"session_id": sid} if sid is not None else {}),
        "provider": provider, "model": model, "reported_model": reported, "effort": effort,
        "effort_source": "reported" if level is not None else "requested", "output": output,
    }


def main():
    try:
        packet = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    except (ValueError, RecursionError):
        return 2
    try:
        result = run(packet)
        sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False) + "\n").encode("utf-8"))
        return 0
    except Failure as exc:
        return exc.args[0]
    except (OSError, http.client.HTTPException):
        return 5
    except (AttributeError, KeyError, TypeError, ValueError, RecursionError):
        return 6


if __name__ == "__main__":
    code = main()
    if code:
        print(ERRORS[code], file=sys.stderr)
    sys.exit(code)
