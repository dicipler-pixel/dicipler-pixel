# m15 (direction d14) — route no-go theorems, exact reformulation, and the state of the nine moduli

Everything below is marked PROOF / COMPUTATION / EVIDENCE. No step is marked PROOF unless it is a proof.
All commands were run in this directory; scripts are in `src/`.

## 1. Atlas: 211 cards read (notes/atlas-notes.md)
Independent re-extraction of the web graph from
`attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html` (`const D=` at offset 3057037,
html-unescape + `json.JSONDecoder().raw_decode`): 211 nodes, 638 links, stats {T 153, V 34, D 6, C 10, H 8,
internal 37, crossing 174, joins 53} — **identical node-by-node and link-by-link to results/atlas_web.json**.
All 211 hero lines read; 498,047 chars of card bodies keyword-scanned; two-way link hunt from the 25 closest cards.
**Result: the Atlas contains no Sidon, difference-set, Golomb, finite-field, subgroup, coding or design bridge.**
`singer` = Atiyah-Patodi-Singer (B93, B163); `finite field` = field energy (B164, B189); `modular` = quantum
modularity / unimodular. Closest cards, stated as analogies only: **B77** "the dictionary's extremal limit is a
packing number" (threshold statements are safe, extremal ones sit on a moving floor — exactly B(v) closed-form vs
C(v) a record); B16/B18 (a direction costs one channel; capped capacity forces full dimension); B37/B132/B104
(finite certificate / identifiability dichotomy); B138 (join edges force thickness three — counting obstruction).

## 2. PROOF — exact reformulation (this is the theorem the whole band rests on)
Write S = {a_0 < a_1 < ... < a_{k-1}} ⊆ {0,...,n-1}. Then S is Sidon in Z_n **iff**
  (i) the C(k,2) positive differences a_j - a_i are pairwise distinct integers,
  (ii) no two of them sum to n,
  (iii) n even implies n/2 is not one of them.
*Proof.* All directed differences lie in (-(n-1), n-1). Two of them are congruent mod n iff equal or differ by
exactly n. The directed difference multiset is symmetric (d and -d always both occur), so the only failures beyond
repeated integers are d>0 and d-n<0 with d + (d-n) = ±n, i.e. the pair {d, n-d}, and the self-pair d = n/2
(where d ≡ -d). ∎
**Consequence.** The "integer ruler" route is not a restricted family: it is an exact reformulation. No search over
rulers can be excused for missing solutions, and ruler search ≡ modular search.

## 3. PROOF — window criterion (packing limit for the band)
Let S be a k-mark ruler of diameter D ≤ n-1 and let Δ+ be its positive differences. If S is Sidon in Z_n then
  #{d ∈ Δ+ : n-D ≤ d ≤ D} ≤ floor((2D-n+1)/2).
*Proof.* Each d in that window pairs with n-d, which also lies in [n-D, D] ⊂ [1, D]; the window therefore splits
into floor((2D-n+1)/2) disjoint pairs, and (ii) forbids containing both members of any pair. ∎
For k=16, n=308: G(16)=177 makes D ≥ 177, the window is [308-D, D] and the budget is D-154. At D=177 the budget is
23 — and the classical optimal 16-mark ruler of length 177
`0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177` has exactly 23 differences ≥ 131 and still fails (a
complementary pair is present). Any construction for the band must satisfy this criterion; it is the "packing
limit" of the band, in the sense of Atlas B77.

