# Temporal constraints for detecting controller-interface faults

*Synthetic study excerpt. All names, values, and runs are fictional. The Methods and Results below use only the supplied study summary; the figure proposal and caption follow the excerpt.*

## Methods

### Monitor comparison and temporal contract

We evaluated whether checking temporal relations at a learned controller's boundary increased timely detection of unsafe interface faults relative to command-range checks, while measuring the associated false-alarm cost. Range checks assess whether commands lie within physical bounds, but do not establish whether their supporting observations are current or arrive with consistent timestamps. The full monitor therefore combined physical command bounds, monotonic sensor timestamps, and a contract requiring each command to be based on an observation no more than 100 ms old. The bounds-only comparator applied the same physical command limits without the temporal checks. This comparison assessed the contribution of adding the temporal constraints together; it did not separately isolate the timestamp and observation-age checks.

Both monitors were evaluated offline on the same saved controller-interface traces sampled at 50 Hz, without access to future frames. The study concerned monitor responses to interface faults rather than navigation performance. The temporal contract assumed a trusted monotonic clock and honest observation timestamps. Forged timestamps were not tested and were outside the assurance claim. Separate implementation checks comprised 19 parser unit tests and a serialization checksum; these established implementation consistency but did not establish the monitoring contract or contribute observations to the fault-injection analysis.

### Development, fault injection, and outcome definitions

A development set of 40 traces was used to select the 100 ms observation-age threshold. Final evaluation used 50 disjoint base traces. Four fault variants—timestamp rollback, stale observation replay, out-of-range commands, and reordered packets—were injected separately into each base trace. Thus, the evaluation comprised 50 injections per family, with paired monitor comparisons and reuse of the same base traces across families. The 200 injections were not 200 independent physical deployments. Timestamp rollback, stale replay, and out-of-range commands had been encountered during development; reordered packets formed a held-out fault family. The final test was not resampled after failures were inspected.

Timely detection required an alarm within 200 ms of fault onset. A missed fault and an alarm arriving after that window both counted as no timely detection. We summarized timely alarms as a fraction of injections within each fault family. Detection-delay medians were restricted to injections with timely alarms; a median was not estimable when a monitor had no timely detections. These conditional medians therefore describe response timing among detected cases rather than delay across all injected faults.

False alarms were assessed on 100 clean traces, each lasting 30 s and independent of the development traces. The outcome was the proportion of clean traces containing an alarm. Alarm-event counts were unavailable, so this trace-level measure could not be converted into an alarm-event rate. The reported analysis was descriptive: no confidence intervals or inferential comparisons were computed.

## Results

### Added temporal checks extended timely fault detection

The full monitor detected timestamp rollback in 49/50 injections (98%) and stale observation replay in 46/50 (92%) within the 200 ms window; the bounds-only comparator recorded 0/50 timely detections for each family (Fig. 1a). Among timely detections, the full monitor's median delays were 20 ms for timestamp rollback and 120 ms for stale replay (Fig. 1b). The corresponding bounds-only medians were not estimable. These findings support an increase in within-window detection for the two temporal fault families encountered during development. They do not provide a numerical estimate of the time saved relative to bounds-only detection, because the comparator produced no timely alarms for those faults.

For out-of-range commands, both monitors detected 50/50 injections (100%), with a median timely detection delay of 20 ms. Adding temporal checks therefore left these two reported outcomes unchanged for the tested command-bound violations. This result also distinguishes the temporal-fault benefit from a general improvement across every fault mechanism.

### Held-out faults and clean traces define the observed limits

The full monitor detected 39/50 reordered-packet injections (78%) within the detection window, with a median delay of 40 ms among those timely detections. Bounds-only monitoring detected 0/50 within the window, leaving its median delay unestimable. The temporal constraints thus detected faults from a family withheld during development, although their timely-detection fraction was lower for reordered packets than for either of the temporal families seen during development.

The full monitor failed to provide timely alarms for one timestamp rollback, four stale replays, and 11 reordered-packet injections. These counts combine missed faults and late alarms; the supplied outcomes do not distinguish the two. Consequently, the conditional delay medians should be read alongside the detection fractions, particularly for reordered packets, where 11 injections do not contribute to the reported 40 ms median.

On clean traces, the full monitor raised alarms on 6/100 traces (6%), compared with 1/100 (1%) for bounds-only monitoring (Fig. 1c), an increase of five percentage points. Some acceptable bursts of network jitter triggered the temporal monitor. The results therefore show a tradeoff between detecting the listed temporal fault mechanisms and rejecting acceptable interface behavior. Whether the additional false-alarm burden is operationally acceptable remains unresolved. Under the stated clock and timestamp assumptions, the evidence supports detection performance against these synthetic injections; it does not establish complete fault coverage, causal noninterference, adversarial security, or closed-loop robot safety.

## Proposed main figure

**Figure 1: Timely fault detection and the associated false-alarm cost.** Use three panels with the full monitor in blue circles and the bounds-only comparator in dark gray squares; preserve these encodings across panels so color is not the only distinction. This is a figure specification, not a rendered result.

- **Panel a — Timely detection by fault family.** Use a horizontal paired dot plot with a 0–100% axis and rows for timestamp rollback, stale replay, out-of-range commands, and reordered packets. Label points with their counts: full monitor 49/50, 46/50, 50/50, and 39/50; bounds-only 0/50, 0/50, 50/50, and 0/50. Mark the reordered-packet row as “held out during development” without implying that it represents all unseen fault families. Offset coincident points only vertically, leaving their percentages unchanged.
- **Panel b — Median delay among timely detections.** Align the fault rows with panel a and use a 0–200 ms horizontal axis. Plot full-monitor medians at 20, 120, 20, and 40 ms, and the bounds-only median at 20 ms for out-of-range commands. Mark its other entries “not estimable,” never zero. Label each median with the number of timely detections contributing to it. Mark 200 ms as the detection deadline; do not display individual delays or distributions that were not supplied.
- **Panel c — Clean traces containing an alarm.** Show two labeled points at 6/100 (6%) and 1/100 (1%), using an explicitly labeled 0–10% axis. State that each of the 100 clean traces lasted 30 s and that the measure counts traces, not alarm events. Keep this panel adjacent to the detection panels so the false-alarm cost remains visible.

Use the values in the supplied `study.md` directly; percentages are the reported counts divided by their respective denominators. Include no error bars, confidence bands, fitted curves, or significance annotations because the supplied analysis contains none.

### Figure 1 caption

**Figure 1 | Temporal checks increased timely detection of injected interface faults and also increased clean-trace alarms in a synthetic offline evaluation.** **a,** Fractions of injections detected within 200 ms by the full monitor and the bounds-only comparator. Four fault variants were injected separately into each of 50 base traces, producing 50 injections per family. Monitor comparisons were paired; variants shared base traces, and the 200 injections were not independent physical deployments. Reordered packets were withheld during development. **b,** Median delays among timely detections only; labels give the contributing counts. “Not estimable” indicates zero timely detections, not zero delay. Missed faults and alarms after 200 ms both count as no timely detection in panel a and do not enter these medians. **c,** Fractions of 100 clean traces containing an alarm; each trace lasted 30 s, and the clean traces were independent of development traces. These fractions are not alarm-event rates. Panel c uses a different percentage range from panel a. No confidence intervals or inferential comparisons were computed. All values and runs are fictional; the results concern the listed fault mechanisms under a trusted monotonic clock and honest observation timestamps, not a guarantee of closed-loop safety.
