# MEETING-01 full-programme audit — member m9, Front 11 (ledger audit)

**Scope.** Independent audit of `results/MASTER_PLAN.md`,
`results/meeting01/MEETING_01_OPENMATH.md`, and `results/CAPABILITIES.md`
against their scripts, certificates, data, and primary sources. Computations were
run in this VM on 28 Nov 2026. Nothing below is a global asymptotic Sidon,
award-status, or precedence assertion.

**Grades.** **PROOF** means a self-contained mathematical argument or a
kernel/exact certificate with all premises shown. **COMPUTATION** means an exact
replay or complete finite enumeration with its domain stated; floating-point
fits are descriptive only. **GUESS** means an extrapolation or an application
whose transfer has not been proved. **CITED** identifies an external premise,
not a local verification.

## Executive correction list

| ID | Ledger location | Finding and required correction | Grade |
|---|---|---|---|
| L1 | Meeting Part 1 | The script computes missing distances through `round(k**1.5)` **inclusively**, not distances strictly below `floor(k**1.5)`. Twelve of 61 rows vary among the original, floor-inclusive, and floor-strict conventions. Publish the convention and raw rows. | COMPUTATION |
| L2 | Meeting Part 1 | `0.95*k^0.609` is not a Ruzsa fit. It is the fit to all 34 positive rows selected by `'cut_' in name` (Singer/Bose/Ruzsa/cyclic). On the same data and convention, Ruzsa-only gives `1.258576598*k^0.633139653`. | COMPUTATION |
| L3 | Meeting Parts 1–3 and `STATUS.md` | Finite tables do not prove a little-\(o\) statement or a \(\Theta(D)\) growth law. The endpoint numbers also lack a normalization; rescaling makes their “separation” arbitrary. Replace the asymptotic wording by finite observations. | PROOF (scaling) + GUESS (extrapolation) |
| L4 | Meeting Part 3 | The reported \(k=11\) separation \(52\) is not the shipped scan's answer. The scan gives \(208/5=41.6\) with `c_end=4`; \(52\) is the same direction scaled by \(5/4\), with `c_end=5`. The original script crashes on an empty census before reaching \(k=11\). | COMPUTATION |
| L5 | Meeting Parts 9–10 | “Uniform rejection sampling is impossible” is false literally and unproved as a probability estimate. Exact expected repeated-difference collision-pairs at the stated \(n=269,k=17\) domain are \(943160/23941=39.395179817\ldots\), not about 45.5868 from the independent-pair approximation. Say “practically unsuccessful in the tested implementation”; no acceptance probability was estimated. | COMPUTATION + PROOF of nonzero acceptance |
| L6 | Master §12; Meeting Part 5 | Target A's matrix theorem and sharpness certificate pass Lean replay, but “any capacity certificate consumes records up to moment order …” does not follow. No map from Sidon/capacity certificates to the two matrix channels is defined. Restrict the application to channel-moment-based arguments or mark it a heuristic analogy. | PROOF (scope) |
| L7 | Meeting replay artifacts | `make_rulers_01_v2.py` and `sidonlib.py` are Google Drive HTML warning pages with a `.py` suffix, not Python. Restore the real sources. The ruler table itself independently passes the Sidon check, so this is a packaging fault, not a refutation of the table. | COMPUTATION |
| L8 | Master header, §12/§14; CAPABILITIES §1 | Accepted-solution totals are stale/inconsistent. The three boards enumerated in Master §12 total \(11+10+9=30\), not 20. Master §12's 46 becomes 52 after §14's six E-COUPLE accepts. Combining later documented accepts, while de-duplicating Target A, gives 66 before the present audit swarm; this is ledger arithmetic, not a fresh board census. | COMPUTATION |
| L9 | Master §§13–14 | “Location data are necessary,” “every charging-rule family,” and “no charging rule produces” are broader than the tested models. Use “the tested mean-only/charging families require additional constraints; other rules are not excluded.” | PROOF (quantifier scope) |
| L10 | Master §10/§11 | Replace the typo “Hou–Zhou” by “Hou–Zhao.” Present the coefficient sequence as a dated source table: the arrows are neither monotone improvement (\(0.94304\to0.94349\)) nor chronological (Hou–Zhao v1 predates COT). | CITED/editorial |
| L11 | Meeting header | “All numbers from code run in this VM” is too broad while the document also carries fetched GPT results and cited optima not replayed in this programme. Change to “Open Math-computed numbers were run in this VM; fetched/cited values are labelled separately.” | Procedural scope |
| L12 | Master §13 and current consolidation | Do not carry historical global \(h(N)\) assertions into the new consolidated audit as fresh conclusions. Keep them only in their dated, attributed source context subject to the current no-\(h(N)\)-claim rule. Mark “first positive result” in §7 as programme-internal, not a general precedence assertion. | Editorial discipline |

