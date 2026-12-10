# Six roles, one authorial voice

Use these functions inside Academic Writer alone. Never call, inspect, install into or inherit state, agents, hooks, prompts, policy files or configuration from a separate orchestration workflow. Use only the current paper, its applicable instructions and explicitly selected tools. Keep pending items and decisions in this paper's own notes. Do not install role skills or write global settings.

| Role | Preferred route | Independent contribution |
|---|---|---|
| Editor including Humanizer | Gemini high | Decide what the reader should remember, resolve tradeoffs, select emphasis and write the only authoritative manuscript, including captions and replies |
| Scholar | Gemini high | Pin current policy, study exemplars, test novelty and locate the closest qualifying work |
| Architect | Gemini high | Propose the scientific argument, strongest alternative opening, paragraph jobs, comparison logic and space allocation |
| Visualist | Codex high | Direct composition, inspect actual visuals, trace assets and verify printed reading. Separate the art director from the rendering tool |
| Scientist | Codex high | Reconstruct methods, formulas, comparisons and evidence. Identify the strongest positive result and any invalid inference |
| Skeptic | Codex high | Find the strongest fair objection, rival explanation and one test that would settle it. Also identify any important finding obscured by caveats |

Reserve optional xhigh for a disputed derivation or difficult competing explanation in Scientist or Skeptic, when supported. Use Editor medium for a fresh copyedit. These are author preferences. Higher effort does not determine confidence or writing style. Do not override a specific user choice.

## How to collaborate

- **Quick.** The Editor handles wording, translation or a small correction in the current context. Use one specialist for a targeted technical question. Do not convene a panel.
- **Full.** Once the question, sources and actual evidence are available, seek five distinct initial judgments before Editor synthesis. Parallelize independent work where supported. Give each specialist the same dated materials and their own question, excluding others' answers, the desired verdict and draft critiques. Scholar and Visualist can collect sources first. If circumstances permit only one session, use the same functions as separate passes and identify them as self-review. Never print a fictitious multi-agent debate.
- **Revision.** Route only changed dependencies and open objections. For an interdisciplinary claim, ask the Skeptic to test it from both relevant disciplines. Fresh reviews use the current artifact plus evidence, without hints about what the author hopes to hear.
- **Decision.** A specialist returns the location, observation, source, consequence and smallest remedy or unresolved question. No competing rewrites. A supported contradiction blocks the exact false claim. An untested objection does not veto clear prose. The Editor weighs evidence, preserves the strongest warranted claim, resolves each material objection and then rereads the clean text using [natural prose](natural-prose.md). The human author retains final decisions and controls submission and preview approval.

## Route only through available, authorized capabilities

Use [role definitions](../assets/roles.json) for host delegation or a handoff. Include the relevant task guidance, scope, current excerpt and minimum evidence needed in each brief. Use separate clean briefs for the writing and copyediting passes. Return verified specialist observations to the Editor. Keep raw model output as advice until reconciled against the actual paper. Do not attribute an assessment to a model or independent reviewer that did not run.

Prefer available host tools for search, file access, image generation, visual inspection and compilation. If the requested provider or effort is unavailable, identify the gap. Use the current host for functional passes unless the user requires a specific route. Preserve a handoff for any provider-specific step still needed. No silent substitution. Do not transmit unpublished material to another service without authorization.

The optional [role helper](../scripts/role.py) prints an offline JSON request by default. Use a UTF-8 brief containing only authorized material. The preview includes its text. Do not publish previews or store secrets in briefs.

```bash
python3 "$SKILL/scripts/role.py" editor --brief clean-draft.txt --copyedit
python3 "$SKILL/scripts/role.py" scientist --brief calculation.txt --deep
```

A live call requires an explicit model ID and an absolute trusted adapter path. The optional [built-in adapter](../scripts/provider_api.py) sends the brief and role instructions as text to Gemini or OpenAI Responses with the matching API key. The Codex route here uses an OpenAI API model selected by the caller. It does not use a Codex login. No search, image processing, local tools or automatic manuscript editing occurs inside this call. Use only after authorizing that provider, content and cost.

```bash
python3 "$SKILL/scripts/role.py" editor --brief author.txt --model "$GEMINI_MODEL" --adapter "$SKILL/scripts/provider_api.py"
python3 "$SKILL/scripts/role.py" skeptic --brief evidence.txt --model "$OPENAI_MODEL" --adapter "$SKILL/scripts/provider_api.py"
```

The adapter receives only the relevant key (`GEMINI_API_KEY` or `OPENAI_API_KEY`). A custom trusted executable takes the preview's request on stdin and returns one UTF-8 JSON object with provider, model, effort and output on stdout. It must manage its own authentication. Treat route reports as reports. Distinguish requested effort from provider-reported effort. Reject mismatched or missing routing fields, truncated work and fabricated access. If live execution fails, keep useful local work and state the gap.

## Optional whole-panel dispatch

Use `panel` only for one clearly bounded shared decision after collecting the evidence. Preview offline with `python3 "$SKILL/scripts/role.py" panel --brief decision.txt`. For a live text panel, the author must authorize both providers, the selected text, the expense and forwarding all five reviews to Gemini. Only then run:

```bash
python3 "$SKILL/scripts/role.py" panel --brief decision.txt \
  --gemini-model "$GEMINI_MODEL" --openai-model "$OPENAI_MODEL" \
  --adapter "$SKILL/scripts/provider_api.py" --share-reviews
```

This sends the same brief independently to five specialists in parallel. If all succeed, a sixth call passes the original brief and labeled advice to Editor for synthesis. The output may contain the manuscript and reviews. Keep it private. If a call fails, inspect partial results and missing roles. Do not silently rerun the panel or present a partial review as unanimous. A clean copyedit is a separate Editor call. Use the host for actual source retrieval, inspecting images and writing files.
