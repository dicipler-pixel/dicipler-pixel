# Witness provenance for m2

These are byte-identical cross-check copies, not witnesses constructed by m2.

- `ap_6_17.json`, `ap_7_24.json`, `ap_8_33.json`, `ap_9_43.json`, `ap_10_54.json`, `calibration_9_48.json`, and `mean_8_32_local.json`: constructed by Open Math member **m1**, direction **d2**. The first six are independent AP-atom laws (not Codex weights). They were checked again by m2's `verify_witnesses.py`; the mean point was checked by `mechanism_8_32.py`.
- `mean_farkas_6_15.json`, `mean_farkas_6_16.json`, `mean_farkas_7_21.json`, `mean_farkas_7_22.json`, `mean_farkas_7_23.json`, and `v7_farkas_8_32.json`: constructed by Open Math member **m4**, direction **d1**. They were checked against m2's independently generated matrices by `verify_farkas.py`.

Codex's coordinator-confirmed certificates in `results/meeting01/drive/codex_v7_replay/` are cited context only. No Codex atom or weight is present in this directory. m2's independent computational contributions are the sparse LP implementations and runs, exhaustive mean scans, generalized crossing-identity selection search, exact audits, finite-window scaling analysis, and mechanism derivation in the parent directory.
