# Implementation excerpt

Synthetic internal snapshot. These snippets document the implementation supplied to the editor; no external repository is available in this case.

```python
import numpy as np

def local_step(H_xx, H_xa, H_aa, b_x, b_a):
    offset_cross = np.linalg.solve(H_aa, H_xa.T)
    offset_rhs = np.linalg.solve(H_aa, b_a)
    S = H_xx - H_xa @ offset_cross
    r = b_x - H_xa @ offset_rhs
    x = np.linalg.solve(S, r)
    a = np.linalg.solve(H_aa, b_a - H_xa.T @ x)
    return x, a
```

`H_xx` is allocated as a dense `(3*N, 3*N)` array on each outer iteration. There is no sparse or incremental solve in this snapshot. The local normal matrix is rebuilt after an accepted increment. A maximum of eight iterations is implemented. The supplied excerpt does not include the convergence-threshold loader or the branch used when no range observation is present.

A saved local input is available for checking the equations:

```text
H_xx = [[3, 0], [0, 2]]
H_xa = [[1], [0.5]]
H_aa = [[2]]
b_x = [2, 1]
b_a = [1]
```

The optimizer allows a map without an absolute-position prior. Whether the supplied experimental configuration fixes a gauge before constructing H is not recorded here.
