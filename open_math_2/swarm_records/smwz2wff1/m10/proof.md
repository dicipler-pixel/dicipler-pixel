# m10 — Atlas audit, structure theory, and verified transport results for the open band

Swarm smwz2wff1. Direction d7 (analytic/structure: deficiency set, exact decompositions).
Everything below is either PROOF, COMPUTATION (exact, reproducible with the named script) or GUESS,
marked as such. No timeout is reported as a negative result.

## 0. Status in one paragraph

The band claim `delta(v) <= 2` for `307 <= v <= 342` is equivalent to `C(v) >= 16`, because
`B(v) = 18` there (`18*17 = 306 <= v-1`, `19*18 = 342 > v-1`; Lean: `B_eq_18`). I did **not** find
16-mark witnesses for the nine moduli 308,309,310,311,312,314,315,316,319 and I did **not** prove
nonexistence; that gap is stated in section 7. What is delivered: an exact structural decomposition
that reduces the even moduli to two smaller Sidon problems (§3), a deficiency/Parseval identity (§4),
two verified negative results that kill routes currently on the board (§5), verified witnesses for 17
of the 36 band moduli (§6), a kernel-checked Lean file (§6c), and the full 211-card Atlas audit (§2).

## 1. Verified extraction of the Atlas web (COMPUTATION)

`attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html`, 3182434 bytes.
`const D=` found at byte **3057037**; the escaped blob ends at the `&lt;/script&gt;` marker;
`html.unescape` + `json.JSONDecoder().raw_decode` consumes **50498** characters and yields
`nodes` 211, `links` 638, `have` 211, `stats = {bridges:211, internal:37, crossing:174, links:638,
joins:53, grades:{T:153,V:34,D:6,C:10,H:8}}`.
`results/atlas_web.json` compared field by field: `nodes`, `links`, `have`, `stats` **all identical**.
So the reference extraction is trustworthy; I used it as a cross-check, never as the source.

