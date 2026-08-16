# Environment

- Python 3.12, constrained by pyproject.toml and uv.lock
- CPU-only reproduction; no GPU, model API, or network service
- mpmath 1.3.0 at 80 decimal digits for Adam and RMSProp tails
- NumPy 2.3.5 and pandas 3.0.3 for float64 controls and tabulation
- Matplotlib 3.11.0 for committed plots
- pytest 9.0.2 for fail-closed regression checks
- Trackio 0.31.5 for the historical evaluator logbook
- Baseline run: approximately 4 seconds on local CPU; 8/8 tests
- Phase-diagram run: approximately 49 seconds on historical HF cpu-upgrade;
  18/18 tests
- Paper PDF SHA-256:
  1a3f05ff0b6faec91a86c17d4dc8919b7ee89e1ee48a44dcaf6b1699b2abce17
- The implementation is independent of any official source.
