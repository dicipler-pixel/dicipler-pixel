# MEETING 07 — m2 — Front 5: Ordered Light instrument certification

## Verdict and boundary

**PASS within the stated scope.** The Ordered Light Reader's packet decomposition is a genuine exact-once labelled-path partition, and its two-mark horizon classifier is sound and complete for a collision-free integer prefix and new marks placed to its right. The staged native JavaScript agrees exactly with the independent transcription, and every tested rejection reason witnesses a real repeated interval.

This front is **instrument certification only**. It does not select intervals, score OLR-8, improve DIG-8's 19/64, or prove anything about $h(N)$. **GUESS: none.** Exact integer arithmetic is used for all path, collision, and truth calculations; only FFT residuals and the JavaScript numerical FFT are floating-point.

The provenance target is `Face_Lab_Ordered_Light_v1.html`, SHA-256 `afa723b267afaa483faae015a0a3a8a3e61509b8c1c25ecef1bfa0ac9e1296c3`; the extracted arithmetic IIFE has SHA-256 `d418d8aa392902da4a1ee07c2460b39cc44ba6274a0cc98c554191e551889bf9`. The named lineage document is not staged, so neither its content nor its claimed 291,126-triple and 1,130-prefix replays is assumed.

## 1. Packet decomposition — PROOF and COMPUTATION

For integer indices $u\le v$, write a path $(i,j)$ with delay $a_j-a_i$ and rank $j-i$. The recursive invariant is

$$
P_{u,v}=\{(u,k):u<k\le v\},\qquad
S_{u,v}=\{(k,v):u\le k<v\},
$$
$$
E_{u,v}=\{(i,j):u\le i<j\le v\}.
$$

A singleton has empty $P,S,E$; a two-point interval has one identical path in each. Joining $(i,k)$ to $(k,j)$ preserves the labels because

$$
(a_k-a_i)+(a_j-a_k)=a_j-a_i,\qquad(k-i)+(j-k)=j-i.
$$

For a cut $c$ inside $[u,v]$, the induction gives:

- $P_{u,v}$ is $P_{u,c}$ plus the join of $(u,c)$ to every path of $P_{c,v}$;
- $S_{u,v}$ is $S_{c,v}$ plus the join of every path of $S_{u,c}$ to $(c,v)$;
- an inside pair lies wholly left, wholly right, or has $i\le c<j$. The last case has a unique expression as an $S_{u,c}$ path joined to a $P_{c,v}$ path.

These three sets are disjoint, cover all inside pairs, and have no repetition. Consequently $|E|=\binom{v-u+1}{2}$, and the UI identity is exactly inside-left + inside-right + across. This proves the claim for every finite increasing list, not merely the tests.

**Computation:** [ordered_light_audit.py](ordered_light_audit.py) checked 14,601 packets and 288,879 inside paths: every normalized ruler in $0..9$ with 1–7 marks and every subinterval, plus 250 seeded random rulers with up to 36 marks and coordinates through 4096 (top level and 24 sampled subintervals each). Both labels and multiplicities match a separately generated list. The native diff independently checked another 13,379 packet calls on 889 arbitrary rulers.

## 2. Horizon soundness and completeness — PROOF and COMPUTATION

Let $A=(a_0<\cdots<a_{n-1})$ be collision-free, and put all new marks after $a_{n-1}$.

### Admissibility and the first pair

For one candidate $x$, the intervals $x-a_i$ are distinct. Thus $A\cup\{x\}$ is collision-free exactly when none belongs to the old delay set $\Delta(A)$, which is the exported admissibility test. For two admissible candidates $x<z$, the only additional possible collisions are:

1. $z-x\in\Delta(A)$;
2. $z-x=(a_j-a_i)$, arising from $x-a_i=z-a_j$;
3. $z-x=x-a_i$, equivalent to $2x-z=a_i$.

The first two are the old-delay branch of `whyPair(x,z)` (the second has $z-x=a_j-a_i$), and the third is its old-mark AP branch. Hence an exported $(x,z)$ row exists exactly when $A\cup\{x,z\}$ is collision-free. The same argument applies to $(x,y)$ and $(y,z)$.

### Exhaustive collision cases for the second mark

