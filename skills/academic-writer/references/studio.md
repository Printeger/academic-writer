# Studio operations

Use only for authorized multi-round work. Start from the [notebook](notebook.md), not for a local edit or a read-only request. Keep all research material, state and generated briefs private. Follow the [editorial team](editorial-team.md) for model routing. The project owner performs one state update at a time.

## A project with files

Run from the paper root. Keep `SKILL` set to the installed directory. Use exact locally available model identifiers after preflight. The host does this work, including summarizing decisions for the author. Never require the author to manage six chats. Use Python 3.9 or newer.

```bash
PAPER="$PWD"
studio() { python3 -B "$SKILL/scripts/coordinator.py" --root "$PAPER" "$@"; }
book() { python3 -B "$SKILL/scripts/paper.py" --root "$PAPER" "$@"; }
book init
studio start --entry main.tex --gemini "$GEMINI_MODEL" --codex "$CODEX_MODEL" \
  --evidence study.md --voice voice.txt --pdf paper.pdf
studio status
```

For an existing notebook skip initialization. For an existing studio use status. Keep one active edition per root. Omit the voice or PDF option when absent. Use normalized paths below the paper root, no symlinks. Supply selected UTF-8 material only. Repeat `--evidence` for stable shared background. Keep changing chapter-specific text, extracts and CSV data in that chapter's `--context`. Keep credentials out. Evidence paths are **read into briefs**. Never send an entire research tree. Do not mix records from other workflows.

## Run one eligible task

Status lists available work and reasons a prior record needs renewal. Use the exact task key. First inspect the local request, scope and recipients. Forward authorized advice only within agreed permissions. For actual work choose **one** supported route per task. No fallback. The examples illustrate alternatives on different tasks, not a complete run.

```bash
studio brief idea.scientist
studio run idea.scientist --backend codex-cli --authorized
studio result idea.scientist
studio run idea.scholar --backend adapter --adapter "$SKILL/scripts/provider_api.py" --authorized
studio brief idea.architect
studio import idea.architect --receipt host/architect.json --output host/architect.txt
```

- Native host or neutral bridge. Send `request.instructions`, the exact `request.brief` string and all `images` in order in a fresh session with the specified route. Respect system and managed instructions. Obtain the actual host response and execution metadata. A trusted host can wrap the native result as a JSON receipt using the following schema. Compute hashes of the exact UTF-8 brief and response bytes including trailing newlines. Do not hash the surrounding JSON. Include `image_sha256` from the actual attachments in order for image jobs. Set unavailable reported model/effort to null. Without a real session or invocation ID leave this task incomplete. An import checks consistency of host testimony, it cannot authenticate the provider.
- Codex CLI. Use `codex_dispatch.py doctor` first. The coordinator executes isolated authorized calls for the three Codex roles. An optional `--deep` on brief or run is for Scientist or Skeptic only. A text adapter cannot inspect images. Native visual jobs require an image-capable session.
- Preserve results and status even when other routes fail. A failed call remains outstanding. Never invent output, copy session IDs, change global configuration or ask a host to self-certify a preferred model. Independent briefs can run concurrently in distinct host sessions. Import each result serially. Use serial writes for all notebook operations. The Editor alone applies the returned manuscript and checks it. Neither run nor import writes paper text.
- For user-authorized alternate routes, keep their actual identity in separate notes if the helper cannot represent them. Leave the default assignment incomplete. A single-session request can still receive the requested draft or edit.

```json
{"workflow":"academic-writer","role":"architect","pass":"main","backend":"native","provider":"gemini",
 "requested_model":"<exact requested model>","requested_effort":"high","reported_model":null,
 "reported_effort":null,"session_id":"<real invocation ID>","status":"completed",
 "brief_sha256":"<brief digest>","output_sha256":"<output digest>"}
```

## Follow the four loops

