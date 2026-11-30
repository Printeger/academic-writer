# Separate research concepts from engineering records

Use with full-paper restructuring. Keep traceability while giving readers meaningful scientific names.

## Translate by verified role

Do not rename an internal code until its role is understood. Maintain an internal mapping when many experiments or variants are involved.

| Source record | Reader-facing form, if supported | What must remain clear |
|---|---|---|
| Milestone / round | The scientific comparison or question | Several simultaneous changes are not a controlled ablation |
| Variant or branch | Method feature or experimental condition | Which factors differ; a new label does not create a new method |
| Seed / checkpoint | Training replicate, continuation, or evaluation scenario | Independence, shared ancestors and selection history |
| Holdout label | Development, validation or test set according to actual use | Reused-for-selection data are not untouched evaluation |
| Lane / case ID | Geometry, motion, disturbance or operating regime | Relevant parameters and exact mapping in a supplement |
| Frozen build / commit | Artifact version in reproducibility details | Version stays in main text if version differences drive the scientific claim |
| Export / unit tests | Implementation consistency or reliability evidence | Tests do not establish flight safety or method superiority |

Prefer “temporal-cue ablation,” “cross-simulator evaluation,” or “approaching-obstacle condition” only when those descriptions are true. Chinese terms should name the same constructs, not new ones.

Renaming is not concealment. Traceable mappings belong in methods/supplementary records when needed; do not remove a selection procedure merely because its original name sounds internal.

## Route information by scientific function

- **Main text:** Question, essential rationale, operative assumptions, design, decisive comparisons, material negative evidence, uncertainty, interpretation and relevant limits.
- **Supplement:** Expanded settings, full condition definitions, secondary analyses, per-run data, sensitivity checks, derivations or proofs too long for the main argument, reproducibility mappings.
- **Repository:** Build instructions, exact package versions, commit IDs, hashes, export commands, routine unit-test logs and deployment recipes when not central evidence.
- **Internal only:** Scheduling, team ownership, milestone acceptance, task tickets and release decisions without a scientific role.

Placement depends on the claim. A compiler correctness paper may need equivalence tests in the main text; a reliability paper may need fault injection as central evidence; runtime may be a main finding when computational feasibility is the contribution. Do not apply a “remove all engineering” rule.

Move rather than discard source records. The clean paper need not print this routing table. If a requested format has no supplement, retain material methods in the main text or a clearly identified available artifact.

## Select details without laundering evidence

Removing provenance from the prose must not increase certainty. Keep shared training origins, tuned-on-test choices, missing real-world evaluations, failed conditions and outcome-dependent exclusions where they affect interpretation.

Separate scientifically necessary specificity from raw operational detail. A sensor's sampling rate can explain a failure; the team's calendar week usually cannot. A latency distribution matters when discussing control deadlines; a hash usually belongs with artifact provenance.

For a short wording edit, leave these content moves as recommendations unless substantive revision is authorized.
