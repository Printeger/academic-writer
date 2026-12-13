# Original abstract authorship · 0.7.1

Use this experimental route for a commissioned abstract or a substantial rethink. For a local edit keep the author's argument. Keep existing notebook work and the [previous experiment](abstract-writer.md) on their own routes. This route does not alter a paper or grant publication approval.

## Prepare the source

Work from the agreed edition. With an open question hide the old title, abstract and editorial answers before the first read. Preserve explicit goals, target language and venue. Read the major counterexamples and strongest comparison. Check the original figures separately where available. This CLI accepts text only. Mark a caption-only read, missing artwork or missing evidence accurately. Include an indexed transcription of any essential visual evidence and how it was verified. Preserve source section or figure locations, experimental units, denominators and adverse outcomes.

A material file has exactly six fields. Replace the example passages with inspected evidence. Include the actual study text, including any result that could change the conclusion. Do not put negative results solely in the audit layer.

~~~json
{
  "audience": "Robotics researchers",
  "format": "One English paragraph of at most 200 words. No heading.",
  "question": "Find the strongest question supported by this study.",
  "author_facts": {
    "Results, Fig. 2": "Inspected passage with comparison, measurement and exceptions.",
    "Methods, section 4": "Inspected passage defining the study and scope."
  },
  "claim_conditions": {"scope": "Preserve the study population when generalizing."},
  "audit_only": {"paper": "Full de-identified source and protocol details for checking."}
}
~~~

Use a fixed question when the author has locked it. The full source should make it possible to verify the manuscript promise, including rival explanations. If reorganizing the paper is under consideration, check the original title, figure order and introduction separately after selection. An anonymized input cannot establish title fit.

## Run

Run inside the skill directory. Use an empty private directory on the project data volume. The default previews the visible materials locally. Inspect the routes in [role settings](../assets/roles.json) and authenticated CLI availability. Live execution shares the relevant manuscript material with both providers. Use only within the user's authorization. Preserve the same arguments to resume with the same assignments.

~~~sh
python3 scripts/authorship.py --legacy material.json private-run
python3 scripts/authorship.py --legacy material.json private-run --practice example.json --authorized
python3 scripts/authorship.py --legacy material.json private-run --practice example.json --replay
~~~

For supervised reading, provide an optional example file with an array of inspected title-free result passages in `excerpts`, and an `original` object with `source` and `text` for the published abstract. The Scholar predicts a lead and comparison before the reveal. Only the lesson and its exception enter revision. Never train on the test manuscript. Omit this option when no appropriate text is available. Do not report reading the paper from a title or metadata.

| Assignment | Requested route | Responsibility |
|---|---|---|
| Discoverer | Gemini 4 Neon high | Unexpected contrast |
| Inventor | Gemini 4 Hydrogen high | Newly possible decision and mechanism |
| Storyteller | Gemini 4 Neon medium | Concrete puzzle and intelligible explanation |
| Scholar | Gemini 4 Neon high | Masked literature exercise |
| Chief | Gemini 4 Neon xhigh | Anonymous selection, then fit with the source |
| Scientist and Skeptic | GPT-6.3 Astra high, separate sessions | Factual errors and rival explanations |
| Literary Critic | Gemini 4 Carbon medium | First reading of the text alone |
| Field, general and independent readers | Hydrogen medium, Carbon medium, Astra high | Anonymous comparative ballots in the trial |
| Visualist and Figure Engineer | Neon high and Astra high | Reserved for art tasks outside this text trial |

A fresh session drafts each argument. Unanimous focus is possible. Inspect the actual choices before claiming diversity. The chief can decline all drafts. Never splice arguments. The selected role revises once from the original text, the reader's reactions and located errors or misleading boundaries. Optional details remain in private reports. An independent fresh factual review can block a draft even when the chief likes it. The separate editorial memo records the author's retrospective explanation.

Inspect `private/paper-result.json`, the initial drafts and the source before delivery. Respect `revise` for remaining errors and `reposition` for changes to the paper. For a mismatch, present the alternative separately and keep an aligned version or obtain a new draft in a distinct edition. Check language, length and figures against the actual venue. A model's `ready` is provisional. Preserve failed calls, declined decisions, differing opinions and factual flags. Never silently change models. A replay checks local binding only. A crash may leave a lock under `active/`. Check for a running worker and completed receipts before clearing an abandoned assignment.

## Author choices and optional diagnostic

Case learning uses an external folder of actual human decisions. Record one JSON object with nonempty strings for `genre`, `issue`, `original`, `revision`, `reason`, `misreading`, `exception` and `feedback`. If there was no observed misreading, state that explicitly. Save only when the human actually confirmed the choice and authorized reuse. Never turn a model vote into author feedback.

~~~sh
python3 scripts/author_cases.py cases decision.json --confirmed
python3 scripts/authorship.py --legacy material.json new-run --cases cases robotics scope --authorized
~~~

Only exact genre and issue matches enter revision. Reuse transfers the matching passages to the author model. Keep the decisions private. No model weights change.

For a separate diagnostic, `python3 scripts/authorship.py --legacy material.json probe-run --retell --authorized` asks Storyteller to pick one test and compose from the selected notes in isolation. Its evidence card may itself be wrong. Compare with the source and do not deliver a blocked text. Never count this extra attempt as a registered winner.
