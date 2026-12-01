# m1 / d18 — results

Everything below is either PROOF, COMPUTATION (with the command and its output line) or GUESS, and
labelled. Nothing here is claimed to close the band: the 16-mark question is still open at all nine
moduli by my work.

## 0. What is settled and verified here

| item | status |
|---|---|
| Atlas extraction exact (211 nodes / 638 links / grades 153-34-6-10-8) | COMPUTATION, equals results/atlas_web.json |
| All 211 cards read and annotated | NOTES-atlas.md |
| Composition lemma `{a+mb}` is FALSE | PROOF + COMPUTATION (finding f2) |
| Divisor lifting cannot reach the band (max proper divisor <= 158, B(158)=13) | COMPUTATION |
| MGR(16) is published only for v >= 355 (Buratti-Stinson Lemma 11 with L(16)=177) | SOURCE (Gordon v3, §III) |
| No 16-mark set in any quadratic or sampled cubic image family, nine moduli | COMPUTATION, exhaustive over the family |
| C(311) >= 15, C(319) >= 15 — hence delta(311), delta(319) <= 3 | COMPUTATION + LEAN KERNEL CHECK |
| 16 marks in Z_v, v = 308..319 | **OPEN** (my searches did not close it) |

## 1. Atlas: read, and what it actually gives

Extraction (verified byte-exactly against results/atlas_web.json):

```
$ python3 (find 'const D=' at 3075804 of 3182434 bytes; html.unescape; json.loads)
keys ['nodes','links','have','stats']; n nodes 211 n links 638
stats {"bridges":211,"internal":37,"crossing":174,"links":638,"joins":53,
       "grades":{"T":153,"V":34,"D":6,"C":10,"H":8}}
nodes equal: True   links equal: True   stats equal: True   have equal: True
link verbs: builds on 190, pairs with 146, feeds 109, same form as 97, contrasts 50,
            extends 19, sharpens 18, cites 7, sharpened by 1, contrasted with 1
```

Keyword hunt over the full text of all 211 cards (hero + equation + say + how-to-cross + closed):

```
sidon 0 | golomb 0 | code 0 | f2 0 | subgroup 0 | combinatoric 0 | laminar 0 |
constant-weight 0 | delsarte 0 | lp 0 | copositive 0 | association 0
packing 1 [B77] | projective 1 [B118] | cyclic 1 [B167] | modular 1 [B106] |
singer 1 [B163] | distinct 5 [16,42,132,146,194] | difference 10 | row count 28 |
grad-C cards: B4 B21 B49 B53 B58 B62 B76 B77 B93 B125
```

**No card in the Atlas states anything about Sidon sets, Golomb rulers, difference sets, finite
fields or codes.** The preceding pass's premise that the Atlas is a source of applicable *theorems*
for this problem is not supported by the artifact. What is applicable is *form*, and only this:

- **B138** (T, L4→L4) "Join edges force thickness three": proves a density obstruction,
  `|E(H)| <= 4N-8` for a triangle-free subgraph of a biplanar graph, and concludes theta(C_n[K_r]) >= 3.
  This is the same method as the Sidon counting bound k(k-1) <= v-1: a counting inequality that
  forbids a structure. It supplies no Sidon content but it is the only card whose *argument type* is
  the one used here.
- **B146** (T, L4→L5) "The permutation coboundary constant of the complete complex is k/3": an
  extremal combinatorial constant *attained exactly at* the Chapman-Lubotzky lower bound, with a
  4-vertex Sym(3) seed replicated. The exact-attainment-at-a-counting-bound pattern is the
  Singer/perfect-difference-set pattern; again form, not content.
- **B95** (T, L4→L5) "The threshold profile reads the cycle type": counts resolvable directions
  `C(eps) = sum_j #{k : sin^2(pi k/L_j) >= eps}` from a cyclic Gram spectrum; the closest thing in
  the Atlas to counting distinct differences on a cycle.
- **B103** (T, L4→L2) Newton's identities turning power sums into a multiset: the inversion that
  reads a difference-multiplicity sequence.