Assume $x,y,z$ are admissible, $(x,z)$ is safe, and $x<y<z$. After the two `whyPair` tests, the only possible equalities involving the new marks reduce as follows.

| Equality type | Equivalent condition | Exported reason |
|---|---|---|
| a new-to-old interval equals an old interval | its delay lies in $\Delta(A)$ | old-delay, at admissibility or `whyPair` |
| $y-x=x-m$ or $z-y=y-m$ for old $m$ | $2x-y=m$ or $2y-z=m$ | old-mark 3-term AP |
| $x-m=z-y$ or $y-m=z-x$ | $x+y=z+m$ | parallelogram |
| $y-x=z-y$ | $x+z=2y$ | AP with fixed end |

For example, cross-equalities $x-a_i=y-a_j$, $x-a_i=z-a_j$, and $y-a_i=z-a_j$ are precisely old-delay conditions on $y-x$, $z-x$, and $z-y$. The remaining algebraic arrangements are impossible by the strict ordering: $y-a_i>y-x$, $z-a_i>z-x$, $z-a_i>z-y$, and $z-x>\max(y-x,z-y)$. All old-old collisions are absent by hypothesis. The four exported reason families therefore cover every possible repeat; priority among several true reasons does not affect soundness.

Each reason has a direct equal-interval witness: old delay gives the stored old pair and the new pair; old AP gives $(m,x),(x,y)$ or $(m,y),(y,z)$; parallelogram gives $(m,x),(y,z)$; and the final AP gives $(x,y),(y,z)$.

### Exact brute-force scope

The exhaustive suite enumerated every normalized 2–6-mark prefix in $0..10$ and every $z$ from `last+1` through 12:

- 637 prefixes; all 537 repeating prefixes were refused, leaving 100 collision-free prefixes and 405 horizon calls.
- 563 admissible sites, 670 blocked sites, and 1,136 checked blocked labels.
- 132 $(x,z)$ rows and 266 candidate $y$ positions.
- 18 survivors, each with every completed-ruler delay unique.
- 248 rejections, every one truly repeated and accompanied by a true witness: 108 old-delay, 79 old-mark AP, 44 parallelogram, and 17 new-mark AP.
- 2,905 ordered-reader collision pairs agreed with $\sum_\delta\binom{m_\delta}{2}$.

A separate seeded suite ran 1,628 collision-free random-prefix horizons: 167,367 rows, 1,549,276 true witnessed rejections, and 11,812,081 collision-free survivors. Every candidate was checked by direct coordinate differences, not by a stored answer key or the engine's own truth field. Detailed examples and the exact scope are in [ordered_light_audit.json](ordered_light_audit.json).

## 3. Native JavaScript binding and FFT audit

[native_engine_diff.py](native_engine_diff.py) extracts the arithmetic directly from the staged HTML and executes it in QuickJS 1.19.4. The only shim is `Array.prototype.at`, implementing indexing and no ruler arithmetic. [native_engine_diff.json](native_engine_diff.json) records exact agreement on:

- 889 reads and distance spectra;
- 13,379 packet calls;
- 1,594 horizon calls (519 successful, 1,075 refused), including complete admissible lists, blocked labels, survivor lists, and every rejection reason string.

The FFT count has the exact integer identity

$$
C[k]=\sum_{b\in A}\sum_{d\in\Delta(A)}[b+d=k]
     =\sum_{b\in A}[k-b\in\Delta(A)],
$$

which is precisely the number of integer blocked labels at $x=k$. Also $b+d\le2\max A$ and the transform length exceeds $2\max A$, so no nonzero convolution coefficient lies outside the pad. Consequently a `z<=pad-1` cap is safe but not necessary for agreement on nonnegative inputs; sites beyond the pad have exact count zero.

**COMPUTATION, not a universal floating-point error bound:** NumPy's independently called FFT matched every integer count on 211,663 horizon-site checks in the main suite, with worst absolute residual $1.7763568394002505\times10^{-15}$. The native diff contributed another 60,574 checks with the same observed maximum. These suites overlap and must not be added as unique ruler counts.

## 4. Controls and the exact separation claim

