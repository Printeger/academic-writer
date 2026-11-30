# Author queries — temporal interface monitoring

These questions identify details not supplied in `study.md`. The draft retains the supported findings without filling these gaps or describing additional analyses as completed.

1. **Specify the executable contract.** What are the physical command bounds, units, and controlled quantities? Does “monotonic” mean strictly increasing or nondecreasing timestamps? Which clocks and timestamp fields define observation age, and how are commands associated with their supporting observations? These details are needed to reproduce the monitor and its trusted-clock assumption.

2. **Document the fault injections.** For each family, provide the onset rule, injected magnitude, duration, and affected interface fields or packets. For reordered packets, specify the reordering pattern. Retain the mapping from each injection to its base trace so the paired design remains recoverable.

3. **Describe threshold selection.** How was 100 ms selected using the 40 development traces—for example, which candidate thresholds and selection objective were actually used? The draft reports the supplied selection history but does not invent a tuning procedure or characterize the chosen threshold as optimal.

4. **Supply the underlying detection records if available.** For each injection and monitor, provide first-alarm time and the triggering check. This would distinguish late alarms from absent alarms and clarify whether particular findings can be attributed to timestamp order or observation age. Any future uncertainty analysis should preserve pairing and dependence across fault variants sharing a base trace; none has been represented as completed here.

5. **Clarify clean-trace alarms and sampling.** Are alarm counts and times, reset or re-arming behavior, and jitter annotations available? How many of the six alarm-positive traces involved acceptable jitter? Also clarify the relationship between the clean traces and the 50 fault-injection base traces; only independence from development traces is stated in the source. The present draft reports the observed trace-level proportions and no alarm-event rate.

6. **Define an acceptable false-alarm cost.** Was a criterion specified for judging whether the increase from 1/100 to 6/100 alarm-positive clean traces was excessive? What operational response and cost would an alarm entail? Without that information, the excerpt can report the detection–false-alarm tradeoff but cannot conclude that its cost is acceptable for deployment.

## Editorial and evidence notes

- The research object is the fault monitor and its specified fault model. Fault injections remain the central scientific evidence, including the held-out family and all failures to achieve timely detection.
- The internal phrase “r4 certified production-safe; 19/19 tests passed” was not adopted as a scientific conclusion. The 19 parser tests and serialization checksum are retained briefly as implementation-consistency checks; they do not enlarge the fault-injection sample or certify the contract.
- Percentages, the five-percentage-point clean-trace difference, and the counts of failures to achieve timely detection are direct arithmetic from the supplied counts. No confidence intervals, significance tests, event rates, individual delay distributions, or experimental outcomes were added.
- The main figure is a proposal and caption only. No plot was rendered, no experiment was run, and no external citation search or source verification was performed.

## Checks performed

- Counted the Methods and Results prose: **813 words**, excluding headings, the synthetic-study note, figure proposal, and caption; 846 words including the section/subsection labels within that excerpt. This satisfies the requested 700–1,000-word excerpt length.
- Checked all four fault-family denominators, monitor counts, detection-delay medians, the 200 ms deadline, the 100 ms age threshold, the 50 Hz trace frequency, the 40/50 development–test trace counts, and the 100 clean traces of 30 s against `study.md`.
- Recalculated the descriptive percentages and the derived counts of untimely full-monitor outcomes (1, 4, 0, and 11), and confirmed the five-percentage-point clean-trace difference. No statistical inference was computed.
- Reviewed the manuscript, figure specification, and caption together for pairing, shared-base-trace dependence, held-out-family status, conditional delay summaries, false-alarm units, synthetic provenance, and the limits of the assurance claim. Found no unresolved manuscript placeholders.
- Read `manuscript_check.py --help` and ran its read-only JSON check. It returned two lexical review signals: “never” in the plotting instruction not to encode an unestimable median as zero, and “guarantee” in the caption's explicit denial of a closed-loop safety guarantee. Both were reviewed in context and retained. This mechanical check does not validate the study's statistics or reproduce its findings.
