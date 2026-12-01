# MEETING_ORDERINV_m2 — exhaustive independent order-invariant computation

## Outcome

**COMPUTATION (all four declared anchored pools; all rows independently replayed by named worker m4):** \(m^*\) is emphatically **not** the least-repeated-distance statistic on the two nonempty-ruler pools. They differ on \(1035/1820=207/364\) atoms of \((6,17)\) and on \(30026/53130=15013/26565\) atoms of \((7,26)\), approximately \(56.8681\%\) and \(56.5142\%\). Predeclared kill criterion **(ii) does not fire**. This is not an overall acquittal: criteria (i) and (iii), and the \(N=24\) scope question, belong to the separate proof/audit lanes and are not decided by this computation.

**PROOF (every nonempty anchored ruler set):** \(m^*(A)\leq\operatorname{lrd}(A)\), and \(m^*(A)=\infty\) exactly when \(A\) itself is a genuine ruler. Empty-ruler pools remain **UNDEFINED**, not infinite.

## Exact definition and conventions

For \(A=(a_0,\ldots,a_{k-1})\), \(0=a_0<a_1<\cdots<a_{k-1}=D\), and \(1\leq m\leq D\),

$$R_m(A)=\{(i,j,d):0\leq i<j<k,\ a_j-a_i=d,\ d\leq m\}.$$

* `(i,j)` refers to sorted-mark indices, so the record is position-aware. Equality is exact set equality of integer triples, not equality of distance multisets.
* All pairs are retained. In particular, pairs touching \(a_0=0\) or \(a_{k-1}=D\) are retained, as is \((0,k-1,D)\) at level \(D\).
* Level 0 is excluded; since it is empty for every atom, this changes no first positive separation level.
* Reversals are distinct atoms and distinct rulers. Atom indices are zero-based in lexicographic tuple order. If several rulers have equally long matching prefixes, `critical_ruler` is the lexicographically least longest survivor, and `last_match` is its last matching level.
* For nonempty \(G(k,D)\), \(m^*\) is the first \(m\) for which no ruler has the same level-\(m\) record. `INF` means some ruler matches through every level. For an empty \(G(k,D)\), the value is `UNDEFINED`.
* `least_repeat` is the least distance realised by at least two distinct index pairs, or `INF` if none. `agrees=YES` uses finite integer equality and also the declared convention `INF=INF`; strict disagreements are `NO`. On empty-ruler pools it is `NA_UNDEFINED`.

These conventions and the kill criteria were fixed in [PREDECLARATION.md](PREDECLARATION.md) before the first statistic was run.

## Two short proofs

**PROOF — max-first-bad identity and least-repeat bound.** For ruler \(G\), let \(f_G(A)\) be the first distance layer \(d\) at which the set of index pairs realising \(d\) differs between \(A\) and \(G\), or \(\infty\) if there is no such layer. Since records are nested, \(R_m(A)=R_m(G)\) iff \(m<f_G(A)\). Hence no ruler matches at level \(m\) iff \(m\geq\max_G f_G(A)\), so

$$m^*(A)=\max_G f_G(A).$$

If \(r=\operatorname{lrd}(A)\) is finite, at layer \(r\), \(A\) has at least two index pairs while a genuine ruler has at most one. Thus \(f_G(A)\leq r\) for every \(G\), proving \(m^*(A)\leq r\). In particular no \(m^*>\operatorname{lrd}\) witness exists.

**PROOF — saturation and infinite status.** At level \(D\), triples \((0,j,a_j)\) for every \(j>0\), together with \(a_0=0\), reconstruct all the marks. Consequently a full-record match with a ruler forces \(A=G\). Therefore every non-ruler has finite \(m^*\), while every ruler matches itself at all levels and has infinite \(m^*\). Also `least_repeat=INF` exactly for rulers, by definition.

## Data and computation

**COMPUTATION:** I enumerated every \((0,)+c+(D,)\), where \(c\) is a lexicographic combination of \(k-2\) marks from \(1,\ldots,D-1\), and independently tested every ruler for \(k(k-1)/2\) distinct differences. Counts are exactly:

| pool | anchored atoms \(\binom{D-1}{k-2}\) | genuine rulers |
|---|---:|---:|
| (6,17) | 1,820 | 8 |
| (7,26) | 53,130 | 14 |
| (7,24) | 33,649 | 0 |
| (8,33) | 906,192 | 0 |

