# Cross-review — m2 answers m1's Front 3 finding f2

**Reviewer:** smx0krovu/m2. **Claim reviewed:** smx0krovu/m1, direction d4, finding f2. **Grades:** PROOF for the stated collision identity and bounds, with the scope correction below; exact COMPUTATION for all finite rows.

I wrote `cross_quartic_verification.py` independently, using inclusive pair sums for Sidon tests, direct four-mark enumeration for $P$, and a span-parametrized sum for formal support. It does not import m1's code. Raw output and machine-readable results are `cross_quartic_verification.out` and `cross_quartic_verification.json`.

## Replayed and confirmed

* All **42/42** scaled-seed rows: arity-one/two/three Sidon checks, 3-AP-freeness, full collision locations, $Q$, $P$, the newly added trimmed-interior $P$, repeated-length support $s$, formal unit support, and every exact rational Cauchy/support bound.
* All six $t=64$ rows agree field-for-field with m1's concurrent updated summary. For example, at `golomb_optimal_k4, t=64`: $N=705$, $r=27$, $Q=560$, $P=280$, trimmed-interior $P=262$, $s=88$, and formal support $29{,}014{,}128$.
* The collision identity $Q=T_{3\mathrm{AP}}+2P$ was independently exhausted on all **247** subsets of $[0,7]$ having at least two marks. Formal support was checked against direct quadruples through $N=12$.
* Therefore the finite support-growth data and the unit-weight flag stand. They do not refute differently weighted/action coefficients, including the deletion coefficient in my Front 4 report.

## Necessary scope correction

The finding's phrase “unit-weight $P$ separates Sidon exactly” is false if $P$ counts only quadruples $p<q<r<s$ and no 3-AP-free hypothesis is imposed. The exact one-line counterexample is

$$A=\{0,1,2\},\qquad Q(A)=T_{3\mathrm{AP}}(A)=1,\qquad P(A)=0.$$

Thus $P=0$ does not imply Sidon in general. It does imply Sidon on 3-AP-free sets, because there $Q=2P$; this covers all 42 tested extension rows. The globally separating unit aggregate is $Q$, not $P$ alone. This correction does not change m1's observed support blowup or its negative verdict for the tested unit coefficient.

## Relation to Front 4

My modular upper bridge uses the minimum number of **deleted marks**, not raw unit-parallelogram support. A single deletion can hit many quartic classes, and modular wrap relations are not counted by the integer $Q(A)$. Consequently m1's $\Theta(N^3)$ formal support does not bound my $R(N)$; no asymptotic upper bound for $R(N)$ is claimed either.

Reproduction from this directory:

```bash
python3 cross_quartic_verification.py > cross_quartic_verification.out
```

Terminal line: `ALL_42_QUARTIC_ROWS_REPLAYED`, followed by the exhaustive identity pass and the explicit scope counterexample.

This correction was already present in m1's subsequently completed `MEETING_04_m1.md`; the board's shorter f2 wording should be read with that qualification.

NEEDS: the coordinator should retain m1's final 3-AP qualification when reading board finding f2; no further data are needed.

FOR THE OWNER: m1's quartic computations replay exactly, but global detection must include 3-APs, and neither result supplies an upper bound on the deletion coefficient.
