# Use real papers as writing exemplars

[corpus/manifest.json](../corpus/manifest.json) contains verified bibliographic records and short original analyses of published papers. It is a small curated exemplar collection, not a training dataset, a comprehensive literature review or an official style manual.

## Study the target field before outlining

For a new full manuscript, aim to study **10–20 distinct, relevant papers** in leading journals for the field. Prefer the target venue and close matches in research question, design and type of contribution. Include the strongest competing explanations and papers with informative figures. When a discipline publishes decisive work in conferences, include relevant flagship proceedings and explain the selection. Do not use prestige or citation counts alone. Keep the built-in collection as optional leads. Reuse inspected material of the same version when appropriate.

1. Describe the question, alternative terms, measurement or method, closest competing approach and target venues. Search in combinations, including contrary outcomes. Inspect primary papers, follow citations to predecessors and forward to recent challengers where accessible. Record query, date, coverage limits and why the candidates fit. Do not include confidential identifiers in search queries.
2. Merge preprints and publications of the same study. Check metadata and the version actually inspected. Separate current novelty evidence from craft exemplars. Trace each novelty comparison to the precise methods and evaluation conditions using [citations](citations.md).
3. Read the opening, transition to the method, decisive comparison, interpretation and ending where applicable. Identify a specific writing decision and what the reader understands because of it. Inspect at least one relevant actual figure per visual exemplar using a rendered PDF page or source image. Capture how the eye enters, what comparison is visible at publication size, what the caption adds and what to avoid. Never infer appearance from a caption, metadata or a model's recollection.
4. Count searched candidates, examined bodies and visually inspected records separately. Replace irrelevant or inaccessible candidates where possible. If access, field size, a figure-free genre or the user's scope limits the study, state the exact shortfall and its effect. Continue supported work with a provisional style. Never pad the count or imply that unwitnessed reading occurred. Honor an explicit no-search constraint.
5. Turn the study into two short style notes before fixing the outline. In WRITING_STYLE link a concrete rhetorical move to paper IDs, locators, the reader effect, its intended use here and a case where it fails. Include the author's preferred voice. In FIGURE_STYLE link real examples to scene choice, panel order, annotation budget, accessible color meanings, print width, type and caption jobs. Compare at least one counterexample when available. Choose moves by their value for this manuscript. Avoid replicas and borrowed language.

For a **revision**, update only affected sources, policies or contested comparisons. A local polish needs no literature survey. Do not substitute a style study for a systematic review.

## Manuscript record format

Use one array in the project's own corpus.json with the [notebook](notebook.md), or an existing equivalent. This illustrative schema describes an empty record. Replace all fields with real observations before counting.

```json
[{"id":"","title":"","venue":"","url":"","doi":"","version":"","accessed":"","fit":"","origin":"current","access":"metadata","locator":"","move":"","figure":"","visual":"","transfer":""}]
```

Use `origin: notes` for bundled or prior notes whose sources were not inspected for the active study. They count only as prior notes regardless of recorded access. Use `origin: current` for this study, including verified reading from earlier rounds on this paper. Older body records with no origin remain visible as unattributed and do not count toward the study until their provenance is confirmed. Count full reads separately from inspected sections and original figures. A 10–20 paper study of relevant sections is not 10–20 full reads.

Use a stable ID, source URL, venue and publication year together, DOI if assigned, exact reading version, ISO access date and reason for fit. Use access values metadata, abstract, sections or full. For sections or full record the text locator, observed move and transfer decision. Supply figure locator and visual observation together only for images actually inspected. Do not write inaccessible candidates as completed records. Store full search notes and coverage caveats with the style decisions.

Honor a preference for established or earlier exemplars as a selection preference, not a claim that publication date proves human authorship or quality. Use current, relevant literature to assess novelty even when older papers guide prose and narrative. Add newly inspected exemplars only with their actual access scope and source locators.

For each selected record, use its specific source locations and access notes. Ask how it introduces the question, connects methods to a difficulty, selects evidence, interprets limitations and makes figures do analytical work. Transfer those reasoning moves, not exact phrases, claims or experimental requirements.

Profiles separate source-derived observations from editorial recommendations. Source examples do not establish a mandatory passive-voice ratio, section order, seed count, figure count or journal acceptance requirement.

## Provenance and access

Records identify publisher/DOI links, the accessible full text or author version, access date, actual access scope and locators. A full-text read can support a narrative observation; a claim about graphic appearance requires visual inspection. If an item was accessible only as an abstract, do not infer its methods, section structure or figures.

Use locators for the inspected version. Author manuscripts can differ from the publisher version. Verify uncertain metadata or changed links before making new claims. Do not infer that an older paper was never edited with language tools.

## Copyright and privacy

The package distributes metadata and short original analysis, not copyrighted publisher PDFs, copied figure images, long excerpts or the user's unpublished manuscripts. Links are for lawful access. Source papers retain their own copyrights and licenses; the skill's MIT license does not relicense them.

Do not add private research inputs or a model's private manuscript output to this corpus without explicit authorization. Synthetic regression fixtures are separate and explicitly labelled.

For corpus maintenance, add only inspected records, keep analysis concise, identify access limits and preserve source attribution. Do not fill a target corpus size with unverified titles.
