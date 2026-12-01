# MEETING-02 dual mining, m3 — pair-slot closed-form search

**Front:** 3, closed-form search.  
**Grade:** COMPUTATION on five finite integer certificates and the explicitly listed auxiliary supports.  
**Outcome:** no tested cross-order numerical formula survived. More importantly, the pair-slot analogue of Rule R's large weight stripping does not occur in these certificates. Intrinsically, no positive row is identically zero on any of the five full domains. Two tempting laws are killed exactly at $k=9$: the zero diagonal $d+e=D$ and complement symmetry.

This follows the collaborator's **DOT_DUAL_MINING_01** score-first methodology and uses **m4's pair-slot family** and integer certificates. Fronts 1 and 2 independently established the same important scope distinction: the Rule R support is an auxiliary microscope, not pair-slot's intrinsic support. All computations below are independent replays or formula fits performed in this directory.

## 1. Inputs and exact row criterion

For $0=x_0<\cdots<x_{k-1}=D$, m4's score is

$$S(A)=\sum_d u_d(R_d-1)+\sum_{d<e}w_{de}f_{de}(A),\qquad
f_{de}=R_d+R_e-R_dR_e-1=-(R_d-1)(R_e-1).$$

The five input certificates have full-domain minima $978,531,195,94,803$ and active total weights $9998,9998,10007,10002,100006$, respectively. Their SHA-256 hashes are in `input_sha256.txt`. The actual $k=9$ filename is `quadratic_cert_9_43_q100000.txt`, not `q10000.txt`.

A direct feature evaluation is necessary. The condition $R_d,R_e\le1$ alone does **not** imply $f_{de}=0$: both lengths absent gives $-1$, and both present gives $+1$. Every keep/drop decision here evaluated the complete integer feature.

Since $R_D=1$ everywhere, $u_D$ and every $w_{d,D}$ row is identically zero on the full domain. All five supplied certificates already put zero weight on those rows.

## 2. Decomposition: intrinsic versus auxiliary Rule R support

### 2.1 Intrinsic pair-slot support — no active mass stripped

Pair-slot rows are unconditioned, so their intrinsic event is the full set of $\binom{D-1}{k-2}$ atoms. I exhaustively checked every active feature at $k=5,6$ and independently found a nonzero retained-support witness for every active feature at $k=7,8,9$. A nonzero feature on a subset is also a nonzero feature on the full domain.

| $k,D$ | full atoms | surviving/raw active weight | active pair rows surviving |
|---|---:|---:|---:|
|5,10|84|9998/9998|9/9|
|6,16|1,365|9998/9998|38/38|
|7,24|33,649|10007/10007|148/148|
|8,33|906,192|10002/10002|291/291|
|9,43|26,978,328|100006/100006|495/495|

Raw replay: `intrinsic_replay.out`, `verify_intrinsic.py`.

### 2.2 Auxiliary Rule R closure — partial only at $k=5$, vacuous at $k=6$

For comparison, I used DOT's occupied-event elimination with zero-based events $(i,a):x_i=a$, $i=2,\ldots,k-3$, only for Rule R lengths $d\le\lfloor D/2\rfloor$. If $d$ is present in every currently active atom of an event, every atom in that event with $R_d>1$ has zero mass and is deleted; iterate to closure. Restricting the length scope is essential: at $(9,43)$ the correct residual has 419,626 atoms, whereas improperly using all lengths gives 166,364.

| $k,D$ | residual atoms | surviving/raw total | surviving/raw pair-only | residual minimum (original = stripped) |
|---|---:|---:|---:|---:|
|5,10|14|8477/9998|4130/4890|978|
|6,16|0|0/9998|0/5479|vacuous|
|7,24|1,828|10007/10007|8408/8408|196|
|8,33|30,924|10002/10002|8859/8859|96|
|9,43|419,626|100006/100006|88256/88256|804|

An independent Python scorer recomputed $R_d$ from coordinates and found **zero score mismatches** between original and stripped certificates on every retained atom (`reduction_replay.out`). The $k=6$ empty closure is a support-only exclusion, not missing data. The larger residual minima at $k=7,8,9$ are $196,96,804$, compared with full-domain $195,94,803$; they are not new global minima.

**Consequence for Front 3:** at the three nonempty high-order cells there is no reduced reweighting to fit. Fitting a heavily stripped vector analogous to Rule R would mean changing the support or row model, not analyzing these intrinsic certificates.

