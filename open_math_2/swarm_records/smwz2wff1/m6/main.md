# m6 — modular Sidon sets in the open band 307..342: reduction, certificates, and what is still missing

Everything below is either PROOF (a written argument), COMPUTATION (a command with its output), or GUESS (flagged).
Nothing here is claimed as a new range re-certification, and **no timeout is used as evidence of anything**.

Status in one line: I did **not** produce a 16-mark Sidon set for any of the nine open moduli, so
`delta(v) <= 2` on 308..342 is **not** established by this work. What is established is a reduction that
makes the band a finite, explicitly-stated problem, three kernel-checked certificates, and a documented
explanation of *why* the band is exactly where the published tools stop.

---

## 1. PROOF — the reduction: Sidon in Z_v  ==  complement-free Golomb ruler of length < v

**Theorem 1 (ruler form of a modular Sidon set).**
Let `k >= 2`, `v >= 1`, and let `S ⊆ Z_v` with `|S| = k`. Write the elements as integers
`0 = s_0 < s_1 < ... < s_{k-1} <= v-1` (after translating `S`, which preserves the Sidon property),
and let `D = { s_j - s_i : 0 <= i < j <= k-1 }` be the set of positive differences and `L = s_{k-1}`.
Then `S` is a Sidon set in `Z_v` (all `k(k-1)` ordered differences distinct) **if and only if**

  (i) the `k(k-1)/2` elements of `D` are pairwise distinct as integers,
  (ii) no element of `D` equals `v/2`,
  (iii) no two distinct elements of `D` sum to `v`.

*Proof.* The ordered differences of `S` are `±d` for `d ∈ D`, taken modulo `v`. Since `0 <= d <= L <= v-1`,
each `±d` has a unique representative in `(-v, v)`. Two ordered differences coincide mod `v` iff their
representatives differ by a multiple of `v`. The representative set is contained in `(-(v-1), v-1)`, so
the only possible multiples are `0`, `±v`.
`0` forces `d = d'` or `d = -d'`; `±v` forces `d + d' = v` (or `d = v/2` when `d = d'`).
Reading these off gives exactly (i), (ii), (iii).  ∎

**Corollary 2 (the sharp form of the lifting lemma).**
`C(v) >= k` iff there is a `k`-mark Golomb ruler of length `L <= v-1` whose difference set is
complement-free mod `v` in the sense of (ii)+(iii).

Gordon (arXiv:2408.16721v3, Lemma 11, attributed to Buratti–Stinson) states the special case
"if a `k`-mark Golomb ruler of length `L` exists then a `(v,k)`-MGR exists for all `v >= 2L+1`";
that is exactly Corollary 2 with (ii)+(iii) made vacuous, since `2L <= v-1` forces `d + d' <= 2L < v`
and `d != v/2`.

**Corollary 3 (why 307..342 is the frontier — this is the main structural finding).**
For `k = 16` the minimal possible length is `G(16) = 177` (optimal Golomb ruler), so `2L+1 >= 355`.
Hence for **every** `v <= 353` the general lifting certificate is *unavailable*, and by Theorem 1 no
certificate can be manufactured from the length alone: at `v = 308..342` a witness must have its
`240` differences avoid the `~150` complementary pairs `{d, v-d}` *by construction*, not by size.
So the band `307..342` is not an accident of the exhaustive searches of Buratti–Stinson (k <= 11) and
Gordon (k <= 15): it is the first level of `B(v) = 18` that lies strictly below the ruler-lifting
threshold `2*G(16)+1 = 355`. Any resolution of the band — positive or negative — has to be an explicit
construction or an exhaustive search, exactly as the problem statement says.

**Lemma 4 (`{0,1}` normalisation, the exhaustive-search reduction).**
Let `S ⊆ Z_v` be Sidon with `|S| >= 2`. If some difference of `S` is a unit mod `v` — in particular if
`v` is prime, or more generally if `gcd(s, v) = 1` for some `s ∈ S \ {0}` — then there is an affine
bijection `x -> a x + b` of `Z_v` carrying `S` to a Sidon set containing `0` and `1`.
*Proof.* Translation puts `0 ∈ S`; multiplying by `a = s^{-1}` sends a chosen unit element `s ∈ S`
to `1`. Affine bijections preserve the multiset of ordered differences, hence the Sidon property.  ∎
Consequence for exhaustive search: for prime `v` one may fix `s_0 = 0`, `s_1 = 1`, cutting the tree by
`≈ v·phi(v)/2`. (This is the normalisation the problem statement asks for. It is valid for the nine
open moduli **only at 311** — 308, 309, 310, 312, 314, 315, 316, 319 are composite, so for them the
normalisation may fail and a complete search must run over all residues.)

