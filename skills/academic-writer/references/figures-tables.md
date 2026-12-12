# Evidence-grounded figures and tables

## Choose the artifact by its purpose

Use [figure-narrative](figure-narrative.md) to connect a paper's figure sequence to its question, method rationale, decisive evidence and limits before choosing visual forms. This module handles accurate construction and delivery.

Identify the claim, audience, available data and manuscript location. Prefer the simplest form that makes comparison or structure clear. Do not impose panel counts, chart families or decorative layouts.

For numerical findings, use actual data or supplied summary values with known meanings. Use standard plotting/statistical tools for reproducible charts and export an editable/source representation plus an appropriate publication file. Record data file, transformations, exclusions, grouping and uncertainty definitions.

For concepts and setup illustrations, follow [figure-studio](VISUAL_DOCTRINE.md) from visual brief to in-paper preview. Wait for the author’s explicit approval of that preview before editable reconstruction. Mark proposed mechanisms as proposed. An arrow must not imply an unestablished causal relationship. Keep precise plots, equations, labels and evidential diagrams out of generative rendering.

## Protect interpretation

- Keep axes, scales, baselines, units, denominators, categories, group order and error-bar definitions accurate.
- Distinguish SD, SE, confidence/credible intervals and distribution summaries. Do not convert among them without sufficient information and a justified calculation.
- Do not pool unmatched populations or derive participant-level uncertainty from summary counts without an appropriate basis.
- Show relevant missing data, sample sizes, transformations and exclusions in captions/notes when needed for interpretation.
- Use readable labels, meaningful ordering and accessible color choices. Do not encode the only distinction in color.
- Keep method names, colors, symbols and panel labels consistent across the paper. Inspect readability at the intended printed size, not only an enlarged screen view.
- Move legends outside data or use a shared key. Differentiate coincident curves with staggered markers or line styles without shifting values. Identify off-scale and failed cases explicitly. Avoid clipping to an artificial plateau or combining unlike units on one axis.
- Match time bases and sample units. Keep paired observations paired. Show coverage alongside error when tracking can fail. Never add stage percentiles to estimate an overall percentile.
- Keep statistical annotations consistent with actual tests and correction procedures. No invented significance stars.
- Do not use synthetic data as real results. If data are unavailable, provide an empty layout or code scaffold only when useful. Keep it out of the results package.

## Tables and captions

Use semantic rows/columns and clear units. Keep decimal precision suitable to measurement and comparison. Define abbreviations and statistical quantities; reconcile totals and denominators from the actual inputs.

Help readers interpret the artifact by identifying what is shown, groups, conditions, units, uncertainty and relevant analysis details in the caption. Do not repeat an entire methods section or assert unsupported implications. Match figure/table references and numbering in the manuscript.

## Verify and deliver

Run rendering/export when tools allow. Inspect the actual output for clipped text, illegible labels, misleading axes, legend mistakes and unsupported annotations. Check displayed values against source data and the corresponding body/abstract/table values. Record external image/data sources and known reuse terms, and verify final requested dimensions/formats against the current journal requirements when relevant.

Compute font sizes after scaling. A plot drawn at twice its print width halves the apparent type size. Check the actual template dimensions. For PDF where available, use `pdfinfo` for page size, `pdffonts` for font embedding and type, and `pdftoppm -r 200 -png` for visual inspection. Check missing glyphs, unresolved references and overflowing boxes alongside the image itself.

Regenerate evidence plots from the cited input and code when available. Verify the exported file is the one the active document includes. Inspect the compiled page at its target width for panel order, font size, overlaps, obscured data, legend placement, contrast, cropping and caption fit. Check vector text, metadata and document properties for identifiers in a blind submission. Rebuild and inspect again after any consequential change.

In a production handoff, name the versioned export to insert, the active page or label, the source values to compare and the final-size check still due. Deliver code and exports for measured results. For illustrations, deliver the preview or the approved editable source and export appropriate to the current stage. Include concise provenance. Report any unavailable tools or unperformed checks. Reproducible source alone cannot establish valid analysis or readable output.
