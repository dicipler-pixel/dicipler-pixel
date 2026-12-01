# Erdős Problem 30 (Sidon sets): verified terrain from the *lower-bound* side

Direction d3 (member m6, swarm smwyex7ua): the error term `delta(N) = h(N) - sqrt(N)`
seen from below, via certified Sidon constructions. Nothing here is a proof or disproof
of the conjecture. Everything numeric is recomputed by the scripts in this directory.

## 0. Definitions and the one dictionary fact used

`A ⊆ Z` is **Sidon** iff the sums `a+b` (a ≤ b) are pairwise distinct. Equivalent:
the positive differences `|a-b|` are pairwise distinct (if `a-b = c-d` with `a≠c` then
`a+d = c+b`; conversely a repeated sum `a+b = c+d`, `{a,b}≠{c,d}`, gives `a-c = d-b`
with `a≠c`). This is the Golomb-ruler condition.

`h(N) = max{|A| : A ⊆ {1..N} Sidon}`.  Write `delta(N) = h(N) - sqrt(N)`.
`L(k) = min{a_k - a_1 : a_1<...<a_k Sidon} = min{N : h(N) ≥ k} - 1` (optimal Golomb-ruler
length).  All rulers below have `a_1 = 0`, so a ruler of length `L` is a Sidon set in
`{1,...,L+1}`.

## 1. THEOREM A (elementary; proved here). delta is maximal at the jump points.

(a) `h(L(k)+1) = k` for all k.
(b) On `[L(k)+1, L(k+1)]`, `h = k`, so `delta(N) = k - sqrt(N)` is *decreasing* in N.
(c) Hence, for every `X`,
    `sup_{N ≤ X} delta(N)/N^{1/4} = max_{k : L(k)+1 ≤ X} (k - sqrt(L(k)+1))/(L(k)+1)^{1/4}`,
    and the same identity holds with `sup` over all N.

*Proof.* (a) `L(k+1) > L(k)`, so no `(k+1)`-mark ruler fits in `[0,L(k)]`.
(b) `h` is non-decreasing, `h(N) ≥ k` for `N ≥ L(k)+1`, and `h(N) ≤ k` for `N ≤ L(k+1)`.
(c) immediate. ∎

So the whole "error term measured in units of `N^{1/4}`" question is a question about the
single integer sequence `L(k)`.

## 2. THEOREM B (elementary; proved here). Erdos 30 in ruler language.

Erdős 30 ("`h(N) = sqrt(N) + O_eps(N^eps)` for every eps>0") is **equivalent** to

    k^2 - L(k) = O_eps(k^{1+eps})   for every eps>0,

i.e. the *saving* `s(k) := k^2 - L(k)` must be essentially `k^{1+o(1)}`.

*Proof.* `h(N) = sqrt N + O(N^eps) ∀eps  ⟺  delta(N) = O_eps(N^eps) ∀eps`.
Using `L(k) = Θ(k^2)` (lower: `L(k) ≥ C(k,2)`; upper: monotonicity plus `L(q+1) ≤ q^2+q`)
and Theorem A(b), `delta(N) = O(N^eps) ∀eps ⟺ delta(L(k)+1) = O(k^{2eps}) ∀eps
⟺ k - sqrt(L(k)+1) = O(k^{2eps}) ⟺ L(k) = (k - O(k^{2eps}))^2 - 1 = k^2 - O(k^{1+2eps})`.
∎

