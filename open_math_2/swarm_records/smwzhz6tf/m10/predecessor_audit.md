# Audit of the predecessor capacity expedition and its bearing on outside walls

## Conclusion

**PROOF + COMPLETE COMPUTATION.** The principal predecessor claims checked here are correct in their stated domains. There is one numerical transcription error in m9's prose, corrected below. More importantly, neither m2's unlabeled full-window graph witnesses nor m9's two asymptotic no-go theorems directly rule out the new one-left/one-right wall reading. That is only a scope conclusion: the wall statistic is still just an exact two-mark, outside placement calculation, and nothing here gives a uniform capacity estimate or an upper bound for `h(N)`.

All arithmetic in the independent verifier uses integer unordered sums with doubles. All finite enumerations described as COMPLETE exhaust the stated candidate sets. There are no probabilistic or sampled negative claims and no GUESS claims in this report.

## 1. Artifacts and independent replay

The actual sources audited were:

* m2: `../../smwzekmh7/m2/solution.md`, `isomorphic_shadow_20.py`, and `isomorphic_shadow_18.py`;
* m6: `../../smwzekmh7/m6/uniform_step.md` and `uniform_check.py`;
* m9: `../../smwzekmh7/m9/window_padding.md` and `padding_calculus.py`.

**COMPUTATION (REPLAY).** Each cited script was run afresh with bytecode writing disabled. Its standard output was byte-identical (`diff` exit status 0) to the stored `.out` file. In particular:

* both m2 scripts reproduced the explicit graph isomorphisms, complete subset censuses, and capacities;
* m6 reproduced its exhaustive checks for every ruler and seed in intervals `N=1,...,16`;
* m9 reproduced all 332285 singleton-formula instances, all 310 ambiguous-seed pair graphs, the large-padding rows, and the higher-arity witnesses. This run took about 30.5 s in the present VM.

The concise run/hash record is `replay_checks.txt`; raw outputs are `audit_m2_20.replay`, `audit_m2_18.replay`, `audit_m6.replay`, and `audit_m9.replay` in this directory.

**COMPUTATION (INDEPENDENT, COMPLETE).** `audit_scope.py` imports none of the predecessor code. It uses a direct Sidon predicate and fresh powerset or pair enumerations. It passed in 0.85 s; its full output is `audit_scope.out`. Run:

```bash
python3 audit_scope.py > audit_scope.out
```

## 2. One correction to m9's numerical prose

For `B=(0,2,15,20,24,31)`, line 255 of m9's `window_padding.md` gives the row

```text
(p,c1,m2,57p-m2) = (126,218,5117,2058).
```

This is internally inconsistent: `57*126-5117=2065`, not 2058. It is also not what m9's own program computed. The stored program and output, the fresh replay, and my independent direct pair enumeration all give

```text
(p,c1,m2,c2) = (126,218,5124,18529),
57*126-m2 = 2058.
```

The corrected three rows for `B` are:

| padding `p` | `c1` | pair conflicts `m2` | legal pairs `c2` |
|---:|---:|---:|---:|
| 124 | 214 | 5010 | 17781 |
| 125 | 216 | 5067 | 18153 |
| 126 | 218 | 5124 | 18529 |

Thus the claimed successive conflict increments really are `57,57`. The error is confined to m9's prose; it does not affect the affine-slope conclusion.

There is a second, smaller provenance mismatch at m9 lines 249--250. The prose says direct brute-force pair counts were used at all three paddings, but `padding_calculus.py` guards its direct `brute_c2` enumeration by `if p <= 4*d+1`, hence performs it only at `p=124,125`. My `large_padding_direct` closes that gap by directly enumerating every candidate pair at all three paddings for both hard seeds. For completeness, the independently confirmed rows for `A=(0,2,7,18,22,31)` are `(p,c1,m2,c2) = (124,214,5003,17788), (125,216,5060,18160), (126,218,5117,18536)`.

## 3. What m2 proves, and what it does not

### 3.1 The original pair-graph barrier is valid

**COMPUTATION, COMPLETE.** In `W=[0,19]`, the full individually legal candidate sets for `X=(1,7,11)` and `Y=(3,7,13)` each have nine vertices. Their conflict graphs have 21 edges and are isomorphic under the explicit map

```text
0->14, 2->2, 4->0, 6->8, 12->12, 14->10, 15->19, 16->18, 18->16
```

