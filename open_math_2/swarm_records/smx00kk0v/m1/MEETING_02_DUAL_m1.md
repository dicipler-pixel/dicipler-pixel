# MEETING 02 — pair-slot dual decomposition (m1)

**Grade: PROOF for the row/support reductions; exact COMPUTATION for every finite count and table.** Inputs are m4's five integer PSM certificates. The residual-support methodology is the collaborator's `DOT_DUAL_MINING_01.md`; I reconstruct its iteration explicitly below. No transfer formula, closed form, asymptotic statement, or priority claim is made. Nothing was fitted, so these descriptive tables are not freeze-test evidence for a recursion.

## 1. Results first

There are two supports that must not be conflated.

1. **Intrinsic PSM support.** Pair-slot rows are unconditioned. With no additional coordinate-conditioned model, their event is the full set of $N=\binom{D-1}{k-2}$ atoms. On all five full domains, **zero positive price mass is stripped**. All $u_D$ and $q_{d,D}$ coefficients are already zero; every positively weighted row has a nonzero feature on some atom. I exhaustively checked the full domains at $k=5,6,7$. At $k=8,9$, the retained subsets computed below are nonempty and supply a nonzero-feature witness for every positive row, hence the same conclusion on their full domains.
2. **Auxiliary Rule R residual microscope.** Applying the recovered Rule R support closure and then restricting the *unconditioned global* PSM features to that support gives:

| $(k,D)$ | full atoms | shortest-row prefilter | final retained $|S|$ | total surviving/raw mass | surviving fraction | pair surviving/raw mass | positive pair rows retained/raw |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(5,10)$ | 84 | 34 | 14 | 8477/9998 | $8477/9998$ | 4130/4890 | 5/9 |
| $(6,16)$ | 1365 | 250 | **0** | 0/9998 | undefined (vacuous) | 0/5479 | 0/38 (vacuous) |
| $(7,24)$ | 33649 | 3192 | 1828 | 10007/10007 | 1 | 8408/8408 | 148/148 |
| $(8,33)$ | 906192 | 44556 | 30924 | 10002/10002 | 1 | 8859/8859 | 291/291 |
| $(9,43)$ | 26978328 | 559424 | **419626** | 100006/100006 | 1 | 88256/88256 | 495/495 |

Thus the Rule R phenomenon—99.47%/99.66% of raw lifted weight disappearing—**does not carry over to these pair-slot prices**. There is no high-$k$ stripped reweighting to fit: at $k=7,8,9$ the stripped and original integer vectors are exactly equal. The $(6,16)$ empty support is a support-only exclusion, not a normalized distribution and not missing data.

At $(5,10)$ the deleted mass is 761 from $u_4$, plus 109 from $q_{2,4}$ and 217 each from $q_{4,5},q_{4,8},q_{4,9}$: $761+109+3(217)=1521$. The surviving ordinary mass is 4347/5108 and pair mass 4130/4890.

Every original/stripped score pair agrees exactly on every retained atom. Their retained minima are:

| cell | full-domain minimum | retained minimum | retained argmin |
|---|---:|---:|---|
| $(5,10)$ | 978 | 978 | $0,1,4,7,10$ |
| $(6,16)$ | 531 | empty | — |
| $(7,24)$ | 195 | 196 | $0,1,3,9,14,20,24$ |
| $(8,33)$ | 94 | 96 | $0,1,6,11,18,20,30,33$ |
| $(9,43)$ | 803 | 804 | $0,1,6,14,24,32,36,41,43$ |

**Scope negative control.** Residual stripping need not preserve full-domain certification. The $(5,10)$ stripped vector has full-domain minimum **0** at $(0,1,4,6,10)$, so it is not a positive full-domain certificate (`stripped_scope_negative_control.out`). At $k=7,8,9$ no coefficient changed, so this issue does not arise there.

## 2. Exact residual support and why 419626 appears

