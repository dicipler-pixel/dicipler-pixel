# MEETING S8 — BUILDER: crowding ledger, exact budgets, and proofs

## Outcome

**PASS for the two frozen seed statements, with zero violations on the 12 staged rulers at both radii.** The implementation produced 24 ruler/radius ledgers, checked every unordered pair of distinct mark centers, checked the reflection row by row, and re-derived general proofs rather than inferring them from the finite run. The bucket/shuffle lane is **DIAGNOSTIC — STOP** under frozen §5; no new bound-facing claim is made.

- Frozen spec: `S8_SPEC.md`, SHA-256 `7959b4664490738df5e31e2dbc5decbf26806e68e38bca043260db2e37b2c215` (recomputed and matched).
- Input JSON: SHA-256 `b8387531de1013eeb8eea2f64df625510e98392396a864e1d4bd7bd68c6f7fa6`.
- Arithmetic: Python arbitrary-precision integers only. No floats or floating ratios occur in `S8_pairs.json`; `replay_s8.py` recursively rejects any float in that file.
- Code follows the required naming separation: `rad` is the radius and `rt` is the right-count.

**Declared-file discrepancy (COMPUTATION).** The operative JSON stages team-table rulers for $k=8,\ldots,16$ ($D=34,44,55,72,85,106,127,151,177$) and Singer cuts $q=2,3,5$ with $D=3,9,18$. The abbreviated prose saying $k=8,\ldots,13$ or Singer $D=6,12,30$ does not describe those actual coordinates. This run uses the hashed JSON, with no ruler added, removed, repaired, or rescaled.

## Frozen expression and one necessary diagnostic interpretation

For each mark, $L$ counts earlier marks and $Rt$ later marks at distance at most `rad`. The recorded fields are $I=Rt-L$, $c=L+Rt$, bucket `"0-1"`/`"2"`/`">=3"`, and sign class `neg`/`zero`/`pos`. The two radii are exactly

$$R=\max(1,\lfloor D/k\rfloor),\qquad R_2=\max(1,\lfloor D/(2k)\rfloor).$$

The spec uses but does not define **boundary class**. Before scoring and independently of the results, this builder operationalized it as **endpoint** ($i=0$ or $i=k-1$) versus **interior** (all other marks), solely for the diagnostic joint shuffles. `S8_shuffle_bin_log.csv` was written before ledger scoring and records the bin sizes $(2,k-2)$ for every row, seed 8301, and 40 shuffles. This interpretation cannot change the requested nine-cell shuffle comparison: Theorem 4 below proves that every joint shuffle preserves those cell counts for *any* boundary-class grouping.

For interval cardinality, $|I|$ means the number of **integers** in the closed interval. Thus $|[x,y]\cap\mathbb Z|=y-x+1$ for integer $x\le y$; the same convention applies to a union of intervals. This is the reading compatible with the frozen bound $|I|\le4R+1$ and the distinct integer distances.

## Exact finite verification (COMPUTATION, scope: the 12 JSON rulers at both radii)

The principal counts are:

| Check | Exact count | Failures |
|---|---:|---:|
| Ruler/radius rows | 24 | 0 invalid staged rulers |
| Original per-mark ledger rows | 242 | 0 ledger/replay mismatches |
| Reflection mark cases | 242 | 0 |
| Unordered mark-center pairs $(a,b)$, including nonqualifying rows | 1,296 | 0 missing cases |
| Ordered disjoint neighborhood pairs on which the union budget applies | 1,180 | 0 |
| Supplemental two-selected-cross-block-pair collections | 7,002 | 0 |
| Short-pair incidence cases | 103 | 0 |
| Joint shuffles | 960 = 24 × 40 | 0 |
| Shuffle cells explicitly reported, including `EMPTY` | 8,640 = 960 × 9 | 0 mismatches |
| Observed and reflection cells explicitly reported | 216 + 216 | 0 mismatches |

A **two-selected-cross-block-pair collection** consists of two qualifying neighborhood pairs $(U,V)$ and $(U',V')$ for which all four blocks are pairwise disjoint. For each, the audit checks unique cross-mark pairs, globally distinct cross distances, containment in the two closed intervals, and $\sum|U||V|\le|\bigcup I_{pq}\cap\mathbb Z|$. This supplemental finite check is not represented as an enumeration of every collection of every size; Theorem 2 proves the general collection statement.

For every one of the 1,296 center pairs, `S8_union_cases.csv` retains $U,V$, the disjointness flags, and (when applicable) the products, all cross separations, interval endpoints, integer cardinality, and every Boolean check. Nonqualifying pairs remain present with blank union-budget fields rather than disappearing from the denominator.