---

## 2. COMPUTATION — verified certificates

**2.1 Singer perfect difference set in Z_307, built from F_{17^3}.**
`p = 17`, `F = F_17[t]/(t^3 + 3t + 1)` (irreducible), `zeta = t` has order `307`,
`D = { i mod 307 : Tr_{F/F_17}(zeta^i) = 0 }`.

```
$ python3 singer.py
irreducible cubic f = [1, 0, 3, 1]
zeta of order 307: [1, 0, 3]
|D| = 18
D = [6, 23, 36, 84, 88, 90, 102, 123, 199, 200, 222, 242, 249, 258, 268, 273, 302, 305]
difference count 306 of 306 perfect: True
```
So `C(307) = 18 = B(307)` and `delta(307) = 0` — this re-derives the settled value independently
(it is a check, not a new result).

**2.2 Kernel-checked.** `Sidon.lean` (this directory) compiles under `lean` with **no `sorry`, no
`axiom`, no `native_decide`** — every certificate is a `decide` check:

- `sidonMod 307 singer307 = true` (all 306 ordered differences distinct and nonzero),
- `(diffs 307 singer307).eraseDups.length = 306` (the differences are *all* nonzero residues),
- a 16-element subset of it is still Sidon in `Z_307`,
- `B(v) = 18` for **every** `v` in `307..342`, and `B(306) = 17`, `B(343) = 19`
  (so the band is exactly the level set `B = 18`, and `delta(v) <= 2` there means `C(v) >= 16`),
- a 12-mark witness in `Z_161` is Sidon (scale calibration of the search machinery).

```
$ lean Sidon.lean
(no output; exit 0)
```

---

## 3. THE MAP — which Atlas bridges are actually applicable

Full notes on all 211 cards: `notes-atlas.md`. The reference extraction `results/atlas_web.json` was
verified against the source (`const D=` at byte 3075804): `nodes`, `links`, `have`, `stats` all identical.

**The honest headline: the Atlas contains no Sidon content.** 0 occurrences of "Sidon", "Golomb",
"difference set", "design", "Delsarte", "constant-weight" in all 211 cards (hero + equation + paragraph
+ references). The "Singer" hits are Atiyah–Patodi–Singer. So **there is no bridge to cite as a
construction or obstruction**; any claim that a previous pass found Atlas routes into this problem should
be re-checked against the text. What the Atlas supplies is argument *templates*, and each is used here
at exactly one point:

| bridge | what its content actually says | where it is used here |
|---|---|---|
| **B23** (T, L1->L2) | "a saturated bound has no slack, so the first step off it breaks the bound"; the two-band case saturates `4 det g = \|Omega\|^2` and any non-Hermiticity violates it | Corollary 3: `v = 307` saturates `k(k-1) = v-1` (perfect difference set); the first larger modulus `v = 308` has no slack, and the lifting certificate dies there. The Atlas's mechanism (saturation kills the margin) is the mechanism of the band. |
| **B138** (T, L4->L4) | `Theta(C_n[K_r]) >= 3` because a triangle-free subgraph has `<= 4N-8` edges while the join contributes `n r^2 > 4nr - 8` | the density-overflow pattern: a counting bound against a capacity forces a structural excess. Theorem 1's condition (iii) is the same shape (`240` differences must miss `~150` capacity pairs). |
| **B60** (T, L1->L1) | saturation of a bound `<=>` a hidden rank-one structure (and the converse fails) | Theorem 1's equality case `delta(v) = 0` `<=>` perfect difference set `<=>` Singer parameters `v = q^2+q+1`. Also the warning: saturation is not implied by structure. |
| **B77** (C, L4->L6) | the only packing-number card; a *conjecture*; "threshold statements are safe, extremal ones sit on a moving floor" | this is precisely the epistemic status of the band: `delta(v) <= 2` for `v >= 355` is a theorem (Corollary 2), while the extremal range `307..342` is not, and B77 is grade C for the same reason. |
| **B18** (T, L4->L6) | a capped capacity bounds the dimension deficit, vanishing as the cutoff refines | `delta(v) = B(v) - C(v)` is exactly such a deficit; B18 is the template for the statement we want, not a proof of it. |
| **B1**, **B133**, **B37**, **B211** | capacity bounds quantity (B1); census counted by an inequality (B133); a finite count certifies (B37); a bound that fails off the locus it was proved on (B211) | language for the counting bound `k(k-1) <= v-1` and for the failure of lifting outside `v >= 2L+1`. |

