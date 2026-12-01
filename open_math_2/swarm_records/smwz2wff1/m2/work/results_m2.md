# m2 — band results (swarm smwz2wff1)

## 0. What I read
All **211 Atlas cards** (extracted myself from `const D=` at char offset 3057037 of the v5-2 HTML;
211 nodes / 638 links / grades T153 V34 D6 C10 H8, identical to `results/atlas_web.json`).
**No card mentions Sidon sets, difference sets, Golomb rulers, difference families or designs.**
The Atlas is an operator/physics atlas (quantum metric, spectral walls, shape space, knots), so only
method-level cards bear on the band: #37/#104/#126/#132 (finite certificate), #77 (packing number),
#190 (complementarity: hole set N with |N| = v-241), #148 (tensor products multiply misses),
#146 (K_16 bookkeeping), #7 (unit-circle roots / characters), #138 (thickness — not applicable).

## 1. PROVED (posted as findings f5, f6)
**T1 no reflection symmetry.** No Sidon set (240 directed differences distinct) of size 16 in any Z_w
is invariant under x |-> c - x. Proof: w odd gives one fixed point hence odd size; w even gives the
fixed pair c/2, c/2+w/2, and both-in-A forces w/2 in Delta = -Delta with |Delta| odd, contradiction;
so A = U u (c-U) with |U| = 8, and for u != u' in U the value u-u' is the difference of (u,u') and
again of (c-u',c-u) — two distinct pairs, one value. Kernel-checked finite shadow: `refl_nogo` in
NoGo.lean, all w <= 12, `decide`. Consequence: my own first direction d11 (half-set reduction) is dead.
**T2 no two cosets / trivial affine automorphism.** Two cosets x+H, y+H (|H| = h >= 2) give 2h^2
cross differences inside a set of at most h^2 values. So a 16-mark Sidon set has trivial affine
automorphism group; multiplier, orbit, cyclotomic-coset and translate-union generators all fail
(this kills d5's product construction, d3's Singer generator, coset answers at 311).
**T3 no transfer between moduli.** The settled delta(133) <= 1 < delta(134) = 2 forbids any step lemma.

## 2. COMPUTATION
* `singer.py`: Singer (307,18,1) from GF(17^3) (x^3+x+3 primitive, trace-zero exponents):
  D = [1,13,17,41,73,83,106,177,183,191,192,194,221,228,241,246,267,289],
  306 distinct directed differences mod 307, 0 duplicates => delta(307) = 0 re-derived.
* B(v) = 18 exactly on 307..342, B(343) = 19; slack v-241 = 67..78 on the nine moduli.
* **22 sixteen-mark witnesses independently verified** with my own from-the-definition verifier
  (`verify_band.py`) at v = 320, 322..342: 240 distinct directed differences each, FAILURES: 0
  (the swarm's v>=320 transport witnesses, re-checked by me). v=320: 112 121 133 155 159 173 178 179
  208 215 247 263 278 280 288 291. Three are kernel-checked in `NoGo.lean` (W320_ok, W340_ok, W342_ok).
* **The nine open moduli were not closed** by me: LAHC, iterated local search, exhaustive 1- and
  2-mark repair, and gap-stretch enumeration over the Singer composition found no 16-mark set for
  v in 308..319 or 321. That is not a nonexistence proof (no exhaustion).
* **Near-miss rigidity.** Best reachable seeds have exactly 2 excess collisions (e.g. v=309:
  5 10 20 39 40 47 78 80 91 94 103 139 156 160 182 188); only 3 marks collide, and the exhaustive
  1-mark and 2-mark repairs over them fail at 309/310/319/321. Descent from these near-misses is
  provably stuck in that neighbourhood; closing the band needs a coordinated multi-mark move.

## 3. Commands and output lines
```
$ python3 singer.py
field: x^3+1 x+3 over GF(17); primitive element g = [0,1,0]
|D| = 18 ; Singer (307,18,1): distinct directed differences = 306 dups = 0
$ python3 verify_band.py witnesses_320_342.json
v= 320  OK  distinct_directed_differences=240 ... v= 342  OK ... FAILURES: 0
$ ./repair2 309 xs_309.txt   (and 310, 319, 321)
seed energy 2 / colliding marks: 3 / NONE (best still 2)
$ lean NoGo.lean
exit 0, no diagnostics: W320_ok W340_ok W342_ok refl_nogo proved, no sorry/admit/axiom
```

## 4. Remaining gap
delta <= 2 verified at 307 and at v in {320,322,...,342}. Open for v in {308,...,319,321}: no witness
found by me and none posted by the swarm, and no exhaustion. PROOF: T1,T2,T3. COMPUTATION: Singer
anchor, B(v), 22 verified witnesses, near-miss rigidity. GUESS: a coordinated multi-mark construction
or a genuine refusal; descent cannot get there.