### Per-row budget counts

`short` is simultaneously the number of short mark pairs, the number of distinct short distances, $\sum L$, and $\sum Rt$; in particular it never exceeds `rad`. All failure columns are zero on every row.

| Ruler | Radius | rad | Center pairs | Ordered-disjoint union cases | Two-pair collections | short |
|---|---|---:|---:|---:|---:|---:|
| team-opt-k8 | PRIMARY | 4 | 28 | 24 | 15 | 4 |
| team-opt-k8 | SECONDARY | 2 | 28 | 26 | 45 | 2 |
| team-opt-k9 | PRIMARY | 4 | 36 | 31 | 39 | 4 |
| team-opt-k9 | SECONDARY | 2 | 36 | 34 | 105 | 2 |
| team-opt-k10 | PRIMARY | 5 | 45 | 38 | 69 | 5 |
| team-opt-k10 | SECONDARY | 2 | 45 | 43 | 210 | 2 |
| team-opt-k11 | PRIMARY | 6 | 55 | 48 | 105 | 6 |
| team-opt-k11 | SECONDARY | 3 | 55 | 51 | 420 | 3 |
| team-opt-k12 | PRIMARY | 7 | 66 | 58 | 105 | 7 |
| team-opt-k12 | SECONDARY | 3 | 66 | 63 | 378 | 3 |
| team-opt-k13 | PRIMARY | 8 | 78 | 70 | 105 | 8 |
| team-opt-k13 | SECONDARY | 4 | 78 | 73 | 714 | 4 |
| team-opt-k14 | PRIMARY | 9 | 91 | 80 | 225 | 9 |
| team-opt-k14 | SECONDARY | 4 | 91 | 86 | 1,134 | 4 |
| team-opt-k15 | PRIMARY | 10 | 105 | 94 | 420 | 10 |
| team-opt-k15 | SECONDARY | 5 | 105 | 100 | 990 | 5 |
| team-opt-k16 | PRIMARY | 11 | 120 | 108 | 420 | 11 |
| team-opt-k16 | SECONDARY | 5 | 120 | 115 | 1,485 | 5 |
| singer-cut-q2 | PRIMARY | 1 | 3 | 2 | 0 | 1 |
| singer-cut-q2 | SECONDARY | 1 | 3 | 2 | 0 | 1 |
| singer-cut-q3 | PRIMARY | 2 | 6 | 3 | 0 | 2 |
| singer-cut-q3 | SECONDARY | 1 | 6 | 5 | 0 | 1 |
| singer-cut-q5 | PRIMARY | 3 | 15 | 12 | 3 | 3 |
| singer-cut-q5 | SECONDARY | 1 | 15 | 14 | 15 | 1 |

The ordinary Golomb checks passed independently of the ledger. In addition, each staged Singer $q$ was checked modulo $v=q^2+q+1$: its $q(q+1)=v-1$ directed modular differences cover every nonzero residue exactly once, which verifies both orientations. This modular check is separate from the ordinary unwrapped Golomb-ruler check.

## Re-derived proofs (PROOF, all valid normalized Golomb rulers)

### Theorem 1 — one ordered disjoint cross-block union budget

Let $U,V$ be subsets of a Golomb ruler with $\max U<\min V$, and suppose $U\subset[a-R,a+R]$, $V\subset[b-R,b+R]$. Define

$$S=\{v-u:u\in U,\ v\in V\},\qquad I=[\min V-\max U,\ \max V-\min U].$$

If $v-u=v'-u'$, the Golomb property says the unordered endpoint pairs agree; since $u<v$ and $u'<v'$, this gives $(u,v)=(u',v')$. Hence $S$ has exactly $|U||V|$ elements. Every such separation obeys

$$\min V-\max U\le v-u\le\max V-\min U,$$

so $S\subset I\cap\mathbb Z$. Consequently

$$|U||V|=|S|\le|I\cap\mathbb Z|.$$

Finally, writing $w(X)=\max X-\min X$,

$$|I\cap\mathbb Z|=w(U)+w(V)+1\le2R+2R+1=4R+1.$$

This proves both $ |U||V|\le|I|$ and $|I|\le4R+1$ with the declared integer-cardinality convention. Disjointness alone is not used as a substitute for orderedness: $\max U<\min V$ makes every cross separation positive and identifies each unordered pair's orientation. This proof applies to arbitrary centers, not just the mark centers used in the finite audit.

