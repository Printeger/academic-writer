# Citation verification and evidence support

## Separate the questions

1. **Identity:** Does the work exist, with the intended authors, title, venue, year, identifier and version?
2. **Support:** Does the inspected source text support this exact proposition, for this population, method, outcome and scope?
3. **Inference:** Does the manuscript's conclusion follow from that evidence, with appropriate uncertainty and without causal/novelty overreach?

A resolving DOI answers none of these in full. Metadata services are useful for identity; content and reasoning are needed for support and inference. Citation syntax is a separate mechanical check.

## Work from the exact item

Extract the citation as supplied. Prefer publisher/repository records and the actual paper; use Crossref, OpenAlex, PubMed, arXiv or suitable discipline-specific services as available. Do not invent API responses or assume a tool exists. Search by supplied DOI/identifier first when present, then title/authors if needed. Compare actual metadata; distinguish online/issue years, preprint/published versions and translated titles.

If identifiers or metadata disagree, report the mismatch and likely candidate separately. Do not silently substitute another paper. A plausible title match is a candidate, not verification. Record access errors separately from unsuccessful search; neither proves fabrication.

Inspect the actual passage, table, figure or methods section relevant to the claim. Record a useful locator (page/section/table/paragraph or URL and version/access date). An abstract may support a narrow abstract-level statement but not an unseen detailed claim. Do not claim full-text verification when only a snippet or abstract was available.

For central novelty, research-gap or closest-method comparisons, inspect the relevant methods and evaluations, including assumptions and conditions. Do not infer an absent capability from a title or abstract, or manufacture a gap by describing prior work unfairly. Separate recent evidence about the research frontier from older exemplar papers selected to study exposition.

Check corrections, retractions and version differences when relevant to current validity or requested verification. Preserve nuance: a correction may affect one result rather than invalidate all findings. Use official notices where available.

For a generated or substantially edited bibliography, verify every affected record, including full ordered author lists through the last author, publication type, year, volume, issue, article number or pages and DOI when assigned. Check online-first records against the version cited. Do not guess unassigned fields. Reconcile cited keys and unused entries against the actual build and target style. Distinguish metadata checks from inspection of the cited claim.

## Status and output

| Layer | Statuses |
|---|---|
| Identity | verified / unresolved / mismatch / not checked |
| Source support | supported / partial / unsupported / not checked |
| Inference | supported / overreach / unresolved / not checked |

Use `unresolved` for insufficient access or ambiguity. Use `unsupported` only when inspected material fails to support the claim, and explain why. Do not equate an unlocated item with a fabricated one.

Return claim/citation, identity status, support status, inference status, locator, issue and smallest useful correction. For large tasks prioritize central claims, quantitative claims, methodological sources, novelty/gap statements and contested findings; state any unreviewed remainder.

If a supplied excerpt is the only evidence, identify it as supplied and evaluate support within that excerpt. Bibliographic identity remains unverified unless independently checked. If all access is unavailable, produce useful local syntax/consistency findings and list exactly what remains unresolved.

## Integrate citations faithfully

Attach citations to the propositions they support. Preserve attribution, quotation accuracy, scope and bibliographic keys during editing. Do not move a citation to make it appear to support a newly added claim. Keep original and review sources distinct; cite a primary result when inspected, and disclose reliance on secondary reporting when necessary.

Never fabricate DOI, author, title, page, sample size, quote or supporting claim. Use an explicit author query rather than a plausible-looking placeholder reference in a final bibliography. Reuse previous checks only while the claim, source version and relevant content remain unchanged.