## 3. Exact distribution of pair mass

Let $Q=\sum_{d<e}w_{de}$. The next table gives raw integer masses, with $Q$ shown in the second column. “Near” means $|d+e-D|\le1$. “$d\le k$” and “both $\le k$” report the fraction of $Q$ with those length restrictions. The last column is the exact complement-asymmetry defined below.

| $k,D$ | $Q$ | $d+e<D$ | $d+e=D$ | $d+e>D$ | near mass | near$/Q$ | $(d\le k)/Q$ | (both $\le k$)/$Q$ | $\delta_k$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|5,10|4,890|1,522|0|3,368|1,195|239/978|1|761/2445|2228/2445|
|6,16|5,479|2,413|0|3,066|861|861/5479|3451/5479|1980/5479|4693/5479|
|7,24|8,408|5,488|0|2,920|755|755/8408|6073/8408|318/1051|3503/4204|
|8,33|8,859|6,594|0|2,265|392|392/8859|5960/8859|1925/8859|7967/8859|
|9,43|88,256|67,031|**17**|21,208|3,044|761/22064|3723/6304|14439/88256|11561/12608|

The machine-readable sources for every entry are `exact_fingerprints.tsv` and `pair_weights.tsv`.

Thus there is no stable short-only or near-$D$ description. For example, at $k=9$ only $761/22064$ of pair mass lies within one diagonal of $D$, both lengths at most $k$ carry only $14439/88256$, and 21,208 units lie above the central diagonal. Full 1,872-row data, including zeros and exact normalized fractions, are in `pair_weights.tsv`; ordinary prices are in `ordinary_weights.tsv`.

## 4. Freeze/test result 1: the zero diagonal dies at $k=9$

Among constant relative offsets $r=d+e-D$ represented in every training cell $k=5,6,7,8$, the only identically zero offset was $r=0$. The rule-selection step reads only the training cells; no target entry enters the rule. This is a computational leave-one-cell-out test, not a claim that the archived target file had never been inspected.

The held-out $(9,43)$ certificate has

$$w_{21,22}=17,\qquad 21+22=43=D.$$

It is the sole nonzero entry on that diagonal. Therefore the training rule $d+e=D\Rightarrow w_{de}=0$ is **falsified exactly**. It is not a usable recursion law. This also corrects my initial hand tally, which had omitted this entry; `support_rule_freeze_test.json` is the exact generated record.

## 5. Freeze/test result 2: numerical formula families fail

Normalize each cell by pair mass: $v^{(k)}_{de}=w^{(k)}_{de}/Q_k$. I fixed these candidate bases before the tests:

1. polynomial in absolute $(d,e)$;
2. polynomial in scaled $(d/D,e/D)$;
3. scaled polynomial multiplied by $(d/D+e/D-1)(1-e/D)$, enforcing the training zero diagonal and $e=D$;
4. separate scaled polynomials below and above $d+e=D$, with factor $1-e/D$;
5. complement-symmetric features $\phi(d,e)+\phi(D-e,D-d)$, in scaled or absolute coordinates.

Total monomial degree was 0, 1 or 2; each coefficient was either constant or linear in $k-7$. Least-squares normal equations were solved entirely with Python `Fraction`. Fitting used $k=5,6,7$, with $k=8$ held out; the same families were refit on $k=5,6,7,8$, with $k=9$ held out.

There were 72 runs: 62 completed fits and 10 rank-deficient systems skipped as uninformative. **Every completed fit had nonzero exact held-out $L^1$ residual.** The selected recipe was chosen by minimum exact $k=8$ residual, never by looking at its $k=9$ result:

- selected family: factored scaled, degree 0, coefficients linear in $k-7$;
- $k=8$ pre-test: normalized $L^1=1.56653199767$, 240 negative entries;
- $k=9$ held-out test after refitting through $k=8$:

$$\left\|\widehat v^{(9)}-v^{(9)}\right\|_1=
\frac{833161931390563305578457527219426541}
{457010986052566081403380328571663820}
\approx1.82306762161.$$

Its maximum entry error is at $(2,4)$, approximately $0.0126702036552$, and **420 of 903 predicted entries are negative**. It is neither an exact formula nor a nonnegative price law. Even the best $k=9$ fit in hindsight has nonzero residual $1.34761104476$ and 219 negative entries; it was not selected or used as a recipe.

