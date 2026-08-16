# Status

## Collection state

- Repository: https://github.com/MachineLearning-Nerd/icml26-adam-degenerate-polynomials
- Paper: Towards Understanding Adam Convergence on Highly Degenerate Polynomials
- OpenReview: uYWVGk1Qt0
- arXiv: https://arxiv.org/abs/2603.09581
- State: VERIFIED_SCOPED_WITH_LIVE_SCORE_PENDING
- Claims 1–6: verified within explicit scalar-polynomial contracts
- Attribution target: MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>

## Claim state

- Claim 1: VERIFIED_SCOPED — Adam local linear rate
- Claim 2: VERIFIED_SCOPED — GD and momentum power-law controls
- Claim 3: VERIFIED_SCOPED_DERIVED — hitting-time complexity comparison
- Claim 4: VERIFIED_SCOPED — second-moment decoupling
- Claim 5: VERIFIED_SCOPED — three representative regimes
- Claim 6: VERIFIED_SCOPED — k = 4 and k = 6 phase boundaries

## Historical evaluator state

- Space: https://huggingface.co/spaces/DineshAI/uYWVGk1Qt0
- Historical record: official high-quality 4/4
- Space SHA: ac1e0022356cb8e41877874c6797ff64f8145538
- Artifact bucket: DineshAI/uYWVGk1Qt0-artifacts
- Judge: not rerun for this audit; no new score is claimed

## Evidence and environment

- Baseline branch: 8/8 tests, approximately 4 seconds on local CPU
- Phase-diagram branch: 18/18 tests, approximately 49 seconds on historical HF cpu-upgrade
- Python 3.12, uv lockfile, mpmath 1.3.0, NumPy 2.3.5, pandas 3.0.3,
  Matplotlib 3.11.0, pytest 9.0.2, Trackio 0.31.5
- Paper PDF SHA-256:
  1a3f05ff0b6faec91a86c17d4dc8919b7ee89e1ee48a44dcaf6b1699b2abce17
- No official implementation was located or imported