from `U(Y)` to `U(X)`. Both have shadow polynomial `1+9z+15z^2+7z^3`, but the exact extension polynomials begin `1+9z+15z^2+2z^3` and `1+9z+15z^2`; hence their capacities are 3 and 2. In `[0,17]`, the analogous 14-vertex controls `(2,8)` and `(3,9)` have common shadow polynomial `1+14z+62z^2+112z^3+81z^4+18z^5` but exact capacities 3 and 4. The second has the unique four-mark extension `(0,5,16,17)`. My direct powerset enumeration verified every one of these statements.

**PROOF (exact scope).** Consequently, a certificate that sees only the abstract, unlabeled 2-shadow cannot distinguish these paired full capacities. This does not say that geometrically labeled or sum-colored pair data must give the same answer.

### 3.2 The witnesses do not transfer to the outside-wall chart

The wall reading supplies the ordered left/right sides and the sum `sigma=x+y`; `sigma` labels the responsible old pair. Since the seed is Sidon, an old unordered pair is uniquely determined by its sum. An arbitrary graph isomorphism, including the maps above, need not preserve any of this information.

More decisively, restrict the same four examples to exactly one individually legal mark left of `min A` and one right of `max A`. Each cross pair is counted once. Direct Sidon tests and the wall predicate `x+y in A+A` gave exactly the same killed sets and the following COMPLETE table:

| seed and window | `|L|` | `|R|` | cross pairs tested | killed | survivors |
|---|---:|---:|---:|---:|---:|
| `X=(1,7,11)`, `[0,19]` | 1 | 5 | 5 | 3 | 2 |
| `Y=(3,7,13)`, `[0,19]` | 2 | 4 | 8 | 4 | 4 |
| `X=(2,8)`, `[0,17]` | 2 | 8 | 16 | 4 | 12 |
| `Y=(3,9)`, `[0,17]` | 3 | 7 | 21 | 5 | 16 |

The outside data therefore separates the original pairs (`2 != 4` and `12 != 16`). Their original full-graph isomorphism no longer supplies an isomorphism of the restricted, side-aware wall data. This is expected: the capacity splits arise from higher forbidden triples/quadruples in arbitrary many-mark extensions, whereas a cross-wall placement contains exactly two new marks.

**Exact negative scope.** This computation does not prove that all homometric pairs are separated, that labeled pair data determine many-mark capacity, or that the 17-pair collaborator claim is true. It proves only that these particular m2 witnesses cannot be invoked directly as a no-go for the wall chart.

## 4. m9's asymptotic no-go theorems: checked hypotheses and transfer

### 4.1 Fixed-seed capacity is `Omega(N^(1/3))`

**PROOF (reviewed derivation).** For a seed of size `s`, let `B=A union S` be a largest completion in an `N`-site interval, with `k=|B|`. Maximality makes every remaining site individually illegal for `B`. The singleton classification puts every illegal site in

```text
F(B)={b+c-a:b,c,a in B} union {(b+c)/2:b,c in B, b+c even},
```

whose size is at most `k(k+1)^2/2`. Hence `N<=k(k+1)^2/2`, so if `rho(N)` is the least `k` with `k(k+1)^2>=2N`, then `cap(A,W)>=rho(N)-s`. For fixed `s`, `rho(N)=(2N)^(1/3)+O(1)`.

**Transfer verdict (PROOF).** This is a lower obstruction to a capacity upper certificate for a fixed seed in a growing window. It is not an upper bound and says nothing restrictive in the near-extremal regime `s~sqrt(N)`, after the fixed-size offset is taken into account. Nor does a one-left/one-right count bound `cap`: many other completions and positions remain. A padded-window wall chart cannot be substituted for capacity in the original interval.

### 4.2 Pair shadows are loose for `s=o(N^(1/4))`

**PROOF (reviewed derivation).** On all individually legal sites, the three pair-conflict forms give maximum degree at most `3s(s+1)/2`. Consequently

```text
alpha(G_2) >= c1/(Delta(G_2)+1) >= 2c1/(3s^2+3s+2).
```

Here `c1=N-O(s^3)`. The elementary distinct-difference bound gives `cap=O(sqrt N)`. Therefore, for `s=o(N^(1/4))`, `alpha(G_2)=omega(sqrt N)` and `cap/alpha(G_2)->0`. Any pair-graph upper certificate `B>=alpha(G_2)` is correspondingly loose.

**COMPUTATION, COMPLETE finite mechanism.** My direct verifier reconstructed a 27-mark pair-independent set for each hard seed in `W=[-248,279]`, where `|U|=462`. A 33-mark ruler in this 528-site interval is impossible because `C(33,2)=528>527`; thus six-mark-seed capacity is at most 26. It also verified the minimal four-mark obstruction `(-244,-236,-219,-211)` for `A`, with `(-244)+(-211)=(-236)+(-219)=-455`, and the minimal triple obstruction `(-247,-226,-19)` for `B`, with `(-247)+2=(-226)+(-19)=-245`. Every proper subset is feasible. These are finite witnesses of the higher-arity mechanism, not exact computations of `alpha` or `cap`.

