# Plain academic author style

Apply this default author preference to newly written or substantially edited Chinese and English manuscript prose unless the user, explicitly retained manuscript convention or required venue format specifies otherwise. It is a configurable style choice, not a rule defining academic quality or evidence of AI authorship. For a narrowly requested edit, do not restyle unrelated passages.

## Integrate explanations into sentences

- Disallow explanatory parentheses that interrupt the main proposition. Move the information into a clear clause or separate sentence, preserving its scope.
- Disallow parenthetical em dashes. Reorganize the sentence rather than substituting commas mechanically.
- Disallow prose semicolons, including lists, asides, abstracts and captions. Use separate sentences or an explicit logical relationship when it is supported.
- Prefer a short established technical name, followed by a precise definition, over a stack of promotional modifiers or a newly coined acronym with no analytical purpose.

Run the [prose scanner](../scripts/prose_lint.py) on final sources. Resolve hits individually and recheck the actual render. A user or venue exception needs a reason. Never claim zero from a manual estimate.

Preserve parentheses and punctuation needed for equations, function arguments, intervals, statistics, abbreviation definitions, citations, formula references, subfigure labels, code, quotations and mandated formats. Preserve subtraction, minus signs, meaningful compound-word hyphens, en-dash ranges and names. This policy targets prose insertions; it is not global character replacement. When an exception can be rewritten naturally without losing scientific meaning, use judgment.

## Keep the scientific relationship

Separate sentences only when the restriction, uncertainty, contrast or causal attribution remains attached to the right claim. Do not turn a conditional statement into an unconditional assertion, interpret an abbreviation expansion as optional evidence, or discard a limitation to produce cleaner prose.

Synthetic examples:

Before: “The estimator uses a fixed window (ten states, initialized from the calibration run)—a choice that limits memory use; convergence outside this setting was not assessed.”

After: “The estimator uses a window of ten states initialized from the calibration run to limit memory use. Convergence outside this setting was not assessed.”

Before: “方法保留历史约束（线性化点固定）——该条件便于复用先验；改变线性化点后的误差尚未评估。”

After: “方法在固定线性化点时保留历史约束，以便复用先验。改变线性化点后的误差尚未评估。”

Keep notation such as f(x), [0, 1], 95% CI, Fig. 2(a), author-year citations and domain-standard compound names intact when they carry meaning. No punctuation count or word blacklist can establish that the revision is scientifically faithful.
