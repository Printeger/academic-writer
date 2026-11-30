# Neuroscience profile

Use for neuroimaging, neural recordings, cognitive experiments and computational neuroscience. Combine with the appropriate empirical or theoretical profile; a discipline does not determine the study design.

## Establish what is measured

Before outlining, identify the neural or cognitive question, population/species, measurement scale, primary contrast, and inferential unit. Distinguish a psychological construct from its task score, a biological process from its imaging proxy, and an algorithmic representation from a discovered biological entity.

Record participants/animals, sessions, trials, cells or regions as separate levels. Do not count correlated observations as independent subjects. Keep discovery, model selection and validation samples distinct. For prediction, check where preprocessing, feature selection and tuning were fitted relative to evaluation data.

## Organize the argument

1. Explain the unresolved scientific or measurement question and the competing interpretations.
2. Justify why the task, recording or model can distinguish those interpretations. State what it cannot resolve.
3. Present the principal contrast with its uncertainty, followed by controls that address specific alternative explanations.
4. Connect converging evidence cautiously. Co-changing behavior and physiology do not by themselves identify a unique mediator.
5. End with the supported interpretation, measurement limits and the conditions under which it might transfer.

For a methods/tool paper, explain the analytical capability and validate its consequences. Software can be a central scholarly contribution. Retain algorithm choices and reproducibility details when they affect inference; move release history and installation logs out of the argument.

## Review the scientific language

- Preserve the distinction between functional association, directional prediction, intervention effects and causal mechanism.
- Describe a null result with its uncertainty and design sensitivity. Do not translate a nonsignificant group contrast into equivalence or complete restoration.
- Check motion, signal quality, preprocessing, site/batch effects, spatial or temporal dependence, and multiplicity when they bear on the claim. State which were evaluated; do not imply every check was performed.
- Distinguish robustness across analysis choices from replication in new participants or settings.
- Describe brain maps with the actual measure, scale, orientation and thresholding. A visually compelling pattern is not an additional statistical test.

## Figure decisions

Give each figure one scientific question. Pair anatomical or latent-space maps with the relevant quantitative comparison; keep scales and transformations explicit. Separate behavioral endpoints from physiological endpoints. In intervention studies, show the comparison conditions and measured time window. Label the independent sampling unit, interval type, exclusions and multiplicity handling in the caption when applicable.

## Source anchors and limits

The inspected examples are `brainspace2020` and `reinhart2019` in [the corpus manifest](../corpus/manifest.json). They support selected editorial choices, not a statistical characterization of all neuroscience journals.

- [BrainSpace, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7058611/): Introduction, alignment Results, Discussion and Figure 4. Use methodological comparisons to explain what an analysis makes interpretable; pair spatial representations with quantitative correspondence.
- [Reinhart and Nguyen, 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6486414/): predictions, confound analyses, Discussion and Figure 2. Connect controls to rival explanations and preserve the observation window. Do not copy its stronger restoration language as a general standard.

Both actual figure images were inspected. Publication year does not establish how any text was produced. For a different subfield or journal, obtain relevant samples before claiming style alignment.