Write an oriented atom as
$$A=(0=a_0<a_1<\cdots<a_{k-1}=D),$$
and let $R_d(A)$ count pairs at distance $d$. No reflection quotient is taken. For Rule R, use zero-based middle marks $i=2,\ldots,k-3$ and lengths $d\le\lfloor D/2\rfloor$. Initially $S_0$ is all atoms. At an iteration, for every occupied current event
$$E_{i,x}=\{A\in S_t:a_i=x\},$$
define its guaranteed-present lengths
$$P(E_{i,x})=\{d\le\lfloor D/2\rfloor:R_d(A)\ge1\ \forall A\in E_{i,x}\}.$$
Delete every atom in $E_{i,x}$ having $R_d\ge2$ for some $d\in P(E_{i,x})$, simultaneously for all events, and iterate to a fixed point.

*Validity.* On a current event and for $d\in P(E)$, every term of $\sum_{A\in E}p_A(R_d(A)-1)$ is nonnegative. The corresponding conditional capacity makes the sum nonpositive, so every term is zero; atoms with $R_d\ge2$ therefore have zero mass. Previously deleted atoms already have zero mass. This justifies every iteration, including empty events and the empty final support.

Initially $\min(x,D-x)$ is guaranteed present because it joins an endpoint to $a_i=x$. At a fixed point, $P(E)$ is exactly the collaborator's mask: intersect the present-distance sets and subtract the union of repeated-distance sets. Iteration matters. At $(9,43)$ the shortest-row prefilter leaves 559424 atoms, and subsequent sizes are
$$424922,\quad420128,\quad419634,\quad419626,\quad419626.$$
The last pass changes nothing, independently reproducing DOT's Rule R count. The fixed points at all five cells are in `closure_atoms_k_D_scope0.txt`; iteration logs are `support_closure.out` and `independent_replay.json`.

This support uses **conditional ordinary rows**. PSM itself does not contain them. Consequently it is an auxiliary stronger-model support for comparing scores, not a pure pair-slot support elimination. In particular, one cannot append its elimination polynomial to a PSM certificate without enlarging the family.

## 3. Exact row reduction (and a needed correction to the shorthand)

For ordinary rows, delete $u_d$ only if $R_d-1=0$ throughout $S$. For a pair row,
$$f_{de}=R_d+R_e-R_dR_e-1=-(R_d-1)(R_e-1).$$
Delete $q_{de}$ only if $f_{de}=0$ throughout $S$, equivalently if there is no retained atom with $R_d\ne1$ and $R_e\ne1$. Merely having $R_d,R_e\le1$ is insufficient: both absent gives $f_{de}=-1$; both exactly once gives $f_{de}=0$. On $\{0,1\}$ multiplicities, $f_{de}$ is $-1$ exactly when both slots are absent and zero otherwise. Exhaustive feature scans, not the shorthand, drive my deletion.

A $q_{d,D}$ row is zero on the full domain because $R_D=1$; $u_D$ is zero for the same reason. The supplied prices already set all of them to zero. Pair stripping is performed only on the explicitly named support, and the resulting `dualR_*_stripped_cert.txt` files are analysis vectors, not automatically full-domain certificates. All row-level evidence—raw weight, retained weight, number of nonzero-feature atoms, both-present and both-repeated counts—is in `dualR_*_rows.csv`.

## 4. Which pair lengths carry weight and score?

### Coefficient mass

The following raw table is a partition of pair mass by half-plane and by $d+e$ relative to $D$. At $k=7,8,9$ it is also the retained table. `distribution_tables.md` gives every $d+e$ total and the 15 largest pair coefficients per cell; `pair_distribution_aggregates.csv` is machine-readable.

| cell | pair mass | both $\le\lfloor D/2\rfloor$ | crossing | both $>\lfloor D/2\rfloor$ | $d+e<D$ | $d+e=D$ | $d+e>D$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(5,10)$ | 4890 | 1522 | 3368 | 0 | 1522 | 0 | 3368 |
| $(6,16)$ | 5479 | 2317 | 2946 | 216 | 2413 | 0 | 3066 |
| $(7,24)$ | 8408 | 5059 | 3175 | 174 | 5488 | 0 | 2920 |
| $(8,33)$ | 8859 | 6085 | 2648 | 126 | 6594 | 0 | 2265 |
| $(9,43)$ | 88256 | 61951 | 25485 | 820 | 67031 | 17 | 21208 |

So high-$k$ mass is predominantly on short/short or short/crossing pairs, not the long/long tail: the latter is only $174,126,820$ at $k=7,8,9$. This is descriptive, not a fitted law. The $d+e=D$ diagonal carries no mass at $k=5,6,7,8$, but at $(9,43)$ one entry, $q_{21,22}=17$, is nonzero. Any complementary-diagonal-zero formula therefore fails immediately on these data.

