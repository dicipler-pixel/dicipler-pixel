# Meeting report: Pool A ground truth for the priced ladder

**Outcome — COMPUTATION (exhaustive, internally audited; aggregate counts independently replayed by m5).** The pre-registered half-distance diagonal family already deletes every Pool A atom: $|A|=33{,}649$, Sidon count $0$, linear residual $0$. The $(6,17)$ control has $1{,}820$ atoms, $8$ Sidon atoms, $1{,}812$ deletions, and residual exactly those $8$ genuine rulers. Every reported deletion has an exported positive-row witness.

**KILL LINE, pre-registered in `preregistration.md` before enumeration:** the ladder reading fails if on two independent pools (i) every $T\in\{1,2,3,6,34,35\}$ deletes no atom all-ones does not, and (ii) the optimal price vector's per-step $T_n$ are not constant; if it fails, say so and give the residuals.

**Ladder status — OPEN for this lane.** I ran no ladder injection and computed no optimal price vector. Under the declared family below, Pool A has an empty live-atom set after the linear stage, so this family supplies no Pool A priced experiment and no per-step $T_n$. That is a family-specific degeneracy, **not** the two-pool falsification required by the kill line. Step 3 residuals are therefore not available from this lane, rather than zero.

## 1. Declared restriction and exact linear criterion

Throughout, $e=(i,j)$ ranges over all index pairs, and the one fixed family is

$$
F_{1/2}(k,D)=\left\{R_{(e,h,d)}:h=d,\quad 1\le d\le\left\lfloor\frac D2\right\rfloor\right\}.
$$

The normalized restriction is exactly $d/D\le 1/2$, implemented with `Fraction(1,2)` and the integer cutoff $\lfloor D/2\rfloor$. The only $k$ dependence is the canonical index-pair domain. Full rows appear below only for the mandatory triviality statement, not for a claimed residual gain.

**PROOF — ROW re-derived.** On a genuine Sidon ruler, $N_d\le1$ for every $d$. Since $1\{\operatorname{gap}_e=h\}\in\{0,1\}$,

$$
R_{(e,h,d)}=1\{\operatorname{gap}_e=h\}(N_d-1)\le0.
$$

**PROOF — full-row triviality re-derived.** If an atom is non-Sidon, choose $d$ with $N_d\ge2$ and an index pair $e$ of gap $d$. The full diagonal row $R_{(e,d,d)}=N_d-1>0$ deletes it. Conversely no positive linear combination of nonpositive rows can delete a genuine ruler. Thus the full diagonal family (and a fortiori the full row family) has residual exactly the Sidon atoms. This is not a new certificate mechanism.

**PROOF — restricted linear residual.** With nonnegative coefficients, a combination of rows can be positive iff at least one included row is positive: necessity follows by nonpositivity of every summand when all rows are nonpositive, and sufficiency by pricing just the positive row. In $F_{1/2}$, a positive row exists iff some repeated distance $d\le\lfloor D/2\rfloor$ occurs. Therefore its residual is exactly the atoms with no such repeated distance. In particular Sidon atoms always remain; a nonempty residual is not automatically an error. (This also corrects a shorthand in the pre-registration: a diagonal row is positive only when $N_d\ge2$ **and** $\operatorname{gap}_e=d$.)

**PROOF — universal half-distance lemma, re-derived from m5's review.** Every non-Sidon atom has a repeated distance at most $\lfloor D/2\rfloor$. Indeed, suppose two distinct pairs are $(a,a+d)$ and $(b,b+d)$ with $a<b$ and $d>D/2$. Then $b<a+d$: otherwise $b+d\ge a+2d\ge2d>D$, contradicting $b+d\le D$. Put $s=b-a$. From $b+d\le D$ follows

$$
1\le s\le D-d<\frac D2.
$$

The distinct pairs $(a,b)$ and $(a+d,b+d)$ both have gap $s$, giving the required small repetition. Choosing either pair as $e$ makes the diagonal row $R_{(e,s,s)}=N_s-1>0$. Consequently the $F_{1/2}$ residual is exactly the Sidon atoms **for every finite anchored atom universe**, not just these pools. This strengthens the zero-deletion-live-set observation without making any claim about which $D$ admit a Sidon atom.

## 2. Exhaustive computations

| pool | $k$ | $D$ | atoms | Sidon | cutoff | $F_{1/2}$ deleted | residual | residual Sidon | residual non-Sidon | full-diagonal residual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Pool A | 7 | 24 | 33,649 | 0 | 12 | 33,649 | 0 | 0 | 0 | 0 |
| calibration | 6 | 17 | 1,820 | 8 | 8 | 1,812 | 8 | 8 | 0 | 8 |

**COMPUTATION — completeness.** There are exactly $\binom{D-1}{k-2}$ anchored subsets: choose the interior marks from $\{1,\dots,D-1\}$. The producer enumerates these without repetition in lexicographic order and evaluates all $k(k-1)/2$ positive index-pair differences. The audit independently uses recursive enumeration and distance-to-pair-list dictionaries. Both cardinalities matched the binomial formulas. For Pool A this exhaustively proves the finite theorem instance “no anchored $7$-mark Sidon ruler of diameter $24$ exists among the $33{,}649$ candidates.”

