# Towards Understanding Adam Convergence on Highly Degenerate Polynomials

Independent ICML 2026 evidence audit for **Towards Understanding Adam
Convergence on Highly Degenerate Polynomials** by Zhiwei Bai, Jiajie Zhao,
Zhangchen Zhou, Zhi-Qin John Xu, and Yaoyu Zhang.

- Paper: [arXiv 2603.09581v2](https://arxiv.org/abs/2603.09581), 25 May 2026
- OpenReview submission: uYWVGk1Qt0
- Repository: https://github.com/MachineLearning-Nerd/icml26-adam-degenerate-polynomials
- Historical evaluator Space: https://huggingface.co/spaces/DineshAI/uYWVGk1Qt0
- Collection status: **VERIFIED_SCOPED_WITH_LIVE_SCORE_PENDING**

This is a clean-room reproduction of the paper's deterministic scalar family
L(x) = x^k/k. It is not a neural-network training reproduction. No official
implementation was found or imported. The recurrence intentionally follows the
paper's epsilon-free, asymptotically uncorrected analysis.

## Current claim results

| Claim | Paper anchor | Verdict | Decisive evidence |
|---:|---|---|---|
| 1 | Theorem 4.1 | VERIFIED, scoped | 80-decimal Adam tails for k = 4, 6, 8, 10; maximum relative slope error 0.008573%. |
| 2 | Theorems 5.1 and 5.3 | VERIFIED, scoped | One-million-step GD and momentum fits recover the predicted exponents with maximum absolute error 0.00028454. |
| 3 | Remark 5.8 | VERIFIED, derived scope | Hitting-time table shows Adam steps grow linearly with log precision while the gradient-flow control follows epsilon raised to -(k-2). |
| 4 | Lemma 5.4 | VERIFIED, scoped | Tail v_t/v_(t-1) equals beta2 = 0.93 and log(v_t/g_t^2) matches its analytic growth law across four degrees. |
| 5 | Theorem 6.1 and Section 6 | VERIFIED, scoped | Three 100,000-step k = 4 trajectories reproduce stable, spike, and SignGD-like regimes at the predicted beta1 values. |
| 6 | Equations 8–9, Figures 3 and 7 | VERIFIED, scoped | 50 × 50 grids for k = 4 and k = 6 achieve 99.96% and 99.64% I-versus-non-I accuracy; wrong-exponent controls are 5.7–6.4× worse. |

The first four claims are produced by the baseline branch. Claims 5 and 6 are
produced by the phase-diagram branch. The canonical main branch contains the
paper-first documentation and evaluator-facing report assets; it deliberately
does not pretend that every raw phase-grid CSV is part of that report surface.

## Reproduce the evidence

The lockfile is pinned. Run each evidence branch separately:

~~~bash
git switch baseline/claims-1-4
uv sync --frozen
uv run python reproduction/reproduce.py --output outputs
uv run pytest -q reproduction/test_reproduction.py

git switch experiment/claims-5-6-phase-diagram
uv sync --frozen
uv run python reproduction/reproduce.py --output outputs
uv run pytest -q reproduction/test_reproduction.py
~~~

The baseline branch records 8/8 tests and the phase-diagram branch records
18/18 tests. The reported runtimes are approximately 4 seconds on local CPU
for Claims 1–4 and 49 seconds on the historical Hugging Face cpu-upgrade run
for Claims 5–6. No GPU, model API, or network service is required.

## Repository map

- reproduction/reproduce.py — high-precision Adam, GD, momentum, RMSProp, and
  hitting-time producers on the baseline and phase-diagram branches.
- reproduction/test_reproduction.py — fail-closed regression checks.
- reproduction/phase_diagram.py — vectorised 50 × 50 phase-grid producer on
  experiment/claims-5-6-phase-diagram.
- outputs/ — raw CSVs and summary JSONs on the corresponding evidence branches.
- reports/phase-diagram/report.md — evaluator-facing Claims 5–6 report on main.
- paper.pdf — local paper source audited by hash.
- STATUS.md, claims.md, CLAIM_EVIDENCE.md — claim contracts and boundaries.
- BRANCH_AUDIT.md, SOURCE_MANIFEST.md, CITATION.cff, EVIDENCE_MANIFEST.json —
  migration, provenance, citation, and machine-readable audit metadata.

## Branches

| Branch | Purpose |
|---|---|
| main | Canonical paper-first README, status, source audit, and Claims 5–6 report surface. |
| baseline/claims-1-4 | Original Claims 1–4 reproducible baseline, raw outputs, and 8-test suite. |
| experiment/claims-5-6-phase-diagram | Executable three-regime and phase-diagram producer, raw grids, and 18-test suite. |

The old OpenResearch-style names and their source tips are preserved only in
BRANCH_AUDIT.md so the migration remains inspectable.

## Historical evaluator boundary

The existing repository record describes an official high-quality 4/4 outcome
for the original judged surface. This audit does not rerun the judge and does
not claim a new score. The Space SHA and artifact metadata are recorded in
STATUS.md and EVIDENCE_MANIFEST.json.

## Citation

~~~bibtex
@article{bai2026understanding,
  title   = {Towards Understanding Adam Convergence on Highly Degenerate Polynomials},
  author  = {Bai, Zhiwei and Zhao, Jiajie and Zhou, Zhangchen and Xu, Zhi-Qin John and Zhang, Yaoyu},
  journal = {arXiv preprint arXiv:2603.09581},
  year    = {2026},
  url     = {https://arxiv.org/abs/2603.09581}
}
~~~

Please cite the paper when using its theory or this reproduction. CITATION.cff
provides the repository software citation as well.

## Thank you

Thank you to Zhiwei Bai, Jiajie Zhao, Zhangchen Zhou, Zhi-Qin John Xu, and
Yaoyu Zhang for sharing a precise scalar testbed that makes the mechanism
behind Adam's convergence behavior inspectable. The paper's explicit
recurrences, asymptotic claims, and phase boundaries make an independent,
reproducible audit possible. This repository is an independent reproduction,
not an official implementation or endorsement by the authors.

## Scope and limitations

The evidence supports the six listed claims within the declared scalar,
epsilon-free, finite-horizon and asymptotic contracts. It does not establish
the claims for arbitrary neural networks, replace the paper's proofs, or remove
finite-grid and finite-horizon uncertainty near phase boundaries. Claim 3 is a
derived complexity comparison from the measured hitting-time table and
analytic control; it is not a new complexity proof. Degree 10 is an
out-of-figure extrapolation.
