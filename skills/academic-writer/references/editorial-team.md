# Six roles, one authorial voice

Academic Writer owns the role definitions, briefs, editorial decisions and paper-local records. It may reuse authenticated CLI clients, SDKs and shared execution bridges. Inspect or borrow generic bridge code as needed; do not activate or inherit another workflow's personas, task state, hooks, prompts or orchestration lifecycle. A bridge is compatible only if it accepts the Academic Writer role brief and requested model/effort, creates an independent session, returns its own result and does not write another workflow's state. The existing Maverick Forge persona-bound forge_dispatch is not such a neutral call: reuse its lower-level execution design or a verified neutral bridge variant instead of starting a Maverick task. Do not change global settings or Maverick itself.

| Role | Assigned route | Independent contribution |
|---|---|---|
| Editor including Humanizer | Gemini high | Decide what the reader should remember, resolve tradeoffs, select emphasis and write the only authoritative manuscript, including captions and replies |
| Scholar | Gemini high | Pin current policy, study exemplars, test novelty and locate the closest qualifying work |
| Architect | Gemini high | Propose the scientific argument, strongest alternative opening, paragraph jobs, comparison logic and space allocation |
| Visualist | Codex high | Direct composition, inspect actual visuals, trace assets and verify printed reading. Separate the art director from the rendering tool |
| Scientist | Codex high | Reconstruct methods, formulas, comparisons and evidence. Identify the strongest positive result and any invalid inference |
| Skeptic | Codex high | Find the strongest fair objection, rival explanation and one test that would settle it. Also identify any important finding obscured by caveats |

Reserve optional xhigh for a disputed derivation or difficult competing explanation in Scientist or Skeptic, when supported. After substantive revisions require Editor medium as Literary Critic in an independent session. Use Editor high again for the final author decision. These assignments are required for Full paper and applicable delegated Revision passes unless the user explicitly changes the route. Higher effort does not determine confidence or writing style. A host's default effort is not proof of an assigned effort.

Use [studio operations](studio.md) for recurring assignments, real receipts and the clean reading boundary. Follow the [review protocol](review_protocol.md) for disagreements. Dispatch briefs use the actual role instructions in roles.json. Supply task-specific material deliberately.

## How to collaborate

- **Quick.** The Editor handles wording, translation or a small correction in the current context. Use one specialist for a targeted technical question. Do not convene a panel.
- **Full.** Once the question, sources and actual evidence are available, seek five distinct initial judgments before Editor synthesis. Parallelize independent work where supported. Give each specialist the same dated materials and their own question, excluding others' answers, the desired verdict and draft critiques. Scholar and Visualist can collect sources first. If a required role cannot run, preserve the other results and mark the panel incomplete. Only with an explicit user route override may a same-session substitute fill in, and it remains a same-model pass, not an independent cross-model review. Never print a fictitious multi-agent debate.
- **Revision.** Route only changed dependencies and open objections. For an interdisciplinary claim, ask the Skeptic to test it from both relevant disciplines. Fresh reviews use the current artifact plus evidence, without hints about what the author hopes to hear.
- **Decision.** A specialist returns the location, observation, source, consequence and smallest remedy or unresolved question. No competing rewrites. A supported contradiction blocks the exact false claim. An untested objection does not veto clear prose. The Editor weighs evidence, preserves the strongest warranted claim, resolves each material objection and then rereads the clean text using [natural prose](LITERARY_DOCTRINE.md). The human author retains final decisions and controls submission and preview approval.

## Route only through available, authorized capabilities

Use [role definitions](../assets/roles.json) for host delegation or a handoff. Include the relevant task guidance, scope, current excerpt and minimum evidence needed in each brief. Use separate clean briefs for the writing and copyediting passes. Return verified specialist observations to the Editor. Keep raw model output as advice until reconciled against the actual paper. Do not attribute an assessment to a model or independent reviewer that did not run.

Prefer available host tools for search, file access, image generation, visual inspection and compilation. Perform routing preflight before any Full panel or delegated Revision pass:

