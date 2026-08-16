# Source and claim audit

## Paper source

- Title: Towards Understanding Adam Convergence on Highly Degenerate Polynomials
- Authors: Zhiwei Bai; Jiajie Zhao; Zhangchen Zhou; Zhi-Qin John Xu; Yaoyu Zhang
- arXiv: 2603.09581v2, 25 May 2026
- Local source: paper.pdf
- PDF SHA-256:
  1a3f05ff0b6faec91a86c17d4dc8919b7ee89e1ee48a44dcaf6b1699b2abce17
- Primary reference: https://arxiv.org/abs/2603.09581

No official implementation was located in the paper or the repository
history. The current producers are clean-room code from the paper's equations;
they do not import or vendor author code.

## Equation-to-evidence mapping

- Section 4, Equations 1–5: uncorrected epsilon-free Adam recurrence and
  normalized state dynamics; implemented in reproduction/reproduce.py and
  reproduction/phase_diagram.py.
- Theorem 4.1: local stability and the Adam linear rate; checked through
  80-decimal slopes and, on the phase branch, stability-boundary comparisons.
- Theorems 5.1 and 5.3: GD and momentum power laws; checked with one-million-
  step float64 controls.
- Remark 5.8: complexity separation; checked from threshold crossing and
  gradient-flow time tables.
- Lemma 5.4: second-moment limit and decoupling; checked by tail ratios,
  log(v/g²) slopes, effective learning-rate slopes, and RMSProp ablation.
- Theorem 6.1: representative stable, spike, and SignGD-like trajectories.
- Equations 8–9 and Figures 3 and 7: vectorised k = 4 and k = 6 phase grids
  with wrong-exponent negative controls.

## Independent checks

- Arbitrary precision is used for Adam tails to avoid underflow-driven
  conclusions.
- Degree 10 is an explicit extrapolation beyond the principal degree examples.
- RMSProp with beta1 = 0 ablates first-moment momentum.
- Phase-grid checks compare empirical boundaries against a separately coded
  theoretical classifier and require wrong-exponent controls to fail.
- Existing fail-closed suites contain 8 baseline tests and 18 phase-branch
  tests.

## Scope

The evidence supports the stated scalar polynomial contracts. It does not
replace the paper's proofs, establish global convergence for arbitrary
initialization, or reproduce neural-network training.
