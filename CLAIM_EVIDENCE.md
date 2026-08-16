# Claim-to-evidence production map

Each claim follows:

paper statement -> explicit scalar contract -> deterministic producer -> raw
CSV/JSON -> regression or negative control -> scoped verdict

The branch field is part of the evidence identity. The main branch is the
publication/report surface; the two evidence branches retain the executable
raw producers.

## Claim 1 — Adam local linear convergence

- Paper anchor: Theorem 4.1 and the asymptotic ratio in Equation 10.
- Branch: baseline/claims-1-4.
- Producer: reproduction/reproduce.py, adaptive_trace with 80-decimal mpmath.
- Raw evidence: outputs/adam_linear_rates.csv.
- Check: reproduction/test_reproduction.py checks exact threshold counts,
  relative slope error below 2e-4, and fit R-squared above 0.999999.
- Result: degrees 4, 6, 8, and 10; maximum relative slope error
  8.572804240376117e-05.
- Boundary: numerical support for the stated scalar asymptotic rate, not a
  proof of a global basin or a neural-network result.

## Claim 2 — GD and momentum sublinear convergence

- Paper anchors: Theorems 5.1 and 5.3.
- Branch: baseline/claims-1-4.
- Producer: reproduction/reproduce.py, one-million-step float64 controls.
- Raw evidence: outputs/gd_momentum_power_laws.csv.
- Check: all fitted exponents are negative, R-squared exceeds 0.999999,
  and maximum absolute error against -1/(k-2) is 0.0002845434416778314.
- Boundary: the code uses the paper's scalar controls and does not establish
  a general discrete-time theorem.

## Claim 3 — Complexity separation

- Paper anchor: Remark 5.8.
- Branch: baseline/claims-1-4.
- Producer: threshold crossings from adaptive_trace plus the analytic
  gradient-flow hitting-time formula.
- Raw evidence: outputs/hitting_times.csv.
- Check: threshold rows show Adam work proportional to added log precision,
  while the analytic control grows as epsilon raised to -(k-2).
- Verdict: VERIFIED_SCOPED_DERIVED. This is a measured consequence and
  formula check, not an independent proof of Remark 5.8.

## Claim 4 — Second-moment decoupling

- Paper anchor: Lemma 5.4 and the effective-learning-rate discussion.
- Branch: baseline/claims-1-4.
- Producer: high-precision tail diagnostics in reproduction/reproduce.py,
  with RMSProp beta1 = 0 as an ablation.
- Raw evidence: outputs/decoupling.csv and outputs/rmsprop_control.csv.
- Check: median v_t/v_(t-1) equals 0.93, tail log(v_t/g_t^2) slopes match
  -log(0.93)/(k-2), and effective-learning-rate slopes match
  -0.5 log(0.93) across k = 4, 6, 8, 10.
- Result: maximum recorded decoupling relative error
  4.207088562138717e-15.

## Claim 5 — Three convergence regimes

- Paper anchor: Theorem 6.1 and Section 6.
- Branch: experiment/claims-5-6-phase-diagram.
- Producer: reproduction/phase_diagram.py, adam_trajectory with 100,000
  steps at k = 4, beta2 = 0.93, and beta1 = 0.90, 0.94, 0.99.
- Raw evidence: outputs/three_regimes_k4.csv and
  outputs/regime_I_stable_trajectory.csv,
  outputs/regime_II_spike_trajectory.csv,
  outputs/regime_III_signgd_trajectory.csv.
- Check: the theoretical classifier matches all representatives; the stable
  case reaches below 1e-100, the spike case reaches below 1e-30 and later
  grows by more than 1e6, and the SignGD-like case remains above L(eta/2).
- Result: spike ratio 8.736324471882722e15 and SignGD-like final loss
  9.601974988255078e-12.

## Claim 6 — Empirical phase diagram

- Paper anchors: Theorem 4.1 stability boundaries, Equations 8–9, and
  Figures 3 and 7.
- Branch: experiment/claims-5-6-phase-diagram.
- Producer: reproduction/phase_diagram.py, vectorised 50 × 50 Adam grids
  for k = 4 and k = 6, each run for 100,000 steps.
- Raw evidence: outputs/phase_diagram_k4.csv,
  outputs/phase_diagram_k6.csv, and outputs/summary.json.
- Check: I-versus-non-I accuracy exceeds 95%, mean boundary error is below
  15%, and the wrong-exponent control is at least 1.5 times worse.
- Result: I-versus-non-I accuracy is 0.9996 for k = 4 and 0.9964 for k = 6;
  mean boundary errors are 0.05051448427982396 and
  0.0332430243174698; wrong-exponent controls are 6.395x and 5.629x worse.

## Collection boundary

The six verdicts are scoped to the paper's deterministic scalar, epsilon-free,
uncorrected recurrence, fixed initialization, finite horizons, and declared
asymptotic fits. They do not transfer automatically to arbitrary neural
networks or to corrected Adam with nonzero epsilon.