**Transfer verdict (PROOF).** The theorem explicitly excludes the near-extremal scale `s~sqrt N`; no `s=o(N^(1/4))` hypothesis holds there. Also, exact enumeration of one cross pair is a fixed-order two-mark problem, not an attempt to approximate a growing independent number. The theorem therefore does not invalidate the exact wall convolution. It does warn against extrapolating that cross-pair table to many-mark capacity: the displayed triple and quadruple obstructions are invisible to pair-only independence.

## 5. m6's reformulation fixes the required window and quantifiers

**PROOF (reviewed derivation).** Let `R_s(N)` be all `s`-mark Sidon seeds in the original `W_N={0,...,N-1}`, and `M_s(N)=|R_s(N)|`. Double counting pairs `(A,S)` with `A in R_s(N)` and `A union S` a `k`-mark ruler gives

```text
sum_{A in R_s(N)} c_{k-s}(A,W_N) = C(k,s) M_k(N).
```

Also, for `s<=h(N)`, `max_{A in R_s(N)} cap(A,W_N)=h(N)-s`: no completion can exceed `h(N)-s`, and deleting an arbitrary `s`-subset of a maximum ruler attains it. A universal bound `cap(A,W_N)<=Q(N,s)` for every `A in R_s(N)` therefore implies `h(N)<=s+Q(N,s)`.

For example, with `s_N=floor(sqrt N)`, the prize-scale sufficient family is: for every `epsilon>0`, there are `C_epsilon,N_epsilon` such that for all `N>=N_epsilon` and every `A in R_{s_N}(N)`, `cap(A,W_N)<=C_epsilon N^epsilon`. This is a reformulation to prove, not a result supplied by the wall table.

**PROOF (fixed-seed averaging threshold, reviewed).** For fixed `s`, all but `O_s(N^(s-1))` of the `C(N,s)` integer `s`-subsets are Sidon: each non-Sidon equation is a nontrivial linear relation that lowers the dimension of choices. Thus `M_s(N)=C(N,s)(1-O_s(1/N))`. If `k/sqrt(N)->1`, the strict-total threshold is `C(k,s)/M_s(N)~N^(-s/2)`. A universal nonzero integer per-seed bound `b_A>=1` is asymptotically far too large for `sum b_A<C(k,s)`; a bound below that threshold eventually says `c_{k-s}(A)=0` for every seed. Similarly, fewer than `C(k,s)` extendable seeds requires their relative density among all seeds to be below approximately `N^(-s/2)`. Trapping a finite list or a constant fraction is insufficient. This asymptotic paragraph is for fixed `s`, not for `s` growing with `N`.

**Transfer verdict (PROOF).** A finite six-mark, diameter-bounded census in padded windows `[-p,D+p]` satisfies none of these universal asymptotic quantifiers by itself. A wall-loss bound for such windows controls only its stated cross placements. To affect `h(N)`, it would first have to yield capacity upper bounds for all extensions, in the same original `W_N`, uniformly over the required seed family. No such implication has been proved here.

## 6. Final claim-by-claim applicability table

| predecessor statement | validity after audit | direct bearing on the two-outside-mark wall instrument |
|---|---|---|
| m2: isomorphic full 2-shadows can have different capacities | **PROOF + COMPLETE COMPUTATION** | Does not transfer to side-aware, sum-colored wall data; the supplied examples have different outside cross counts. |
| m9: fixed-seed capacity is `Omega(N^(1/3))` | **PROOF** | A lower obstruction for full capacity, not a wall-count bound; fixed-seed regime is not near-extremal. |
| m9: pair shadows are loose for `s=o(N^(1/4))` | **PROOF + finite COMPLETE witnesses** | Does not cover `s~sqrt N`, nor exact fixed two-mark cross enumeration; still blocks many-mark pair-only extrapolation. |
| m6: exact double count and uniform-capacity reformulation | **PROOF + COMPLETE checks through `N=16`** | Supplies the required original-window/all-seed quantifiers; the padded finite wall chart does not meet them. |

**Overall.** The wall reading avoids these three no-go statements only by having different data or hypotheses, not by a proved general increase in capacity-certifying power. Its exact cross-pair convolution is compatible with every audited theorem. Any stronger escape claim, uniform near-extremal loss bound, or consequence for `h(N)` remains unproved.
