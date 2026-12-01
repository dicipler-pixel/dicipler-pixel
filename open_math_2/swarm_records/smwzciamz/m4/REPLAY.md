# Replay commands (run from `.ultramath/smwzciamz/m4/`)

Requirements: Python 3 and a C++17 compiler with OpenMP.  No third-party
Python packages are used.  The two OEIS text inputs are included; network is
needed only to re-fetch them.  `OMP_NUM_THREADS=4` matches the recorded runs,
but results do not depend on scheduling.

```bash
python3 -m py_compile extension_census.py brute_reference.py contract317.py control_transport.py

g++ -O3 -std=c++17 -fopenmp small_exact.cpp -o small_exact
OMP_NUM_THREADS=4 ./small_exact 64 2 > small_exact_2_64.log 2> small_exact_2_64_progress.log
OMP_NUM_THREADS=4 ./small_exact 100 65 > small_exact_65_100.log 2> small_exact_65_100_progress.log
python3 brute_reference.py > brute_reference.log
python3 control_transport.py > control_transport.log
python3 contract317.py > contract317.log

python3 extension_census.py --skip-small \
  --output target_census_results.json | tee target_census.log
python3 extension_census.py --skip-targets --small-smax 20 \
  --output small_census_results.json | tee small_census.log

g++ -O3 -std=c++17 -fopenmp affine_onegap.cpp -o affine_onegap
OMP_NUM_THREADS=4 ./affine_onegap > affine_onegap.log 2>&1

g++ -O3 -std=c++17 -fopenmp affine_twogap.cpp -o affine_twogap
OMP_NUM_THREADS=4 ./affine_twogap > affine_twogap.log 2>&1

g++ -O3 -std=c++17 -fopenmp affine_threegap.cpp -o affine_threegap
OMP_NUM_THREADS=4 ./affine_threegap > affine_threegap.log 2>&1
```

The transport programs return 10 if they print a `HIT`; otherwise 0.  A hit is
a candidate requiring independent Python replay before use.  The complete
small-`v` runs are exact searches, not tests with a time budget.Get the sources afresh only if desired:

```bash
curl -fsSL https://oeis.org/A260999/a260999_2.txt -o oeis_a260999_2.txt
curl -fsSL https://oeis.org/A260999/b260999.txt -o oeis_b260999.txt
```

The concise 317 output has `tested 5056 hits 0`; its full input and loop are
in `contract317.py`. All mathematical claims now have standalone replay code.