1. **Research.** Fill the scope and reading notes and record them with `book record scope` and `book record reading`, each with `--note` describing work performed. State any reading shortfall with `--partial`. With multiple independent assignments ready, start with the five `idea.*` specialists. Editor synthesizes after all five. Missing routes leave a partial panel. Continue independently useful work without inventing receipt history.
2. **Design.** Run the three `design.*` specialists then Editor. Apply decisions in the five plan notes and style guides. Record plan. For a full new paper capture one author choice with an actual locator. Use `--decision write-through` only for explicit permission to write without waiting. Neither choice approves an image.
3. **Compose.** Register each chapter once. Include `--technical` for science or math and `--visual` when artwork participates. Scholar supplies section examples by default. Only for an unchanged reading decision substitute a located note via `--reuse`. Run the ready roles then `chapter.ID.write`. Apply the text, inspect it and capture that standalone section. For a monolithic manuscript use a clean section extract. Do not include plans, hidden notes, macro comments or previous reports. Inspect the blind brief before routing. For visual chapters attach actual working pages. Run reverse, comparison and applicable specialist checks. Read and apply `chapter.ID.revise`, verify against sources, then assemble the actual manuscript.
4. **Refine.** Capture `review` with print-size page images for a PDF or illustrated paper. Obtain the four independent reviews, then Editor high. Resolve substantive findings before capturing `literary`. Only a new Editor medium session can take `critic`. The `author` task is Editor high. Apply the final choices. Reopen review if the meaning changed. Check remaining signals and assets, rebuild, capture `proof` and run its science and applicable visual checks. Recheck the actual returned output for unresolved findings before recording completion.

Examples of the manual checkpoints between assigned calls follow. A capture freezes the actual current text, never an intended future version. Keep working and final page images at distinct immutable paths. Repeat `--image` for all relevant pages. Text-only projects omit these options.

```bash
book record plan --note "Matched scope, tests, visuals and section arguments"
studio capture decision --decision approved --note "Author accepted the coverage framing in message 5"
studio chapter method --purpose "Explain the choice of observation window" --technical --visual --context timing.csv
studio capture chapter.method.draft --source sections/method.tex --image work/method.png --note "Placed timing diagram"
studio capture review --image work/review.png --note "Integrated all verified sections"
studio capture literary --note "Reconciled group definitions with the original data"
studio capture proof --image print/page1.png --note "Rebuilt the actual delivery PDF and compared the changed passages"
```

## Reopen only the affected work

Use [review dispositions](review_protocol.md). Assign an ID, track the actual affected passages and sources and verify changes. Record missing experiments as research tasks, scope the claim and retain any material limit. A preference can be rejected. A demonstrated error cannot. After a harmless change to a closed issue's files, use `reverified` only after actually checking that the prior disposition still holds.

```bash
studio issue counts open --kind gap --track sections/results.tex --track counts.csv --note "Matched denominator missing in paragraph 2"
studio issue counts scoped --note "Checked that the revised result now compares coverage only"
studio reopen review --note "The corrected denominator changes the central result"
```

`status` tracks dependencies. Unchanged chapter inputs and existing reviews survive unrelated changes. If changing the story or the reviewed text itself, reopen the earliest affected snapshot, such as `chapter.method.draft`, `review` or `literary`. Past captures are frozen, so ordinary editing does not create a loop. The proof is checked against the live edition. A new proof is sufficient for a purely typographic change. Confirm replacements to any stale figure approval separately.

## Check the delivered edition

Record draft with all active sources, review and art, and submission with the PDF if applicable, following the [notebook](notebook.md). These document actual scope. They never grant submission authority.

```bash
python3 -B "$SKILL/scripts/prose_lint.py" main.tex --json
python3 -B "$SKILL/scripts/figure_review.py" --root "$PAPER"
python3 -B "$SKILL/scripts/quality_gate.py" --root "$PAPER"
```

Resolve individual signals. For valid notation missed by the scanner, quotations, required format or meaningful stylistic exceptions, put `{"digest":"<current scan digest>","exceptions":{"<finding ID>":"<specific reason>"}}` in `.academic-writer/exceptions.json`. Rerun after edits and review every retained exception. The standalone scan takes `--decisions` explicitly. The project gate reads this file automatically and keeps undismissed warnings visible as incomplete.

The gate reports separate source, reading, review, routing and visual records. Exit 0 means records are present and current, 1 indicates gaps, 2 indicates invalid input. Check null telemetry, access limits, model outputs, physical relationships and artwork by judgment. Literal file scanning cannot evaluate arbitrary macros, dynamic paths, generated labels, rendered punctuation, the identity of a reviewer or the contents of every page. Inspect the delivery PDF itself. In unsupported layouts report partial coverage. Never convert a return code to a scientific or aesthetic grade.