For A = $(0,1,4,10,12,17)$ and B = $(0,1,8,11,13,17)$, my coordinate enumeration gives the same spectrum: each delay $1,\dots,13,16,17$ occurs once. They are both collision-free, but path memory separates them at 11 delays by index labels and at 12 delays by realized coordinate labels. At delay 2 the indices remain $(3,4)$ in both, while the coordinates change from A's $(10,12)$ to B's $(11,13)$.

**Scope limitation:** at the built-in $z=38$, their unlabelled horizon classifications are identical: admissible sites $(31,32,35,36,37,38)$, the same blocked sites, and no rows. Labelled ledgers/reasons differ; placement-only separation at $z=38$ does not. The first unlabelled difference in the scan is $z=49$: A has row $x$ values $[31,35]$, B has $[35]$, and neither row has a survivor. This z49 distinction independently agrees with m1's native scan.

The bad prefix $(0,2,3,5,8)$ has five collision pairs over delays 2, 3, and 5, and its horizon call is refused. The exhaustive refusal test also covers all 537 repeating small prefixes above.

**REPAIR:** a claim that every reader output separates the built-in homometric pair is too strong. Retain labelled path memory for z38, or explicitly use a separately declared unlabelled horizon such as z49; do not silently equate index-label and coordinate-label counts.

**REPAIR (test-oracle issue found during development):** expecting `E` in lexicographic order and `S` in increasing departure order produced false mismatches. The engine intentionally groups `E` as left/right/across and emits `S` in decreasing departure order; compare `E` as an exact set with multiplicity and retain the documented `S` order. No instrument arithmetic was changed.

## 5. Independent native checks and named cross-review

- Main certificate: [ordered_light_audit.py](ordered_light_audit.py), [ordered_light_audit.json](ordered_light_audit.json), and [audit_run.out](audit_run.out).
- Native binding: [native_engine_diff.py](native_engine_diff.py), [native_engine_diff.json](native_engine_diff.json), and [native_diff_run.out](native_diff_run.out).
- **Named review by m2 of d1/m1:** [REVIEW_M1.md](REVIEW_M1.md), [review_m1_map.py](review_m1_map.py), and [review_m1_map.json](review_m1_map.json). No m1 code was imported. The reviewed map hash is `82fcea1acb244ff6ee6d3d12b955f97dbf793ff0d224526d4cc26cceb714295c`. The independent replay passed 19 side maps, 270 UI packets, 90 cut identities, 47 full plus 92 scan horizon states, 431 brute-force candidate pairs, and 46 FFT summaries.
- **Named independent review of this m2 front by m1:** `../m1/CROSS_REVIEW_M2_INSTRUMENT.md` and `../m1/cross_review_m2.json` accept the 14,601-packet suite, exhaustive D≤10 horizons, complete small-prefix placements, controls, and native-JavaScript comparisons after independent coordinate replay. It reproduces every core count and the control separation. It explicitly does **not** replay the supplementary 1,628 randomized horizons or aggregate 211,663-site FFT total, so those remain m2-only computations rather than second-worker-certified claims. The correction to index pair $(3,4)$ was applied in this report after that review.

The browser's DOM appearance was not tested; Front 1 owns UI/control presentation and Ball-2 exports. No fresh-ruler predictive selection was performed in this front.

## Reproduce

From `.ultramath/smx1bpf5n/m2/`:

```bash
python3 ordered_light_audit.py --output ordered_light_audit.json
python3 -m pip install --target .scratch/pydeps quickjs==1.19.4
python3 native_engine_diff.py --output native_engine_diff.json
python3 review_m1_map.py --output review_m1_map.json
sha256sum -c SHA256SUMS
```

Observed runtimes here were about 46 seconds for the main exact suite, 21 seconds for the native diff, and under one second for the map review. The QuickJS dependency is local to this member's `.scratch/`; the two JSON outputs contain seeds and exact enumeration limits.

NEEDS: The exhaustive core now has m1's named independent replay, but the supplementary randomized-horizon and aggregate-FFT totals still need separate replay if they are to carry that status, and the lineage document is needed only to review its unstaged large-run claims.
FOR THE OWNER: The Ordered Light arithmetic is now independently certified with proofs and native tests, strengthening the instrument lane but changing no predictive score and making no h(N) prize advance.