- **B92/B128** (integer winding survives; a nonzero winding needs `delta >= 16/d^2`): the
  "integer record implies a quantitative floor" pattern.
- **B56/B76** (codimension counting decides an intersection before any model; a counting bound
  fails at n=5): counting settles existence questions, and counting bounds are not existence proofs.
- **B117** (`d_H/2 <= L^2/n <= pi^2 d_H/8`, equality iff only fixed points and swaps): a two-sided
  count with an exact equality case, the shape of `delta(v)=0 <=> perfect difference set`.

Every other card has no bearing (see NOTES-atlas.md for the per-card verdict, all 211).

## 2. The composition lemma is false (PROOF + COMPUTATION)

A = {0,1,3} is Sidon in Z_8, B = {0,1} is Sidon in Z_3, but {a + 8b} = {0,1,3,8,9,11} in Z_24 is
not Sidon:

```
$ python3 ... diffs over Z_24
collisions: {8: [(8,0),(9,1),(11,3)], 16: [(0,8),(1,9),(3,11)], 23: [(0,1),(8,9)], ...}
so product NOT Sidon: True                      (from .scratch, C-independent code)
integer product {0,1,4,6}+13*{0,1,4,6}: every block-internal difference repeated 4 times
```

Cause: `a - a' = 0 mod m` is realised by *every* diagonal pair `(a,a)`, so Sidon-ness in the factor
does not pin pairs with `a = a'`. Every `{a + m b}` construction — coprime or not, one step or many,
modular or integer — is therefore invalid. This refutes d5's route and the "(v,k,0,t)"-style product
tricks wholesale; f2 on the board.

## 3. Where the literature actually stops (SOURCE)

From Gordon, arXiv:2408.16721v3, §III (read from the arXiv HTML):

- Lemma 11 (Buratti-Stinson): a Golomb ruler of order k and length L gives a (v,k)-MGR for all
  `v >= 2L+1`. With L(16) = 177 this gives MGR(16) only for **v >= 355**.
- `MGR(12) = {133} u {156} u {158,159} u {v >= 161}`
- `MGR(13) = {168} u {183} u {v >= 193}`
- `MGR(14) = {183} u {v >= 225}`
- `MGR(15) = {255} u {v >= 267}`

So every band modulus already carries 14 and 15 marks (all are >= 267), and only 16 is missing.
The empirical "all v" threshold for k=15 is density 210/266 = 0.789; the band sits at
240/307..240/318 = 0.782..0.755, just below it. Nothing published reaches 241 <= v <= 354 for k=16.

Divisor lifting is provably useless here: the largest proper divisor of each band modulus is at most
158 and B(157) = B(158) = 13 < 16.

```
$ python3
band B(v) = 18 for every v in 307..342
v=308 largest proper divisor=154 B(m)=12 ; v=314 -> 157, B=13 ; v=319 -> 29, B=5 ; ...
```

## 4. My own killed direction: polynomial ansatz families (COMPUTATION, complete over the family)

```
$ .scratch/poly v 16 300000   (C, exhaustive quadratic family + 300k random cubics)
quadratic family v=308 k=16 exhausted, hits=0 ; cubic sample 300000 done, total hits=0
... same for 309 310 311 312 314 315 316 319 (all hits=0)
```

So *no* 16-mark Sidon set in any band modulus is the image of `{0,...,15}` under a quadratic
polynomial mod v, and 300000 random cubic images per modulus give none either. That is a complete
negative about the family, not about the moduli; the Erdos-Turan justification (the integer set
`{2ui + i^2}` is Sidon) does not survive reduction into a group this small.

## 5. Witnesses I did produce (COMPUTATION + LEAN KERNEL CHECK)

A 15-mark cyclic Sidon set in each of Z_311 and Z_319, found by tabu search and verified twice:
once by a Python checker sharing no code with the search, once by the Lean 4 kernel.