1. Read roles.json and determine the required roles. Discover actual native subagents, authenticated local CLI clients (codex and agy), and trusted compatible neutral bridges. Check executable version, supported flags, login, model and effort support; use a non-sensitive live smoke test when necessary. Do not infer unavailability from missing API keys. Do not change account or global configuration automatically.
2. In an Antigravity session, use the actual Gemini 4 Neon high route for Editor, Scholar and Architect and a verified Gemini medium route for copyedit. Native invoke_subagent is appropriate only when it actually supports the assigned model/effort. Use authenticated Codex CLI for the three Codex specialists. In other hosts, use an available correct-provider native route or compatible CLI/neutral bridge; do not assume a headless AGY command or model slug without checking it locally.
3. Use the bundled native Codex dispatcher below, a verified equivalent neutral bridge or a correctly scoped host route. The optional API adapter is another alternative, not a prerequisite for CLI execution. Authorize the selected provider, material and cost once for the task scope; do not ask again for unchanged authorized work. Local CLI login still sends material to the configured remote model service.
4. Before Editor synthesis or review closure, record role, pass, requested provider/model/effort, actual execution mechanism, reported model/effort if exposed (otherwise unknown), session or invocation ID where available, result path, input scope and status. A real session and completed output are required; a brief, configuration, launch or another role's response is not a completed review. A route mismatch or failure leaves that assignment incomplete. Continue unrelated work. No silent model substitution, no fake model metadata and no full dual-model completion claim for a partial panel.

### Native Codex CLI (no API-key requirement when already logged in)

Use the [native dispatcher](../scripts/codex_dispatch.py) for independent read-only Visualist, Scientist and Skeptic calls. It uses the existing Codex CLI login, not the API adapter's stripped environment. The model default follows the existing gpt-6.2-sol setup; verify its availability on the current machine or explicitly select the supported Codex model. The doctor checks executable, flags and login only; a real smoke run verifies that the requested model/effort actually works. Run only after authorization for the material and service.

```bash
python3 "$SKILL/scripts/codex_dispatch.py" doctor
python3 "$SKILL/scripts/codex_dispatch.py" run scientist --root "$PAPER" --brief brief.txt --authorized
python3 "$SKILL/scripts/codex_dispatch.py" run skeptic --root "$PAPER" --brief evidence.txt --deep --authorized
python3 "$SKILL/scripts/codex_dispatch.py" run visualist --root "$PAPER" --brief figure.txt --image preview.png --authorized
```

The driver starts Codex outside the research project in a neutral temporary directory, suppresses user configuration and project instructions for that invocation, requests read-only command sandboxing and disables workflow hooks and nested agent delegation. It does not modify global settings, bypass managed policies or guarantee that every read is restricted to an allowlist. Give only authorized evidence paths with repeatable --evidence and actual images with --image. It writes unique run receipts, event logs and successful output under the paper's .academic-writer/dispatch directory. Inspect the output and reported coverage; a successful command is not a scientific certification. A provider/effort not exposed in CLI events remains unknown rather than inferred. If the installed CLI lacks required flags or the isolated route cannot use the configured model, report the gap and choose a verified equivalent neutral route without relaxing the workflow boundary.

### Optional API or custom text adapter

The optional [role helper](../scripts/role.py) prints an offline JSON request by default. Use a UTF-8 brief containing only authorized material. The preview includes its text. Do not publish previews or store secrets in briefs.

```bash
python3 "$SKILL/scripts/role.py" editor --brief clean-draft.txt --copyedit
python3 "$SKILL/scripts/role.py" scientist --brief calculation.txt --deep
```

For a live role.py adapter call, supply an explicit model ID and an absolute trusted adapter path. This requirement does not apply to the separately documented native CLI dispatcher. The optional [built-in adapter](../scripts/provider_api.py) sends the brief and role instructions as text to Gemini or OpenAI Responses with the matching API key. The Codex route here uses an OpenAI API model selected by the caller. It does not use a Codex login. No search, image processing, local tools or automatic manuscript editing occurs inside this call. Use only after authorizing that provider, content and cost.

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
