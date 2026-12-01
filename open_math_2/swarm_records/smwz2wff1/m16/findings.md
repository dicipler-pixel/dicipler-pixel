# Modular Golomb rulers in the band 307..342: derivation, verified data, gap

All statements below are one of PROOF, COMPUTATION (command + output shown),
CITATION (source named) or GUESS (labelled). No timeout is used as evidence.

## 1. The exact form of the condition (PROOF)

Write `S ⊂ Z_v` for a k-mark modular Golomb ruler (MGR): the k(k−1) directed
differences `a - b` (a ≠ b in S) are pairwise distinct.

**Lemma 1 (ruler form).** Let `A = {x_0 < x_1 < … < x_{k-1}} ⊂ [0,L]` be an
integer Golomb ruler (its C(k,2) positive differences are distinct) and let
`P = {x_j − x_i : j > i}` be that set of positive differences. Then `A mod v`
is a (v,k)-MGR for **every** `v` with `L < v` such that `v ∉ P + P`, where
`P + P = {p + q : p, q ∈ P}`.

*Proof.* The directed differences of `A` lie in `[-L, L]` and, being ± of the
distinct positive differences, are distinct as integers. Two of them, `d ≠ d'`,
satisfy `d ≡ d' (mod v)` iff `d − d' = ±v` (the alternatives `0, ±2v, …` are
excluded because `|d − d'| ≤ 2L ≤ 2(v−1)` and `d ≠ d'`). Same-sign pairs have
`|d − d'| ≤ L − 1 < v`; opposite-sign pairs have `d − d' = p + q` or `−(p+q)`.
Hence a collision exists iff `v ∈ P + P`. ∎

This is the sharp form of Gordon's *Lemma 11* ([arXiv:2408.16721v3]("Suppose there is a Golomb
ruler of order k and length L. Then there is a (v,k)-MGR for all v ≥ 2L+1")), which is the
special case in which `max(P+P) = 2L < v` makes the condition automatic. The sharpening matters
here: the optimal 16-mark ruler has `L = G(16) = 177` (CITATION: OEIS A003022), so the classical
bound gives only `v ≥ 355` and **cannot reach the band 307..342 at all**; every band modulus has
to come from the finer condition `v ∉ P + P`. Equivalently (and this is the formulation used for
search), the 120 positive differences must avoid the 23..154 reflecting pairs `{p, v−p}`.

**Lemma 2 (counting = definition of B).** If a (v,k)-MGR exists then `k(k−1) ≤ v−1`.
PROOF: the difference set omits 0 and has cardinality k(k−1). This is
kernel-checked in `Sidon.lean` as `card_bound`.

**Lemma 3 (lifting).** A (v,k)-MGR is a (vt,k)-MGR for every t (same marks, and
`a−b ≡ 0 mod vt ⟹ a−b ≡ 0 mod v`). Consequence: no divisor of a band modulus
that is `< 241` can supply 16 marks, and indeed no proper divisor of any of
`308,309,310,311,312,314,315,316,319` is `≥ 241`. So lifting contributes nothing
to the band (this is COMPUTATION: divisors checked in the shell).

## 2. The band, exactly (COMPUTATION)

`B(v) = max{k : k(k−1) ≤ v−1} = 18` for every `307 ≤ v ≤ 342` (18·17 = 306 ≤ v−1 < 342 = 19·18;
kernel-checked as `band` in `Sidon.lean`). The open problem is `C(v) ≥ 16` on the nine moduli.
For a 16-mark set the difference packing leaves `v−1−240 = v−241` residues free:

| v | 308 | 309 | 310 | 311 | 312 | 314 | 315 | 316 | 319 |
|---|---|---|---|---|---|---|---|---|---|
| leave v−241 | 67 | 68 | 69 | 70 | 71 | 73 | 74 | 75 | 78 |

Perfect (delta = 0) needs leave 0; the nine sit 28–32% above the perfect point 241.
For comparison the least known modulus for 16 marks is 255 (leave 14) — OEIS A004136.

**Parity window (PROOF, the Atlas-B138 template).** For even v put e = #(S ∩ 2Z_v), o = 16 − e.
The e(e−1) + o(o−1) ordered pairs with even difference must be distinct in the v/2 − 1 nonzero
even residues, and the 2eo pairs with odd difference must be distinct in the v/2 odd residues:
`e(e−1)+o(o−1) ≤ v/2 − 1` and `2eo ≤ v/2`. Evaluating (COMPUTATION) for k = 16:

    v=308,310,312,314,316 : e ∈ {4,5,6,7,8,9,10,11,12}
    v=318,320,...,342     : e ∈ {3,4,...,13}

So parity leaves 9 (later 11) of the 17 splits open — it never obstructs a band modulus.
This is the *only* place where an Atlas bridge's proof template is used verbatim: B138
(triangle-free subgraph of a two-plane drawing) counts one class of incidences against the
capacity of a class of residues and concludes a collision; the parity bound counts the even-
difference class against the v/2−1 even residues in exactly that way.

**Residue-class budgets (COMPUTATION, negative result).** For m | v and a class vector
`(e_0,…,e_{m-1})`, `Σ_i e_i e_{i+r} ≤ ⌊v/m⌋ − [r=0]` must hold for every r (differences with
residue r mod m must be distinct inside their class). The balanced class vector, which
minimises every one of these sums simultaneously, satisfies all of them for every divisor
m ≤ 13 of every one of the nine moduli:

    v=308  m=2 cap154 [8,8]      m=4 cap77 [4,4,4,4]    m=7 cap44 [3,3,2,2,2,2,2]  m=11 cap28 [2,2,2,2,2,1,1,1,1,1,1]
    v=312  m=2 cap156 [8,8]      m=3 cap104 [6,5,5]     m=4 cap78 [4,4,4,4]        m=13 cap24 [2,2,2,1,...]
    v=319  m=11 cap29 [2,2,2,2,2,1,1,1,1,1,1]           (all others similar)

