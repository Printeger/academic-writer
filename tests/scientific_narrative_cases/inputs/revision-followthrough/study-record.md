# Study record available for the revision

This case and its measurements are synthetic.

## Existing runs

The same four recorded sequences were processed once by each configuration. Evaluation uses a rigid transformation, with no scale fitting, to compare each available estimated trajectory with the same reference. The meaning of the metric is aligned trajectory disagreement. It is not an unaligned online position error. Sequence D ends after 35% of the reference timestamps for the full system. Its 0.10 m RMSE is a prefix result. Registration completes all sequences.

There are no paired full-trajectory observations for the missing 65% of the full system's sequence D. Raw poses are not supplied. No uncertainty estimate, significance test, new dataset, or additional run has been produced for this revision. Three jointly complete sequences are available in the CSV.

## Mathematical implementation

The local normal system is constructed after fixing the gauge. The reported local run uses a positive-definite H and H_aa. Residual weights remain fixed within each reduced solve. They may change at the next nonlinear iteration. The code implements the subtraction shown in Eq. (1). No proof of global consistency or convergence of the nonlinear estimator is supplied.

## Timing

The saved timer encloses only the front-end update on a named desktop CPU. Its mean is 18 ms over the supplied recorded input. The timer excludes background optimization, sensor acquisition, queuing, and output publication. There is no end-to-end latency distribution, sustained throughput measurement, deadline-miss rate, or real-robot trial in the available records.

## Current work status

The author has drafted a configuration for a retention-only comparison but has not executed it. No algorithm or data change is authorized in the present manuscript revision. A real-robot trial has been discussed but not scheduled. The existing complete system and recorded-sequence evaluation remain valid subjects for a bounded system paper, subject to the limitations above.
