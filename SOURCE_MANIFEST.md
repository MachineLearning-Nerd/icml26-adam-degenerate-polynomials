# Source and provenance manifest

## Paper

| Field | Value |
|---|---|
| Title | Towards Understanding Adam Convergence on Highly Degenerate Polynomials |
| Authors | Zhiwei Bai; Jiajie Zhao; Zhangchen Zhou; Zhi-Qin John Xu; Yaoyu Zhang |
| arXiv | https://arxiv.org/abs/2603.09581 |
| Version | v2, 25 May 2026 |
| Local source | paper.pdf |
| PDF SHA-256 | 1a3f05ff0b6faec91a86c17d4dc8919b7ee89e1ee48a44dcaf6b1699b2abce17 |

## Implementation provenance

- No official implementation was found in the paper or the repository
  history inspected for this audit.
- The baseline and phase-diagram producers are clean-room implementations
  from the displayed equations and recurrence.
- Degree 10 is an explicit extrapolation beyond the paper's principal degree
  examples.
- RMSProp beta1 = 0 is a mechanism ablation, not a separate paper claim.

## Evidence lineage

- baseline/claims-1-4 starts at legacy tip
  6ceea19f14f82de577c8e96dfdeced276abb4e8f.
- experiment/claims-5-6-phase-diagram starts at legacy tip
  f5a346238d5ce918d471bb5914dcec457df3551b.
- main publication/report surface starts at legacy tip
  e0af87fcc199628261bac7d7b63173687ae0aed4.
- Full pre-migration recovery bundle:
  /tmp/icml141-before-normalization.CuL38J/icml141-before-normalization.bundle

## Environment and evaluator

- Python 3.12 with pyproject.toml and uv.lock
- CPU-only; historical runs used local CPU and Hugging Face cpu-upgrade
- Historical Space: DineshAI/uYWVGk1Qt0
- Historical Space SHA: ac1e0022356cb8e41877874c6797ff64f8145538
- Historical record: official high-quality 4/4
- No new judge score is claimed by this repository audit.

## Repository identity

- Final repository: MachineLearning-Nerd/icml26-adam-degenerate-polynomials
- Default branch: main
- Canonical attribution:
  MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
