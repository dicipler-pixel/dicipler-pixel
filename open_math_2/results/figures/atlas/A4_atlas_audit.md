# A4 — ATLAS AUDIT

Every generator is rerun into an isolated member-owned scratch directory. Every recognized printed SHA and every stored input/output SHA is checked against real bytes. Intermediate arrays are independently compared with source files. A missing plate or unreadable artifact is FAIL.

## A1 — PASS

- Script: `results/figures/atlas/render_a1_collapse_field.py`
- Hash files checked: **18**
- Source-value comparisons: **58**
- Total checks: **85**

No mismatches. The ≥12 plotted-value requirement is met.

## A2 — PASS

- Script: `results/figures/atlas/render_a2_closure.py`
- Hash files checked: **26**
- Source-value comparisons: **134**
- Total checks: **180**

No mismatches. The ≥12 plotted-value requirement is met.

## A3 — PASS

- Script: `results/figures/atlas/A3_ruler_atlas.py`
- Hash files checked: **37**
- Source-value comparisons: **7090**
- Total checks: **7143**

No mismatches. The ≥12 plotted-value requirement is met.

## A4 — PASS

- Script: `results/figures/atlas/A4_verify_truth.py`
- Hash files checked: **33**
- Source-value comparisons: **1287**
- Total checks: **29**
- Final-size text audit: **115 artists · 0 clipped · 0 pairwise overlaps · 1080×1350**
- Parameter-to-heading clearance: **16.21 px**.

No mismatches. The ≥12 plotted-value requirement is met.

NEEDS: Rerun this auditor after any generator or source change; do not promote a plate carrying a named FAIL.
FOR THE OWNER: This report distinguishes reproducibility, input identity and source-value correctness; it does not convert finite computation into an asymptotic theorem.
