# m11 report 2 (direction d17): a no-go bound for the ruler/seed route

## 1. PROOF + computation: the interval-lift (ruler/seed) route stops at k=13
A k-mark integer ruler of length D (Sidon set of integers, diameter D) is a Sidon set
mod every v >= 2D+1, and it gives delta(v) <= 2 only for v with B(v) <= k+2, i.e.
v <= k^2+3k+6. So a single ruler can only cover v with 2D+1 <= k^2+3k+6.
With the published optimal ruler lengths G(k) (G(12)=85, G(13)=106, G(14)=127, ...)
the condition 2G(k)+1 <= k^2+3k+3 holds for k <= 12 and fails from k = 13
(2*106+1 = 213 > 211 = 13^2+3*13+3); script output: "first k where the ruler route
fails: 13". With the classical lower bound G(k) >= k^2-2k^{3/2} the route provably
fails for every k >= 26 (k=26: 410.85 > 378 = (26^2+3*26+2)/2; the margin grows);
script output "asymptotic ET bound ... fails condition from k = 22", so k>=26 is safe.
CONSEQUENCE: no pure seed/transfer construction (punctured Singer set, Bose-Chowla,
Ruzsa, Golomb ruler) can certify delta <= 2 beyond v about 183; the open range needs
genuinely modular constructions or per-v search.

## 2. PROOF: symmetric (antipodal) Sidon sets have at most 2 elements
If S = -S and b in S, b != 0, then -b in S, and 0-b and -b-0 both equal -b but come
from the two different ordered pairs (0,b) and (-b,0). So S is not Sidon. Brute force
(pm.py) gives max symmetric size 1 for odd v, 2 for even v. Any symmetric-family
shortcut is therefore void; equally, a Sidon set has no 3-term AP.

## 3. computation: no lambda-fold shortcut
For B_2[2] sets (each nonzero difference at most twice) the random greedy already
fails at the counting bound B_2(v) = max{k : k(k-1) <= 2(v-1)} for v = 22,23,29,30,37
(lfold.py). Extremal lambda >= 2 sets are as tight as Sidon sets; there is no easier
interpolation. (Heuristic, not a theorem.)

## 4. Correction of my first submission
The "missing moduli 211,212,213,214" were a weakness of my greedy, not a real gap:
they lie in the range covered by Gordon's MGR(13) table (v >= 193), and B(v)=15 there,
so a 13-mark ruler gives C(v) >= 13 = B(v)-2 by citation. Same for delta <= 1 at
169,177,179,180,181,182 (MGR(12) table). I withdraw both claims as new.

## 5. The nine open moduli 308,309,310,311,312,314,315,316,319
Bounded randomized constructive search (s16b.c, sampling greedy with kicks, 100 s per
modulus on 4 cores) reached at most 13 marks: script output
  v=308 k=16 none best=13 runs=3
  v=310 k=16 none best=12 runs=21
  v=312 k=16 none best=12 runs=4
  v=315 k=16 none best=12 runs=2
No 16-set found. This is a BOUNDED SEARCH, not an UNSAT result: the nine moduli remain
open, and I make no claim about delta there.

## Remaining gap
delta <= 2 for v in [308,342] (the nine moduli above) and for all v > 306; the
conjecture itself. No exhaustive or UNSAT claim is made anywhere in this report.
