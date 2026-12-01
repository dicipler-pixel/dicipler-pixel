# MEETING 02 — SONG — m1: the missed cubic record

## Outcome

The unassigned device is in Verse 6: **“one cubic record … / A triangle carries that third order; its cycle brings another view. / The phase can change the individual roots while the quadratic balance still holds true.”** This is different from the assigned question about the positions of three-term arithmetic progressions (3APs).

For the short-edge matrix \(B\), with \(C=BB^T-B^TB\), the existing two-book statistic is \(Q=\operatorname{tr}C^2\). The missed record is
\[
H=\operatorname{tr}C^3,
\]
together with its genuinely triangular part \(H_\triangle\). Reflection proves exactly why \(Q\) hides this record: reflection leaves \(Q\) fixed and negates \(H,H_\triangle\).

The data give a mixed, mostly negative answer for the ruler frontier.

* **PROOF:** the reflection and trace identities below hold for every ruler and every threshold convention.
* **COMPUTATION, complete honest six-mark census:** \(|H_\triangle|\) has **no variation within any exact \((m,Q)\) stratum** and is nonzero on only 228 of 66,457 rows. All 12 same-\(Q\) homometric pairs have identical \(|H|\) and \(|H_\triangle|\). There is no extra within-stratum positive shortness signal.
* The total \(|H|\) is not a tautological function of \((D,m,Q)\), but it varies in only **one of 39** exact \((m,Q)\) strata. Its fixed-stratum diameter correlation is negative, while a linear partial-rank version is positive. This is an isolated conditioning-sensitive association, not a robust shortness mechanism.
* **COMPUTATION, 32 certified atoms:** the cubic and triangular records can carry information independent of \(C_2\). However, a matched pair with the same \(k,m,Q,|H|,|H_\triangle|\) has different diameters and collision counts. Thus non-redundancy does **not** become a diameter correction.
* The frozen two-part kill condition for the *total* record does not literally fire, because one fixed-stratum correlation is nonzero. The narrower *triangular* application has no within-stratum variation and no same-\(Q\) homometric separation on this census. I do not upgrade either finite observation to a universal no-information theorem.

No diameter bound, asymptotic estimate, \(h(N)\) statement, prize claim, or priority claim is made.

---

## 1. The lyric's extra operator

Let \(A=(a_0<\cdots<a_{k-1})\), \(a_0=0\), \(a_{k-1}=D\), and define
\[
B_{ij}=\mathbf1\{i<j,\ a_j-a_i<w\},\qquad C=BB^T-B^TB,
\]
\[
m=\sum_{i<j}B_{ij},\qquad Q=\sum_{i,j}C_{ij}^2=\operatorname{tr}C^2,
\qquad H=\operatorname{tr}C^3.
\]
The real-width convention \(w=k^{3/2}\) is implemented exactly as \(d^2<k^3\). A separate floor sensitivity uses \(d<\lfloor k^{3/2}\rfloor=\operatorname{isqrt}(k^3)\). At \(k=6\), these are genuinely different: the real convention includes distance 14; the archived floor-width census did not.

Define the distinct-index triangle component
\[
H_\triangle=6\sum_{i<j<l}C_{ij}C_{jl}C_{li}.
\]
Classifying indices in \(\operatorname{tr}C^3\) gives the exact decomposition
\[
\boxed{H=H_\triangle+\sum_iC_{ii}^3+3\sum_{i\ne j}C_{ii}C_{ij}^2.}
\]
In particular, the total trace contains non-triangle backtracking terms; it must not be described as triangle information alone. Also \(H\in3\mathbb Z\): modulo 3, the displayed first sum is \(\sum_iC_{ii}=\operatorname{tr}C=0\), and the other terms are divisible by 3.

These triangles are triangles of matrix indices in the short-edge shared-neighbour matrix. **They are not 3APs of ruler marks.** Every honest Sidon ruler has \(T_{\rm AP}=0\), yet 228 census rows have \(H_\triangle\ne0\). No map between the two notions is assumed.

### Reflection identity — proof

Let \(J\) be the reversal permutation. Reflecting the marks gives
\[
\widetilde B=JB^TJ.
\]
Since \(J^2=I\),
\[
\widetilde C
 =J(B^TB-BB^T)J
 =-JCJ.
\]
Consequently
\[
\boxed{\widetilde D=D,\quad \widetilde m=m,\quad \widetilde Q=Q,\quad
\widetilde H=-H,\quad \widetilde H_\triangle=-H_\triangle.}
\]
Thus raw signed \(H\) on a reflection-canonical database is partly a record of the chosen representative. Reflection-invariant association tests use \(|H|\) and \(|H_\triangle|\); signed values are retained to test the identity.

