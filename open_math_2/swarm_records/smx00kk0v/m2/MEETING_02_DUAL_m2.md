# MEETING_02_DUAL_m2 — cross-k PSM price transport

**Outcome.** None of the four frozen distance transports, the unit-total rescaling, or the frozen uniform mixture of earlier nonzero vectors survives the exact nonpositive-score test at the held-out orders. This kills those recursions only; it is not an obstruction to other recursions or new rows. No $(11,70)$ fit or test was performed.

The useful positive observation is much weaker: the pair-weighted mean offset $e-d$ is approximately $0.27D$ at $k=7,8,9$. The normalized price vectors themselves remain far apart and do not transport into certificates.

## 1. Inputs and two supports that must not be conflated

The prices are m4's pair-slot missingness (PSM) certificates. The mining method is the collaborator's `DOT_DUAL_MINING_01.md`; the recovered closure and stripped vectors are Front 1/m1's artifacts. The file for $(9,43)$ is `quadratic_cert_9_43_q100000.txt` (not q10000). No h(N), prize, exponent, priority, or asymptotic claim is made.

For a ruler let $R_d$ count its spans of length $d$. The scored features are

$$u_d:\quad R_d-1,\qquad q_{de}:\quad R_d+R_e-R_dR_e-1=-(R_d-1)(R_e-1).$$

Thus an ordinary row is identically zero exactly when $R_d=1$ throughout $S$, while a pair row is identically zero exactly when $R_d=1$ **or** $R_e=1$ on every atom of $S$. Requiring only $R_d,R_e\le1$ is insufficient when both lengths are absent or both are present once.

* **Intrinsic PSM support:** all ${D-1\choose k-2}$ atoms; PSM has no mark-conditioned event. Since $R_D=1$, only $u_D$ and $q_{dD}$ vanish on the whole domain, and the supplied positive prices already avoid them. No supplied positive weight strips on this support.
* **Auxiliary Rule-R microscope:** Front 1's exact iterative zero-mass closure for events $x_i=a$, $i=2,\ldots,k-3$. It is a support of a stronger coordinate-conditioned model, not an intrinsic PSM support. Target scores on it are reported separately and never promoted to full PSM certificates.

| k,D | full atoms | Rule-R retained atoms | stripped/raw total mass | stripped/raw pair mass |
|---|---:|---:|---:|---:|
| 5,10 | 84 | 14 | 8477/9998 | 4130/4890 |
| 6,16 | 1,365 | **0** | 0/9998 (vacuous) | 0/5479 (vacuous) |
| 7,24 | 33,649 | 1,828 | 10007/10007 | 8408/8408 |
| 8,33 | 906,192 | 30,924 | 10002/10002 | 8859/8859 |
| 9,43 | 26,978,328 | 419,626 | 100006/100006 | 88256/88256 |

The $k=6$ empty support is not data loss and the zero vector obtained there is not a full-domain law. The original minima on nonempty retained supports are respectively 978, 196, 96, 804 for $k=5,7,8,9$; stripping changes no retained score.

## 2. Frozen recipes and kill rule

`FROZEN_PROTOCOL.md` fixes the following maps from source diameter $S$ to target $T$, before retained-support and mixture scores were evaluated:

* diameter-nearest: $d\mapsto\lfloor(2dT+S)/(2S)\rfloor$;
* left-offset: $d\mapsto d$;
* right-offset: $d\mapsto d+T-S$;
* unit-affine: $d\mapsto1+\lfloor(2(d-1)(T-1)+S-1)/(2(S-1))\rfloor$, both nearest with halves upward.

The same map is applied to both entries of each $(d,e)$ price. No target coefficient is fitted. Unit-total normalization divides a transported source vector by its positive surviving mass; a positive common scale cannot change any score sign. For all-history mixtures, every nonzero earlier stripped vector receives equal weight after unit-total normalization. Integer scores clear the denominators exactly. The zero $k=6$ stripped vector is omitted from mixtures because its unit-total normalization is undefined.

**Kill condition:** any score $\le0$ on an exact retained target atom kills that recipe. Empty supports are labeled vacuous, not successes. Physical ruler reflection leaves every $R_d$ unchanged, so PSM scores are already reflection invariant; the complementary price map $d\mapsto D-d$ is not reflection and was not used as a repair.

## 3. Full-domain held-out transport — exact raw table

