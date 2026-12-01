# MEETING-01 audit — m11 — coordinator-verification attack

**Scope:** `MEETING_01_OPENMATH.md`, Part 7, items 2–3: the global/conditioned
\(k=8\) certificates, the 14-cell true-maximum DFS sweep, and V7 witness loading.
All computations below were rerun in this VM with new m11 code. No programme
verifier was imported. Arithmetic in certificate checks is integer or `Fraction`.

## Verdict first

1. **Confirmed:** the exact global \((8,32)\) exclusion, the 21-atom global
   \((8,33)\) law, and the conditioned \((8,33)\) exclusion all survive a fresh
   enumeration. The direct all-configuration conditional check is slightly
   stronger than the reported clean-only replay.
2. **One concrete correction:** the 14 maxima are correct, but the coordinator's
   published **census-count sequence is not**. It matches neither the full
   fixed-endpoint ruler count nor its reflection-canonical half. A fresh complete
   DFS and a coordinate-level comparison to Codex's archived canonical lists
   independently establish the corrected table below.
3. **Confirmed within loader scope:** 17 V7 JSON files pass a fresh conceptual-row
   rational verifier, with four negative mutation controls. The exact
   \(83/2\) calibration bound is independently re-derived. This verifies V7
   feasibility/calibration, **not** the separate V7 lower-bound Farkas rays.
4. **Scope warning:** my DFS verifies true maxima, not the conditioned LP optima.
   A true-max census alone does not independently establish the primal side of
   every conditioned-cell claim.

There is no asymptotic, \(h(N)\), prize, or priority conclusion in this audit.

## 1. Exact \(k=8\) replay

Source certificates are GPT/Codex Cycle-1 files under
`results/meeting01/drive/gpt_cycle1_replay/cycle01/`; the claims attacked are the
coordinator's Part-7 referee statements. New checker: [audit_k8.py](audit_k8.py).
Raw output: [k8_audit.out](artifacts/k8_audit.out); structured results:
[k8_audit.json](artifacts/k8_audit.json).

### 1.1 Global exclusion at \((8,32)\) — PROOF by exact finite certificate

For each of the \(\binom{31}{6}=736{,}281\) tuples
\(0=a_0<a_1<\cdots<a_6<a_7=32\), my code recomputed all 28 distances and
\(\sum_d w_dR_d(A)\). The 32 input prices are nonnegative integers, with 21
nonzero entries. The exhaustive result was

| quantity | fresh value |
|---|---:|
| configurations | 736,281 |
| \(\sum_dw_d\) | 94,579 |
| \(\min_A\sum_dw_dR_d(A)\) | 94,608 |
| excess | 29 |
| multiplicity of minimum | 2 |
| one minimizer | \((0,1,4,12,18,23,29,32)\) |

Thus any global law with \(E[R_d]\le1\) would spend at most 94,579 but at least
94,608, a contradiction. This excludes the global unconditioned-budget model at
\(D=32\), not pair-local or conditioned models at other cells.