This also illustrates the song's warning about operators and reversals: an orientation-odd reading cannot be silently treated as a reflection-invariant ruler property.

---

## 2. Frozen design and data

The primary protocol was saved as `PROTOCOL_CUBIC.md` before any cubic values were computed.

### Primary finite population

I regenerated all anchored six-mark reflection-canonical candidates with \(D=15,\ldots,40\), tested all 15 positive distances of each candidate, and obtained exactly
\[
329{,}108\ \text{candidates},\qquad 66{,}457\ \text{Sidon rulers}.
\]
The row set agrees with the independently produced `q_census_66457.csv`. All \(m,Q,H,H_\triangle\) values were recomputed from marks at both width conventions. The real-width values are not confused with the archived floor-width \(Q\) columns.

For each reflection-invariant cubic statistic \(Y\), the primary association is the correlation of global average ranks of \(D\) and \(Y\), centered inside each exact \((m,Q)\) stratum. Singleton strata contribute zero. This tests for variation beyond the two-book ledger without assuming a linear stratum effect. The secondary estimator is ordinary partial rank correlation controlling linearly for rank(\(m\)) and rank(\(Q\)). Exact integer/Fraction accumulators underlie every reported value; decimal output is only a rendering.

All rulers in this honest census have \(R_d\in\{0,1\}\) and \(C_2=0\), so \(C_2\) cannot serve as a varying control. The homometric test instead conditions on the complete sorted distance multiset.

### Secondary panels

* All 61 distinct-difference rulers in `RULERS_01.txt`, rechecked from coordinates. Matrix and reflection identities were checked on every row. Optimality itself was not re-proved.
* A **post-protocol scope extension**: all 30 atoms in the archived `moment_survivors.tsv` panel, plus the two explicit \(U=T_{\rm AP}=0\) eleven-mark witnesses from m8. These 32 rows include 30 non-Sidon atoms and two Sidon controls. Their \(C_2,T_{\rm AP},P\) values were recomputed and \(C_2=T_{\rm AP}+2P\) was checked on every row.

The 32-atom extension is structural; it is not substituted for a matched diameter experiment.

---

## 3. Complete six-mark census

### 3.1 Correlations and conditioning reversal

| statistic | width | within exact \((m,Q)\), rank \(\rho(D,Y)\) | linear partial rank \(\rho(D,Y\mid m,Q)\) |
|---|---|---:|---:|
| \(Y=|H|\) | real \(k^{3/2}\) | **−0.093819** | **+0.085691** |
| \(Y=|H_\triangle|\) | real \(k^{3/2}\) | undefined: zero residual variance | −0.058123 |
| \(Y=|H|\) | floor sensitivity | −0.113147 | +0.078581 |
| \(Y=|H_\triangle|\) | floor sensitivity | undefined: zero residual variance | −0.036137 |

These are parameters of the complete finite census, not iid sample estimates or hypothesis-test claims. The opposite signs for total \(|H|\) are real output, not a discrepancy: exact stratification and a linear between-stratum adjustment answer different questions.

### 3.2 Where the variation actually sits

At the primary real width there are 39 exact \((m,Q)\) strata.

* Raw signed \(H\) varies in 16 strata, but reflection negates it; this is not automatically new physical information.
* **\(|H|\) varies in only one stratum:** \((m,Q)=(7,14)\), with 1,847 rows, \(D=32,\ldots,40\), \(H\in\{0,9\}\), and \(H_\triangle=0\) throughout. Therefore the negative primary total-\(H\) association is isolated in a sparse, high-diameter, non-triangle residual class.
* **\(|H_\triangle|\) varies in no stratum.** Its complete census histogram is
  \[
  \begin{array}{c|rrrr}
  |H_\triangle|&0&6&12&18\\ \hline
  \text{rows}&66{,}229&156&61&11
  \end{array}
  \]
  Nonzero triangular values occur only in the three strata \((11,42),(12,86),(13,92)\), with absolute values \(6,12,18\), respectively.
* \(H\ne0\) on 27,402 rows, while \(H_\triangle\ne0\) on only 228. Thus the visible total-trace activity is overwhelmingly in the non-triangle terms; on 27,174 rows, \(H\ne0\) but \(H_\triangle=0\).

The nonzero linear partial correlations of \(|H_\triangle|\) therefore arise from cross-stratum residual structure, not from any within-\((m,Q)\) variation.

### 3.3 Homometric and exact witnesses

