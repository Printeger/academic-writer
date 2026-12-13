# Collaborative manuscript review

Use the first complete draft or the edition the user chose. For a new paper write the first draft without a panel. Read the typeset paper before revising it. For a pasted paragraph or a specific wording fix, edit directly. Keep explicit scientific audits, rebuttals and submission checks on their own routes. Keep all review files private.

## Read independently

Work on a copy. Use Python with PyMuPDF (tested on 1.25.5) and the configured AGY CLI for live readings. Run from the skill directory. PDF is an existing searchable paper. RUN, OUT and other destinations are fresh paths outside the manuscript. Prepare SKIM as plain UTF-8 text containing the actual title, abstract, key captions, contributions and conclusion, without answers or earlier reviews. Deep review requires --skim. For anonymous reading supply a redacted copy of the actual materials and check the preview, including figure pages. No automatic anonymization.

### Default deep review

~~~sh
python3 -B scripts/review_deep.py "$PDF" "$RUN" --skim "$SKIM" --index > index.json
~~~

Inspect the page:line index against the actual typeset paper. Copy its plan object to plan.json and check every boundary. Use these keys.

* starts maps abstract, intro, related, method, experiment and conclusion to inclusive page:line strings in printed reading order. Set abstract_end immediately after the abstract, end just before the references or to "end". Both ends are exclusive. For nonstandard headings assign the actual functional equivalents. Don't invent absent sections. Use scoped local review for incomplete manuscripts and state missing coverage.
* breaks lists each subsequent paragraph start in intro through conclusion, excluding section starts. Include captions, table notes and displayed items as appropriate. Check column flow, equations, page continuations and footnotes. Optional running_header removes an exact repeated first line and its page number. Automatic sentence splits in the abstract are a draft. Check abbreviations, decimals and line wraps before dispatch. If necessary set abstract_sentences to the ordered original sentences without the heading. The combined text must match the PDF. chunk controls maximum prose units per call, default 16. Review only after inspecting the proposed units.
* methods, experiments and visuals are separate lists of pairs, each with a descriptive question or object group and a list of actual page numbers. For example, use [["Gravity prior and its covariance",[5,6,7]],["Gating and state transitions",[7,8]]] for two method studies. Give each mechanism and experimental question its own read. Cover every method and experiment page. Identify every figure, table and algorithm for the visualist, grouping related panels and including relevant caption, method and callout pages. Use page groups for the remaining layout so that all pages receive a full-resolution read. Review slide-like overviews separately from full-resolution images.

~~~sh
python3 -B scripts/review_deep.py "$PDF" "$RUN" --skim "$SKIM" --plan plan.json --preview-images images > preview.json
python3 -B scripts/review_deep.py "$PDF" "$RUN" --skim "$SKIM" --plan plan.json --authorized
python3 -B scripts/review_deep.py "$PDF" "$RUN" --skim "$SKIM" --plan plan.json --replay
python3 -B scripts/review_markup.py "$PDF" "$RUN/round.json" "$OUT"
~~~

Preview is offline. Inspect materials, image sheets, assignments, models, language, and identity before sending. Use --authorized only with permission for these materials and services. Estimate cost from assignment_count. Use --language and --workers as appropriate. Use the same edition and arguments to resume. --until overview runs the initial memos, --until sections runs independent section/specialty reads without waiting for the chair, --until read includes cross-reads and the independent chair memo. Default final also runs chair synthesis and reread. Permit one separate correction call for malformed or incomplete structured responses. Inspect failures and never count them as coverage. If the final memo omits review IDs or cites unknown IDs, the chair receives one separate correction with the comment index and source. Preserve summary.md, check each link in linked-summary.md and deliver the corrected memo when present. Only confirmed preflight EOF with no turn gets bounded automatic retries.

A, W and L read the whole paper, each chapter, then the paper again with their own observations. W uses the review-only high prose and xhigh abstract passes. Check each KEEP reason or concrete alternative, including the handling of scanner signals. W1's full draft is a proposal only. E follows the experimental questions, S checks six classes of internal evidence, V inspects sheets, each named group and the whole layout again. R keeps its skim separate. C0 reads independently, C1 groups real IDs and disagreements, C2 rereads the original against that advice and proposes a final alternative for comparison with W1. Check coverage in round.json against actual page content and inspect the draft for changed facts. Do not count a model’s assertion that it read everything as independent proof. Deliver the verified final memo and abstract-proposal.md with the marked copy and offline reader. Report calls, missing units and unresolved claims.

### Existing records and role identities

Keep scripts/review_round.py for pre-0.8.1 replay and local imports. Do not pass off these paths as deep readings. The standalone chair command below is for legacy or local rounds only. Keep PDF and HTML anchor recovery identical for all versions.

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
