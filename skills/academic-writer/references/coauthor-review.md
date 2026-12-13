# Collaborative manuscript review

Use the first complete draft or the edition the user chose. For a new paper write the first draft without a panel. Read the typeset paper before revising it. For a pasted paragraph or a specific wording fix, edit directly. Keep explicit scientific audits, rebuttals and submission checks on their own routes. Keep all review files private.

## Read independently

Work on a copy. Use Python with PyMuPDF (tested on 1.25.5) and the configured AGY CLI for live readings. Run from the skill directory. PDF is an existing searchable paper. RUN, OUT and other destinations are fresh paths outside the manuscript. Prepare SKIM as plain UTF-8 text containing the actual title, abstract, key captions, contributions and conclusion, without answers or earlier reviews. Omitting --skim uses page one. For anonymous reading supply a redacted copy of the actual materials and check the preview, including figure pages. No automatic anonymization.

~~~sh
python3 -B scripts/review_round.py "$PDF" "$RUN" --skim "$SKIM"
python3 -B scripts/review_round.py "$PDF" "$RUN" --skim "$SKIM" --authorized
python3 -B scripts/review_round.py "$PDF" "$RUN" --skim "$SKIM" --replay
python3 -B scripts/review_markup.py "$PDF" "$RUN/round.json" "$OUT"
~~~

Preview locally first. Include --preview-images DIR on the preview command to render the exact images into a fresh directory for inspection. Inspect recipients, page ranges and actual images before sending. Use --authorized only for permitted sharing with these roles. Same arguments resume completed calls. Replay verifies recorded sessions offline. Choose --language for commentary, --workers for parallelism and --batch for the number of pages per image call. Text reviewers receive all extracted pages. The visual reviewer receives rendered pages without existing annotations. Keep missing, unreadable or truncated coverage visible. Use OCR on a separate copy for scans and verify anchors against the page. No independent review claims from host-written examples.

| Key | Existing role | Reading task |
|---|---|---|
| R | field_reader | First impression in isolation, then compare with the full draft |
| A | architect | Reconstruct what the paper actually argues, suggest moves |
| W | narrative_author | Read every section for voice, list-like writing and rhythm. Offer a concrete replacement. No AI authorship scores |
| L | invention_author | Connect assumptions, definitions, mechanism and equations |
| E | discovery_author | Find stronger supported results, check comparisons and denominators |
| V | author_visualist | Inspect rendered figures, tables and captions at print scale |
| S | source_scholar | Cross-check statements, numbers and attribution within the supplied paper. External verification needs separate source work |

Each reviewer keeps an independent identity and color. Check the annotated copy at reading size, especially visually estimated rectangles, mathematical extraction, multiple columns and repeated text. Keep positive observations. Reply to disagreements without voting. One clear objection can outweigh several stylistic preferences. Inspect manually before adopting any factual change.

## Local option

If no external calls are permitted, read locally and state who actually contributed. Import actual local observations with `python3 -B scripts/review_round.py "$PDF" "$RUN" --local local.json`, then run the same markup command. All local reviewers are explicitly labeled. Keep a single assistant's different perspectives distinct from independent readings. Assign only the pages read. Comment kinds are check, change, option and keep. For V, use a box instead of a quote when appropriate.

~~~json
{"W":{"pages":[1],"summary":"The opening is concrete.","comments":[{"page":1,"quote":"This paper is organized as follows","title":"Shorten the roadmap","why":"This repeats the headings.","suggest":"Go directly to the design question.","kind":"option"}]}}
~~~

## Place and discuss

A nonzero pending count writes the partial review and its unresolved comments to locations.json. Use --anchors anchors.json with review_markup.py and a new OUT to fix only positions. Even a successfully placed visual region can need adjustment. Key each override by the exact ID and provide one or more selectors. Pages and occurrences are one-based. Text uses literal wording from that page. A box uses left, top, right, bottom from the displayed page's top-left scaled to 1000 per dimension.

~~~json
{"A-01":[{"page":2,"quote":"The proposed method","occurrence":2}],"V1-01":[{"page":3,"box":[90,110,450,260]}]}
~~~

Deliver review.pdf and its offline review.html companion. Use the comments pane, author names and colors to navigate. A second overlapping reading may use an underline. A third may use a colored margin comment quoting the selection. Viewer chrome is application-specific. To commission synthesis, preview the following without --authorized, then run with authorization to share these comments. Supply --preferences FILE for prior author choices or an author_steward memo. Do not put preferences in the independent readings.

~~~sh
python3 -B scripts/review_actions.py chair "$RUN/round.json" "$CHAIR" --authorized
~~~

Deliver summary.md alongside the original opinions. Check important findings in the source. Stop for review-only requests. For a combined assignment proceed with the authorized revisions. The corresponding author gives advice, the researcher decides. No automatic research experiments, changes to measurements or acceptance predictions.

## Edit and reread

Use the [revision scope](manuscript-revision.md) on the matching clean source. Have the chapter authors write the approved replacements, or edit locally. Use exact IDs from this round. The host prepares a decision for every comment, including replies and earlier preferences. For example:

~~~json
{
  "A-01":{"decision":"adapt","targets":["opening"],"reason":"Move the main question before the implementation details."},
  "R-01":{"decision":"keep","reason":"The readers need the physical example."}
}
~~~

Use accept or adapt with edited scope targets. Keep, discuss and defer take a reason without targets. Use lowercase keys and values for decision names. Map several compatible comments to one edit. Keep substantive disagreements explicit. Avoid promises about unresolved issues.

To commission the original chapter roles, preview the drafting command and use --authorized for permitted sharing. Review WRITERS/drafts.json, apply local corrections and save as edits.json. For local writing skip draft. The choices file links reviewer IDs to actions. The scope must contain only the selected changes and any KEEP anchors.

~~~sh
python3 -B scripts/review_actions.py draft "$RUN/round.json" "$WRITERS" "$ROOT" scope.json choices.json
python3 -B scripts/review_actions.py draft "$RUN/round.json" "$WRITERS" "$ROOT" scope.json choices.json --authorized
python3 -B scripts/review_actions.py edit "$RUN/round.json" "$EDITION" "$ROOT" scope.json edits.json choices.json --trusted-tex
python3 -B scripts/review_actions.py check "$RUN/round.json" "$CHECK" "$EDITION"
python3 -B scripts/review_actions.py check "$RUN/round.json" "$CHECK" "$EDITION" --authorized
~~~

Edit is offline. Inspect both edges of each edited passage in the compiled page. REFINE checks for missing literal numbers. Restore accidental losses. When deliberately removing a misleading repetition or changing a value on verified evidence, explain each missing token in the scope, e.g. `"numeric_omissions":{"opening":{"3.45":"Use the table reference in place of a duplicated value."}}`. This guard cannot validate units, swapped conditions, repeated occurrences, or signs. Keep the source check separate. Only include --trusted-tex for inspected TeX, as in the dual-delivery instructions. For rechecking, pass --pages pages.json to both preview and execution for targeted reading, for example `{"A":[1,2],"V":[5,16]}` for two affected roles. Choose pages on the new clean draft, including cross-references. V receives rendered images of the explicitly selected pages. Without a V range the visual items stay open for manual verification. Other roles default to all available text. The preview includes the revised text and the accepted original comments grouped by role. Verify the actual files, including changed dependencies. Require an actual new visual inspection for figure changes. A text response cannot close a visual question. Read resolution.json and distinguish the independent recommendation from author approval. Deliver the clean edition and the word-blue revision with linked reasons separately from the first-round review. Use new positions for the next round, carry forward author choices and never overwrite prior runs.
