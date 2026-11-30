### Axial translation symmetry of ideal range observations

Similar range scans at different initial speeds motivate an analysis of the information supplied by corridor geometry. For an infinite, uniform corridor, this analysis yields an instantaneous measurement symmetry. The result concerns the range component of the observation API; extending it to velocity inference requires the dynamics and the remaining observations.

Let \(e\in\mathbb{R}^{3}\) be a unit vector along the corridor axis, and let \(S\) denote the set of surfaces sensed by an ideal range scanner. An infinite, uniform corridor without end walls satisfies \(S+\delta e=S\) for every \(\delta\in\mathbb{R}\). For scanner position \(p\), orientation matrix \(Q\), and unit ray direction \(d_j\) in the scanner frame, define

\[
r_j(p,Q)=\inf\{\rho\geq 0:p+\rho Qd_j\in S\},
\qquad
h_{\mathrm{range}}(p,Q)=\bigl(r_j(p,Q)\bigr)_j,
\]

with \(\inf\varnothing=+\infty\). This ideal measurement depends on the instantaneous pose and scene geometry.

**Proposition 1 (instantaneous axial translation invariance).** In the corridor defined above, an axial translation of the scanner preserves its ideal range scan when its orientation is held fixed. Specifically, for every scanner pose \((p,Q)\) in the corridor and every \(\delta\in\mathbb{R}\),

\[
h_{\mathrm{range}}(p+\delta e,Q)
=h_{\mathrm{range}}(p,Q).
\]

**Proof.** Translation invariance of \(S\) gives, for every ray \(j\) and distance \(\rho\geq 0\),

\[
p+\delta e+\rho Qd_j\in S
\quad\Longleftrightarrow\quad
p+\rho Qd_j\in S.
\]

Thus the two poses have the same set of intersection distances along each ray. Their infima agree, including when neither ray intersects a surface. Equality holds for every range component and therefore for the complete ideal scan. \(\square\)

The proposition establishes an ambiguity in absolute axial position for this instantaneous measurement. Its transformation shifts position while leaving velocity unchanged. It therefore supplies no pair of trajectories with distinct axial velocities and identical complete observation histories. Although velocity is absent from the ideal instantaneous range function, inferring velocity from a sequence is a separate question.

The observation API also exposes an IMU acceleration vector, previous commanded thrust, and an episode clock. Initial orientation is recorded, whereas initial velocity is not supplied to the policy. A complete-history non-identifiability argument would have to construct different initial velocities compatible with the declared initial information and show that the resulting trajectories obey the same specified dynamics under common controls while producing identical observations over a stated horizon. With process noise, the corresponding claim requires equality of observation distributions under a specified noise model. These conditions have not been established. The simulator includes linear aerodynamic drag, so acceleration measurements and drag transients must be examined as possible sources of velocity information; their presence alone does not establish identifiability either. The pilot runs with zero and nonzero initial velocity cannot resolve this question because their control histories have not been shown to coincide. Any use of a known initial velocity would also require specifying whether that knowledge is available to the policy.

The geometric assumptions delimit the proposition. A visible end wall can supply an axial range reference and is outside the infinite-corridor model, even when corridor length is initially unknown. The absence of visual texture on the floor supplies no additional indistinguishability argument for the stated range sensor. Moreover, a claim covering every controller would have to address information obtained through admissible policy interventions. A stopping impossibility result would further require a defined stopping objective and an argument showing why the available information and actions cannot meet it; measurement symmetry alone provides no such result.

The supplied synthetic observations illustrate the controller's behavior within their reported conditions. With a visible end wall, one controller stopped before impact in 17 of 20 fixed scenarios. With the end wall removed, it issued a braking command in 3 of 20 scenarios. The first count records stopping outcomes and the second records command events, so they do not define a common stopping-success measure or an estimate of velocity identifiability. No raw time series were supplied for comparing complete observation histories, and no real-world experiment is reported. These observations therefore support neither a universal stopping-failure claim nor an all-controller lower bound.