**Conclusion: the whole counting/parity/residue-class family of obstructions gives nothing on
the nine moduli.** Every structural bound of the "count a class against its capacity" kind is
satisfied with slack; no modulus is excluded by anything except a genuine search.

## 3. Verified certificates (COMPUTATION)

`verify.py v k m1 … mk` recomputes every directed difference and counts collisions.
Output, verbatim:

    v=255 k=16 directed differences: 240 (need 240), collisions: 0   PASS
    v=273 k=17 directed differences: 272 (need 272), collisions: 0   PASS
    v=307 k=18 directed differences: 306 (need 306), collisions: 0   PASS
    v=308 k=15 directed differences: 210 (need 210), collisions: 0   PASS
    v=319 k=15 directed differences: 210 (need 210), collisions: 0   PASS

Marks (the first three are the lexicographically first bases of OEIS A004136, verified
independently here; the last two are output of my own simulated annealing):

    v=255 k=16  {0,1,3,7,15,26,31,53,63,98,107,127,140,176,197,215}
    v=273 k=17  {0,1,3,7,15,31,63,90,116,127,136,181,194,204,233,238,255}
    v=307 k=18  {0,1,3,21,25,31,68,77,91,170,177,185,196,212,225,257,269,274}
    v=308 k=15  {4,8,11,22,35,37,57,69,85,123,144,195,196,252,275}
    v=319 k=15  {4,16,23,72,78,86,132,176,177,203,212,254,270,295,318}

Consequences (PROOF + CITATION): `C(255) ≥ 16 = B(255)`, `C(273) ≥ 17 = B(273)`,
`C(307) ≥ 18 = B(307)`, so **delta(255) = delta(273) = delta(307) = 0** — two exact values
beyond the known delta(307) = 0. Also `C(308) ≥ 15` and `C(319) ≥ 15`, i.e. delta ≤ 3 there
at worst. And (CITATION OEIS A004136, a(16) = 255) no 16-mark MGR exists below 255, so
`C(v) ≤ 15` for `v ≤ 254`.

## 4. Kernel check (PROOF, machine)

`Sidon.lean` — zero `sorry`, `admit`, `axiom`; `lean Sidon.lean` exits 0 (2m38s wall, `real
2m37.704s`). Contents: `diffSet`, `IsSidon`, `zero_not_mem_diffSet`, `card_bound`
(k(k−1) ≤ v−1), `S255_diffs = 240`, `S273_diffs = 272`, `S307_diffs = 306` (each by `decide` on
the literal difference set), `delta_zero_255/273/307`, `band` (B(v) = 18 on 307..342),
`band_reduction` (16 marks ⟹ delta ≤ 2). To certify a new witness: insert its marks as `S255`
is and rerun `lean`. This is the finite-certificate template of Atlas B104 made machine-exact.
Note the one technical point: `decide` needs `set_option maxRecDepth 100000` for a 240-element
difference set, and `native_decide` is deliberately avoided so no extra axiom enters.

## 5. Dead ends (COMPUTATION, so nobody repeats them)

1. **Singer/Bose–Chowla + all affine images.** The Bose–Chowla 16-mark set in Z_255, under all
   128 units and all 255 translations mod 255, embedded in Z_v: 32 640 images × 9 moduli →
   **zero** admissible images for every one of the nine. `bc_scan.py`, 2 s.
2. **Puncturing the 18-mark perfect set of Z_307 down to 16 marks** inside Z_v (v = 308..319):
   the 306 differences already cover every nonzero residue of Z_307 once, so a 16-subset
   leaves 240 differences spread over the whole circle; the expected number of `v`-apart
   collisions is ~93 before any multiplier or translation is chosen. Hopeless, not tried in full.
3. **Compositions.** `S ∪ (S+v) ⊂ Z_{2v}` duplicates every difference of S, so doubling fails.
   The CRT product `{d_1 + v_1 d_2}` is a genuine (v_1v_2, k_1k_2)-MGR, but
   `(k_1k_2)(k_1k_2−1) ≤ v_1v_2 − 1` is incompatible with `k_i(k_i−1) ≤ v_i−1` unless some
   `k_i ≤ 1`: it never reaches 16 marks at 308..319. Lifting (Lemma 3) is the only surviving
   composition and gives nothing (no divisor ≥ 241).

## 6. What is still missing (the gap), stated exactly

The problem reduces to: for each `v ∈ {308,309,310,311,312,314,315,316,319}`, exhibit 16 marks
in `Z_v` (then delta(v) ≤ 2 by Lemma 2 and `band`), or prove none exists (then delta(v) = 3 and
the stated target `delta ≤ 2 for all v` is **false** at that v).

* I do not have a witness for any of the nine and I do not have a nonexistence proof.
* No structural obstruction exists: section 2 shows the counting, parity and every residue-class
  budget are slack at all nine moduli.
* Search evidence only: annealed/tabu/min-conflicts searches reach collision cost 3–8 and stall;
  15 marks are easy (found in ~20 s of CPU at 308 and 319), 16 marks were not found in the
  compute available (the VM was at load ~22 from the 16 agents throughout, so 60 s of budget
  bought ~10 s of CPU). A timeout is not a negative result and is not offered as one.
* The one cheap decisive experiment left: exhaustive DFS with the Haanpää canonical-form test
  (the method that determined MGR(12..15)), started at v = 342 and run downwards, with the
  Lemma-1 `P+P` filter to prune at every node. That is a bounded-compute job, not a new idea,
  and it needs a quiet machine.