Consequently the conjecture predicts `s(k)/k^{3/2} → 0` (faster than any power), while
the rigorous upper-bound machinery predicts only `s(k)/k^{3/2} ≤ 2c` where
`h(N) ≤ sqrt N + c N^{1/4} + O(1)`: `c = 1` (Erdős–Turán) gives `≤ 2.000`,
`c = 0.98183` (Carter–Hunter–O'Bryant) gives `≤ 1.96366`.

## 3. Verified data

### 3.1 Ruler table re-verified from scratch

Marks for the shortest known Golomb rulers of orders 2..28 were taken from the table in
https://en.wikipedia.org/wiki/Golomb_ruler (raw wikitext, fetched by `web_curl`), which
lists one optimal ruler per order. **What is verified here is the Sidon property and the
length only** (recomputed as `max - min`); the *optimality* of each length is a cited
result (distributed.net OGR-24..28) and is **not** re-proved here.

    $ python3 deficit.py
    ## verification of every ruler (Sidon property + length), recomputed
    k= 2 marks=2 span=  1 distinct_diffs=  1/  1 sidon=True
    ...
    k=28 marks=28 span=585 distinct_diffs=378/378 sidon=True
    ## spans vs OEIS A003022 (a(n) for n marks, n=2..28)
    mismatches: none  (all 27 spans equal the published optimal lengths)

(The marks themselves are printed in `deficit.py`; every one is re-checked by the
distinct-differences test in `ruler2.is_sidon`.)

### 3.2 delta at the jump points, and the maximum of `delta/N^{1/4}`

    $ python3 deficit.py | sed -n '/deficit at the jump points/,/max ratio/p'
      k     N  h>=k   sqrt(N)  deficit  N^(1/4)   ratio
      4     7     4    2.6458   1.3542   1.6266  0.8326
     10    56    10    7.4833   2.5167   2.7356  0.9200
     ...
     26   493    26   22.2036   3.7964   4.7121  0.8057
     28   586    28   24.2074   3.7926   4.9201  0.7708

    max ratio over ALL N<=586: 0.9200 at N=56 (h>=10)
      N in [5,50]: max ratio 0.8849, min ratio 0.3517
      N in [50,150]: max ratio 0.9200, min ratio 0.5008
      N in [150,300]: max ratio 0.8517, min ratio 0.4649
      N in [300,586]: max ratio 0.8389, min ratio 0.4101

Record deficits (each backed by an explicit verified Sidon set):

    $ python3 records.py | sed -n '/record verified deficits/,$p'
        N  h(N)>=    delta  beats 1/2  beats 1  beats 2  beats 3 delta/N^.25
        2       2   0.5858       True    False    False    False      0.4926
        7       4   1.3542       True     True    False    False      0.8326
       35       8   2.0839       True     True     True    False      0.8568
      217      18   3.2691       True     True     True     True      0.8517
      493      26   3.7964       True     True     True     True      0.8057

    largest verified delta over all N<=586: 3.7964
      attained at k=26, N=493: h(493) >= 26 = sqrt(493) + 3.7964

**Hence `sup_N (h(N) - sqrt N) ≥ 3.7964`** — rigorously, since `h(493) ≥ 26` is witnessed by
the explicit 26-mark ruler `0 1 33 83 104 110 124 163 185 200 203 249 251 258 314 318 343
356 386 430 440 456 464 475 487 492` (verified Sidon). Singer's infinite family only gives
`1/2 - o(1)`. Note this is a statement about the `sup`, **not** about the `limsup`
(a finite-N value never bounds a limsup from below).

### 3.3 The exponent of the saving is ≈ 3/2, not 1+eps

    $ python3 final.py | sed -n '/ruler saving/,/fraction of/p'
      k  L(k)    k^2  s=k^2-L  s/k^1.5
     10    55    100       45    1.423
     20   283    400      117    1.308
     28   585    784      199    1.343
    leastsquares slope of log(k^2-L(k)) vs log(k) over k=10..28: 1.4262
      at k=28: s/k^1.5 = 1.3431  (fraction of the 1.96366 ceiling: 0.684)

`delta(586) = 28 - sqrt(586) = 3.7926 = 586^{0.2092}`.

So over the whole verified range the deficit behaves like `0.5–0.92 · N^{1/4}` — squarely
at exponent 1/4 — whereas Erdos 30 requires exponent eps for every eps>0.

### 3.4 Singer's family versus the verified rulers at the same N

Singer (1938): for every prime power q there is a perfect difference set in
`Z/(q^2+q+1)`, of size `q+1`; taken as integers in `[0,q^2+q]` it is a Sidon set, so
`h(q^2+q+1) ≥ q+1`. (This size is **cited**; I do not construct the difference sets here.)

    $ python3 final.py | sed -n '/Singer vs verified/,/verified ratios stay/p'
      q= 2 N=   7  Singer q+1=  3 ratio=0.2178   verified h>=  4 ratio=0.8326
      q=12 N= 157 Singer q+1= 13 ratio=0.1328   verified h>= 15 ratio=0.6978
      q=23 N= 553 Singer q+1= 24 ratio=0.0998   verified h>= 26 ratio=0.5122
      Singer ratio falls from 0.2178 (N=7) to 0.0998 (N=553); verified ratios stay in [0.512,0.892]

Every verified ruler **beats Singer at Singer's own modulus** (gap 1 to 3 elements).
Singer's deficit is `1/2 - O(1/q)`, a *constant*, so its ratio `delta/N^{1/4} → 0`;
the verified rulers' ratio does not decay.

### 3.5 Rigorous bracket at N=586

    $ python3 records.py | sed -n '/E-T bracket/,$p'
    verified  h(586) >= 28   =>  delta >= 3.7926,  delta/N^(1/4) >= 0.7708
    E-T       h(586) <= sqrt(586)+586^(1/4)+1 = 30.128  =>  h(586) <= 30
    so h(586) in {28,29,30} and delta/N^(1/4) <= 1.1773

using only the cited explicit Erdős–Turán bound `h(N) ≤ sqrt N + N^{1/4} + 1`.

## 4. Own independent constructions (cross-check of the pipeline)

A from-scratch tabu search over Golomb rulers (`ruler2.py`, exact incremental move
evaluation cross-checked against brute force by `move_row` in the selftest) independently
produced, from random starts,

    k=8  span 34   marks 0 1 4 9 15 22 32 34      (= L(8), verified Sidon)
    k=10 span 55   marks 0 2 14 21 29 32 45 49 54 55 (= L(10), verified Sidon)

and failed to reach the optimal length for k ≥ 12 (e.g. k=12: found span 91 vs L(12)=85).
**This method could not extend the verified frontier past k = 28**: attempts for
k = 29..32 never reached the Sidon property (f > 0 after ~2.4·10^5 moves each). So the
data in §3 is cited-input / verified-output, not self-generated, beyond k = 10.

## 5. What this does and does not establish

Established (proof or verified computation):
- Thm A, Thm B (proved above, elementary) — the deficit is a ruler-length question and
  Erdos 30 ⟺ `k^2 - L(k) = O_eps(k^{1+eps})`.
- `sup_N (h(N)-sqrt N) ≥ 3.7964` (verified set at N=493); `sup_{N≤586} delta/N^{1/4} ≥ 0.9200`.
- Singer's construction gives only a constant deficit, ratio `→ 0`; it is beaten at its
  own moduli by 1–3 elements throughout `q ≤ 23`.
- `h(586) ∈ {28,29,30}` (bracket from the cited explicit E–T bound).

NOT established, and not claimed:
- No proof, no disproof, no new bound of either type. In particular option 2 of the task
  ("`h(N) > sqrt N + c N^{1/4}` for infinitely many N, c>0") is **not** achieved and
  cannot be: it would contradict the published Carter–Hunter–O'Bryant theorem
  (`c ≤ 0.98183`). What would refute *that* theorem is a verified Sidon set with
  `delta/N^{1/4} > 0.98183`; the largest verified value here is 0.9200 (N=56).
- The data cannot discriminate. The verified `delta/N^{1/4}` is 0.84–0.92 at these N and
  flat across blocks (`0.885, 0.920, 0.852, 0.839`), which is what one sees if the truth
  is `delta ≈ 0.65 N^{1/4}` (conjecture false) *and* what one sees if the `k ≤ 28`
  behaviour is a small-scale artefact that dies out (conjecture true). No infinite family
  in the literature has `delta → ∞`; the conjecture is exactly the statement that the
  finite-range behaviour in §3.3 does not persist.

## Files and commands

    ruler2.py     Sidon test (distinct differences), exact incremental move evaluation,
                  tabu search; `python3 -c` selftest inside the file's history
    ruler.py      earlier/slower version, contains the brute-force move_table selftest
    solve.py      descending-descent driver
    run_k.py      per-k descending search; produced out/r8.jsonl, out/r10.jsonl
    extend.py     attempt to extend past k=28 (failed; see §4)
    deficit.py    ruler table + verification + deficit table + Singer comparison
    final.py      saving s(k), log-log slope, ratio maxima, Singer comparison
    records.py    record-deficit table and the E–T bracket
    out/*.jsonl   raw search output
