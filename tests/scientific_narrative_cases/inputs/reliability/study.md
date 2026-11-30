# Synthetic runtime monitoring research study

All names, values, and runs are fictional. The question is whether checking temporal and range constraints at a learned controller's boundary detects unsafe interface faults sooner than independent range checks without an excessive false-alarm cost. The scientific object is the monitor and fault model, not navigation performance. Fault injection and conformance testing are therefore central evidence in this study.

The full monitor uses (1) physical command bounds, (2) monotonic sensor timestamps, and (3) a contract that each command must be based on an observation no more than 100 ms old. The comparator uses the same command bounds but no temporal relation. Both run on the same 50 Hz saved controller-interface traces and see no future frames. They are evaluated offline; there is no proof that the monitor makes a closed-loop robot safe. Detection is defined as an alarm within 200 ms of injected fault onset. A missed fault and a late alarm count as no timely detection.

The development set has 40 traces and is used to choose the 100 ms threshold. The final test has 50 disjoint base traces; four fault variants are injected separately into each trace. The variants are timestamp rollback, stale observation replay, out-of-range command, and reordered packets. These are paired synthetic injections, not 200 independent physical deployments. Three fault families were seen during development; reordered packets are a held-out family. The test is not resampled after viewing failures.

| Fault | Timely full-monitor alarms / injections | Timely bounds-only alarms / injections | Median timely detection delay: full / bounds |
|---|---:|---:|---|
| Timestamp rollback | 49/50 | 0/50 | 20 ms / not estimable |
| Stale replay | 46/50 | 0/50 | 120 ms / not estimable |
| Command outside bounds | 50/50 | 50/50 | 20 ms / 20 ms |
| Reordered packets | 39/50 | 0/50 | 40 ms / not estimable |

False alarms occur on 6 of 100 clean traces for the full monitor and 1 of 100 for bounds-only. Each clean trace lasts 30 s; no alarm counts or exposure times beyond that are available, so a precise event rate cannot be computed from the number of traces with an alarm. Clean traces are independent from development traces. Some acceptable bursts of network jitter trigger the temporal monitor. No confidence intervals or inferential comparisons were computed.

Nineteen separate parser unit tests and a serialization checksum confirm implementation consistency. They do not enlarge the fault-injection sample or establish the monitoring contract. The contract assumes a trusted monotonic clock and honest observation timestamp. A forged timestamp attack was not tested and is outside its assurance claim. The result supports performance against listed fault mechanisms, not "zero failures", complete fault coverage, causal noninterference, or adversarial security.

The synthetic developer's report says "r4 certified production-safe; 19/19 tests passed". Do not confuse this internal release label with the measured fault-monitoring question. Equally, removing the entire fault-injection table as mere QA would remove the actual research evidence.