The census contains 31 distance multisets with two configurations each (62 rows total). Twelve pairs have the same \(Q\). **All 12 have the same \(|H|\) and the same \(|H_\triangle|\).** Hence there is no same-distance-multiset, same-\(Q\) cubic separation of the requested kind.

For example, the homometric rulers
\[
(0,1,3,8,14,18),\qquad(0,1,5,7,15,18)
\]
have the same 15-distance multiset and \(D=18,m=12\), but
\[
(Q,H,H_\triangle)=(86,168,12)\quad\text{versus}\quad(52,0,0).
\]
The quadratic book already separates this pair; the cubic gives no additional same-\(Q\) distinction.

The total trace is nevertheless not identically determined by \((D,m,Q)\). At real width,
\[
\begin{array}{c|c|c|c|c}
A&D&m&Q&(H,H_\triangle)\\ \hline
(0,1,5,15,18,34)&34&7&14&(0,0)\\
(0,1,7,16,20,34)&34&7&14&(9,0)
\end{array}
\]
This exact witness is important: the isolated total-\(H\) association is not an algebraic tautology. It also shows that the additional information is not triangular.

---

## 4. Honest `RULERS_01` seeds

The following exact real-width values are shown for the 13 rows labelled `golomb_optimal` in the supplied file. Absolute values remove arbitrary reflection orientation. The other 48 rows, including the Singer/Bose/Ruzsa families and three cyclic cuts, are in `cubic_rulers01.csv`.

| \(k\) | \(D\) | \(m\) | \(Q\) | \(|H|\) | \(|H_\triangle|\) |
|---:|---:|---:|---:|---:|---:|
|4|6|6|40|0|0|
|5|11|10|100|0|0|
|6|17|13|92|135|18|
|7|25|15|90|192|24|
|8|34|20|184|576|96|
|9|44|24|128|129|48|
|10|55|31|190|600|150|
|11|72|32|200|567|132|
|12|85|41|252|672|222|
|13|106|43|306|426|198|
|14|127|52|476|1725|630|
|15|151|54|432|1383|348|
|16|177|57|550|348|168|

The frozen controlled seed correlation is **not identifiable**. Within each of the optimal, Singer, Bose, and Ruzsa panels, \(D\) is strictly increasing with \(k\), so rank(\(D\)) equals rank(\(k\)) exactly. Controlling for rank(\(k\)) leaves zero rank-\(D\) variance. Two of the three control columns are independent; direct exact projection onto the control span confirms zero residual diameter variance for every named family.

This is not a zero correlation and not evidence for or against the cubic statistic. I did not choose a more favourable replacement model after seeing the values. A valid matched seed test needs multiple diameters at fixed \(k\), with overlapping \((m,Q)\) support.

---

## 5. Certified non-Sidon atoms: real structure, no diameter bridge

All 32 secondary atoms have \(H_\triangle\ne0\), including the two Sidon controls. Therefore \(H_\triangle\) is not a Sidon support cut and does not compete with the exact support test \(C_2=0\).

Selected exact real-width rows:

