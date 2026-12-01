# MEETING 06 — m4: the cyclic $C(M)$ side of the modulus tradeoff

## 1. Prize path and evidence labels

**Prize path.** At a fixed modulus, $C(M)$ is exactly the first term in $C(M)+R(N,M)$. A proved deficit $P(M)-C(M)=c$ improves that term by $c$ at that modulus, and can change a minimizing modulus or the sharp finite bound. This front therefore tightens the second bridge only where the deficit is proved; it does **not** by itself prove $T(N)=\sqrt N+O(N^\varepsilon)$, nor prove that the bridge cannot attain it. The deletion term must still be analysed.

The labels below are consequential:

* **PROOF** — counting, semantic equivalence, completeness of my normalization, and the sparse parity-family argument in Section 5.
* **COMPUTATION, exact finite scope** — new exhaustive determination of $C(M)$ for every $101\le M\le156$, plus my independent full replay of m2's tradeoff curve.
* **COMPUTATION, external source plus local witness checks** — the landscape through $M=295$. A260999 supplies the maximum values; I checked every witness, but did not replay the published upper exclusions above $156$.
* **GUESS** — none. In particular, positive asymptotic density of deficit moduli is **UNKNOWN**, and no universal bound $P-C\le2$ is claimed.

## 2. Exact new computation: $C(M)$ through $M=156$

The accepted table ends at $100$. My exhaustive computation gives:

| moduli $M$ | $P(M)$ | $C(M)$ | $P-C$ | upper certificate |
|---|---:|---:|---:|---|
| 101–106 | 10 | 9 | 1 | no 10-mark set |
| 107–110 | 10 | 10 | 0 | 10-mark witness + counting |
| 111–119 | 11 | 10 | 1 | no 11-mark set |
| 120 | 11 | 11 | 0 | 11-mark witness + counting |
| 121–132 | 11 | 10 | 1 | no 11-mark set |
| 133 | 12 | 12 | 0 | 12-mark witness + counting |
| 134 | 12 | **10** | **2** | **no 11-mark set** |
| 135–155 | 12 | 11 | 1 | no 12-mark set |
| 156 | 12 | 12 | 0 | 12-mark witness + counting |

Thus the new range contains $48$ deficit-one moduli and one deficit-two modulus. In particular, the initial table's “$P$ or $P-1$” pattern does not persist: **$C(134)=10=P(134)-2$**. Also, $C$ itself is locally nonmonotone: $C(133)=12$ and $C(134)=10$.

Every row and its witness is in `C_table_101_156_exact.tsv`; every upper exclusion has a separate log in `search_logs/`. There are **49 complete infeasibility searches**, **7 ceiling witnesses**, no UNKNOWN results, and a total of **343,594,675,657** DFS nodes. All 56 displayed lower witnesses were checked directly. The seven no-search cases are $107,108,109,110,120,133,156$.

### Why this is an exact maximum computation

For $k$ marks, the $k(k-1)$ directed differences are distinct nonzero residues, so
$$k(k-1)\le M-1,\qquad C(M)\le P(M).$$
A valid $P$-mark witness therefore settles a ceiling row. At a deficit-one row my DFS excludes $P$ marks and a checked $(P-1)$-mark witness supplies the lower bound. At $M=134$, excluding 11 marks also excludes every larger set; the checked 10-mark witness settles the value.

The DFS searches sorted sets containing $\{0,1\}$ and maintains a bitset of used directed differences. Adding $x$ to a partial $A$ is allowed exactly when all $x-a$ and $a-x$ $(a\in A)$ are new and mutually distinct. This is precisely the cyclic-Sidon condition, and the increasing enumeration visits every partial set containing $\{0,1\}$.

The normalization loses no target set in the completed runs. Let $\varphi(M)$ count units. If a $k$-set had only non-unit differences, then
$$k(k-1)\le M-\varphi(M),$$
because there are only $M-\varphi(M)$ non-unit residues including zero. Every completed target satisfies the strict opposite inequality, recorded as `normalization_margin` in the table. Hence each target set has a unit difference $a-b$. Multiplying by its inverse and translating sends $(b,a)$ to $(0,1)$ while preserving directed-difference uniqueness. Sorting then gives a set in my search domain.

`test_dfs_semantics.py` independently compared the executable with literal subset enumeration for all $M=5..18$, $k\le6$, plus larger positive controls: **71/71 controls pass**. This is a reproducible exhaustive computation, not a SAT timeout or a failure-to-find argument.

### Literature cross-check, with correct scope

