# Raw-gap meeting report — m3, explicit lattice construction

## Outcome

**OPEN:** no uniform infinite-family bound
$A_v\ge c(v/k)\log k$ is proved here. The route is not killed either.

**PROOF:** a dilate gap is exactly an inhomogeneous integer-lattice **box**
problem. This gives compact, independently checkable lower-gap certificates,
a finite enumeration criterion, and a precise explanation of why symmetric
Minkowski pigeonhole is insufficient.

**COMPUTATION with independent $m5$ full-scan cross-check; target inequalities PROOF:**
closest-vector/Babai trials
constructed nonmaximal gaps exceeding the generated integer targets
$\lceil(3/2)q\log q\rceil$ at $q=29,31,37,41,43$, and
$\lceil q\log q\rceil$ at $q=47$. These are lower-bound
witnesses, not values of $A_v$ and not an asymptotic argument.

**COMPUTATION, different-worker REPLAYED by $m3$:** the six prime-row maxima
reported by $m5$ at $q=29,31,37,41,43,47$ were independently reconstructed
and scanned over every unit.

## 1. Exact reduction to a one-sided lattice box (PROOF)

Let $D\subset\mathbb Z/v\mathbb Z$, $v=q^2+q+1$, $k=q+1$. For unit $U$ and
$d\in D$, put
$$T_{U,d}=\{U(a-d)\bmod v:a\in D\}.$$
There is a gap of forward endpoint distance at least $G$ if and only if, for
some $U,d$, the translated set $T_{U,d}$ is contained in $[0,N-1]$ with
$N=v-G+1$. The empty residues are $t+1,\ldots,v-1$, where
$t=\max T_{U,d}$. Thus gap distance and the number of empty residues differ by
one; the stored certificates retain both endpoints.

If $s=b-d$ is a unit, set $W=s^{-1}(D-d)$. Then $0,1\in W$. Replacing $U$ by
$Us$ changes no gap question. List the $q$ nonzero elements of $W$, with $1$
first, as $w_0,\ldots,w_{q-1}$. Define the rank-$q$ lattice
$$\mathcal L_W=\mathbb Z(w_0,\ldots,w_{q-1})
  +\sum_{i=1}^{q-1}\mathbb Z\,ve_i,\qquad
  \det\mathcal L_W=v^{q-1}.$$
For $r\in\mathcal L_W$, the first coordinate is an integer $U$, and
$r_i\equiv Uw_i\pmod v$. Consequently
$$r\in[0,N-1]^q\quad\text{and}\quad\gcd(U,v)=1$$
certify a cyclic gap at least $v-N+1$. Conversely, every such box vector gives
such a gap. The unit check is essential for injectivity and for preserving the
Sidon property. [`LATTICE_PROOF_m3.md`](LATTICE_PROOF_m3.md) contains the full
argument, including the reverse cutting implication.

This reduction is constructive only when a lattice algorithm actually returns
a box vector. No general success theorem is claimed for Babai, LLL, or CVP.

## 2. What the lattice method constructed

Each run supplied only the target integer
$T_q=\lceil c_{\mathrm{target}}q\log q\rceil$; it did **not** supply the
true maximum as a search bound. The constant was $3/2$ for the first five
rows and $1$ for the $q=47$ fallback. Floating-point logarithms were used
only to propose a candidate integer. A separate exact `Fraction` calculation
truncates
$\log q=2\operatorname{artanh}((q-1)/(q+1))$ and bounds its geometric
tail. At each row it proves
$$T_q-1<c_{\mathrm{target}}q\log q<T_q\le G_U.$$ 
Thus $T_q=\lceil c_{\mathrm{target}}q\log q\rceil$ and the claimed
logarithmic inequalities are **PROOF**, with no floating-point assumption.
The brackets use respectively $23,23,33,37,36,46$ retained series terms; see
`rational_log_checks.py` and `rational_log_target_proofs.json`.

The six returned gap rows are **REPLAYED COMPUTATION**: $m5$ independently
scanned every unit with different code, and its per-unit tables contain the
exact aligned $(U,G_U)$ entries below. The true-$A$ column is also separately
replayed (Section 3). Every $G_U/A$ is an exact reduced `Fraction`.