```
v=311 marks [18,28,57,65,76,77,80,107,174,179,195,239,252,305,307]
   directed differences: 210; distinct: 210; Sidon: True; all nonzero: True -> delta(311) <= 3
v=319 marks [29,37,84,86,87,107,123,153,163,182,191,197,204,215,303]
   directed differences: 210; distinct: 210; Sidon: True; all nonzero: True -> delta(319) <= 3
```

`SidonCert.lean` (Mathlib, **zero sorry/admit/axiom**) contains

* `sidon_counting : A.card * A.card - A.card <= v - 1` for a Sidon `A : Finset (ZMod v)` — the
  counting bound, proved from injectivity of `(a,b) |-> a - b` on `A.offDiag` into `univ.erase 0`;
* `W311_sidon`, `W319_sidon` : the 210 directed differences of each witness list are `Nodup`,
  closed by `decide` over `Nat`.

```
$ lean SidonCert.lean     (exit 0, no messages)
$ grep -c sorry SidonCert.lean -> 0
```

This is a certified floor of `delta <= 3` at two moduli, not the required `delta <= 2`: it makes no
claim about 16 marks.

## 6. How rare is a 16-mark set? (COMPUTATION)

Take a uniformly random k-subset A of Z_v and count colliding ordered-difference pairs,
`X = #{{p,q} : delta(p) = delta(q)}` over the k(k-1) slots. Two slots sharing one index collide
only in the "reversed" configuration `a_i - a_j = a_j - a_i'`, with probability exactly `1/(v-2)`;
two slots with four distinct indices collide with probability `(v-1)/(v(v-2))`. Hence

```
E[X] = C(k,2)(k-2)(k-3)/2 * (v-1)/(v(v-2)) + C(k,2)(k-2)/2 * 1/(v-2)
```

and numerically

```
v=311 k=16: E[X] = 75.889,  log10 C(v,k) = 26.39 ->  log10(expected #Sidon) ~ -6.6
v=311 k=15: E[X] = 57.257,  log10 C(v,k) = 25.13 ->  log10(expected #Sidon) ~ +0.3
v=306 k=15: E[X] = 58.196  -> -0.3   (MGR(15) at 306 exists)
v=267 k=15: E[X] = 66.731  -> -4.9   (MGR(15) at 267 exists)
v=255 k=15: E[X] = 69.884  -> -6.6   (MGR(15) at 255 exists)
v=200 k=12: E[X] = 33.2    -> +4.4   (exists, my search found one in 27 tabu steps)
```

Read as a calibration and not as a theorem: known-existing cases sit at predicted counts between
10^{-6.6} and 10^{+4.4}, and the band's k=16 predictions (10^{-6.6} at v=311) are at the low end of
that existing range. So 16 marks in the band is *plausible*, of the same order of rarity as
MGR(15) at v=255 which is known to exist — but this is a heuristic (GUESS) about difficulty, not
an existence or nonexistence statement. It does explain the swarm-wide experience: the object is
rare enough that random restarts, annealing and union bounds cannot reach it, and rare enough that
a failure of any search is no evidence at all.

## 7. The remaining gap, stated exactly

Required: an explicit 16-mark subset of Z_v with 240 distinct directed differences, for each of
v = 308, 309, 310, 311, 312, 314, 315, 316, 319 — or a complete proof that a given modulus refuses.
My searches (simulated annealing with 10^6-10^7 relocations, then exhaustive two-mark repair, then
tabu with the full single-mark neighbourhood) reached excess-collision counts 8-10 at v = 314..319
and 2 at v = 306 with k = 15 (where a 15-mark set does exist, so even that case did not close).
**No timeout is offered as a negative result**: at none of the nine moduli do I claim nonexistence.

What I contribute to the swarm: the composition no-go (f2), the published ceiling for the band
(§3), the Atlas verdict that no card supplies a theorem here (§1), the death of the polynomial
families (§4), a certified `delta <= 3` floor at two moduli (§5), and the rarity calibration (§6)
which says the surviving routes must be algebraic or exhaustive, not statistical.
