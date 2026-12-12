"""Exercise the JSON pipe with mocked HTTPS. No credentials or live API calls."""

import io
import json
import os
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("ACADEMIC_WRITER_SKILL_DIR", ROOT / "skills" / "academic-writer"))
ADAPTER = str(SKILL / "scripts" / "provider_api.py")
PACKET = {
    "provider": "gemini", "model": "gemini-example", "effort": "medium",
    "role": "editor", "pass": "copyedit", "instructions": "Edit.", "brief": "修改摘要",
}
DEEP = dict(PACKET, provider="codex", model="gpt-example", effort="xhigh",
            role="scientist", **{"pass": "deep"})
KEYS = {"GEMINI_API_KEY": "key-g-example", "OPENAI_API_KEY": "key-o-example"}


def gemini(*parts, finish="STOP"):
    return {
        "modelVersion": PACKET["model"],
        "candidates": [{"finishReason": finish, "content": {"role": "model", "parts": parts}}],
    }


def message(text, **fields):
    return {
        "type": "message", "role": "assistant", "status": "completed",
        "content": [{"type": "output_text", "text": text}], **fields,
    }


def openai(*items, **fields):
    return {
        "model": "gpt-example-2025-10-23", "reasoning": {"effort": "xhigh"},
        "status": "completed", "output": items, **fields,
    }


class AdapterTests(unittest.TestCase):
    def invoke(self, packet, reply=None, *, code=0, status=200, env=KEYS, error=None):
        data = packet if isinstance(packet, bytes) else json.dumps(packet).encode("utf-8")
        inp = io.TextIOWrapper(io.BytesIO(data), encoding="utf-8")
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        err = io.StringIO()
        with patch.dict(os.environ, env, clear=True), patch("http.client.HTTPSConnection") as https, \
                patch("sys.stdin", inp), patch("sys.stdout", out), patch("sys.stderr", err):
            connection = https.return_value
            connection.request.side_effect = error
            response = connection.getresponse.return_value
            response.status = status
            response.read.return_value = json.dumps(reply).encode("utf-8")
            with self.assertRaises(SystemExit) as exit_info:
                runpy.run_path(ADAPTER, run_name="__main__")
        self.assertEqual(exit_info.exception.code, code)
        data = out.buffer.getvalue().decode("utf-8")
        for secret in (*KEYS.values(), "private", PACKET["brief"]):
            self.assertNotIn(secret, data + err.getvalue())
        if code in (2, 3):
            https.assert_not_called()
        else:
            https.assert_called_once()
            connection.request.assert_called_once()
            connection.close.assert_called_once()
        if code:
            self.assertEqual(data, "")
            self.assertTrue(err.getvalue().strip())
            return
        self.assertFalse(err.getvalue())
        method, path, body, headers = connection.request.call_args.args
        self.assertEqual(method, "POST")
        return https.call_args.args[0], path, headers, json.loads(body), json.loads(data)

    def test_gemini_text_only_and_effort_provenance(self):
        reply = gemini({"thought": True, "text": "private"}, {"text": "改", "thoughtSignature": "private"},
                       {"text": "好"})
        host, path, headers, body, result = self.invoke(PACKET, reply)
        self.assertEqual(host, "generativelanguage.googleapis.com")
        self.assertEqual(path, "/v1beta/models/gemini-example:generateContent")
        self.assertEqual(headers["x-goog-api-key"], KEYS["GEMINI_API_KEY"])
        self.assertNotIn("Authorization", headers)
        self.assertEqual(body["systemInstruction"]["parts"][0]["text"], PACKET["instructions"])
        self.assertEqual(body["contents"][0]["parts"][0]["text"], PACKET["brief"])
        self.assertEqual(body["generationConfig"]["thinkingConfig"],
                         {"thinkingLevel": "MEDIUM", "includeThoughts": False})
        self.assertNotIn("tools", body)
        self.assertEqual(result, {"provider": "gemini", "model": "gemini-example",
                                  "reported_model": "gemini-example", "effort": "medium",
                                  "effort_source": "requested", "output": "改好"})

    def test_openai_final_answer_and_snapshot(self):
        reply = openai({"type": "reasoning", "summary": [{"text": "private"}]},
                       message("private", phase="commentary"), message("Answer.", phase="final_answer"))
        host, path, headers, body, result = self.invoke(DEEP, reply)
        self.assertEqual((host, path), ("api.openai.com", "/v1/responses"))
        self.assertEqual(headers["Authorization"], "Bearer " + KEYS["OPENAI_API_KEY"])
        self.assertNotIn("x-goog-api-key", headers)
        self.assertEqual(body, {"model": DEEP["model"], "input": DEEP["brief"],
                                "instructions": DEEP["instructions"], "reasoning": {"effort": "xhigh"},
                                "store": False, "tools": []})
        self.assertEqual(result, {"provider": "codex", "model": "gpt-example",
                                  "reported_model": reply["model"], "effort": "xhigh",
                                  "effort_source": "reported", "output": "Answer."})
        self.assertEqual(self.invoke(DEEP, openai(message("OK"), reasoning=None))[-1]["effort_source"],
                         "requested")

    def test_invocation_id_preserved_if_reported(self):
        reply = dict(gemini({"text": "ok"}), responseId="native-response-1")
        self.assertEqual(self.invoke(PACKET, reply)[-1]["session_id"], "native-response-1")
        self.assertEqual(self.invoke(DEEP, openai(message("ok"), id="resp-2"))[-1]["session_id"], "resp-2")
        self.invoke(DEEP, openai(message("ok"), id=KEYS["OPENAI_API_KEY"]), code=6)

    def test_no_transmission_on_bad_inputs(self):
        for packet in [b"\xff", b"{", {}, dict(PACKET, model="../../elsewhere"),
                       dict(PACKET, brief=KEYS["GEMINI_API_KEY"]), dict(PACKET, provider="invalid")]:
            self.invoke(packet, code=2)
        self.invoke(PACKET, code=3, env={"OPENAI_API_KEY": KEYS["OPENAI_API_KEY"]})
        self.invoke(DEEP, code=3, env={"OPENAI_API_KEY": "foo\r\nbar"})

    def test_no_redirect_retry_or_error_body_echo(self):
        for status in (302, 307, 401, 429):
            self.invoke(DEEP, {"error": "private"}, code=4, status=status)
        self.invoke(PACKET, code=5, error=TimeoutError("private"))

    def test_no_partial_refused_or_nontext_output(self):
        for reply in [gemini({"text": "part"}, finish="MAX_TOKENS"), gemini({"thought": True, "text": "private"}),
                      gemini({"text": "part"}, {"functionCall": {}}), gemini({"text": KEYS["GEMINI_API_KEY"]}),
                      {"promptFeedback": {"blockReason": "SAFETY"}}, {}, None]:
            self.invoke(PACKET, reply, code=6)
        for reply in [openai(message("part"), status="incomplete"), openai(message("part", status="incomplete")),
                      openai(message("private", phase="commentary")), openai({"type": "function_call"}),
                      openai({**message(""), "content": [{"type": "refusal", "refusal": "private"}]})]:
            self.invoke(DEEP, reply, code=6)

    def test_reject_model_and_effort_mismatch(self):
        for model in (None, "gpt-example-other", "gpt-example-2025-02-30", "other-2025-10-23"):
            self.invoke(DEEP, openai(message("OK"), model=model), code=7)
        self.invoke(DEEP, openai(message("OK"), reasoning={"effort": "high"}), code=7)
        self.invoke(PACKET, dict(gemini({"text": "OK"}), modelVersion="other"), code=7)


if __name__ == "__main__":
    unittest.main()
