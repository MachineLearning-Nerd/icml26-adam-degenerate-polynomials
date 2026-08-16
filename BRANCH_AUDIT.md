# Branch audit and migration map

## Repository rename

The repository started as
icml26-repro-uYWVGk1Qt0-adam-degenerate-polynomials and is normalized to
icml26-adam-degenerate-polynomials. The final public URL is documented in
README.md and SOURCE_MANIFEST.md.

## Legacy-to-final branch map

| Final branch | Legacy branch | Source tip before migration | Role |
|---|---|---|---|
| main | main | e0af87fcc199628261bac7d7b63173687ae0aed4 | Canonical paper-first documentation and evaluator-facing Claims 5–6 report surface. |
| baseline/claims-1-4 | orx/baseline-claims-1-4-regression | 6ceea19f14f82de577c8e96dfdeced276abb4e8f | Claims 1–4 producer, raw outputs, pinned environment, and 8-test suite. |
| experiment/claims-5-6-phase-diagram | orx/claims-5-6-three-regimes-phase-diagram | f5a346238d5ce918d471bb5914dcec457df3551b | Claims 5–6 producer, raw phase grids, trajectories, and 18-test suite. |

## Why the evidence is split

The main publication commit moved the phase-grid image assets into
reports/phase-diagram and removed the large raw phase CSVs and phase producer
from that publication surface. The raw executable history remains reachable
on experiment/claims-5-6-phase-diagram. This is documented deliberately so the
main README does not imply that a report image is itself the raw producer.

## Final invariants

- The public inventory contains exactly main, baseline/claims-1-4, and
  experiment/claims-5-6-phase-diagram.
- The baseline branch retains the original four-claim numerical surface.
- The experiment branch retains the executable three-regime and phase-grid
  surface.
- Main links to the final branch names and records the six-claim boundary.
- All reachable commits are rewritten to
  MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>.
- No co-author trailers or legacy public branch names remain after migration.