### Theorem 2 — collections of pairwise disjoint ordered blocks

Let blocks $B_1,\ldots,B_m$ be pairwise disjoint subsets of a Golomb ruler. Choose distinct ordered block pairs $(p,q)$ with every element of $B_p$ left of every element of $B_q$. For each chosen pair put

$$S_{pq}=\{y-x:x\in B_p,y\in B_q\},\qquad I_{pq}=[\min B_q-\max B_p,\ \max B_q-\min B_p].$$

Each Cartesian product $B_p\times B_q$ contains each of its cross-mark pairs once. Different selected block pairs cannot share a cross-mark pair: pairwise block disjointness means two distinct marks determine the unique two blocks to which they belong. Theorem 1 applies within each selected pair, and the global Golomb property makes all cross separations distinct even across different selected pairs. Therefore

$$\sum_{(p,q)}|B_p||B_q|
 =\left|\bigcup_{(p,q)}S_{pq}\right|
 \le\left|\bigcup_{(p,q)}I_{pq}\ \cap\ \mathbb Z\right|.$$

This is precisely the frozen cross-block union budget; overlap among the *intervals* is handled by taking their union, not by adding their cardinalities.

### Theorem 3 — incident budget and reflection

Let $P_R=\{\{u,v\}\subset A:u<v,\ v-u\le R\}$. Each pair in $P_R$ contributes exactly one to $Rt(u)$ and exactly one to $L(v)$, and no other pair contributes to either sum. Hence

$$\sum_aRt(a)=\sum_aL(a)=|P_R|.$$

The map $\{u,v\}\mapsto v-u$ is injective by the Golomb property and lands in $\{1,\ldots,R\}$. Thus $|P_R|$ is also the number of distinct short distances and is at most $R$, with equality possible only when every distance $1,\ldots,R$ occurs.

Under reflection $a\mapsto D-a$, the marked order reverses and distances are unchanged. At the reflected mark,

$$L_{\mathrm{ref}}(D-a)=Rt_A(a),\qquad Rt_{\mathrm{ref}}(D-a)=L_A(a).$$

Therefore $c$ and its bucket are invariant and $I_{\mathrm{ref}}(D-a)=-I_A(a)$, so `neg` and `pos` exchange while `zero` remains fixed. The run checks these identities mark by mark, rather than assuming them.

### Theorem 4 — exact shuffle invariance and the diagnostic obstruction

A joint shuffle permutes whole pairs $(L,Rt)$ within bins. It therefore preserves the multiset of all pairs in the ruler/radius row, regardless of how bins are defined. Every count of a joint property of $(L,Rt)$—in particular each of the nine crowding-bucket × imbalance-class cells—is exactly invariant, including whether the cell is empty. This is why all 8,640 shuffled cell counts agree with their observed rows.

This certifies an obstruction to using **this particular nine-cell table and joint-shuffle comparison** as evidence of an association gain. It does not claim that no richer external response or higher-order functional of the labels could ever carry information. No such response or tighter all-$k$ inequality was supplied, so frozen §5 requires the bucket association lane to remain DIAGNOSTIC and stop.

## Verification chain, controls, and preserved failure

**Optimal positive control (COMPUTATION, limited scope).** `team-opt-k8` agrees coordinate for coordinate with the frozen table entry $[0,1,4,9,15,22,32,34]$, has $D=34$, and passes a fresh all-pairs Golomb validity check. This is a validity/table-consistency control, **not a newly derived optimality proof**.

**Intentional false certificate (COMPUTATION).** `S8_false_certificate.json` submits the false claim that $[0,1,2,4]$ is a valid Golomb ruler. The verifier rejects it and preserves both exact reasons: distance 1 occurs on $[0,1]$ and $[1,2]$; distance 2 occurs on $[0,2]$ and $[2,4]$. It is excluded from all 12-ruler aggregates.

**Development failure preserved and fixed (COMPUTATION).** Before any final ledger/budget/bucket results were written, the supplemental collection assertion caught an implementation bug on `team-opt-k8:SECONDARY`: unsorted intervals $[8,9]$ and $[7,7]$ were assigned integer-union size 2 instead of 3. The helper failed to move the left endpoint when the second interval extended left. The correct set is $\{7,8,9\}$. This was a checker defect, not a seed counterexample; it aborted the run, is recorded in `S8_development_failures.json`, and is now a regression assertion in both implementations. The corrected build and replay both return 3.

