# Cycle 1 replay

Unpack the archive retaining cycle01/ and meeting01_codex/ as sibling directories. The report and every finite model name state exactly which results were certified. Use Python 3 with NumPy/SciPy and a C++17 compiler for regeneration. Core rational verifiers use only the standard library where marked. Leave assertions enabled.

From cycle01/ run:
- python replication.py for all phases of the reproduction and the seven-interior-mark census.
- python b_verify.py for the complete endpoint certificate panel. The separate B replay zip also contains its frozen verifier and instructions.
- python global1_verify.py for all 33 global-subset first-level integer optima.
- python Codex_SA_Sqrt_Depth_v1.py, python jitter_certificate.py and python fit_witness.py for the asymptotic constructions, diagnostics and descriptive slope.
- python Codex_SA3_checkpoint_v1.py for the sequential finite level-three exclusions available at archiving. A gap or timeout is UNKNOWN.
- python b_slots_verify.py for the aggregate-slot hierarchy, and python b_v7_verify.py for progression-free global mixtures mapped to local triangle tables.
- python slot_bridge.py for the nine-mark endpoint comparisons. Additional diameter/band pairs may be supplied as 52/2 etc. Exact rational certificate rows are saved beside these scripts. python slot_extra.py covers the selected ten- and eleven-mark cases.
- python instruments.py, python slot_psd.py, python band_capacity_controls.py, python hidden_band.py for the extra measurement, PSD and adversarial checks.
- python e_capacity.py and python e_raw_missing.py for the capacity panel and width thresholds (see e_capacity.md for arguments).
- python cycle_f.py for the construction comparison. Consult cycle_f.md for the admissible template family.
- python shared_gap.py for geometric coupling. An argument pair such as 11 68 asks for one exact-diameter pointwise feasibility witness.
- The nested meeting01_codex/cycle01/ contains the independent half-width and multi-copy experiments. Preserve its parent input files.

Every .out in the bundle is a raw run or explicitly marked partial output. In particular exploratory runs that stop before a decision leave no certificate for the missing case. No reported bound relies on an incomplete solve. Some small reference scripts print to standard output; redirect to a separate file if rerunning. Do not overwrite team files in Drive.