## 1. Part 1: exact replay of all 61 rulers

Independent code: [`audit_missing.py`](audit_missing.py); raw output:
[`audit_missing.out`](audit_missing.out); all 61 machine-readable rows:
[`missing_audit_rows.csv`](missing_audit_rows.csv). The shipped script and input
were copied to [`replay_missing/`](replay_missing/) and run without editing;
its output is `replay_missing/original_output.txt`.

The independent reader verified every row has the stated length, diameter, and
ordered marks, and that all \(\binom{k}{2}\) positive differences are distinct.
Thus **61/61 data rows are ordinary Sidon rulers** (COMPUTATION, complete input
census). It also reproduced the shipped script's original values, including
zero missing counts on Singer cuts for \(q\ge11\), and Bose maximum 8 at
\(q=59\), **on the shipped rounded-inclusive convention**.

### 1.1 The convention changes

`floor_k_3_2(k)` below is computed exactly as `isqrt(k**3)`. “Original” is the
shipped `int(round(k**1.5))`, counting distances \(1,\ldots,w\). The two literal
alternatives use an exact floor, respectively inclusive and strict at \(w\).
Only rows with at least one different count are printed; all 61 are in the CSV.

| ruler | \(k\) | floor \(w\) | rounded \(w\) | original | floor inclusive | floor strict |
|---|---:|---:|---:|---:|---:|---:|
| golomb k4 | 4 | 8 | 8 | 2 | 2 | 1 |
| golomb k6 | 6 | 14 | 15 | 2 | 1 | 0 |
| Singer q7 | 8 | 22 | 23 | 1 | 1 | 0 |
| Ruzsa p7 | 6 | 14 | 15 | 4 | 4 | 3 |
| Bose q11 | 11 | 36 | 36 | 3 | 3 | 2 |
| Ruzsa p11 | 10 | 31 | 32 | 6 | 5 | 5 |
| Ruzsa p17 | 16 | 64 | 64 | 7 | 7 | 6 |
| Ruzsa p19 | 18 | 76 | 76 | 8 | 8 | 7 |
| Ruzsa p37 | 36 | 216 | 216 | 13 | 13 | 12 |
| Ruzsa p59 | 58 | 441 | 442 | 23 | 22 | 22 |
| cyclic 314 | 16 | 64 | 64 | 12 | 12 | 11 |
| cyclic 319 | 16 | 64 | 64 | 11 | 11 | 10 |

In particular, the ledger's cyclic values \((11,12,11)\) are the original
rounded-inclusive values; literal floor-strict values are \((11,11,10)\).
These are definition corrections, not new constructions or exclusions.

### 1.2 Fits: the Ruzsa attribution is wrong

The following independently recomputes the script's log–log OLS on **positive
counts only**. Coefficients and exponents are floating-point descriptive fits,
not certificates and not asymptotic estimates. The original selection has 48
algebraic/cyclic rows total, of which 34 have positive count.

