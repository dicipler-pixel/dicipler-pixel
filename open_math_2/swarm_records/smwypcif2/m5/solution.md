# Algebraic-construction results in the band 307..342

## Outcome

I found and independently rechecked 16-mark modular Golomb rulers at **26 of the
35 moduli** 308..342:

```text
313,317,318,320,321,322,323,324,325,326,327,328,329,330,331,332,
333,334,335,336,337,338,339,340,341,342
```

Thus the proved lower bound at these values is `C(v) >= 16 = B(v)-2`. Together
with the given `C(307)=18`, the corrected conjecture is established at 27 of the
36 values in 307..342 by this direction. These computations do **not** determine
the actual maximum `C(v)` above 16 and do not prove nonexistence at any other
value.

The remaining values after this direction are:

```text
308,309,310,311,312,314,315,316,319
```

Every witness is in `witnesses.json`. `verified_witnesses.out` has one explicit
`240/240 PASS` line per modulus. The checker recomputes every ordered difference,
rather than trusting the searches' output.

## Constructions and scope

* `singer_structural.py` constructs GF(17^3) by explicit polynomial arithmetic,
  takes trace-zero exponents of a primitive element, and checks that the
  resulting 18-set at 307 has each nonzero residue once as a directed
  difference. It searches unit multipliers and all two-mark deletions at the
  other moduli. This produced the initial 16 moduli 320, 322, 324, 329, 330,
  332, 333, 334, 335, 336, 337, 338, 339, 340, 341, and 342.
* `singer273_structural.py` similarly constructs the 17-mark Singer difference
  set of PG(2,16), checks its 272 native directed differences, and tries all unit
  multipliers and one-mark deletions. It adds 323,325,326,327,328,331.
* A circular cut must also be searched when representatives modulo one integer
  are reused modulo another: wrapping by the old modulus is not a translation
  modulo the new one. `singer_fullcuts.cpp` performs this full search over every
  unit multiplier, every cut, and the deletions. At the then-missing values it
  adds 317 and 321 from the order-17 Singer set. Its order-16 all-cut search had
  no additional hit (8,687,952 tested deletion candidates).
* `bose_fullcuts.cpp` checks the analogous construction from Bose--Chowla sets
  at 255 (16 marks, no deletion) and 288 (17 marks, one deletion). It adds 313
  and 318, and independently finds another solution at 321. The native 255 set
  is checked directly (`240` directed differences, `240` distinct); the 288 set
  is constructed and checked by `bose288_structural.py`.

No-hit sweeps were also run for all Ruzsa primitive-root variants at 272 and
342, all-cut Ruzsa images, a direct two-coordinate Welch--Ruzsa Costas search,
and additional Singer/Bose images. These are finite-family results only, not
general nonexistence arguments.

The parity and mod-4 necessary conditions of Buratti--Stinson (Theorems 3.7
and 3.15 in their 2021 paper) were checked conceptually at k=16: their required
square/sum-of-two-squares choices are feasible throughout these even moduli,
so they supply no band obstruction. No CRT/UNSAT completeness claim is made.

## Reproduction

Run from `.ultramath/smwypcif2/m5/`:

```sh
python3 singer_structural.py > singer_structural.out
python3 singer273_structural.py > singer273_structural.out
g++ -O3 -fopenmp -std=c++17 singer_fullcuts.cpp -o singer_fullcuts
OMP_NUM_THREADS=4 ./singer_fullcuts 307 > singer307_fullcuts.out 2> singer307_fullcuts.err
g++ -O3 -fopenmp -std=c++17 bose_fullcuts.cpp -o bose_fullcuts
OMP_NUM_THREADS=4 ./bose_fullcuts > bose_fullcuts.out 2> bose_fullcuts.err
python3 collect_verify.py > verified_witnesses.out
tail -2 verified_witnesses.out
```

The last command prints exactly:

```text
VERIFIED_MODULI=26/35
MISSING=308,309,310,311,312,314,315,316,319
```

Representative newly found witnesses are:

```text
n=313 A=[0,34,40,51,55,86,96,98,99,118,125,167,175,191,200,205]
n=317 A=[0,24,28,40,59,81,102,107,120,127,154,156,157,165,171,275]
n=318 A=[0,21,48,60,63,70,86,88,117,141,147,152,160,161,193,197]
n=321 A=[0,36,46,47,51,67,74,91,116,124,150,153,159,172,211,225]
```

All others, and their source logs, are listed by `collect_verify.py`.