For calibration, the independently enumerated oriented rulers agree exactly, modulo reversal, with the existing `b_census/6_17.txt` (4 rows) and `b_census/7_26.txt` (7 rows). The new `rulers_*.csv` files list every oriented ruler. No table of optimal rulers was trusted.

Every atom was computed twice: Method I evaluates the max-first-bad identity using exact integer bitmasks; Method II constructs literal frozen sets of \((i,j)\) pairs and filters the ruler candidates level by level. The full tuples `(mstar,least_repeat,critical_ruler,last_match)` had to agree on every atom. A third set-based calculation independently checked every least repeat, and all distributions were rebuilt by re-reading every output CSV atom. Any mismatch aborted the run.

## Full marginal distributions

**COMPUTATION (scope: the complete pools above):** Each entry is `value : exact atom count`; `INF` and `UNDEFINED` are distinct.

### \(m^*\)

| pool | full distribution |
|---|---|
| (6,17) | 1:1490, 2:246, 3:52, 4:20, 5:4, INF:8 |
| (7,26) | 1:37626, 2:12592, 3:2462, 4:296, 5:88, 6:44, 7:8, INF:14 |
| (7,24) | UNDEFINED:33649 |
| (8,33) | UNDEFINED:906192 |

### Least repeated distance

| pool | full distribution |
|---|---|
| (6,17) | 1:665, 2:445, 3:361, 4:181, 5:112, 6:16, 7:26, 8:6, INF:8 |
| (7,26) | 1:18246, 2:12381, 3:9696, 4:5623, 5:3708, 6:1786, 7:954, 8:336, 9:180, 10:86, 11:64, 12:24, 13:32, INF:14 |
| (7,24) | 1:13181, 2:8456, 3:6111, 4:3151, 5:1746, 6:556, 7:308, 8:80, 9:36, 10:16, 11:8; no INF |
| (8,33) | 1:357182, 2:226282, 3:157017, 4:84113, 5:48316, 6:19750, 7:8682, 8:2934, 9:1188, 10:424, 11:206, 12:62, 13:24, 14:8, 15:2, 16:2; no INF |

### Agreement and complete joint data

| pool | YES | NO (necessarily \(m^*<\operatorname{lrd}\)) | NA_UNDEFINED | differing fraction |
|---|---:|---:|---:|---:|
| (6,17) | 785 (including 8 INF) | 1,035 | 0 | 207/364 |
| (7,26) | 23,104 (including 14 INF) | 30,026 | 0 | 15013/26565 |
| (7,24) | 0 | 0 | 33,649 | undefined |
| (8,33) | 0 | 0 | 906,192 | undefined |

The **full joint \((m^*,\operatorname{lrd})\) distributions**, not only the marginals, are in `joint_distribution_6_17.csv`, `joint_distribution_7_26.csv`, `joint_distribution_7_24.csv`, and `joint_distribution_8_33.csv`. The per-atom values for all 992,791 pooled atoms are in `atoms_*.csv`.

## Question (b): exact witnesses both ways

**COMPUTATION, independently rechecked by direct level filtering:** agreement and strict inequality both occur with a nonempty matched prefix.

* **Strict witness, (6,17):** \(A=(0,1,3,6,9,17)\), \(m^*=2<3=\operatorname{lrd}\). Its distance-1 pair is \((0,1)\). Exactly the four rulers beginning \((0,1,\ldots)\) survive level 1. At distance 2, \(A\) has pair \((1,2)\), while the four survivors respectively have \((3,4),(4,5),(3,4),(3,4)\). Hence none survives level 2. Distance 3 is the first repeat, realised by \((0,2),(2,3),(3,4)\). The displayed critical ruler is \((0,1,4,10,12,17)\), with `last_match=1`.
* **Strict witness, (7,26):** \(A=(0,1,3,6,9,12,26)\), \(m^*=2<3=\operatorname{lrd}\). Exactly the six listed rulers beginning \((0,1,\ldots)\) survive level 1. At distance 2, \(A\) has \((1,2)\); their pairs are respectively \((5,6),(3,4),(5,6),(5,6),(2,3),(5,6)\), so all fail. Distance 3 is repeated by \((0,2),(2,3),(3,4),(4,5)\). The critical ruler is \((0,1,5,8,14,24,26)\), with `last_match=1`.
* **Nontrivial equality witness, (7,26):** \(A=(0,1,3,5,7,9,26)\), \(m^*=\operatorname{lrd}=2\). The same six rulers survive level 1, but at distance 2 the atom has four pairs \((1,2),(2,3),(3,4),(4,5)\), which no ruler can match. This also explains why the two statistics often agree even though they are different measurements.