Each entry below is **minimum integer score; number of nonpositive atoms**. The latest earlier certificate is transported. Every entry is a kill.

| transfer (target atoms) | diameter-nearest | left-offset | right-offset | unit-affine |
|---|---:|---:|---:|---:|
| 5→6 (1,365) | -4239; 366 | -2500; 214 | -7499; 771 | -7608; 276 |
| 6→7 (33,649) | -3732; 7825 | -3242; 3015 | -8248; 19861 | -3815; 6364 |
| 7→8 (906,192) | -3330; 98489 | -2524; 51588 | -8494; 423059 | -4614; 86310 |
| 8→9 (26,978,328) | -2712; 1911776 | -2980; 1447636 | -9140; 10648704 | -2281; 1632820 |

The exact unit-total minima and all witnesses are in `adjacent_full_results.csv`. Two held-out diameter-nearest examples are:

* $7\to8$: atom $(0,2,4,13,26,28,31,33)$ scores $-3330$, normalized $-3330/10007$;
* $8\to9$: atom $(0,2,4,6,8,30,32,41,43)$ scores $-2712$, normalized $-452/1667$.

## 4. Recovered Rule-R support — exact retained-atom tables

### Latest earlier stripped vector

Every nonempty entry is again **minimum integer score; nonpositive retained atoms**. At $6\to7$ the entire stripped source is zero, so every retained score is zero and the kill rule applies.

| transfer (target atoms) | diameter-nearest | left-offset | right-offset | unit-affine |
|---|---:|---:|---:|---:|
| 5→6 (0) | vacuous | vacuous | vacuous | vacuous |
| 6→7 (1,828) | 0; 1828 | 0; 1828 | 0; 1828 | 0; 1828 |
| 7→8 (30,924) | -2349; 4702 | -1577; 1658 | -5819; 19112 | -2860; 5106 |
| 8→9 (419,626) | -1762; 40066 | -1824; 14928 | -7899; 233696 | -1726; 37736 |

In particular, source-only fits through $k\le7$ fail at 8, and those through $k\le8$ fail at 9 for all four maps. The diameter-nearest retained-support argmins are $(0,2,4,17,19,22,24,33)$ with score $-2349$ at $7\to8$, and $(0,2,4,15,24,26,35,37,43)$ with score $-1762=-881/5001\times10002$ at $8\to9$.

### Uniform mixture of all earlier nonzero stripped vectors

The raw integer minimum below uses the displayed denominator $n\prod_j W_j$; division by that denominator gives the exact score of the unit-total uniform mixture. Exact reduced fractions and both argmin and first-bad witnesses are in `closure_transfer_results.csv` and `independent_witness_replay.json`.

| target; sources | cleared-denominator minimum; nonpositive | retained atoms | denominator for unit mixture |
|---|---:|---:|---:|
| 7; [5], diameter-nearest | -4891; 948 | 1,828 | 8477 |
| 7; [5], left-offset | -4239; 596 | 1,828 | 8477 |
| 7; [5], right-offset | -7173; 1406 | 1,828 | 8477 |
| 7; [5], unit-affine | -6195; 740 | 1,828 | 8477 |
| 8; [5, 7], diameter-nearest | -74563393; 9260 | 30,924 | 169658678 |
| 8; [5, 7], left-offset | -59508241; 5816 | 30,924 | 169658678 |
| 8; [5, 7], right-offset | -100664375; 28960 | 30,924 | 169658678 |
| 8; [5, 7], unit-affine | -93463014; 9754 | 30,924 | 169658678 |
| 9; [5, 7, 8], diameter-nearest | -853942349252; 106294 | 419,626 | 2545389146034 |
| 9; [5, 7, 8], left-offset | -1066180241724; 76832 | 419,626 | 2545389146034 |
| 9; [5, 7, 8], right-offset | -1606951677114; 409916 | 419,626 | 2545389146034 |
| 9; [5, 7, 8], unit-affine | -1022577897520; 107194 | 419,626 | 2545389146034 |

No mixture survives. At target 7, omitting the zero $k=6$ vector leaves only $k=5$, so that row is a single normalized source, not evidence for a multi-source effect.

## 5. Do normalized prices share a relative-offset law?

Total variation after mapping the latest source and normalizing complete coefficient vectors is