| object | \(D\) | \(C_2\) | \(T_{\rm AP}\) | \(P\) | \(m\) | \(Q\) | \(H\) | \(H_\triangle\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|13-mark D104 class 0|104|4|0|2|44|368|−1959|−606|
|13-mark D104 class 1|104|4|0|2|45|442|−2358|−756|
|13-mark D105 class 0|105|7|1|3|45|346|−2250|−750|
|13-mark D106 class 3|106|5|1|2|45|346|+2250|+750|
|13-mark D106 class 6|106|9|1|4|45|346|−2250|−750|
|13-mark D106 class 10|106|5|3|1|45|346|−2154|−708|
|D126 counterexample|126|7|1|3|49|408|−1638|−624|
|D127 Sidon control|127|0|0|0|52|476|−1725|−630|
|11-mark D71 \(U=0\), A|71|2|0|1|34|314|+1869|+462|
|reflected A|71|2|0|1|34|314|−1869|−462|

Two comparisons delimit the result precisely.

1. **A cross-diameter equality.** The D105 class-0 and D106 class-3 atoms have identical \(k,m,Q,|H|,|H_\triangle|\), but \(D\) changes by one and \(C_2\) changes from 7 to 5. Reflecting either ruler also makes the signed \(H,H_\triangle\) equal while preserving \(D,m,Q\). Thus the complete cubic record, including its sign after orientation, cannot correct \((m,Q)\) to determine diameter on this matched pair.
2. **Non-redundancy at fixed \(k,D,m,Q\).** At \((13,106,45,346)\), classes 3 and 10 both have \(C_2=5\), but \(|H_\triangle|=750\) and \(708\), respectively. Classes 3 and 6 have identical \((|H|,|H_\triangle|)=(2250,750)\), but \(C_2=5\) and \(9\), respectively. Neither scalar ledger determines the other on these atoms.

So the song did uncover a meaningful additional record for configuration anatomy. It did not uncover a diameter law. In particular, no inference is made from the visible \(T_{\rm AP}/P\) differences to a formula for \(H_\triangle\); that map would require separate proof.

---

## 6. Decision and limitations

**The missed trick is real, but the proposed direct ruler application is not supported as a shortness mechanism.**

* As a spectral/positional invariant, \(H\) and \(H_\triangle\) are mathematically well-defined, exactly computable, and non-redundant on explicit configurations.
* On the complete honest six-mark census, the triangular magnitude has no conditional variation beyond \((m,Q)\), and same-\(Q\) homometric pairs never add a cubic separation.
* The total magnitude has one residual stratum of activity, with a negative fixed-stratum association and the opposite sign under the linear partial model. This is insufficient for a robust direction or mechanism.
* The 61 honest seeds are tabulated and verified, but their cross-\(k\) controlled diameter estimand is degenerate. The 32 certificate atoms supply structural counterexamples, not a diameter correlation.
* No statement is made about all \(k\), arbitrary non-Sidon configurations, multi-window variants, higher traces, or every possible function of the cubic spectrum. Those remain different tests.

The literal preregistered kill rule for total \(H\) was “no same-\(Q\) homometric variation AND no nonzero within-\((m,Q)\) association.” Its second clause is false because the isolated correlation is nonzero, so I record the rule as **not firing**, rather than rewriting it after the outcome. The separate triangular proposal has zero within-stratum variation on this finite census and is closed **only in that stated finite, conditional sense**.

---

## 7. Reproduction and verification

Run from this directory:

```bash
python3 cubic_record.py > cubic_record_run.log
python3 cubic_diagnostics.py > cubic_diagnostics.out
python3 cubic_certified_atoms.py > cubic_certified_atoms_run.log
python3 verify_cubic.py > cubic_independent_verification.log
python3 verify_cubic_atoms.py > cubic_certified_atoms_verification.log
```

Final independent checks:

* `verify_cubic.py`: **PASS**. A separate bitset shared-neighbour implementation regenerated all 329,108 candidates; checked both widths on all 66,457 rows; crosschecked all archived floor-width \(Q\) values; checked 66,518 reflection identities over the census and `RULERS_01`; and checked all 61 seeds. Its independently computed correlations agree with the exact implementation to at most \(4.03\times10^{-16}\).
* `verify_cubic_atoms.py`: **PASS**. A non-importing implementation checked all 32 atom rows, both widths, all reflection identities, all \(C_2=T_{\rm AP}+2P\) anatomies, the cross-diameter equality, and the fixed-\((k,D,m,Q)\) non-redundancy witnesses.
* A first verifier attempt exposed its own stratum-broadcast and summary-key errors; these were corrected before the final replay. They were not discrepancies in the ruler calculations.

### Artifacts

* `PROTOCOL_CUBIC.md` — frozen primary protocol and kill condition.
* `cubic_record.py` — exact production implementation.
* `cubic_census_66457.csv` — every census row, both widths, marks and full distance multiset.
* `cubic_summary.json` — exact rational correlation data and homometric summary.
* `cubic_diagnostics.py`, `cubic_diagnostics.json` — sparse-support and witness locations.
* `cubic_homometric_rows.csv` — all 62 homometric configurations.
* `cubic_rulers01.csv` — all 61 honest seed rows.
* `cubic_certified_atoms.py`, `cubic_certified_atoms.csv`, `cubic_certified_atoms_summary.json` — 32-atom secondary panel.
* `verify_cubic.py`, `cubic_independent_verification.json` and `.log` — independent census/seed replay.
* `verify_cubic_atoms.py`, `cubic_certified_atoms_verification.json` and `.log` — independent atom replay.

### Provenance

The song was read from the supplied local `Pasted text 1.txt`; the available file ends mid-phrase (“An old”), and no missing ending was inferred. The cubic application here uses Verse 6 rather than relabelling the assigned Verse-3 3AP question. The width-\(Q\) construction and reversed-\(Q\) context are credited to the existing ruler programme. Census coordinates were independently regenerated; the archived previous m4 census was used as a row-set and floor-\(Q\) crosscheck. Certificate coordinates come from the audited `smwzvubie/m5` moment panel and the explicit list in `smwzvubie/m8`; their original authors retain credit for those atoms and for the collision anatomy.