The claimed global minimum \(D=33\) also uses the standard monotone extension
\(T(x)=\lfloor(D'/D)x+U\rfloor\), \(U\sim\mathrm{Unif}[0,1)\), for \(D'>D\).
It preserves strict order and endpoints and sends each old lag to at most two
new lags with total tent mass at most one. Hence a feasible law below \(D=32\)
would also lift to \(D=32\). My finite scan supplies the decisive cell, not a
new proof of that extension.

### 1.2 Twenty-one-atom global law at \((8,33)\) — PROOF

The fresh loader checked 21 distinct strictly ordered atoms, positive exact
weights, total mass \(1\), and every expected distance load. Maximum load is
exactly \(1\), all 33 lengths have positive load, and the tight lengths are
\(1,\dots,20,30,33\). It also independently recovered

\[
\Pr(x_3=11)=\frac{6412}{59147},\qquad E[R_{19}\mid x_3=11]=2.
\]

Together with the exclusion above and monotonicity, this proves the stated global
model minimum \(D=33\). It is not a true-ruler witness and need not be Sidon.

### 1.3 One-mark-conditioned exclusion at \((8,33)\) — PROOF

The short certificate has 185 distinct nonnegative integer prices and price sum
\(8391\). Fresh enumeration of all \(\binom{32}{6}=906{,}192\) tuples gave 8,238
clean tuples and minimum clean symmetrized score \(S=1\), as reported.

I additionally checked the complete penalized inequality, rather than using the
reported dirty-tuple lower estimate. Let

\[
P(A)=\sum_{i=1}^{6}[(R_{a_i}-1)+(R_{33-a_i}-1)]\ge0.
\]

My code evaluated \(T(A)=S(A)+16783P(A)\) on every tuple. Results:

| quantity | fresh value |
|---|---:|
| clean tuples | 8,238 |
| minimum clean \(S\) | 1 |
| minimum \(T\), all 906,192 tuples | 1 |
| minimum \(T\), dirty tuples only | 16,188 |
| minimum dirty \(P\) | 1 |
| one all-tuple minimizer | \((0,1,3,13,19,24,29,33)\) |

Every summand of \(P\) and \(S\) is a allowed one-mark-conditioned numerator
(either on \(A\) or its reflection), so a feasible law forces \(E[T]\le0\),
whereas the scan forces \(E[T]\ge1\). This closes the cell without assuming
reflection symmetry of the law.

The actual ruler \((0,1,4,9,15,22,32,34)\) has 28 distinct positive distances.
Global infeasibility below 33 excludes conditioned laws there as well; the fresh
conditioned certificate excludes 33; the ruler is feasible at 34. Thus the stated
conditioned minimum and true minimum \(34\) follow in the stated model chain.
The pair-local certificate is outside this member's replay.

## 2. Fresh 14-cell true-max DFS — exact COMPUTATION

New source: [sweep_audit.cpp](sweep_audit.cpp). New second coordinate checker:
[validate_sweep.py](validate_sweep.py). Raw summaries:
[sweep_summary.out](artifacts/sweep_summary.out),
[sweep_validation.out](artifacts/sweep_validation.out); raw table:
[sweep_validated.csv](artifacts/sweep_validated.csv); every generated ruler is in
`artifacts/sweep/`.

The DFS fixes \(a_0=0,a_{k-1}=D\). When adding \(x\), it explicitly rejects any
duplication among the new distances \(x-a_i\), \(D-x\), or against every previous
used distance. It tries every strictly increasing position with only the trivial
room-before-\(D\) bound. There is no reflection reduction, external optimal-
diameter table, subset-tail prune, or node cap. Therefore every fixed-endpoint
Sidon ruler is generated exactly once. At a leaf it recomputes

\[
L=2(g_0+g_{k-2})+g_1+g_{k-3},\qquad g_i=a_{i+1}-a_i.
\]

A separate Python pass recomputed every difference, checked reflection closure,
recomputed \(L\), and compared the canonical set \(g_0<g_{k-2}\) exactly with
Codex Cycle 1's archived `b_census` coordinate files. All coordinate sets match.
"Full" below includes both orientations; "canonical" is its exact half.

| \(k,D\) | true max \(L\) | full rulers | canonical rulers | coordinator count |
|---|---:|---:|---:|---:|
| (9,44) | 18 | 2 | 1 | 1 |
| (9,45) | 24 | 8 | 4 | 5 |
| (9,46) | 25 | 8 | 4 | 5 |
| (9,47) | 31 | 42 | 21 | 29 |
| (9,48) | 32 | 80 | 40 | 53 |
| (9,49) | 43 | 192 | 96 | 140 |
| (9,50) | 37 | 334 | 167 | 228 |
| (9,51) | 43 | 796 | 398 | 605 |
| (9,52) | 45 | 1,398 | 699 | 991 |
| (9,53) | 45 | 2,850 | 1,425 | 2,184 |
| (9,54) | 51 | 4,194 | 2,097 | 3,121 |
| (10,64) | 45 | 714 | 357 | 503 |
| (10,65) | 50 | 1,320 | 660 | 971 |
| (11,74) | 27 | 22 | 11 | 13 |

The maximum sequence is exactly the coordinator's
\(18,24,25,31,32,43,37,43,45,45,51,45,50,27\). **The ruler-count sequence is
wrong in every cell under the full convention and is not the canonical sequence
either.** The total number of DFS nodes and best witnesses are preserved in the
CSV and raw logs.

### Required ledger correction

Replace the sentence containing

> 1, 5, 5, 29, 53, 140, 228, 605, 991, 2184, 3121, 503, 971, 13 rulers

with a convention-explicit table from this section (or the compact sequence
`2, 8, 8, 42, 80, 192, 334, 796, 1398, 2850, 4194, 714, 1320, 22` full rulers).
Do not change the maximum sequence. Also narrow “full sweep independently
confirmed” to the true-max side unless the exact conditioned primal/dual
certificates are separately replayed; this member did not perform that LP replay.

## 3. V7 loader attack

New checker: [audit_v7.py](audit_v7.py); mutation tests:
[test_v7_controls.py](test_v7_controls.py). Raw exact results:
[v7_audit.out](artifacts/v7_audit.out), [v7_audit.json](artifacts/v7_audit.json),
[v7_mutation_controls.out](artifacts/v7_mutation_controls.out).

The checker reconstructs variables by their conceptual keys, not by importing a
team matrix constructor. For direct-column files it independently reconstructs
lexicographic spans/triples and off-diagonal pairs from the published file format.
For atom files it constructs \(y\) and \(z\) from raw exact weights. It checks:

- M1 mass one for every span and M2 load at most one for every distance;
- M3 endpoint law and nonnegativity/upper bounds;
- both V1 marginals, every V2 additive-parent row, every V3 diagonal;
- every redundant M4 identity as an additional control;
- the exact stored objective metadata, when present.

Checked files comprise two old Cycle-1 atom files, three Codex replay atom files,
six `smwzrqtyr/m2` atom files (constructed by m1/d2), and six `smwzrqtyr/m4`
direct-column files. Duplicate archival copies were counted as files, **not** as
17 independent constructions.

### Diameter-cell feasibility witnesses — PROOF, feasibility only

| cell | m1/m2 common-atom file: atoms | m4 direct file: stored nonzeros | base row count* |
|---|---:|---:|---:|
| (6,17) | 1 | 423 | 1,053 |
| (7,24) | 14 | 844 | 2,566 |
| (8,33) | 19 | 1,148 | 5,606 |
| (9,43) | 26 | 1,922 | 10,916 |
| (10,54) | 33 | 2,050 | 19,540 |

*Base row count is M1/M2/M3 + V1/V2. V3 (respectively 340, 840, 1848, 3612,
6480 diagonal rows) and M4 were separately checked as well. Maximum load is \(1\)
in every file. Exact \(E[L]\) values for all 17 files are in the raw JSON.
These witnesses do **not** by themselves prove any lower diameter floor. I did
not audit the V7 \((8,32)\) Farkas ray or the other lower-cell Farkas rays.

Mutation controls reject: global mass scaled to \(1/2\), false \(E[L]\) metadata,
an injected positive V3 diagonal, and a duplicate serialized column.

### Exact \(83/2\) calibration at \((9,48)\) — PROOF

New derivation: [audit_calibration.py](audit_calibration.py), with raw coefficient
table in [calibration_bound.json](artifacts/calibration_bound.json).
Select the 21 spans of rank distance at most three and add \((2,6)\) (zero-based).
Their gap-crossing vector is freshly computed as

\[
(3,5,7,7,7,7,5,3)=7(1,\dots,1)-2(2,1,0,0,0,0,1,2),
\]

so the selected expected lengths sum to \(7D-2E[L]\). M1 and M2 give 22 units of
fractional distance capacity with \(0\le q_d\le1\); water filling makes their
minimum first moment \(1+\cdots+22=253\). Therefore at \(D=48\),

\[
7(48)-2E[L]\ge253\quad\Longrightarrow\quad E[L]\le\frac{83}{2}.
\]

Three verified V7 files attain \(83/2\) exactly: Codex's 24-atom benchmark,
m1/m2's 25-atom law, and m4's direct-column point with 3,329 stored nonzeros.
Since the upper bound uses only mean rows and V7 satisfies those rows, this
establishes the exact maximum \(83/2\) for both stated finite models. It says
nothing beyond \((9,48)\).

## 4. Grading and unaudited boundaries

| claim | grade after this audit | exact boundary |
|---|---|---|
| global budget infeasibility at (8,32) | PROOF, finite integer certificate | global law, all strict tuples, \(E[R_d]\le1\) |
| global feasibility at (8,33) | PROOF, rational witness | 21 explicit atoms only |
| conditioned infeasibility at (8,33) | PROOF, finite integer certificate | one global law, all one-interior-mark budgets |
| 14 true maxima and corrected censuses | exact exhaustive COMPUTATION, with independently checked coordinates | listed cells and stated \(L\) only |
| 17 V7 files | PROOF, exact rational feasibility | displayed M1–M3/V1–V3 rows; not lower-floor exclusions |
| max \(E[L]=83/2\) at (9,48) | PROOF | MEAN and V7 at this one cell |
| coordinator's listed ruler counts | **REFUTED** | replaced by full/canonical table above |
| asymptotic extrapolation, uniform rules, Rule R | GUESS / not addressed here | no experiment performed |

Not audited here: the pair-local \((8,32)\) certificate, exact conditioned LP
primal/dual table beyond the true-max side, V7 Farkas rays, and Rule R. No failed
floating-point solve is used as evidence.

## 5. Reproduction and credit

From this member directory:

```bash
python3 audit_k8.py | tee artifacts/k8_audit.out
bash run_sweep.sh
python3 audit_v7.py | tee artifacts/v7_audit.out
python3 test_v7_controls.py | tee artifacts/v7_mutation_controls.out
python3 audit_calibration.py > artifacts/calibration_bound.out
```

Python was the VM's Python 3; GCC was the VM's C++17 compiler. Input certificates
are GPT/Codex Cycle-1 artifacts and Open Math `smwzrqtyr` artifacts, as identified
in §3. The m1/d2 atom-law construction, m2's rational replay, m4's direct-column
certificates, and the coordinator's referee claims are credited separately; all
new enumeration/checking code and the corrected count analysis here are m11.