Buratti–Stinson, *New Results on Modular Golomb Rulers*, Theorem 2.3, classifies all modular Golomb rulers of order $k\le11$:
$$\operatorname{MGR}(10)=\{91\}\cup\{v:v\ge107\},$$
$$\operatorname{MGR}(11)=\{120,133\}\cup\{v:v\ge135\}.$$
Together with the preceding order classifications, these independently corroborate my upper exclusions through $134$. The primary source is [arXiv:2007.01908v2](https://arxiv.org/html/2007.01908v2), retained as `sources/buratti_stinson.html`.

A260999 describes maximal sets with distinct sums of any two elements. This is the same condition here. Indeed, $a+d=b+c$ rearranges to $a-b=c-d$; double-sum cases such as $2a=2c$ or $a+d=2b$ give respectively antipodal or three-term directed-difference collisions, and the converse rearrangement is immediate. My checker tested **all 294 published nontrivial witnesses** by raw directed differences, and all 295 rows including the trivial row by sums with doubles. All 94 values in the accepted $7..100$ table match A260999 exactly.

Sources: [A260999 values](https://oeis.org/A260999/b260999.txt) and [published witnesses](https://oeis.org/A260999/a260999_2.txt), retained under `sources/`.

## 3. The deficit landscape through $295$

For the larger landscape I use A260999's values, with the provenance limitation above. There are **25 maximal deficit runs within fixed $P$-bands**. Exact intervals are in `deficit_intervals_source.tsv`; compactly, writing $a..b$ for an inclusive interval:

```text
P-C=1:
22; 32..34; 43..47; 58..62; 74..79; 81..84;
92..106; 111..119; 121..132; 135..155;
158..159; 161..167; 169..182; 193..210; 225..240; 267..271.

P-C=2:
134; 157; 160; 184..192; 211..224;
241..254; 256..266; 274..287; 289..295.
```

The last two intervals are truncated by the source endpoint $295$, not asserted to end there. No larger deficit occurs in this finite table. The longest completed run is the deficit-one interval $135..155$ of length 21. The largest deficit-two runs have length 14. Exact prefix counts are:

| range | deficit-one | deficit-two | any deficit | exact fraction |
|---|---:|---:|---:|---:|
| 1..100 | 33 | 0 | 33/100 | 33/100 |
| 101..156 (my exact range) | 48 | 1 | 49/56 | 7/8 |
| 101..200 | 79 | 12 | 91/100 | 91/100 |
| 201..295 | 31 | 60 | 91/95 | 91/95 |
| 1..295 | 143 | 72 | 215/295 | **43/59** |

These increasing finite fractions do **not** establish positive asymptotic density. They describe one deterministic finite prefix, and the final $P=17$ band is incomplete. `P_band_summary_source.tsv` gives every band's counts and ceiling moduli.

## 4. Relation to Singer, Bose–Chowla, and Ruzsa moduli

The construction-base moduli are ceiling spikes, not deficit examples. Every represented base modulus has $C=P$ in the checked source table:

| family | base moduli within $M\le295$ |
|---|---|
| Singer $q^2+q+1$ | 7, 13, 21, 31, 57, 73, 91, 133, 183, 273 |
| Bose–Chowla $q^2-1$ | 3, 8, 15, 24, 48, 63, 80, 120, 168, 255, 288 |
| prime Ruzsa $p^2-p$ | 2, 6, 20, 42, 110, 156, 272 |

The full $q$, mark-count, $P$, $C$, deficit, and successor table is `family_moduli_source.tsv`. The geometry of the intervals is now explicit:

* deficit $43..47$ ends at Bose $48$;
* Singer $57$ is followed by deficit $58..62$, then Bose $63$ returns to ceiling;
* Singer $73$ is followed by $74..79$, Bose $80$ is a ceiling spike, then $81..84$ is deficient;
* Singer $91$ is followed by $92..106$;
* Bose $120$ is the sole ceiling modulus in the whole $P=11$ band $111..132$;
* Singer $133$ is followed by $C(134)=P-2$, and Ruzsa $156$ returns to ceiling;
* Bose $168$, $255$, and $288$, and Singer $183$ and $273$, are later ceiling spikes.

Every Singer successor $q^2+q+2$ represented for $q\ge4$ is below ceiling in this finite table, namely $22,32,58,74,92,134,184,274$. This is an observation in the stated range, not a theorem for every prime power.

**Cross-answer to Front 2.** m3's per-ruler Singer/Bose lower bound at the original modulus does not gain from these deficits: there $C=P$, and the correct cardinality argument gives $C+\rho\ge k$ and $P+\rho\ge k$ separately. A deficit at a nearby sliding modulus may improve that particular cell, but it cannot alter the exact per-ruler minimum already attained at the base modulus, and nothing here exchanges the per-ruler minimum with the global maximum defining $R(N,M)$.

## 5. Infinite deficit families, but no positive-density conclusion

There is a rigorous general mechanism behind some intervals. Let $A$ be a $k$-mark modular ruler at $M=k^2-k+2\ell$, and let its **leave** be the unused residues. The leave has size $2\ell$, contains $0,M/2$, and is negation-closed.

For $M\equiv0\pmod4$, let $2i$ be the number of odd leave elements. If $a,b$ count even and odd marks, then counting odd directed differences gives $2ab=M/2-2i$. Since $a+b=k$, the discriminant
$$(a-b)^2=k^2-4ab=k-2\ell+4i$$
must be square for some $0\le i\le\ell-1$. This is Buratti–Stinson's Theorem 3.6 in the case needed here; the derivation is elementary.

A useful sparse family follows. Put
$$k=4t^2+4t+4,\qquad M=k^2-k+4s,\qquad1\le s\le t.$$
Here $\ell=2s$ and $M\equiv0\pmod4$. The candidate discriminants are $k-4s+4i$, $0\le i<2s$, all divisible by four, and
$$(2t)^2<k-4s\le k-4s+4i\le k+4s-4<(2t+2)^2.$$
A square divisible by four is an even square, so none lies strictly between these consecutive even squares. Hence no $k$-mark ruler exists, while $P(M)=k$; therefore **$C(M)\le P(M)-1$ at infinitely many $M$**. For $t=1$ this says $C(136)\le11$, independently confirmed by my exact $C(136)=11$. For $t=2$ it excludes 28 marks at $M=760,764$. `verify_parity_family.py` checks the arithmetic for $t\le20$.

However, this particular mechanism has zero asymptotic density: through scale $O(T^4)$ it supplies only $O(T^2)$ moduli. Other mechanisms could of course supply more. Consequently it neither proves positive density nor repairs the finite-prefix extrapolation. **Whether the density of $\{M:C(M)<P(M)\}$ stays positive is unanswered by this work.**

## 6. Effect on $T(N)$ and named cross-review of Front 1

For fixed known $R(N,M)$,
$$C(M)+R(N,M)=P(M)+R(N,M)-\bigl(P(M)-C(M)\bigr).$$
Thus a deficit $c$ gives exactly $c$ marks of improvement at that modulus. In the checked source range $c\le2$, but no universal bounded-deficit claim follows. In particular, these finite additive improvements do not decide the asymptotic deletion problem.

I cross-reviewed m2's exact Front-1 report with independently written code. `review_front1.cpp` recomputed the full ruler census and wrap transversals; `compare_front1.py` checked raw directed differences and derived the curve afresh. The replay found:

* all **1,254** $R(N,M)$ cells, all **44** $h(N)$ values and node counts, and every complete argmin set agree with m2;
* **1,210** nonzero deletion certificates and **20,730** smaller raw deletion subsets pass (the other 44 cells have $R=0$);
* exact $C$ beats the corresponding $P$-only requested-window optimum by one at
  $N=21,22,28,35,36,43,44,45,46,47$;
* it beats the extended-window $P$-only optimum by one at
  $N=17,22,23,24,30,31,38,39,40,41,42,46,47,48,49,50$;
* of 15 strict no-wrap extension improvements, 13 use $C=P-1$ at that endpoint and the other two ($N=14,15$) use $C=P$.

The named review is `CROSS_REVIEW_FRONT1_m2.md`; its machine-readable result is `review_front1_summary.json`. It independently confirms m2's minimum squared ratio $16/11$ at $N=11$, no normalized ratio below $6/5$, and 92 strict increases of $R$ inside the requested windows. The $C\le100$ upper exclusions remain the coordinator-accepted input to that review, not something it claims to redo.

## 7. Reproduction and artifact map

Core new computation:

* `cm_sidon_dfs.cpp`, `search_jobs_all.tsv`, `search_logs/`, `C_table_101_156_exact.tsv`;
* `map_c.py`, `map_summary.json`, `C_table_1_295_source.tsv`, `deficit_intervals_source.tsv`, `P_band_summary_source.tsv`, `family_moduli_source.tsv`, `leave_parity_source.tsv`;
* `test_dfs_semantics.py`, `verify_parity_family.py`;
* `review_front1.cpp`, `compare_front1.py`, `review_front1_cells.tsv`, `review_front1_summary.json`, `CROSS_REVIEW_FRONT1_m2.md`;
* `sources/` retains the three primary-source downloads with hashes included in `SHA256SUMS`.

From this directory, `./run_all.sh` rebuilds both programs and both reviews, rebuilds all tables from the retained logs, and checks hashes. `REPEAT_SEARCH=1 WORKERS=4 ./run_all.sh` additionally repeats all 49 exclusions into `replay_logs/` and compares status, node counts, and normalization while ignoring timings, preserving the pinned evidence. The retained searches total about 7,740 recorded CPU seconds. The independent Front-1 census itself takes about 42 seconds here. `sha256sum -c SHA256SUMS` is the final integrity check.

NEEDS: A named second worker should replay the 49 $C(M)$ upper exclusions, especially $M=134$ and $155$, and the external $157..295$ upper values must remain source-labelled until independently replayed.

FOR THE OWNER: Exact $C(M)$ now extends through $156$ with a deficit two at $134$ and many one-mark bridge gains, but these bounded finite gains neither close the asymptotic deletion gap nor establish positive density of deficit moduli.