Raw tables: `formula_errors.tsv` (all runs), `selected_formula_result.json` (exact selection), and `formula_freeze_tests.json` (every exact coefficient and exact residual). Different normalizations or richer formulas remain untested; these failures do not prove that no closed form exists.

## 6. Complement pairing is strongly unsupported

Write $w^c_{de}=w_{D-e,D-d}$ when both indices are valid, and zero otherwise. Normalize by $Q$. Half the coefficient $L^1$ distance to the complemented vector,

$$\delta_k=\frac{1}{2Q}\sum_{d<e}\left|w_{de}-w^c_{de}\right|,$$

is the minimum normalized $L^1$ residual obtainable by averaging each complementary pair (an entrywise median minimizes each pair's $L^1$ error). The $\delta_k$ values are the last column of the distribution table; none is zero. At $k=9$,

$$\delta_9=\frac{161854}{2\cdot88256}=\frac{11561}{12608}\approx0.9170.$$

Therefore no exactly complement-symmetric formula can reproduce the supplied $k=9$ optimum. This concerns these particular optimal dual vectors, not the possible existence of another optimal vector.

### Exact negative control: complementing prices is not geometric reflection

For an actual ruler reflection $x_i\mapsto D-x_{k-1-i}$, every physical difference is unchanged, so the entire histogram $R_d$ is unchanged. PSM scores are consequently invariant under ruler reflection without changing any prices. The map $d\mapsto D-d$ is **not** induced by that reflection, and complement-averaging prices has no validity guarantee.

I explicitly formed the integer sum of each original vector and its complemented vector, then ran m4's independent exhaustive integer scorer:

| $k$ | minimum of original+complement | minimizing atom |
|---:|---:|---|
|5|-2500|0,3,5,6,10|
|6|-2269|0,5,8,9,10,16|
|7|-2330|0,6,9,11,13,16,24|
|8|-3081|0,8,11,14,16,21,23,33|
|9|-32769|0,11,15,17,21,24,29,31,43|

All five complemented sums are invalid certificates. These are deliberate negative controls, not proposed certificates. See `complement_verify.out` and `complement_status.tsv`.

## 7. What survives, and what does not

- **Survives:** the structural zero rows $u_D$ and $w_{d,D}$, already zero in every supplied certificate; exact score preservation when a row is directly proved zero on a specified support.
- **Killed for these data:** a heavily stripped high-order pair vector; $d+e=D$ as a zero law; exact complement symmetry; all 62 completed low-degree frozen numerical fits; complement-sum as a certificate recipe.
- **Not established:** nonexistence of every closed form, nonexistence of another optimal dual with special structure, or a recursion at $k\ge10$.

The useful negative instruction for the next rung is precise: do not hard-code the training zero diagonal or complementary coefficient symmetry into a candidate $(11,70)$ law. A formula based on genuinely preserved **scores** needs a different representation from the raw coefficient fits attempted here.

## 8. Reproduction and artifacts

From this directory, `bash run_reproduction.sh` regenerates every table (including the expected negative-control failures). The individual analysis commands are:

```bash
g++ -O3 -std=c++17 pair_residual.cpp -o pair_residual
python3 verify_intrinsic.py
python3 verify_reduction.py
python3 closed_form_search.py
python3 export_weights.py
python3 selection_summary.py
python3 mirror_expand.py
```

`pair_residual` takes `k D certificate [atom_output]`. The original certificate paths and run outputs are retained in `residual_*.out`, `residual_*.log`, and `residual_*.txt`. `mirror_expand.py` is explicitly labeled a negative complement experiment. The complemented vectors were scored with m4's `quadratic_verify_exact`; their exit statuses are all 1 (invalid), as required by the negative scores above.

Core deliverables:

- `MEETING_02_DUAL_m3.md` — this report;
- `pair_weights.tsv`, `ordinary_weights.tsv`, `exact_fingerprints.tsv` — raw per-row and distribution data;
- `formula_errors.tsv`, `formula_freeze_tests.json`, `selected_formula_result.json` — complete frozen-fit record;
- `intrinsic_replay.out`, `reduction_replay.out` — independent exact support checks;
- `support_rule_freeze_test.json`, `complement_verify.out` — exact counterexamples;
- `pair_residual.cpp`, `closed_form_search.py`, `verify_intrinsic.py`, `verify_reduction.py` — main sources, each with a `# SCRIPT:` header.

No diameter asymptotic, exponent, or global characterization of the optimal-dual set is inferred from these five cells.
