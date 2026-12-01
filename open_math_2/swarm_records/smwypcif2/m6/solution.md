# Sixteen-mark modular rulers in 307..342

## Verified result (Task 1 only)

`witnesses_all.json` contains one 16-mark witness at each of 26 moduli:
313, 317, 318, and every integer 320..342.  `final_verify.py` independently recomputes every one of the 240 directed differences, rather than relying on the search programs' accept predicates.

Command run in this directory:

    python3 final_verify.py

Final output lines:

    VERIFIED_MODULI=26/35
    MISSING=308,309,310,311,312,314,315,316,319

Every individual line says `marks=16 directed=240 distinct=240 PASS`; the full output is in `final_verify.out`.  Consequently C(v) >= 16 at these 26 moduli, and since B(v)=18 in this band, delta(v) <= 2 there.  This does not determine whether C is 16, 17, or 18.  At the other nine moduli the conjecture remains unresolved (the supplied integer-ruler lower bound C >= 15 is unaffected).  No UNSAT claim is made.

## My construction searches

For an integer Golomb ruler with positive distances d_i and diameter D < v, equal-sign collisions modulo v are impossible.  Opposite signs collide exactly when d_i+d_j=v (including twice the same distance when v is even).  The C++ search programs evaluate this condition and confirm each hit directly modulo v.

I used three exhaustive short-integer families:

1. All 16-subsets of the published optimal integer rulers of orders 16..26 (`fold_subsets.cpp`).  The orders 16..24 run found six moduli, and independent verification is in `verified.out`.
2. Every circular cut of the order-17 Singer set modulo 307: all 306 multipliers, 18 cuts, and 153 two-mark deletions, or 842724 candidates (`singer_cuts.cpp`).  Output: `SINGER_CUT_SUBSETS=842724`, `SUMMARY valid_moduli=19`.  In particular it gives witnesses at 317, 321, and 331.
3. The order-16 Singer set modulo 273, constructed in GF(4096) by `singer16.py`, then all 144 multipliers, 17 cuts, and 17 deletions (`singer273_cuts.cpp`).  Output: `SINGER273_CUT_SUBSETS=41616`, `SUMMARY valid_moduli=18`.  It supplies 323, 325, 326, and 327, among others.

Representative commands:

    g++ -O3 -std=c++17 -fopenmp singer_cuts.cpp -o singer_cuts
    OMP_NUM_THREADS=4 ./singer_cuts
    python3 singer16.py
    g++ -O3 -std=c++17 -fopenmp singer273_cuts.cpp -o singer273_cuts
    OMP_NUM_THREADS=4 ./singer273_cuts
    python3 verify_any.py singer_cuts.out fold_subsets_16_24.out singer273_cuts.out

The consolidated table also includes the algebraic witnesses from the other swarm directions; all 26 were checked again locally by `final_verify.py`.

## Resisting cases and searches that are not proofs

The smallest resisting value is v=308; the complete resisting list is 308,309,310,311,312,314,315,316,319.  All nine have nearby integer rulers with just one undirected collision.  Incremental annealing (`integer_local.cpp`) and exact repair enumeration (`repair_k.cpp`, `repair_scan.py`) found no completion.  In particular, the selected one-collision seeds have no solution in their tested repair neighborhoods through six changed marks.  These are incomplete searches, not nonexistence proofs.  The exact enumeration claims in these logs concern only the stated frozen-mark neighborhoods, never all of Z_v.

The order-19 Singer circular-cut family also yielded no hit (`SINGER381_CUT_SUBSETS=24418800 SHORT=1571220`).  This negative family result is computational evidence only.

## Remaining work

Task 2 requires an exact exhaustive search and completeness argument at one of the nine values.  Task 3 has not supplied a CRT construction or obstruction for those values.  The Singer-diameter bonus was settled negatively by another direction; no diameter-153 lift is claimed here.
