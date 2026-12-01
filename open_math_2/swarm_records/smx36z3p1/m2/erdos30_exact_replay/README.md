# Portable exact replay — Sidon research attempt, 30 November 2026

This bundle replays eight finite checks using **Python 3.10 or newer and its
standard library only**. No network, NumPy, SciPy, Lean installation, or solver
is required for the replay command:

```sh
python verify_all.py
```

Run without `-O`; the mathematical verifiers use assertions. The script works
from any current directory. It stages copies in a temporary directory, checks
bundled file hashes, preserves the original receipts, and writes raw stdout,
stderr, fresh receipts, and `FINAL_REPLAY_RECEIPT.json` beside this README.

## What is checked

1. The exact rational nonmonomial tensor witness, its nonzero integer
   determinant, all 462 five-point subsets of `[0,10]`, and controls.
2. The finite Fourier-label/degree separation checks and graded-price controls.
3. Exact carry equivalence for **607,987** quadruples and the integer/XOR
   distinction. Only the three original carry-test functions are loaded; the
   NumPy discovery code is not imported or executed.
4. All **35** saved band-certificate runs, containing **2,704** accepted rows,
   with a positive Sidon control and rejection of a corrupted deletion.
5. The **886-row** existing certificate on **2,490** hard atoms, including the
   relative capacity margin **6/79**.
6. The finite counterexamples to the specified nonincreasing and dyadic-band
   price templates across all **17,633** original post-six atoms.
7. Exact positive-map contraction, symmetric-gap, Schur, outside-supplier,
   multi-demand, and integer-count controls.
8. The pooled local certificate: **358** exact steps exclude **2,517** of the
   **17,633** supplied atoms and leave **15,116**. This is a finite exclusion
   receipt, not a certified fixed point.

Every deterministic result is compared with the archived original receipt.
Elapsed times and the Python version are excluded from those comparisons.

## Contents and provenance

- `originals/`: byte-for-byte original Python, JSON, CSV, and notes from the
  three research lanes and the pooled-capacity experiment.
- `checks/`: executable copies and their required receipts. Four original
  Python files have only their absolute input-directory expression replaced by
  the bundled relative input-directory expression. The exact substitutions and
  original/portable hashes are recorded in `manifest.json`.
- `inputs/gap08_run/`: the four original post-six CSVs, the hard 2,490-atom CSV,
  the 886-row certificate, related archived certificates, metadata, and existing
  raw logs/timeout receipts.
- `verify_all.py` and `checks/verify_carry_equalities.py`: new standard-library
  orchestration wrappers; these add no new mathematical hypothesis.
- `replay_logs/`, `replay_receipts/`, `FINAL_REPLAY_RECEIPT.json`: outputs from
  this portable replay. Original source lanes are never modified.

The archived discovery scripts are included for provenance. Some discovery
scripts require NumPy/SciPy and are **not** part of the standard-library replay.
Historical absolute paths inside original notes and receipts remain untouched
as provenance; the replay does not depend on them.

Copied full third-party papers and the OpenAI manuscript catalogue are excluded.
The research notes retain source citations and the commit/source information
needed to locate that material independently.

## Scope

These are exact finite certificates and explicit limitation controls. The
bundle does not regenerate the earlier enumeration that produced the supplied
post-six pools, certify a new uniform interval Sidon bound, establish a prize
solution, or replay the external OpenAI/Lean research. The original pooled
global-solver timeout receipts are preserved as **unresolved**, and no solver
timeout is treated as an exact infeasibility certificate.
