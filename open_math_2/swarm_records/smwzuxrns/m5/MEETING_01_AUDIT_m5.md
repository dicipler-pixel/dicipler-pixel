# MEETING-01 audit — m5, Rule R at $(10,54)$

## Outcome

**PROOF (finite exact computation): Rule R is infeasible at $k=10$, $D=54$.** A nonnegative integer price certificate is strictly positive on every ordered ruler with endpoints $0$ and $54$. Two exact checkers agree: one uses reflection and an algebraic score evaluation; the other evaluates the definition through direct $R_d$ counts on **all $886,322,710$ configurations**, without symmetry reduction.

Consequently the Rule R feasibility threshold at $k=10$ is **exactly $55$**: the lower side is the certificate at diameter $54$, and the explicit ruler
$(0,1,6,10,23,26,34,41,53,55)$ has $45$ distinct pairwise spans, hence is a one-atom feasible law at diameter $55$.

**Scope:** this is a result at $k=10$ only. It says nothing about $(9,43)$, other mark counts, asymptotics, or any $h(N)$ claim. No prize or priority claim is made. The margin normalization below is different from earlier reports and must not be appended to a margin-collapse sequence.

## 1. Exact claim ledger

| Claim | Grade | Evidence and exact scope |
|---|---|---|
| The supplied integer prices are nonnegative and use only Rule R rows at $(10,54)$ | PROOF, certificate schema | `summarize_certificate.py`: $23$ nonzero unconditioned prices, $572$ canonical conditioned prices, or $1,144$ conditioned prices after reflection |
| Minimum integer score at $(10,54)$ is $3,121,321,501>0$ | PROOF, exhaustive finite computation | Independent exact reduced and full scans agree; logs `exactCG_exact.out`, `exactCG_direct_full.out` |
| Rule R admits no feasible probability law at $(10,54)$ | PROOF | Positive certificate plus the averaging argument in §3 |
| Number of ordered endpoint-fixed configurations is $886,322,710$ | PROOF / recomputation | $\binom{53}{8}=886,322,710$; also counted independently by both scanners |
| Rule R minimum feasible diameter at $k=10$ is $55$ | PROOF | Certificate at $54$ plus the explicitly verified $55$-ruler |
| The final restricted floating LP had $z=0.003121321507542967$ and full-stream minimum $0.0031213215073925722$ | COMPUTATION, search only | `exactCG_log.jsonl`, `exactCG_pricing.txt`; neither float is used in the proof |
| Current shared `score_row` matches direct coefficients on one explicit executed example | COMPUTATION, one example only | `shared_master_current_check.json`, source SHA-256 recorded there; not an audit of the whole shared programme |

The front description's tentative “154M configurations per stream” is not correct for $(10,54)$. The required full count is $\binom{53}{8}=886,322,710$.

## 2. Model and certificate format

Write $0=x_0<x_1<\cdots<x_9=54$ and let
$$R_d(x)=\#\{0\le a<b\le9:x_b-x_a=d\}.$$
Rule R consists of
$$\mathbb E[R_d-1]\le0\quad(1\le d\le54),$$
and
$$\mathbb E[\mathbf1\{x_i=a\}(R_d-1)]\le0$$
for $2\le i\le7$, every geometrically possible site $a$, and $1\le d\le27$.

`exactCG_integer_prices.txt` has header `10 54`. Its second line is `u` followed by $54$ integer weights $u_d$. Each later line is `i a d w`, defining a canonical conditioned weight $w_{i,a,d}=w$. To make the certificate full but reflection-symmetric, each canonical conditioned price is also assigned to
$$(i,a,d)\longmapsto(9-i,54-a,d).$$
There is no reflection assumption on the law; symmetry is merely a convenient choice of sufficient prices.

For a configuration $x$, its integer score is exactly
$$
S(x)=\sum_{d=1}^{54}u_d(R_d-1)
+\sum_{i=2}^{7}\sum_a\sum_{d=1}^{27}w_{i,a,d}
  \mathbf1\{x_i=a\}(R_d-1).
$$
All arithmetic in both final verifiers is signed `__int128`; the full verifier uses no floating point in scoring.

### Certificate data

| Quantity | Exact value |
|---|---:|
| Scale used while constructing the integer file | $10^{12}$ |
| Nonzero unconditioned prices | $23$ |
| Nonzero canonical conditioned prices | $572$ |
| Nonzero full conditioned prices after reflection | $1,144$ |
| Canonical weight sum | $1,000,000,000,009$ |
| Full expanded weight sum | $1,649,215,216,220$ |
| Exhaustive minimum | $3,121,321,501$ |
| Argmin | $(0,1,6,17,28,31,35,44,53,54)$ |

For clarity, the minimum divided by the canonical weight sum is exactly
$$\frac{3,121,321,501}{1,000,000,000,009}
=0.003121321500971908\ldots,$$
while division by the full expanded weight sum is
$$\frac{3,121,321,501}{1,649,215,216,220}
=0.001892610176223129\ldots.$$
These are two explicitly stated normalizations of this certificate, not estimates of unrelated LP margins. The certificate's validity uses positivity directly and does not require either normalization.

