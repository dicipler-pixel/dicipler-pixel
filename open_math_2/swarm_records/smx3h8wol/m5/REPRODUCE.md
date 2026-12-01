# Reproduction notes

Run from `.ultramath/smx3h8wol/m5/`. The stored `results/field_polynomials.json` removes any dependency for the numerical replay. A C++17 compiler and Python 3 suffice for the core computations.

```bash
bash reproduce.sh
```

The script builds both scanners, recomputes every row, separately performs the full 594,000-unit q=1024 scan, runs the different-primitive Python replay, regenerates the tables/report, checks all certificates (including rejection of the deliberate false witness), and writes `SHA256SUMS`. It overwrites only files in this member directory.

Expected run time on this VM is about 12–15 minutes. The main q=4096 C++ scan took 120.193 seconds and its Python replay took 634.367 seconds; the full q=1024 C++ scan took 18.6565 seconds. The q=4096 scan uses at most the 64-bit polynomial-basis representation (degree 36).

The report-generation and provenance stages read, but never modify, replay artifacts in `../m1`, `../m4`, and `../m7`; they are intended for the original swarm workspace. The GF construction and gap scans themselves do not read other members' files. No network access is needed with the supplied files.

## Optional regeneration of field-polynomial configuration

This is not part of the normal replay. The checked-in configuration was generated with galois 0.4.11. To rebuild that cache and regenerate only the configuration:

```bash
mkdir -p .scratch/pydeps
python3 -m pip install --target .scratch/pydeps --disable-pip-version-check galois==0.4.11
PYTHONPATH=.scratch/pydeps python3 make_fields.py
```

The C++ and Python scanners do not trust the package's field calculations: both implement their own arithmetic, test the primitive element's exact order, and verify the complete ordered-difference identity.

## Individual checks

```bash
python3 -m py_compile independent_replay.py summarize.py certify_outputs.py cross_worker_replays.py build_report.py make_manifest.py
bash -n reproduce.sh
python3 summarize.py
python3 certify_outputs.py
python3 make_manifest.py
sha256sum -c SHA256SUMS
```