Each card's full text (hero, display equation, prose) was parsed out of the `<article class="card"
id="Bk">` blocks: 141392 bytes, all **211** cards read (`work/notes_211.md` has one row per card:
number, route, grade, hero, verdict).

## 2. Applicability map (what the Atlas actually says about our problem)

Keyword hunt over the full text of all 211 cards (case-insensitive):
`Sidon 0, Golomb 0, "difference set" 0, Singer 0, cyclic 0, subgroup 0, "association scheme" 0,
Delsarte 0, "constant weight" 0, code 0, "tree metric" 0, "rank kernel" 0, combinator* 0,
copositive 0, laminar 0`; `packing 1 (B77)`, `projective 1 (B118)`, `finite field 1 (B189)`,
`coboundary 1 (B146)`.

**Finding.** The Atlas has no bridge on finite fields, difference sets, cyclic groups or designs.
`B118`'s "projective" is a Veronese family in complex projective space; `B189`'s "finite field" is a
reaction-diffusion phrase; `B77`'s "packing" is the kissing number. Any proposal that cites an "Atlas
Singer/Golomb/difference-set bridge" is citing something that is not in the Atlas. What is applicable
is structural, and these are the bridges that carry it:

| bridge | grade/route | what it actually asserts | bearing on our problem |
|---|---|---|---|
| B16 | T, L1->L4 | two directions are distinct at threshold eps iff `sin^2 theta >= eps`; depth `Lambda_delta = 2 log(1/sin delta)` | the counting bound `k(k-1) <= v-1` is a **threshold** count, and its depth cost is logarithmic in the resolution; it is not an extremal statement |
| B77 | C, L4->L6 | at eps = 3/4 the census count becomes a kissing number: "threshold statements are safe; extremal ones sit on a moving floor" | the Atlas's own separation of `B(v)` (threshold, safe) from `C(v)` (extremal, hard). This is the closest the Atlas comes to our difficulty, and it says the difficulty is real |
| B133 | T, L1->L4 | `N_eps(A) <= ||B||_F^2/(eps(1-eps))`: a count bounded by a floor divided by a per-slot cost | the prototype of `k(k-1) <= v-1`: 240 differences into 307 slots |
| B117 | T, L1->L4 | `d_H/2 <= L^2/n <= (pi^2/8) d_H`, upper equality **iff** only fixed points and swaps | the equality case of a counting bound forces structure. Exactly our situation: equality `k(k-1) = v-1` forces a perfect difference set, hence `v = q^2+q+1` |
| B60 | T, L1->L1 | saturation of a bound diagnoses a hidden rank-one structure; the converse fails | attainment of `k(k-1) = v-1` diagnoses arithmetic (Singer/prime power), not a mark count |
| B104 | T, L5->L0 | silence certified by `q` moments, `BD^jC = 0` for `j < q`, and the finite bound is sharp | the certificate format: `k(k-1)` difference checks none fewer; `k(k-1)-1` checks can miss a collision |
| B132 | T, L0->L1 | identifiability dichotomy: either the probe set certifies the functional, or an invisible perturbation exists, with a certificate either way | what a legitimate negative result must contain: a coverage certificate, not a failed search |
| B161 | T, L5->L0 | a hidden difference shows in `dT^2-1` derivatives; the check is finite | certificates are finite objects |
| B128 | T, L5->L5 | defect/guard budget `delta + g^2 <= 4`, plus an amplitude floor: an integer record needs a minimum defect | nearest analogue of the deficiency `v-1-k(k-1)` as a budget; different objects (commutators of unitaries) |
| B103 | T, L4->L2 | Newton's identities turn power sums into a cubic | the moment machinery used in second-moment obstructions |
| B95 | T, L4->L5 | threshold profile of a cycle's Gram spectrum is `2 sin^2(pi k/L)`, fixed by cycle type | cycle/multiplicity bookkeeping, as in difference-multiset counts |
| B18 | T, L4->L6 | capped capacity forces full dimension, `n-d <= log C_0/log(1/a)` | capacity-to-count inequality of the same shape |
| B138 | T, L4->L4 | triangle-free subgraph of a two-plane drawing has `<= 4N-8` edges; `nr^2 > 4nr-8` excludes biplanarity | "too many objects for the slots", in another category |
| B146 | T, L4->L5 | permutation coboundary constant of the complete complex is `k/3` | coboundary expansion, not a difference-set statement |

Bridges the previous pass missed (they are not in the keyword neighbourhood and are not x-references
of anything about counting): **B133** (the counting bound from a Frobenius norm), **B117** (equality
characterisation as a structural forcing), **B104 + B132** (the certificate/identifiability pair that
tells you what a complete negative must look like), **B77** (the threshold/extremal separation).
GUESS-level, stated as such: none of these transports a number; they transport method. No bridge in
this Atlas can certify a value of `C(v)`.

## 3. PROOF: exact reduction of the even moduli (validated by brute force)

**Theorem 1.** Let `v = 2m`, `S subset Z_{2m}`, `A = {s/2 : s in S, s even}`, `B = {(s-1)/2 : s in S,
s odd}`, both viewed in `Z_m`, and let `diff(X) = {x - x' mod m : x != x' in X}`, `A - B = {a-b mod m}`.
Then `S` is a modular Sidon set in `Z_{2m}` (all `|S|(|S|-1)` directed differences distinct) iff
(i) `A` and `B` are Sidon in `Z_m`;
(ii) `diff(A) cap diff(B) = empty`;
(iii) `(a,b) |-> a-b` is injective on `A x B`;
(iv) `((A-B)-1) cap (-(A-B)) = empty`.

*Proof.* Within class 0 the differences are `2(a-a')`; within class 1 they are `2(b-b')`; both are
even residues, and `2c = 2c'` in `Z_{2m}` iff `c = c'` in `Z_m`. Distinctness and nonvanishing of the
even differences is therefore exactly (i) plus the disjointness (ii). Cross differences are
`2a - (2b+1) = 2(a-b-1)+1` and `(2b+1) - 2a = 2(b-a)+1`, odd residues, and odd never equals even.
Writing an odd residue as `2c+1`, the cross differences are `c = a-b-1` and `c = b-a = -(a-b)`;
they are distinct iff (iii) (the `a-b` are pairwise distinct) and (iv) (the two families are
disjoint). Nonvanishing is automatic for odd residues. Hence the equivalence. QED

*Corollary (the parity constraints are not an add-on).* With `e=|A|, o=|B|`: (i)+(ii) give
`e(e-1)+o(o-1) <= m-1`; (iii)+(iv) give `2eo <= m`. These are exactly the inequalities quoted as
"parity for even v" in the problem statement: they are two of the four defining conditions of an
exact bijection, not merely necessary conditions.

*Computational validation of Theorem 1 (COMPUTATION).* For `v = 14` and `v = 16` all 4-mark Sidon
sets were enumerated by brute force (28 and 192 of them) and every one satisfies (i)-(iv); no
4-mark Sidon set exists at `v = 8,10,12`, consistent with the count `2eo <= m`.
Consequence at `v = 308` (`m = 154`): 18 marks forces `(e,o) = (7,11)` (from `2eo <= 154` with
`e+o = 18`: only `eo = 77` fits), and then `2eo = 154 = m` means the odd differences saturate all 154
odd residues exactly once while the even ones use 152 of 153. An 18-mark set at 308 would therefore
be an almost perfect object; this is why the deficiency structure at 308 is rigid (see §4).
Whether 16 or 18 marks exist at 308 is NOT decided here.

## 4. PROOF: deficiency set and Parseval

**Theorem 2.** Let `S subset Z_v` be Sidon with `k = |S|`, `D` its set of directed differences,
`N = Z_v \ ({0} cup D)`, so `|N| = v-1-k(k-1)`. Then (a) `N` is closed under negation; (b) for every
nontrivial additive character `chi`, `sum_{n in N} chi(n) = k-1-|sum_{s in S} chi(s)|^2`, hence
`sum_{n in N} chi(n) <= k-1`; (c) summing (b) over all nontrivial `chi` recovers `|N| = v-1-k(k-1)`.

*Proof.* `|sum_S chi|^2 = sum_{s,s'} chi(s-s') = k + sum_{d in D} chi(d)`, since `S` Sidon means each
nonzero difference occurs for at most one ordered pair. For nontrivial `chi`, `sum_{d != 0} chi(d) =
-1`, and `Z_v^* = D ⊔ N`, so `sum_{d in D} chi(d) = -1 - sum_{n in N} chi(n)`. Rearranged, (b).
(a) `d in D` iff `-d in D` by the symmetry of directed differences. For (c): the left side sums to
`v k - k^2` (Parseval, since `sum_{chi} |sum_S chi|^2 = v|S|`), the right side to `(v-1)(k-1) + |N|`
because `sum_{chi != 1} chi(n) = -1` for `n != 0`; both give `|N| = v-1-k(k-1)`. QED

*Computation (COMPUTATION).* For every verified witness of §6 the deficiency set was computed and the
one-sided bound `max_{chi != 1} sum_{n in N} chi(n) <= k-1 = 15` checked numerically; it is satisfied,
and it is **attained** (value 15.0000) at `v = 326, 332, 342`, i.e. those witnesses have a vanishing
Fourier coefficient — a genuinely extremal deficiency configuration. Script: `work/consolidate.py`.
The bound is one-sided; I have no lower bound and no case in which it excludes a `(v,k)`.

## 5. Two verified negatives (COMPUTATION, complete, not timeouts)

**5a. The q=17 Singer perfect difference set does not transport into the band at all.**
`D = [53,96,97,114,123,154,160,162,174,190,195,242,245,249,264,274,287,298]` was constructed from
`GF(17^3)` (`Tr(alpha^i) = 0`, alpha primitive; `work/gf.py`) and verified: `|D| = 18` and the 306
directed differences are exactly `Z_307 \ {0}` — a perfect difference set, so `C(307) = 18` and
`delta(307) = 0` (this is the one settled band value).
An 18- or 16-mark set carried from `[0,306]` into `Z_v`, `v >= 308`, is Sidon iff no two of the 153
positive differences sum to `v` (reflection). Complete check over **all 306 multipliers**
`u in (Z/307)^*`, **all 36 moduli** `308..342`, and **all subsets of size 18, 17 and 16**: no
candidate is Sidon. So neither the choice of multiplier nor deleting two marks rescues the transport
(`work/mult.py`, `work/subset.py`). This kills the "Singer-17 integer lift" route outright; in
particular it is not a matter of a better search.

**5b. The product lemma is false.** "A Sidon in `Z_m`, B Sidon in `Z_n` implies `{a+m b}` Sidon in
`Z_{mn}`" is used on the board. Counterexample: `A = {0,1}` (Sidon in `Z_3`), `B =
[2,8,11,25,29,60,73,75,85]` (verified 9-mark Sidon set in `Z_103`). Then `{a+3b}` in `Z_309` has 306
directed differences but only **218** distinct: the value 308 occurs 9 times, because the within-`A`
difference 1 repeats once for every `b`. The correct composition needs `diff(A)` and `diff(B)`
disjoint (which Theorem 1 makes explicit for `m=2`). Script: `work/compose.py`.

## 6. Verified positives

**(a) Singer q=16 lift (COMPUTATION).** The perfect difference set
`[11,22,43,44,71,79,86,88,91,117,142,158,172,176,182,195,234]` in `Z_273` (17 marks, 272 directed
differences `= Z_273\{0}`, verified; constructed from `GF(16^3)`, `work/gf16.py`) transports to
16-mark Sidon sets in `Z_v` for **17 of the 36 band moduli**: 323, 325, 326, 327, 328, 329, 331, 332,
333, 334, 335, 337, 338, 339, 340, 341, 342. Each has 240 distinct directed differences (exact
check). It fails for 308-322, 324, 330, 336 — exactly the range that contains the nine open moduli,
and the failure is again the reflection pairing. Witnesses: `work/certificates.json`.
So `C(v) >= 16` and `delta(v) <= 2` are **established** for those 17 moduli plus 307.

**(b) A complete certificate format.** For each witness, `S` (16 residues) plus the 240 directed
differences; the check `len(set(differences)) == 240` is the whole verification, no search and no
search-completeness claim needed. Sizes: `16*15 = 240`, matching `B(v) = 18 => C(v) >= 16`.

**(c) Lean 4, kernel-checked, zero sorry / zero axiom / no native_decide (`work/BandCert.lean`).**
`lean BandCert.lean` succeeds in 2m39s and proves:
`B_eq_18 : 307 <= v -> v <= 342 -> 18*17 <= v-1 ∧ ¬ (19*18 <= v-1)` (by `omega`);
`sidon_307` (18 marks, 306 directed differences `Nodup`), `sidon_323`, `sidon_325`, `sidon_326`,
`sidon_342` (16 marks, 240 directed differences `Nodup`), each closed by `decide`, i.e. kernel
reduction. `diffs v S` is the list of `(a-b) mod v` over ordered pairs `a != b`, so `Nodup` of that
list of length `k(k-1)` **is** the modular Sidon property (a duplicate is exactly a forbidden pair of
equal differences). The Lean file is a complete formal proof of those five finite statements.

## 7. The remaining gap, stated exactly

* **Not proved:** existence of a 16-mark Sidon set in `Z_v` for the nine moduli 308, 309, 310, 311,
  312, 314, 315, 316, 319 (and for 313, 317, 318, 320-322, 324, 330, 336 — the other moduli in the
  bad range), and therefore `delta(v) <= 2` for those `v`.
* **Not proved:** nonexistence for any of them. In particular I make **no** claim from the failed
  searches: simulated annealing on 16-subsets, numpy min-conflicts, a mark-based CP-SAT model
  (95k booleans, 8 workers, 180 s per modulus), a parity-reduced CP-SAT model over `(A,B)`, and
  repair from the q=16 lift all failed on 308, 309, 310, 311, 312, 314, 319. A timeout is not a
  negative result, and this is a report of failure to construct, not of impossibility.
* What would close it: either sixteen-mark witnesses for the nine moduli (a certificate of the
  format in §6b, one `decide` line each) or a coverage certificate in the sense of B132: a
  normalization (translate to force `0 in S`, multiply by a unit to force one difference to 1) plus a
  complete enumeration of the normalized classes. Theorem 1 is the right shape of such a
  normalization for the even moduli (it splits `Z_{2m}` into two `Z_m` problems of half the size),
  and the sharp deficiency at `v = 308` (`2eo = m`, one free even residue) is where a counting
  obstruction, if any, would have to live.

## 8. Commands and outputs

```
python3 work/gf.py            -> |D| = 18 ; 306 directed differences distinct ; covers 1..306: True
python3 work/gf16.py          -> |D| = 17 ; perfect difference set mod 273: True
python3 work/mult.py          -> for v=308..342 and all 306 units: 0 successful images
python3 work/subset.py        -> for v=308..342: 18: None 17: None 16: None   (all units, all deletions)
python3 work/lift273.py       -> k=16 for v in {323,325,...,342}; k=0 for 308..322,324,330,336
python3 work/consolidate.py   -> B(v)=18 for 307..342; 18 band moduli certified; deficiency table
python3 work/compose.py       -> {a+3b} in Z_309: 306 differences, 218 distinct  (lemma false)
python3 cpsat2.py 308:16:180 311:16:180 314:16:180 319:16:180 -> all UNKNOWN (timeouts)
lean work/BandCert.lean       -> exit 0, 2m39s, 6 theorems, no sorry/axiom/native_decide
```

Files: `work/notes_211.md` (all 211 cards), `work/certificates.json` (witnesses),
`work/BandCert.lean` (kernel certificates), `work/{gf,gf16,mult,subset,lift273,consolidate,compose,
cpsat2,parity,split2,repair,hunt3,hunt4}.py` (all computations).