| selection | original rounded-inclusive \(a,b,n_+\) | floor inclusive \(a,b,n_+\) | floor strict \(a,b,n_+\) |
|---|---|---|---|
| Golomb optimal (13 total) | 0.406603916, 0.863881157, 10 | 0.291093858, 0.987347457, 10 | 0.190559947, 1.173238079, 9 |
| Ruzsa (15 total) | **1.258576598, 0.633139653, 15** | 1.158151205, 0.653962840, 15 | 0.859653741, 0.731809046, 15 |
| Bose (15 total) | 0.656494899, 0.588301897, 15 | 0.656494899, 0.588301897, 15 | 0.521669649, 0.649502218, 15 |
| shipped `'cut_'` selection (48 total) | **0.949926816, 0.608876841, 34** | 0.918028107, 0.617440884, 34 | 1.022333359, 0.583847381, 33 |
| Ruzsa+Bose (30 total) | 0.972745571, 0.589959546, 30 | 0.929973162, 0.601326321, 30 | 0.712178092, 0.671659768, 30 |

No meaningful Singer power fit exists: only q7 is positive on the original and
floor-inclusive conventions, and none is positive on floor-strict. The ledger's
Golomb fit is reproduced on its own convention. Its “Ruzsa fit” is actually the
fourth row of this table. The strong change in finite Golomb exponents across
conventions is further reason not to turn them into a little-\(o\) conclusion.

## 2. Part 3: the \(\Theta(D)\) statement is not well-defined

Independent replays:

- [`nine_mark_replay.out`](nine_mark_replay.out): exact exhaustive script finds
  80 oriented rulers at \((9,48)\), minimum 14 and maximum 32, matching the
  ledger.
- Original `ten_eleven_search.py`: finds two rulers at \((10,55)\), then raises
  `ValueError: max() iterable argument is empty` at \((10,56)\). Its saved
  failure output is [`ten_eleven_search.out`](ten_eleven_search.out).
- [`ten_eleven_replay_fixed.py`](ten_eleven_replay_fixed.py) changes only empty
  census handling and includes the omitted \(D=57\). Its complete output is
  [`ten_eleven_replay_fixed.out`](ten_eleven_replay_fixed.out).

The fixed complete replay confirms counts \(2,0,0\) at \((10,55)\),
\((10,56)\), \((10,57)\), and four at \((11,72)\). It obtains:

| cell | shipped scan's best direction | exact equal-gap mean | integral maximum | exact separation |
|---|---|---:|---:|---:|
| \((10,55)\) | `c_end=4, c_next=0` | \(440/9\) | 12 | \(332/9=36.888\ldots\) |
| \((11,72)\) | `c_end=4, c_next=0` | \(288/5\) | 16 | **\(208/5=41.6\)** |

The ledger's \(72-20=52\) uses the same two outer-gap direction with
`c_end=5`, outside the script's `range(0,5)`. It is exactly
\((208/5)(5/4)=52\). This is not a different true maximum or a stronger
normalized result.

More fundamentally, if \(s(c)\) is the mean value minus the integral maximum
for weights \(c\), then \(s(\lambda c)=\lambda s(c)\) for every
\(\lambda>0\). Whenever one positive separation exists, the unnormalized
separations are unbounded. Consequently the displayed progression
\(4/48\to36.9/55\to52/72\) cannot define a growth order, and neither can a
\(\Theta(D)\) assertion, without a fixed normalization and the full mean
polytope. The code's artificial weight bound 4 does not solve this: it puts an
optimum on the boundary, and \(k=11\) silently changes the scale to 5.

This correction is not presented as new mathematics. GPT Cycle 1 §B had
already recorded the scaling proof and adopted \(|u|+|v|\le1\). Part 3 and
`STATUS.md` should be marked **superseded by that normalized analysis**. The
separate E-INTEGER collapse proof is not affected.

## 3. Rejection sampling: exact expectation and a probability wording fix