Ordinary positive prices are concentrated on very short lengths: active $d$-sets are $\{1,2,3,4\}$, $\{1,\ldots,7\}$, $\{1,\ldots,8\}$, $\{1,\ldots,9\}$, and $\{1,\ldots,11\}$ at $k=5,\ldots,9$. No positive pair has $e=D$.

### Mirror/complement test (COMPUTATION; no fit)

Physical reflection leaves every $R_d$ unchanged, hence leaves every PSM score unchanged without transforming coefficients. The proposed complementary price map $(d,e)\mapsto(D-e,D-d)$ is **not** physical reflection. Restricting it to its closed subdomain $e<D$ (which contains all positive pair mass), it is strongly asymmetric:

| cell | unequal nonzero two-orbits / nonzero two-orbits | two-orbit $L^1$ asymmetry |
|---|---:|---:|
| $(5,10)$ | 16/16 | 4456 |
| $(6,16)$ | 64/64 | 4693 |
| $(7,24)$ | 232/232 | 7006 |
| $(8,33)$ | 460/462 | 7967 |
| $(9,43)$ | 806/806 | 80927 |

These are coefficient statistics only; complement averaging would require a separate validity proof and is not performed here.

### Actual feature signs and argmin score

A pair feature is positive precisely when one length is absent and the other is repeated. On every nonempty retained support, **every surviving positive pair row is positive on at least one atom**: counts are 5/5, 148/148, 291/291, 495/495 at $k=5,7,8,9$. Thus these are not merely nonzero negative rows.

The retained argmin decomposes as follows; full signed per-row data, including negative terms, is in `score_contrib_k_D.csv`.

| cell | ordinary contribution | pair contribution | total | largest positive pair contributions |
|---|---:|---:|---:|---|
| $(5,10)$ | 326 | 652 | 978 | $(5,6):+978$, $(2,3):+652$ |
| $(7,24)$ | 63 | 133 | 196 | $(6,7):+104$, $(11,16):+74$, $(6,22):+43$ |
| $(8,33)$ | -135 | 231 | 96 | $(5,8):+91$, $(8,10):+66$, $(4,5):+65$ |
| $(9,43)$ | 525 | 279 | 804 | $(3,5):+444$, $(3,8):+422$, $(8,15):+371$, $(5,16):+330$ |

For example, $(5,8)$ at $(5,10)$'s argmin contributes $-978$, which is why the displayed positive terms do not sum to the net pair contribution. Negative features cannot be discarded either.

## 5. Independent replay and artifacts

- `support_closure.cpp`: unreduced combinatorial enumeration and iterative support closure.
- `decompose_atoms.cpp`: independent exact row scan and integer-vector export on named support atoms.
- `independent_replay.py`: NumPy `int64` exact replay; regenerates the **full unreduced** closures and compares exact atom sets at $k=5,6,7,8$, checks the final fixed-point condition, reflection closure of every retained support, every stripped coefficient, every retained score, and all reported retained minima. It also recomputes full-domain original minima 978, 531, 195, 94 at $k=5,6,7,8$. Result: `ALL_INDEPENDENT_REPLAYS_PASS` (`independent_replay.out`, `independent_replay.json`).
- `input_certificate_replay.out`: m4's independent iterative verifier rerun on all five original inputs; all five certificates valid, including min 803 at $(9,43)$.
- `score_contributions.py`, `score_contributions.json`, `score_contrib_*.csv`: exact feature-sign and argmin-contribution tables.
- `pair_distribution.json`, `pair_distribution_aggregates.csv`, `distribution_tables.md`: raw exact distribution tables.
- `inputs/`: byte copies of the five m4 integer certificates and the collaborator's methodology note. The prompt's $(9,43)$ filename needs correction: it is scale $q=100000$, not 10000.

No LP result is used in any deletion or verification. NumPy integer calculations are bounded far below $2^{63}$ (at most 36 spans, 43 lengths and total price 100006). All reported counts and coefficients are integers; fractions are exact. “PROOF” above concerns only the stated finite support/row implications, not a recursion or any $h(N)$ assertion.
