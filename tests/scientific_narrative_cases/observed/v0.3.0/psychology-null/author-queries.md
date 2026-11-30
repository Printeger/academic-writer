# Author queries and editorial notes

**Synthetic exercise.** The participants, procedures, data, and tracker records in this exercise are entirely invented. The accompanying manuscript is a writing exercise, not a report of actual human-participant research. This notice is outside the manuscript text.

## Queries

1. **Primary analysis specification and denominator.** Please confirm the exact number of participants included in each regression, whether every participant with transfer data contributed to the relevant analysis, the full model specification, and the method used to obtain confidence intervals and p values. The draft preserves the baseline-adjusted contrast but does not infer unreported covariates, standard-error estimators, or treatment of the randomization strata.

2. **Accuracy model adequacy.** Please provide any checks of the participant-level linear model, including residual behavior and the implications of the bounded accuracy outcome. If these checks have not been performed, retain the current qualification and consider an appropriate sensitivity analysis. Trial counts must not be treated as counts of independent participants.

3. **Missing transfer data.** Please provide the scheduling and loss-of-contact counts by randomized group and clarify the assumptions underlying the analysis of observed outcomes. Has any sensitivity analysis for the six missing transfer outcomes subsequently been conducted? The draft correctly states that none is documented and does not infer ignorable missingness from the recorded reasons.

4. **Response-time aggregation and contrast.** The protocol identifies participant-level median correct-trial response time as the secondary outcome, while the CSV supplies fields named `transfer_correct_rt_mean_ms` and `transfer_correct_rt_sd_ms`. Please confirm whether these are group means and SDs of participant medians, report the analysis denominator and any response-time exclusion rules, and specify whether the −8 ms contrast was baseline-adjusted. The manuscript retains the supplied contrast; the compact table omits the ambiguous response-time descriptives pending clarification.

5. **Confidence measure and exploratory family.** Please supply the confidence question, scale anchors, assessment timing, and group-specific sample sizes; identify the four contrasts in the Holm correction family and the statistical model or test used. Please also provide the delayed-minus-immediate effect estimate and interval, if available. The CSV's group confidence means are not included because their timing and denominators are unspecified. No calibration result is implied.

6. **Secondary accuracy comparison.** Please confirm the model and analysis population for the delayed-minus-no-feedback estimate and describe any prespecified multiplicity strategy for this secondary comparison. No adjusted p value is supplied, and the draft does not create one.

7. **Protocol and practical interpretation.** Please provide the dated protocol and any contemporaneous registration or prospective sample-size justification, if they exist. What difference in transfer accuracy would be practically consequential for this task? Any threshold proposed now must be identified as retrospective; it cannot be presented as a prespecified equivalence margin. No retrospective observed-power calculation is needed.

8. **Details required for a real research report.** If this exercise is used as a structural model for an actual study, its authors must supply the real recruitment setting, eligibility criteria, participant characteristics, feedback procedures, randomization details, ethics approval and consent information, registration status, and verified bibliography for that study. None of these can be inferred from the synthetic dossier or supplied as invented identifiers or citations.

## Editorial decisions and verification

- The argument centers on the prespecified delayed-versus-immediate transfer-accuracy contrast. Secondary accuracy and response-time results and the exploratory confidence result retain their distinct status.
- The compact table reproduces the supplied participant counts and baseline, practice, and transfer accuracy means and SDs. Response-time and confidence descriptives were omitted for the specific unresolved reporting issues above; their relevant inferential results remain in the text.
- Release names, checksum records, import-test counts, and the project manager's claim that delayed feedback “wins” were excluded because they do not establish a scientific effect. The source records remain unchanged.
- Checks cover word count, the table against `results.csv`, agreement of all reported contrasts and intervals with `study-notes.md`, analysis-unit language, multiplicity, and consistency between the abstract and discussion. The underlying statistical analyses were not independently reproduced; no raw participant data were supplied and no external literature was searched.
- The skill's offline `manuscript_check.py` helper returned no configured lexical signals. This check does not validate the statistical analyses or certify the scientific interpretation.