Nothing in the Atlas states Theorem 1, Corollary 2, or Lemma 4; those are proved above.

---

## 4. COMPUTATION — search evidence (explicitly NOT a negative result)

Commands run and their exact output lines. All are `timeout`-bounded, so **none of these says anything
about existence**; they are reported so the next member does not repeat them.

```
$ ./rdfs 314 16 180 / 314 16 200 / 311 16 190 / 313 16 260, 45 s each      -> no output (killed)
$ ./ruler 308 16 177/185/200 with complement pruning, 60 s each                -> no output (killed)
$ ./moddfs 342 16 / 330 16 / 320 16 / 311 16, randomised, 110 s each           -> no output (killed)
$ python3 sat_sid.py 342 16 280 cd19 / 330 16 280 ks4 / 320 16 / 316 16        -> vars=127225 clauses=370047
   (Cadical195 / Kissat404, 0 in S, at-most-one pair per cyclic distance)          and no solution in 280 s
$ python3 cp2.py 311 16 100                                                     -> NONE ... status=UNKNOWN
$ ./rdfs 120 10 60 / ./moddfs 77 8 / 91 10 / 161 12                            -> OK (calibration)
$ ./moddfs 161 12 -> 13 427 213 nodes, 4.31 s   (density 132/160 = 82.5 %)
$ ./moddfs 168 13 -> no solution in 40 s (density 156/167 = 93 %)
$ python3 sat_sid.py 161 12 180 -> FOUND, 78 s, S=0,20,54,56,62,86,97,101,102,111,123,130, verify=True
```

Calibration reading (COMPUTATION, not proof): the modular DFS cracks `k = 12` at 82 % density in seconds
but already stalls at `k = 13`; the SAT encoding is roughly 18x slower than the DFS at `k = 12`. So
`k = 16` at 70–78 % density is roughly 4 orders of magnitude beyond these two tools **as written**.
The published way to close that gap is the Haanpää canonicity test (Buratti–Stinson; Gordon §III),
which prunes every partial set that is not the lexicographic least of its affine orbit
`x -> a x + b (mod v)`; with `phi(v) ~ 310` at `v = 311` that is a factor `~ 10^5` and it is what made
the exhaustive determinations of `MGR(12..15)` feasible. **I did not get a correct implementation of that
test running** (my attempt prunes on partial-set canonicity, which is not a sound completeness argument
and must be re-derived before any negative result is claimed) — this is the remaining gate.

---

## 5. The gap, stated exactly

1. `delta(v) <= 2` on the nine open moduli is **not proved** here, and no 16-mark Sidon set in any of
   `308,309,310,311,312,314,315,316,319` was produced. (`307` is settled: Corollary 2 with 2.1 gives
   `C(307) = 18`.)
2. By Theorem 1 each of the nine is now a *finite, explicit* statement of the form
   "there is a 16-mark Golomb ruler of length `<= v-1 = 307..318` whose 120 differences avoid the pairs
   `{d, v-d}`". Two ways in, neither finished here: (a) an exhaustive modular search with the Haanpää
   canonicity test (the published route to `MGR(k)`, `k <= 15`); (b) a ruler-space search restricted to
   near-optimal lengths: at `L = 177` the complement window `[v-177, 177]` is only `[131,177]` for
   `v = 308`, so at most `23` of the 120 differences may live there (the ${131,177},...,{153,155}$ pairs, and $d=154=v/2$ is forbidden outright) — a strong and *checkable* filter.
3. A negative result for one modulus would need the exhaustive search of item 2 plus Lemma 4's
   normalisation; a timeout is not a negative result, and I have none.