## 4. PROOF — products/compositions cannot reach 16 marks at all
If A ⊆ Z_m and B ⊆ Z_n each have at least two elements then A × B ⊆ Z_m × Z_n is never Sidon: for a≠a' in A and
b≠b'' in B the ordered pairs ((a,b),(a',b)) and ((a,b''),(a',b'')) both have difference (a-a', 0). Z_9 witness:
A=B={0,1} in Z_3 gives {0,1,3,4} with 3-0 = 4-1 = 3.
Since 16 = |A||B| forces both factors ≥ 2, **every {a + m·b} construction fails in every factorization.**
(Posted to the board as finding f3.)

## 5. PROOF — unions of two translates fail; the parity split's exact conditions
(a) For any A with |A| ≥ 2 and any c, the difference c is realised by every ordered pair (a+c, a), so A ∪ (A+c) is
not Sidon. In particular the "half-shift" idea (c = v/2 at v=308) fails.
(b) For v = 2m and S = 2A ∪ (2B+1) with A,B ⊆ Z_m, |A|=e, |B|=o: S is Sidon in Z_{2m} **iff**
    (i) A and B are Sidon in Z_m; (ii) Δ(A) ∩ Δ(B) = ∅; (iii) A ∩ B = ∅;
    (iv) (a,b) ↦ a-b is injective on A × B; (v) e(e-1)+o(o-1) ≤ m-1 and 2eo ≤ m.
*Proof.* Even differences are 2Δ(A) ∪ 2Δ(B); 2d ≡ 2d' (mod 2m) iff d ≡ d' (mod m), giving (i),(ii). Odd
differences are 2(a-b)+1 for the eo pairs of A × B, congruent iff a-b ≡ a'-b' (mod m), giving (iv); the value 1
occurs once per element of A ∩ B, giving (iii). Counts give (v). ∎
Conditions (ii) and (iii) are the two that naive implementations drop, and dropping either produces false
certificates. The 16 = e+o splits admissible at v=308 (m=154) are e ∈ [4,12].

## 6. COMPUTATION — certified object: Singer perfect difference set at 307
Via F_{17^3} = F_17[t]/(t^3+t+3), primitive ω = (0,0,3), the line {a + b t}: (src/singer.py, 0.14 s)
D = [0,15,25,38,49,111,154,155,172,181,212,218,220,232,248,253,300,303] ⊆ Z_307
All 306 directed differences distinct (`perfect difference set: True |diff| 306 n-1 306`) — an independent
certificate that C(307) = 18 and delta(307) = 0. Best 16-subsets of D, as integer sets, have energy
E = #colliding pairs = 25 (v=308), 21 (310), 21 (312), 22 (315), 24 (319), 28 (309), 33 (314), 28 (316), 36 (311);
random 16-sets have E ≈ 93. These are the best seeds found (`src/seeds.json`).

## 7. EVIDENCE (not proofs) — the nine moduli are at the search frontier
- greedy, Z_308, 759,340 random trials (`src/rr`): size 12: 33926, 13: 522280, 14: 200935, 15: 2199, **16: 0**
- simulated annealing: NOTFOUND at (255,16) and (288,17), where Bose–Chowla solutions exist; finds low-density
  (400,16), (600,16), (1000,16) instantly — so failure is a density effect, not a bug
- min-conflicts with elite pool, repair-value moves and 2-opt attempts (`src/mc2`, `src/python`): best energy
  E = 6 at v=308 from a Singer seed (E=25 -> 6), E=9 parity-restricted, in 25-60 s runs
- OR-Tools CP-SAT 9.15, model: 16 sorted marks, 240 modular differences AllDifferent, reflection symmetry
  (`src/cpsat.py 308 16 120`): status **UNKNOWN**, wall 120.0 s
- corrected bitmask DFS (`src/dfs3`, 1M nodes/s, self-verifying): 40M nodes at (308,16) no leaf; and 20M nodes at
  (307,16) no leaf **where a solution certainly exists** — so that DFS is not evidence against existence
- short-ruler sampling, 4.3M rulers vs n ∈ [308,319]: 0 hits
- **RETRACTED:** an earlier version of the ruler generator checked new differences against the used set but not
  against one another, and produced "hits" at n=339,341. Both were verified by `check.py` and are false (not
  Golomb rulers). Anyone sampling rulers must check pairwise distinctness of the newly created differences.

## 8. Gap
No 16-mark Sidon set in Z_v for v ∈ {308,309,310,311,312,314,315,316,319} is produced here, and no nonexistence
proof either. The nine witnesses remain open in this record. Sections 2, 3, 4, 5 are proofs; 1 and 6 are verified
computations; 7 is evidence; 8 is the gap.