**Builder's second-implementation replay (COMPUTATION).** `python3 replay_s8.py` passes without importing `build_s8.py`. It directly recomputes all 242 marks, 1,296 pair cases, 1,180 qualifying union cases, 7,002 two-pair collections, 103 short pairs, 242 reflection cases, and 960 shuffles; checks the modular Singer property and CSV arities along with explicit `EMPTY` statuses across all 9,072 bucket CSV rows. See `S8_replay.json`. This is an internal robustness replay, not the required named-second-worker review.

**Named m2 replay and two presentation fixes (COMPUTATION).** M2's separate `review_builder.py` independently regenerated every full JSON row and all five CSVs, with a pointwise integer-set implementation of interval unions. Its first run found zero mathematical discrepancies but flagged two presentation defects: the report edit had made one manifest hash stale, and bucket CSV serialization placed shuffles before observed/reflection instead of the independent serializer's observed/reflection/shuffles order. Both are preserved in `S8_development_failures.json`; the CSV order was corrected without changing `S8_pairs.json` (still SHA-256 `c8b7707cfe8a26498005c5faa43fd04018bff21d47a045cee40106159a2f968e`), and the manifest is regenerated after final prose. The current verdict is in m2's `S8_builder_review_m2.json`; m2 also reviewed the proofs and expressly retained the finite two-pair scope reservation and the Python-version scope of matching the random stream.

## Claim grades and stop/go disposition

| Claim | Grade and exact scope |
|---|---|
| One-pair and collection union budgets; incident budget; reflection identities | **PROOF** — every valid normalized Golomb ruler and every applicable radius |
| All finite checks and tabulated counts in this report | **COMPUTATION** — the exact 12 JSON rulers at both frozen radii |
| Singer modular coverage | **COMPUTATION** — exactly $q=2,3,5$ at the staged coordinates |
| Joint-shuffle invariance of the nine-cell table | **PROOF** — every joint permutation and every boundary-bin definition |
| Bucket associations yielding a tighter all-$k$ bound | **OPEN / NOT CLAIMED**; this pilot's table/shuffle lane is **DIAGNOSTIC, STOP** |
| Any diameter law, $h(N)$ statement, or prize implication | **NOT CLAIMED** |

No held-out association is promoted, no bound is fitted after seeing the rows, and no further association compute is recommended under the frozen stop/go rule.

## Artifact guide and reciprocal reviews

- `build_s8.py` — frozen-expression implementation and assertions.
- `S8_pairs.csv` — 242 per-mark ledger rows with reflection data.
- `S8_pairs.json` — complete ledgers, all pair cases, budgets, cells, permutations, controls, and Singer checks.
- `S8_union_cases.csv` — all 1,296 center-pair cases, including nonqualifying ones.
- `S8_budgets.csv` — the 24 per-row budget summaries above.
- `S8_bucket_tables.csv` — 9,072 observed/reflection/shuffle cells with explicit `EMPTY` statuses.
- `S8_shuffle_bin_log.csv` — bin sizes written before scoring.
- `S8_false_certificate.json`, `S8_development_failures.json` — negative control and preserved implementation failure.
- `replay_s8.py`, `S8_replay.json` — second-implementation replay and receipt.
- `review_breaker.py`, `S8_breaker_review.json`, `S8_breaker_crossreview.md` — m1's independent replay and named review of m2's witnesses.
- `SHA256SUMS` — exact file hashes (generated after the final report/review updates).

**Named second-worker review by m2:** m2 owns `.ultramath/smx1u3jh7/m2/review_builder.py` and files the machine verdict in `.ultramath/smx1u3jh7/m2/S8_builder_review_m2.json`, with its proof review in `MEETING_S8_breaker.md`. Its initial two presentation findings and their fixes are disclosed above; the receipt at that path, rather than this prose, carries the current replay verdict.

**Builder's cross-review of breaker m2:** **ARTIFACT AND FINAL-PROSE PASS.** m1's independent `review_breaker.py` recomputed all seed counts and attack aggregates, directly checked all four canonical witnesses, and exactly regenerated all 84 modular failure rows; see `S8_breaker_crossreview.md` and `S8_breaker_review.json` (issues: none). M2's final report was then read in full: its proof scopes, four violated rows, modular one-mark-cut limitation, controls, and stop/go disposition agree with those replayed artifacts, with no substantive issue found.

NEEDS: The coordinator should independently rerun both workers' verifiers and inspect the final reciprocal review receipts.
FOR THE OWNER: Use the two budgets as proved baselines, retain the exact ledgers and controls, and stop the bucket-association lane as diagnostic.