| $q$ | $c_{\mathrm{target}}$ | $T_q$ | constructed $U$ (in $m3$'s $D$) | $G_U$ | replayed true $A_v$ | $G_U/A$ | constructed cut $N=v-G_U+1$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 29 | $3/2$ | 147 | 9 | 175 | 191 | $175/191$ | 697 |
| 31 | $3/2$ | 160 | 901 | 176 | 209 | $16/19$ | 818 |
| 37 | $3/2$ | 201 | 158 | 217 | 261 | $217/261$ | 1191 |
| 41 | $3/2$ | 229 | 1305 | 266 | 326 | $133/163$ | 1458 |
| 43 | $3/2$ | 243 | 1364 | 267 | 297 | $89/99$ | 1627 |
| 47 | $1$ | 181 | 1926 | 226 | 342 | $113/171$ | 2032 |

For every row, [`verification.log`](verification.log) records recomputation
of the ordered-difference identity, the single dilate and all its gaps, the
rotation, and all $k(k+1)/2$ unordered pair sums. The respectively checked
pair-sum counts are $465,528,741,903,990,1176$. At $q=47$, the lattice
box initially certified one gap of length $200$; sorting all points of that
same $UD$ proved $G_U=226$, which is the value used in the table and cut.
Hence each stored row also has a locally checked finite statement
$h(N)\ge q+1$. These exhaustive pair-sum printouts remain $m3$-only
computations; independently, the general cut argument below proves the Sidon
property, while $m5$ replays every tabled $G_U$.

[`constructive_summary.csv`](constructive_summary.csv) and
[`constructive_summary.json`](constructive_summary.json) are the concise
machine-readable table. The complete lattice outputs and cut witnesses are in
`construct_q{29,31,37,41,43}_c1_5_exact.json` and
`construct_q47_c1.json`.
[`constructive_m5_coordinate_bridge.json`](constructive_m5_coordinate_bridge.json)
maps these same witnesses into $m5$'s Singer coordinates; there the tuples
$(q,U,G)$ are
$$(29,276,175),\ (31,142,176),\ (37,577,217),\
  (41,1305,266),\ (43,709,267),\ (47,521,226).$$
The exact $G_U$ entries at these six mapped units match $m5$'s independently
generated full-unit CSV files. The source paths, row counts, and source
SHA256 values are in `second_worker_crosscheck.{csv,json}`; m5 is therefore
the named second-worker replay for the gap values, not merely for $A_v$.

**OPEN:** none of these finite computations proves that one fixed positive
constant works for all prime powers. No continued-fraction formula or
infinite explicit unit family was found.

## 3. Independent baseline and different-worker replay

### Original prime rows — REPLAYED COMPUTATION

My primitive-cubic $GF(p^3)$ construction, all-unit scan, and direct cuts give
$$A_v=14,22,48,56,91,98,128$$
at $q=5,7,11,13,17,19,23$, exactly the supplied values. $m6$ independently
rebuilt the $GF(p^3)$ sets and obtained the same values (its board finding
f2), so these rows have a named different-worker replay, not merely agreement
between two routines in this directory. My exact data and witnesses are in
[`baseline_certificates.json`](baseline_certificates.json) and
[`baseline_summary.csv`](baseline_summary.csv).

The prompt's asserted range $1.6$–$1.9$ for
$A_v/((v/k)\ln k)$ is **incorrect**, a REPLAYED COMPUTATION correction:
$$q=5:\ 1.5122997622678955\ldots,\qquad
q=7:\ 1.4848791064120326\ldots.$$
The $A_v$ values themselves agree.

### Six new prime rows — NAMED REPLAY BY $m3$

Using only my separately written finite-field and gap routines, with the
complete ordered-difference check and every unit scanned:

| $q$ | $\varphi(v)$ | $m3$ computed $A_v$ | $m5$ value | verdict |
|---:|---:|---:|---:|---|
| 29 | $3/2$ | 792 | 191 | 191 | MATCH |
| 31 | $3/2$ | 660 | 209 | 209 | MATCH |
| 37 | $3/2$ | 792 | 261 | 261 | MATCH |
| 41 | $3/2$ | 1722 | 326 | 326 | MATCH |
| 43 | $3/2$ | 1260 | 297 | 297 | MATCH |
| 47 | 2160 | 342 | 342 | MATCH |

These scans are in
[`replay_m5_prime_rows.py`](replay_m5_prime_rows.py),
[`replay_m5_prime_rows.json`](replay_m5_prime_rows.json), and
[`replay_m5_prime_rows.csv`](replay_m5_prime_rows.csv). They are a different-
worker replay for these six prime rows only; no prime-power row is implied by
that statement.

## 4. What does not prove the logarithmic bound

### Centred Minkowski is insufficient (PROOF)

The determinant is $v^{q-1}$. Symmetric Minkowski applied to $[-L,L]^q$ needs
$L>v^{1-1/q}$. For $q\ge5$, $q^2+q+1<2^q$ by induction, hence
$v^{1-1/q}>v/2$ and the certified centred arc has length greater than $v$.
That application is vacuous. At $q=2,3,4$, direct evaluation gives no
super-average conclusion. Any successful argument must exploit the one-sided
box or additional Singer geometry, not just quote symmetric Minkowski.

### Nearest-vector success is not box feasibility (REPLAY-NEEDED COMPUTATION)

At $q=19,d=23,N=284$, the closest vector found had a coordinate $299$ and lay
outside the box. Exact returned vectors from bounded enumeration gave squared
distances
$$139945,\ 141238,\ 142576,\ 142869,\ 142989,\ 144792;$$
the sixth, with normalized $U=94$, lies inside the box and certifies $G=98$.
Enumeration used 2,840 nodes. All integer vectors and squared distances were
rechecked, but this particular computational counterexample is currently
$m3$-only. See [`q19_enumeration.py`](q19_enumeration.py) and
[`q19_enumeration_counterexample.json`](q19_enumeration_counterexample.json).

There is nevertheless a **PROOF** of a finite decision criterion: with
$m=\lfloor N/2\rfloor$, every vector in $[0,N-1]^q$ lies within squared radius
$qm^2$ of $(m,\ldots,m)$. Exhaustive enumeration through that radius therefore
checks every box candidate for the anchor. Its potentially exponential cost
is unresolved; failed Babai/CVP calls alone prove no absence.

### Determinant thresholds are only heuristics (GUESS)

If residue coordinates over $U$ behaved independently, one fixed-anchor box
would have heuristic expected count $N^q/v^{q-1}$. With $N=v-G$ its threshold
one is
$$G\sim(v/q)\log v\sim2q\log q.$$
Taking a union over the $q+1$ choices of gap endpoint shifts the naive
extreme-value scale to
$$G\sim(v/q)(\log v+\log(q+1))\sim3q\log q.$$
Dependencies and unit restriction are not analysed. **Neither number is a
lower or upper bound.** In particular, a computed maximum above $2q\log q$
does not contradict the fixed-anchor count heuristic. The full calculation is
in the proof note.

## 5. Transfer and exact scope

For each **verified gap witness**, cutting after the right endpoint gives
$$S=\{(Ua-r)\bmod v:a\in D\}\subset[0,N-1],
\qquad N=v-G+1.$$
For a planar difference set, a nontrivial integer pair-sum collision would
repeat a nonzero ordered modular difference, impossible when $\lambda=1$.
This is a **PROOF** that the rotated set is strong Sidon, and my stored pair-
sum checks independently test the examples. Every gap works, not only a
maximum one.

**PROOF of the conditional implication only:** if an infinite prime-power
sequence had $G\ge c(v/k)\log k$ for one absolute $c>0$, then
$$\sqrt N=q+\frac12-\frac c2\log q+o(1),\qquad
h(N)-\sqrt N\ge\frac12+\frac c2\log q+o(1)$$
along the constructed $N$; equivalently the route would give
$h(N)\ge\sqrt N+\Omega(\log N)$ on that sequence. The required uniform gap
bound remains OPEN. This is a **lower-order improvement of the lower
construction, not the prize** $h(N)=\sqrt N+O_\varepsilon(N^\varepsilon)$;
nothing here is an $h(N)$ upper-bound result.

## 6. False certificate, failures, and repairs

- **Deliberate false certificate, caught:** starting with a genuine $q=5$
  maximum gap of distance $14$, `baseline_certificates.json` inflates the
  claimed distance to $15$ and moves the claimed right endpoint accordingly.
  The real endpoint-plus-empty-run verifier rejects it at the $q=5$ row;
  `verify_deliverables.py` repeats that rejection from disk.
- **REPAIR: primitive quotient construction.** Using $\beta^{p-1}$ fails when
  $3\mid p-1$: its image need not generate the projective quotient. The
  cardinality check caught nine instead of eight exponents at $p=7$. The
  repaired construction uses primitive $\beta$ itself and exponents modulo
  $v$, valid because $\beta^v\in GF(p)^*$.
- **REPAIR: nearest-vector call.** A failed or outside-box nearest point is not
  an absence certificate. Use bounded enumeration through $qm^2$ for a
  decision, or report only returned positive witnesses.
- **REPAIR: $q=47$ lattice timing.** The $c=3/2$ CVP attempt emitted repeated
  fplll infinite-loop warnings and hit the command deadline; it remains
  excluded. A separate, weaker $c=1$ Babai run succeeded with $G_U=226$ and
  is the row shown above. The ordinary all-unit $m3$ replay independently
  verified the larger unrestricted maximum $A_v=342$.

## 7. Files and reproducibility

Primary sources: `singer_lattice.py`, `lattice_search.py`,
`construct_targets.py`, `q19_enumeration.py`, `replay_m5_prime_rows.py`, and
`verify_deliverables.py`, `rational_log_checks.py`, and
`second_worker_crosscheck.py`. Concise tables: `baseline_summary.csv`,
`constructive_summary.{csv,json}`, and `replay_m5_prime_rows.{csv,json}`.
Proof: `LATTICE_PROOF_m3.md`. Full witnesses: the baseline, constructive,
coordinate-bridge, and $q=19$ JSON files. Running
`python3 verify_deliverables.py` completed with every stored check passing;
`sha256sum -c SHA256SUMS` provides integrity checking. No external search or
unreviewed theorem is used in the mathematical argument.

NEEDS: an optional named replay remains only for the supplementary q=19 nearest-versus-box enumeration example and the exhaustive pair-sum printouts; the six tabled gaps already match m5 independent full scans, while the uniform c>0 infinite-family bound remains OPEN.
FOR THE OWNER: retain the exact lattice-box formulation and the replayed A_v values, label the six lattice gaps lower witnesses independently cross-checked by m5, treat c=2 and c=3 only as heuristics, and present any logarithmic consequence as a lower-order improvement of the lower construction—not as progress toward the h(N) upper-bound prize.