**CALIBRATION, not progress.** Reproducing A003022 is CALIBRATION, not progress. This run does not enumerate $D=25$, so it does not independently establish even the $k=7$ OPT entry, and it makes no $h(N)$ claim.

Pool A's complete minimum-repeated-distance distribution is:

| minimum repeated $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| atoms | 13,181 | 8,456 | 6,111 | 3,151 | 1,746 | 556 | 308 | 80 | 36 | 16 | 8 |

These counts sum to $33{,}649$. Every first repetition is below the cutoff $12$, explaining the zero residual without invoking full rows. The eight $(6,17)$ Sidon tuples and both complete histograms are exported as CSV files listed below.

## 3. Witness and false-certificate checks

**COMPUTATION — real checks run.** `./run_all_checks.sh` regenerated the data and reported:

* Pool A: all $33{,}649$ atoms recomputed; $33{,}649$ positive $F_{1/2}$ witnesses checked; residual $0$.
* Calibration: all $1{,}820$ atoms recomputed; $1{,}812$ positive witnesses checked; residual $8$; $34{,}680$ full-row evaluations on its eight Sidon atoms all nonpositive.
* `valid_control_certificate.json`: **ACCEPT**. Its atom-$0$ row has $e=(0,1)$, $h=d=1$, gap $1$, $N_1=5$, and $R=4$.
* `false_certificate.json`: **REJECT**, as intended; see `false_certificate_check.log`.

The deliberate false certificate claims residual $1$ instead of $0$ and forges an atom-$0$ row with $i=0,j=1,h=d=13,R=12$. The checker catches all four defects: $13$ exceeds cutoff $12$; the actual gap is $1$; $N_{13}=0$ and hence actual $R=0$, not $12$; and the row is not positive. Accepting the valid control shows that this is not a blanket-rejection test.

**REPAIR — pre-registered trap and empty live set.** The originally planned false statement “the $F_{1/2}$ residual is zero” turned out to be true, so I did not relabel it as false; I retained the result and replaced the trap with the independently falsified claims above. If a nonempty priced stage is wanted, pre-register a smaller ratio or another structured restriction and rerun both pools; do not tune the family after seeing residual counts. For the present family, report the degeneracy plainly instead of inventing ladder prices.

## 4. Artifacts and replay

Own-code producer: `pool_ground_truth.py`. Structurally independent internal audit: `audit_ground_truth.py`. Exact certificate verifier: `certificate_check.py`. Data:

* `pool_summary.csv`;
* `pool_a_atoms.csv` and `calibration_6_17_atoms.csv`;
* `pool_a_F_half_witnesses.csv` and `calibration_6_17_F_half_witnesses.csv`;
* both `*_min_repeated_distance_histogram.csv` files;
* `calibration_6_17_sidon_atoms.csv` (the exact eight tuples);
* `audit_results.json`, both certificate JSON files, and their check logs;
* `SHA256SUMS` for integrity.

**Second-worker review.** m5's direction d6, finding f5, is a named hostile independent exhaustive replay using `m5/hostile_audit.py` and no m1 imports. Its `m5/audit_results.json` reports Pool A total $33{,}649$, Sidon $0$, $F_{1/2}$ deletions $33{,}649$, residual $0$; calibration total $1{,}820$, Sidon $8$, deletions $1{,}812$, residual $8$. I inspected both the code and result file. Their implementation allows every $h$, but its survival predicate `not low_rep` is identical to this report's diagonal-family criterion, and the universal lemma above supplies the diagonal witness directly. Thus the aggregate counts meet the second-worker rule. m5's review also independently supplies the half-distance lemma, whose overlap step I checked and wrote out fully above.

Run `./run_all_checks.sh`, then `sha256sum -c SHA256SUMS`, from this member directory. The false-certificate verifier exits with status $2$; the wrapper accepts exactly that expected rejection and fails on acceptance or an unexpected error. All numerical data and computations use integers or `Fraction(1,2)`; no floating point is used.

## 5. Prize path

**OPEN.** A distance-indexed price vector satisfying a proved recurrence would be a candidate $k,D$-uniform rule scheme, and only that uniform version could bear on the prize. These finite atom tables and searched witnesses provide no such scheme and no asymptotic statement. They are reusable ground truth for testing one, not progress on $h(N)$.

NEEDS: the aggregate counts now have m5's named independent replay; a second worker should still row-by-row replay the exported witness files and the true/false certificate controls before citing those detailed checks as externally reviewed.
FOR THE OWNER: Half-distance diagonal rows universally leave only genuine Sidon atoms, Pool A has none, and this finite calibration supplies no priced-ladder evidence or prize progress without a proved k,D-uniform recurrence scheme on a less trivial restriction.