Code and full fractions: [`audit_numeric.py`](audit_numeric.py),
[`audit_numeric.out`](audit_numeric.out). For a uniform \(k\)-subset of an
\(n\)-point interval, two distinct equal-difference pairs either overlap,
forming a three-term progression, or use four distinct positions. Put
\(p_r=\binom{k}{r}/\binom{n}{r}\). For distance \(d\), there are
\(\max(n-2d,0)\) overlapping adjacent edge-pairs and
\(\binom{n-d}{2}-\max(n-2d,0)\) disjoint edge-pairs. Summing their selection
probabilities gives the exact expectation. The implementation was checked
against complete subset censuses for \(n=4,\ldots,8,k=4\), all passing.

At \(n=269,k=17\):

- overlapping contribution: \(91120/23941=3.8060231402\ldots\);
- disjoint contribution: \(852040/23941=35.5891566768\ldots\);
- total: **\(943160/23941=39.3951798171\ldots\)**;
- independent-pair birthday approximation:
  \(821610/18023=45.5867502636\ldots\).

The use of \(e^{-45}\) as an acceptance probability is only a Poisson
heuristic, not a bound; no such estimate is needed for the measured generator
failures. Literal impossibility is also refuted without a probability estimate:
the input contains a 17-mark Sidon ruler of diameter 199, wholly inside
\([0,268]\), independently checked to have 136 distinct positive differences.
Uniform acceptance is therefore nonzero. Retain only the practical statement
that the tested rejection implementation was unsuitable, with its node/time
budget, and leave the exact acceptance probability **UNKNOWN**.

## 4. Target A: theorem confirmed; capacity interpretation needs a premise

I copied the independent replay sources into [`targetA_replay/`](targetA_replay/)
and ran `bash VerifyTargetA.sh`. It rebuilt the general two-channel theorem, the
exact finite corollary, the normalized paper example, and the rational sharpness
certificate; all three intended-failure controls failed at their intended
contradictions. Reported axiom dependencies contain only `propext`,
`Classical.choice`, and `Quot.sound`. See `targetA_replay/replay_console.out`
and `targetA_replay/TargetA.log`. Independent exact moment arithmetic in
`audit_numeric.py` gives \((2,0,98,0)\) and \((2,0,98,-4704)\).

So the **matrix theorem and its \(Q=4\) endpoint sharpness certificate are
confirmed** (PROOF, kernel and exact computation). There is no off-by-one in
that certificate: both hidden blocks are two-dimensional, moments below
\(Q-1=3\) agree, and kernels differ.

The universal capacity conclusion in Master §12 and Meeting Part 5 is a
separate assertion. Neither ledger defines a transformation from an arbitrary
capacity certificate into \(B_i,D_i\), nor shows that its soundness depends on
recovering those channels. The accepted `TargetA.md` itself correctly says the
matrix theorem does not prove or refute the capacity reformulation. Therefore:

> **Conditional application only:** an argument based solely on the first \(Q\)
> two-channel moments cannot infer a different kernel future. Any other use of
> the matrix theorem in the Sidon programme is a GUESS until such a transfer is
> supplied.

## 5. Packaging, bookkeeping, and capability checks

### 5.1 Broken `.py` artifacts

`file` and `py_compile` identify `make_rulers_01_v2.py` and `sidonlib.py` as
HTML documents; Python raises `SyntaxError` at `<!DOCTYPE html>`. Both checks are
recorded in [`html_script_check.out`](html_script_check.out). SHA-256:

- `make_rulers_01_v2.py`:
  `d15c0fe313776cdb97466485fc33da5d37073279a05b6c36966aea1444623a5e`;
- `sidonlib.py`:
  `9427fc4d171f3976dcf754193e029af364326a0d82f67713b2cc3bedd56181c5`.

Restore the actual files, then rerun generation. Until then, credit
`RULERS_01.txt` as an independently verified data table, not as a table whose
shipped generator replays. No content from the HTML was executed or treated as
an instruction.

### 5.2 Ledger totals

Using only counts explicitly printed in the documents:

| documented stage | arithmetic |
|---|---:|
| first three boards listed in Master §12 | \(11+10+9=30\) |
| six-expedition total in Master §12 | \(30+8+6+1+1=46\) |
| after Master §14 E-COUPLE | \(46+6=52\) |
| add Q, corrected Q, E-INTEGER | \(52+4+2+4=62\) |
| add two smwzsqfzc and two v7 accepts | \(62+2+2=66\) |