## 3. Why infeasibility follows

Suppose $\mu$ were any probability law satisfying every Rule R row. Since every certificate weight is nonnegative, summing the listed inequalities against those weights gives
$$\mathbb E_{x\sim\mu}[S(x)]\le0.$$
But exhaustive verification proves $S(x)\ge3,121,321,501$ for every configuration in the support domain. Hence $\mathbb E[S(x)]\ge3,121,321,501>0$, a contradiction. Thus no such $\mu$ exists.

In particular, a Sidon (Golomb) ruler of diameter $54$ would itself be a feasible one-atom law and therefore cannot exist. At diameter $55$, `summarize_certificate.py` recomputes all $\binom{10}{2}=45$ spans of the displayed ruler and checks they are distinct. Every $R_d$ is then $0$ or $1$, so every unconditioned and conditioned load is at most one. The Rule R threshold is therefore exactly $55$.

## 4. Independent verification

### Exhaustive domain and reflection reduction

There are $\binom{53}{8}=886,322,710$ configurations. A reflection-fixed interior set has no central mark and consists of four pairs chosen from $26$ mirror pairs, giving
$$\binom{26}{4}=14,950$$
fixed configurations. Hence the number of reflection representatives is
$$\frac{886,322,710+14,950}{2}=443,168,830,$$
exactly as counted by `stream_separator`.

The reduced checker uses the identity
$$S=-U-\sum_iQ_i(x_i)+
\sum_{a<b}\left(u_{x_b-x_a}+\sum_iq_{i,x_i,x_b-x_a}\right),$$
where $Q_i(a)=\sum_dq_{i,a,d}$ and $U=\sum_du_d$. This is only a rearrangement of the definition.

### Checks actually run

1. **Direct-$R_d$ validation of the reduced scorer.** `validate_stream.py` independently enumerated every configuration at $(6,16)$ and $(7,24)$, checked mirror-score equality, and compared the exhaustive minimum against the C++ scanner. The exact matches were respectively $-73$ and $-181$ on randomly generated test prices. See `stream_validation.json`.
2. **Reduced exact scan.** `stream_separator` scored all $443,168,830$ representatives in $53.391549981$ seconds on four threads. Minimum: $3,121,321,501$.
3. **Independent direct full scan.** `verify_direct` directly constructs the $R_d$ table for each configuration, uses no reflection reduction, and scanned all $886,322,710$ configurations in $100.213$ seconds on four threads. It obtained the same minimum and argmin.
4. **Independent schema and arithmetic audit.** `summarize_certificate.py` rejects duplicate or noncanonical prices, checks every site/length/index bound, expands reflection itself, recomputes the argmin score with Python arbitrary-precision integers, verifies the raw output counts and minima, checks the diameter-$55$ ruler, and emits exact weight sums plus hashes.

Run times are performance measurements only; no mathematical statement depends on them.

## 5. Search provenance (not part of the proof)

Rule R itself is the tree worker/coordinator formulation in LEAD_v11. The independent certificate and both scans here are m5 audit work.

The search used a reflection-symmetrized restricted primal, near-Golomb atom generation, and warm-started HiGHS primal simplex. Floating LP was used only to propose prices. The final exhaustive pricing step found no column below the floating dual value within $5\times10^{-10}$. Decimal rounding at scale $10^{12}$ then produced the standalone integer certificate, which was re-verified as described above. `primal_exhaustive.py` and `exactCG_atoms.txt` preserve this search route.

Earlier heuristic search attempts, restricted-pool infeasibility messages, and intermediate floating minima are not evidence for the result and are deliberately excluded from the proof chain.

## 6. Reproduction and artifacts

From this member directory, `bash reproduce.sh` rebuilds the two checkers and repeats both exact scans and the audits (about three minutes on the four-thread run recorded here).

Core proof artifacts:

- `exactCG_integer_prices.txt` — standalone integer certificate;
- `exactCG_exact.out` — reduced exhaustive exact scan;
- `exactCG_direct_full.out` — independent direct-$R_d$, full-domain exact scan;
- `certificate_summary.json` — exact schema, count, weight, margin, ruler and SHA-256 summary;
- `stream_separator.cpp`, `verify_direct.cpp` — independently structured exact verifiers;
- `summarize_certificate.py`, `validate_stream.py`, `stream_validation.json`;
- `reproduce.sh`.

Search-only artifacts:

- `primal_exhaustive.py`, `exactCG_atoms.txt`, `exactCG_prices.txt`;
- `exactCG_float_converged.json`, `exactCG_log.jsonl`, `exactCG_pricing.txt`.

Shared-code spot check:

- `audit_shared_master.py`, `shared_master_current_check.json`.

The result relies only on the core proof artifacts, not on the search-only artifacts or the shared master.
