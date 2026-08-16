# Six claim contracts

This file uses the six-claim numbering exposed by the current repository
surface. Claims 1–4 are produced on baseline/claims-1-4. Claims 5–6 are
produced on experiment/claims-5-6-phase-diagram.

## Claim 1 — Adam local linear convergence

Theorem 4.1 predicts local linear convergence for the epsilon-free Adam
dynamics on L(x) = x^k/k. The producer uses 80-decimal mpmath trajectories
for k = 4, 6, 8, and 10, fits steps against ln(1/epsilon), and compares the
slope with 2(k-2)/(-ln(beta2)). The exact threshold counts are stored in
outputs/adam_linear_rates.csv. Verdict: VERIFIED_SCOPED.

## Claim 2 — GD and momentum sublinear convergence

Theorems 5.1 and 5.3 predict a power-law exponent -1/(k-2) for gradient flow
and heavy-ball momentum. The producer runs one million float64 steps for both
controls at every degree and fits the final 500 log-time samples. Evidence is
outputs/gd_momentum_power_laws.csv. Verdict: VERIFIED_SCOPED.

## Claim 3 — Complexity separation

Remark 5.8 contrasts GD time epsilon raised to -(k-2) with Adam time
(k-2) ln(1/epsilon). The producer records every Adam threshold crossing and
the corresponding analytic gradient-flow time in outputs/hitting_times.csv.
This is a derived numerical comparison, not a replacement for the paper's
asymptotic argument. Verdict: VERIFIED_SCOPED_DERIVED.

## Claim 4 — Second-moment decoupling

Lemma 5.4 predicts v_t/v_(t-1) tending to beta2 and geometric growth of
v_t/g_t^2 and the effective learning rate. The producer evaluates the
high-precision tail for all four degrees and includes RMSProp (beta1 = 0) as
a first-moment ablation. Evidence is outputs/decoupling.csv and
outputs/rmsprop_control.csv. Verdict: VERIFIED_SCOPED.

Claims 2 and 4 are related but intentionally separate: Claim 2 is the
baseline optimizer-rate comparison, while Claim 4 audits the internal
second-moment mechanism.

## Claim 5 — Three convergence regimes

Theorem 6.1 and Section 6 predict stable exponential convergence, a
transient-convergence/spike regime, and SignGD-like oscillation. The producer
in reproduction/phase_diagram.py runs 100,000-step trajectories at k = 4,
beta2 = 0.93, and beta1 = 0.90, 0.94, and 0.99. Evidence includes
outputs/three_regimes_k4.csv and the three regime trajectory CSVs. Verdict:
VERIFIED_SCOPED.

## Claim 6 — Empirical phase diagram

Equations 8–9 and Figures 3 and 7 predict stability boundaries over
(beta1, beta2). The producer runs vectorised 50 × 50 grids for k = 4 and
k = 6, extracts the empirical boundary, and compares it with the theoretical
curve. Wrong-exponent controls are required to be materially worse. Evidence
includes outputs/phase_diagram_k4.csv, outputs/phase_diagram_k6.csv, and the
machine-readable summary. Verdict: VERIFIED_SCOPED.

## Global boundary

All results concern the deterministic scalar polynomial, epsilon-free,
uncorrected recurrence with the stated initialization. They do not prove
global convergence for arbitrary initial states or transfer the phase diagram
to neural-network training.