Target A is already in the 46 and must not be added again from Meeting's
“11 accepted” header. The 66 is a documented running total only; it neither
counts this audit swarm nor substitutes for reading every board. Fix the
header's 20 and update CAPABILITIES' 46/“six expeditions” snapshot, or attach
explicit timestamps.

The local runtime does match CAPABILITIES on Python **3.12.14**, Lean
**4.35.0**, and **27 skill directories**. “Zero unverified accepts” remains a
procedural attestation, not a fact established by these files alone.

## 6. Attribution and certificate checks that passed

These are positive controls; they do not extend beyond the stated sources and
finite certificates.

1. **Varlamov certificate.** Exact replay in [`var_replay/`](var_replay/) passed
   **12,289/12,289** covering inequalities at \(n=512,m=1024,L=12\), with
   SHA-256
   `fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`.
   `check_barrier.py` also rejected the corrupted control. Grade:
   **COMPUTATION**, exact finite certificate arithmetic. This does not by itself
   prove the upstream Hou–Zhao lemma or the universal barrier theorem.
   [Tao's constants page](https://teorth.github.io/optimizationproblems/constants/5a.html)
   identifies Varlamov's independent certificate and the same hash. Akwei's framework/kernels are separately credited there.
2. **Hou–Zhao and COT.** The primary arXiv pages for
   [2607.01169](https://arxiv.org/abs/2607.01169) and
   [2610.36207](https://arxiv.org/abs/2610.36207) confirm the authors, the
   \(0.94349\ldots\) vector-smoothing result, and COT's explicit \(k\ge483\)
   statement. The separate Chen priority/date detail was not independently
   supported by a primary source in this lane; keep it **CITED/unverified**
   rather than claiming all attribution details were source-checked.
3. **Cariboni and Buratti–Stinson.** The live
   [OEIS A260999 b-file](https://oeis.org/A260999/b260999.txt) gives
   \(a(133)=12,a(134)=10,a(135)=11\). The primary Buratti–Stinson
   [HTML Table 1](https://arxiv.org/html/2007.01908v2) explicitly lists
   \(v=134,k=11\) as “does not exist.” These credit assignments are confirmed.
4. **V7 calibration bound.** Independent integer construction of the selected
   spans gives crossing vector \((3,5,7,7,7,7,5,3)\), total
   \(1+\cdots+22=253\), hence \((7\cdot48-253)/2=83/2\). This confirms the
   **upper-bound argument only**, not the five-cell witness table.
5. **Rule R configuration counts only.** Direct binomial arithmetic confirms
   \(736281,906192,26978328\) at \((8,32),(8,33),(9,43)\). No Rule R proof or
   feasibility result is certified by this counting check.

## 7. Claims deliberately not certified in this lane

I did **not** rerun the full Rule R configuration streams or integer price
certificates, the 13 V7 witness/Farkas files, the k=11/k=13 Cycle-2 ladder, the
SA asymptotic obstruction, the cyclic ledger, or the BHP/Li lower-side sources.
Each belongs to another audit front. The affirmative checks above must not be
read as covering those results. The V7 diameter table also uses cited mean
floors at some cells; its consolidation should show those premises rather than
imply every lower floor was re-proved by the five feasible witnesses.

## Reproduction index

```bash
python3 audit_missing.py
python3 audit_numeric.py
(cd targetA_replay && bash VerifyTargetA.sh)
(cd var_replay && python3 verify_certificate.py certificate.json \
  --output certificate_replay.json && python3 check_barrier.py)
python3 ten_eleven_replay_fixed.py
```

All four exact/Lean audit scripts completed with exit status 0. The fixed
\(k=11\) exhaustive replay completed in 479.0 s for its last cell. The original
`ten_eleven_search.py` was also run and failed as documented; that failure is a
script defect, not an empty-search inference.