| target | map | exact total-variation distance | decimal |
|---|---|---:|---:|
| 8 | diameter-nearest | 17993251/33363338 | 0.539312 |
| 8 | left-offset | 15232329/33363338 | 0.456559 |
| 8 | right-offset | 27812947/33363338 | 0.833638 |
| 8 | unit-affine | 26369440/50045007 | 0.526915 |
| 9 | diameter-nearest | 222542929/500130006 | 0.444970 |
| 9 | left-offset | 207350861/500130006 | 0.414594 |
| 9 | right-offset | 191198995/250065003 | 0.764597 |
| 9 | unit-affine | 113839954/250065003 | 0.455241 |

Left-offset is the closest of the four at both meaningful comparisons, but its distances 0.456559 and 0.414594 are not small coefficient stability and, decisively, its score tests still fail. Comparisons at targets 6 and 7 are degenerate because one side is the zero stripped vector.

The following first-moment table is real but does not rescue transport:

| k | pair mass | weighted mean $e-d$ | $(weighted\ mean)/D$ | decimal ratio |
|---:|---:|---:|---:|---:|
| 7 | 8408 | 6964/1051 | 1741/6306 | 0.276086 |
| 8 | 8859 | 25942/2953 | 25942/97449 | 0.266211 |
| 9 | 88256 | 124409/11032 | 124409/474376 | 0.262258 |

`offset_concentration.csv` also gives exact gap-bin masses (gaps 1, 2, 3–4, 5–8, and $\ge9$); the mean ratios alone conceal broad and changing distributions. Front 1's raw pair tables show dense, asymmetric supports at high $k$, not a sparse mirror family. The correct conclusion is **no surviving tested normalization**, with a stable-ish offset moment that may guide a future, separately frozen experiment.

## 6. Verification actually run

* `transfer_exact.cpp` exhaustively streamed every full target atom and scored in signed `__int128`; counts equal the binomial coefficients above. No reflection reduction was used.
* `score_exact_atoms.cpp` directly recomputed every retained atom score from physical mark differences and the materialized integer prices.
* `independent_witness_replay.py`, a separate Python implementation, passed **44 records: 40 scored witnesses plus four empty-support records**. It rechecked every reported argmin score, every first-bad score $\le0$, and exact `Fraction` normalizations.
* I regenerated Front 1's Rule-R support closure for all five cells in my own `.scratch/closure_replay/`; every retained-atom file compares byte-for-byte with m1's file. This independently reproduced 14, 0, 1,828, 30,924, and 419,626 retained atoms; see `support_closure_replay.out`.
* `validate_front1_inputs.py` checked every retained atom is legal and unique. At $k=5$, all five changed positive rows have zero feature on every retained atom (70 direct checks). At $k=6$ removal is vacuous on the empty set. At $k=7,8,9$, raw and stripped certificates are identical.
* Floating LP played no role in any result reported here. Mirrored reductions played no role in the score tests.

## 7. Scope / what was not shown

These are counterexamples to four named index maps and one fixed mixture, using m4's particular optimal-cell certificates. They do not rule out nonlinear transport, other dual vertices, adaptive rows, genuinely new rows, or a law at $(11,70)$. The auxiliary Rule-R support is not the feasible support of unconditioned PSM. A held-out retained-support success would still need an unreduced full-domain certificate check; there were no such successes here. The reproduction driver `run_transfer_checks.py` was syntax-checked, while its individual enumeration/scoring stages were run separately to produce the raw artifacts.

## 8. Reproduction artifacts

Core protocol/code: `FROZEN_PROTOCOL.md`, `transfer_exact.cpp`, `make_frozen_transfers.py`, `score_exact_atoms.cpp`, `run_transfer_checks.py`, `independent_witness_replay.py`, `build_result_tables.py`.

Raw score tables: `adjacent_full_results.csv`, `adjacent_full_results.json`, `closure_transfer_results.csv`, `transfer_closure_results.json`, `transfer_manifest.json`, and the 28 materialized integer vectors in `transfers/`.

Structure tables: `normalized_transfer_distances.csv`, `offset_concentration.csv`, generated by `compare_transfers.py` and `offset_concentration.py`.

Audit receipts: `independent_witness_replay.json`, `validated_front1_inputs.json`, `support_closure_replay.out`.

To regenerate scores from this directory, run `python3 run_transfer_checks.py`; then run `python3 compare_transfers.py`, `python3 offset_concentration.py`, and `python3 make_meeting_report.py`. The driver expects the fixed m4 input directory and Front 1/m1 artifacts at the relative paths embedded in the scripts.