Machine certificates for the first finite equality and first strict witness in both nonempty pools are in `witness_certificates.csv`; additional finite equality values can be inspected directly in `atoms_*.csv`.

## Deliberate false certificate — caught

**COMPUTATION:** `DELIBERATE_FALSE_wrong_mstar` in `witness_certificates.csv` takes the genuine strict \((7,26)\) witness above but falsely claims \(m^*=3\) and `last_match=1`. The independent direct-record check recomputed \(m^*=2\), rejected the certificate, and wrote the mismatch to `validation_m2.log`. The check compares claimed and actual values; it does not merely trust the row's `expected_valid=FALSE` label.

**REPAIR:** The first complete run stopped during certificate validation because one in-memory integer `last_match` was compared to a CSV string. I fixed the serialization at the comparison boundary and reran the entire computation and all assertions; the second run passed. No failed assertion was suppressed.

## Empty-ruler scope

**COMPUTATION:** The independent exhaustive enumerations found zero rulers for both \((7,24)\) and \((8,33)\), as declared. Therefore all 33,649 and 906,192 respective atoms have `mstar=UNDEFINED`, not `INF`. Their least-repeat distributions are genuine computed statistics, but no agreement/disagreement verdict is defined. This distinction is explicit in every per-atom row.

## Kill audit and limits of this lane

* **(ii) numerical kill — COMPUTATION: NOT TRIGGERED.** The exact differing counts are 1,035 and 30,026, vastly above 1% on each pool. The statistic also has a proved strict one-sided relationship to least repeat rather than being an unrelated synonym.
* **(i) difference-multiset function — OPEN in this lane.** A distribution comparison with least repeat does not prove or refute dependence on the whole difference multiset. The designated proof/N=24 lane must answer this.
* **(iii) rho-hypergraph reduction — OPEN in this lane.** No reduction is asserted or ruled out by this computation.
* **(c) N=24 pair — OPEN in this lane.** I did not relabel \(D=26\) or either zero-ruler pool as the cyclic \(N=24\) problem. The pair must be reconstructed at its own \((k,D)\), and an empty anchored ruler set there would be a scope answer, not a separation win.
* No \(h(N)\) claim is made.

## Reproduction and file map

From this directory, `python3 order_invariant_m2.py` regenerates the per-atom CSVs, rulers, all distributions, witnesses, false-certificate rejection, `summary.json`, and `validation_m2.log`. The successful second run took about 29 seconds and uses only Python's standard library with exact integers and `Fraction`. `sha256sum -c SHA256SUMS` checks the delivered files.

* `atoms_{6_17,7_26,7_24,8_33}.csv`: every atom, least repeat, \(m^*\), agreement, critical ruler, last match.
* `distribution_{mstar,least_repeat,agreement}_*.csv` and `joint_distribution_*.csv`: complete summaries.
* `rulers_*.csv`: independently enumerated oriented ruler sets (including empty headers where appropriate).
* `witnesses.csv`, `witness_certificates.csv`, `validation_m2.log`, `run_m2.log`, `crosscheck_m4.log`: witnesses and executable audit trail.
* `summary.json`: exact machine-readable counts and reduced disagreement fractions.

**VALIDATION STATUS: PASS, INCLUDING NAMED SECOND WORKER ON ALL FOUR POOLS.** Internal dual-method and CSV-reread checks pass. Worker **m4**, using separately written direct-set and bitmask code without reading or importing m2's source, independently replayed every pool (board finding **d3/f7**; `replay_m2_m4.py`, `m4_second_worker_replay.json`). The replay matched all 1,820, 53,130, 33,649, and 906,192 per-atom rows respectively. Nonempty-pool comparisons include \(m^*\), least repeat, agreement, critical ruler, and last match; m4's own two methods also agree on every nonempty-pool atom. Both zero-ruler pools independently re-enumerated to zero. `crosscheck_m4.log` records the named replay and artifact locations; the m4 JSON records my input CSV hashes and `all_four_pools_row_by_row_match=true`.

NEEDS: final integration with the proof verdicts for kill criteria (i)/(iii) and the N=24 pair; no further numerical replay is outstanding.
FOR THE OWNER: On the existing nonempty pools the order statistic is not least-repeat in disguise—over 56% of atoms separate the two—so kill (ii) fails cleanly; do not call the invariant alive overall until the multiset and rho-core tests are decided.
