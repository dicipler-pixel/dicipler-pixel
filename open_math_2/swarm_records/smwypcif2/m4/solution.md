# Modular 16-mark rulers in the band 307--342

## Positive result (computation, independently verified)

My algebraic searches found 16-mark modular Sidon/Golomb rulers at the 22 values
`313,318,321,323,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342`.
After also independently rechecking the three additional values from m5's
Singer-17 log (`320,322,324`) and m6's Singer-cut value (`317`), the verified
union is

`313,317,318,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342`.

Thus **C(v) >= 16 = B(v)-2** at these 26 values. These are lower bounds on C,
not assertions that C is exactly 16. The given, not-redone Singer result at 307
is C(307)=18. The complete integer witness for every value is in
`verify_swarm_union.out`; `verify_swarm_union.py` recomputes all 16*15=240
directed differences and asserts that they are nonzero and pairwise distinct.
Its summary is:

```
VERIFIED_RECORDS 85 all directed differences 240/240
UNION 26 COVERED 313,317,318,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342
MISSING 308,309,310,311,312,314,315,316,319
```

Run `python3 verify_swarm_union.py`. My separate 22-value check is
`python3 verify_hits.py`, whose output ends `UNION 22` and lists every set.

## Constructions and reproduction

`make_bose_chowla.py` constructs Bose--Chowla sets in `Z_255`, `Z_288`, and
`Z_360` from GF(16^2), GF(17^2), and GF(19^2). It checks respectively
240,272,342 distinct directed differences. `make_ruzsa.py` constructs and checks
Ruzsa graph/CRT sets at 272,342,506. `singer16.py` constructs the planar
(273,17,1) Singer set from GF(4096), using primitive polynomial `0x1053`, and
checks all 272 differences. `singer19.py` constructs and checks a (381,20,1)
Singer set.

The finite scans enumerate every multiplier coprime to the construction modulus,
every circular cut, and the required deletions:

```
g++ -O3 -std=c++17 scan_bose.cpp -o scan_bose
./scan_bose 16   # candidates=32640
./scan_bose 17   # candidates=470016
OMP_NUM_THREADS=4 ./scan19  # candidates=33488640
./scan_ruzsa 17  # candidates=34816
./scan_ruzsa 19  # candidates=5651208
./scan_ruzsa 18 singer16_sets.txt  # candidates=668304
```

Hit files contain the construction parameters and sets. `scan16.log`,
`scan17.log`, and `scan_singer16.log` are captured outputs.

For 20- and 22-mark parents, `repair_singer19.cpp` and `repair_ruzsa23*.cpp`
use exact collision-guided deletion. At a collision, every valid subset must
delete at least one endpoint of one colliding directed pair; branching on all
those endpoints to the required deletion depth therefore loses no subset.
Singer-19 examined 96012 full lifts and 237014571 repair nodes, without a hit at
the then-open ten. Ruzsa-23 examined 111320 full lifts at each of the final nine
open moduli: 485637614 nodes at 308, 424432382 at 319, and 2854274170 nodes over
the other seven, with no hits. These are restricted-family negatives only.

## Remaining gap

The least resisting value is **v=308**, followed by
`309,310,311,312,314,315,316,319`. I found no general nonexistence proof at any
of them and make no UNSAT claim. Consequently these nine values remain open;
the corrected conjecture is computationally certified at the 26 values above,
not on the entire band.
