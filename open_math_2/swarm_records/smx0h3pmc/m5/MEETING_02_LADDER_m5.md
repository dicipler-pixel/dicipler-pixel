# MEETING 02 — m5, Front 2: odd/even rungs versus the Q split

**Outcome.** The proposed odd/even–$Q_{\rm diag}/Q_{\rm off}$ correspondence is
not an algebraic correspondence. It conflates a distance-span incidence matrix
with the ordered-adjacency matrix used for $Q$. Positive distance rungs do carry
diameter associations beyond $m$ and $Q$ in the tested finite ensembles, but the
pattern is governed by exponent, scale, and maximum distance—not by parity.
At the natural fixed width, scale-free higher-rung effects remaining after
$m,S_1,Q$ are small and negative in both independent fresh replicates.

This is a finite structural and computational result, not an $h(N)$, prize,
asymptotic, or universal diameter-bound claim. The Moment Ladder and VOTKP
framework are the owner's prior work. The established $Q$ convention comes from
the ruler programme's reversed-$Q$ protocol and Q-deficit replay; the census is
the previously enumerated RULER-CENSUS-01 six-mark coordinate census.

## 1. Two matrices that must not be identified

For active distances, write

$$
S_q(W)=\sum_d R_d(W)d^q,\qquad R_d(W)=\#\{i<j:a_j-a_i=d<W\},
$$

and $m=S_0(W)$. For a Golomb/Sidon ruler, $R_d\in\{0,1\}$. I used $q=1,\ldots,6$.

The existing $Q$ instead uses the $k\times k$ strictly upper-triangular matrix

$$
B_{ij}=\mathbf1[i<j,\ a_j-a_i<W],\qquad C=BB^T-B^TB,
$$
$$
Q=\|C\|_F^2,\qquad Q_{\rm diag}=\sum_iC_{ii}^2,\qquad Q_{\rm off}=Q-Q_{\rm diag}.
$$

Here $(B^TB)_{ii}$ is the **indegree of mark $i$**, not a distance multiplicity.
If $o_i,r_i$ are outdegree and indegree, then $C_{ii}=o_i-r_i$. Off-diagonal
entries compare shared out-neighbours with shared in-neighbours. No distance
parity appears in this split.

There are two natural span-incidence alternatives, and neither repairs the
identification:

* Let $E$ have one row per pair and one column per length, with the single entry
  $E_{p,d}=1$ when pair $p$ has length $d$. Then $\operatorname{diag}(E^TE)=R_d$.
  For a Sidon ruler, $EE^T=I_m$ and $E^TE=\operatorname{diag}(R_d)$. Consequently
  $\operatorname{tr}(E^TE)^r=m$ for every $r\ge1$: this spectrum has no higher
  moment information beyond the distance multiplicities themselves.
* An oriented mark-by-length left-endpoint incidence matrix has diagonal $R_d$
  and off-diagonal shared-left-mark counts, but its $BB^T$ and $B^TB$ act on
  different spaces (marks and lengths). It is not the square adjacency matrix in
  the existing $Q$. An undirected endpoint incidence instead has diagonal $2R_d$.

Thus distance power sums, span-incidence spectra, and the adjacency commutator
are three different constructions.

## 2. Exact structural consequences

### 2.1 High positive rungs read maximum distance and scale

For $q>0$ and $d_{\max}=\max\{d:R_d(W)>0\}$,

$$
d_{\max}^q\le S_q\le m d_{\max}^q,
\qquad \lim_{q\to\infty}S_q^{1/q}=d_{\max}.
$$

On the full ladder $d_{\max}=D$. The limit holds along either the odd or even
subsequence. This predicts stronger maximum-distance reads at high $q$ without
any odd/even distinction.

For integer dilation $t$, at full width or either relative width $D/4,D/2$,

$$
S_q(tA)=t^qS_q(A),\qquad D(tA)=tD,
$$

whereas $B,Q,Q_{\rm diag},Q_{\rm off}$ are unchanged. The raw-rung associations
therefore include exactly the uniform-scale information that $Q$ discards.

At full width, $B$ is the same complete upper-triangular matrix for every ruler:

$$
Q=\frac{k^2(k^2-1)}6,\quad Q_{\rm diag}=\frac{k(k^2-1)}3,\quad
Q_{\rm off}=\frac{k(k-2)(k^2-1)}6.
$$

Those full-window $Q$ components have zero variance at fixed $k$, while the
moments vary and $S_q^{1/q}\to D$.

### 2.2 Homometry is a hard fence against the proposed correspondence

Any moment of any integer order, at any cutoff, is a function only of the sorted
distance multiset. The census has 31 two-ruler homometry classes. Every class
has identical $S_1,\ldots,S_6$ at every tested cutoff (and hence identical full
odd/even subladders), but at natural width:

* 19 classes have different $Q$;
* 17 have different $Q_{\rm diag}$;
* 13 have different $Q_{\rm off}$.

An exact witness is

$$
A=(0,1,3,8,14,18),\qquad \tilde A=(0,1,5,7,15,18).
$$

Both have full distances

$$
(1,2,3,4,5,6,7,8,10,11,13,14,15,17,18).
$$

At the natural cutoff $d^2<6^3$, both have $m=12$ and exactly

$$
(S_1,\ldots,S_6)=(84,790,8568,100390,1231944,15574870),
$$

whereas respectively

$$
(Q,Q_{\rm diag},Q_{\rm off})=(86,34,52)\quad\text{and}\quad(52,28,24).
$$

At full width both instead have
$(S_1,\ldots,S_6)=(134,1628,22688,339512,5300744,85115288)$ and the common
constant $(Q,Q_{\rm diag},Q_{\rm off})=(210,70,140)$. So no function of the
full distance ladder can reproduce the natural-width $Q$ split, while the full
$Q$ split is blind to all distance information. This is a two-way disproof of
the claimed algebraic identification.

## 3. Computational protocol

The five cutoffs were fixed in code before the fresh generation:

| name | active distances |
|---|---|
| `D4` | $4d<D$ |
| `D2` | $2d<D$ |
| `natural` | $d^2<k^3$ (the real $k^{3/2}$ cutoff) |
| `D` | $d<D$ |
| `all` | $d\le D$ |

All moments and $Q$ components were recomputed as Python integers from marks.
Census input: all 66,457 reflection-canonical six-mark rulers, SHA-256
`51b5ebd9...adbc830c9`; their coordinates were revalidated, but completeness
was not independently re-enumerated in this lane.

Fresh replication: two independently seeded replicates, 1,000 rulers for each
$k=6,\ldots,14$ and each seed (18,000 total). The generator proposes successive
Geometric($1/(2k)$) gaps and accepts a mark only if all new positive differences
are absent. There is no selection on $D,m,Q$, or a moment. Seeds were
202611281483 and 202611281489. Sampled $D$ ranged from 20 to 1,029.

Correlations are **within $k$**. Thus $\binom k2$ is controlled exactly by
stratification, not by a misleading pooled regression across orders. For each
seed, $k$, and width, I computed average-rank partial Spearman
$\rho(D,Y\mid m)$, residualizing both ranks on $\operatorname{rank}(m)$. A
second sensitivity demeaned ranks within exact-$m$ strata. For distance rungs I
also computed $\rho(D,S_q\mid m,Q)$. Fresh meta effects below combine within-$k$
effects by inverse-variance-weighted Fisher $z$, separately for each seed. They
are descriptive effect sizes; no independence assumption between different
rungs is made. `RULERS_01.txt` supplied 61 additional exact spot checks, not a
heterogeneous cross-$k$ correlation sample.

## 4. Natural-width effects: smooth in $q$, not odd versus even

Entries in the first fresh pair of columns are
$\rho(D,Y\mid m)$ for seed 1 / seed 2. The last pair are
$\rho(D,Y\mid m,Q)$ for the distance rungs.

| $Y$ | census $\rho\mid m$ | census $\rho\mid m,Q$ | fresh $\rho\mid m$ | fresh $\rho\mid m,Q$ |
|---|---:|---:|---:|---:|
| $S_1$ (odd) | +0.2299 | +0.3307 | +0.0744 / +0.0739 | +0.1861 / +0.1811 |
| $S_2$ (even) | +0.2100 | +0.2974 | +0.0705 / +0.0604 | +0.1740 / +0.1590 |
| $S_3$ (odd) | +0.1918 | +0.2645 | +0.0668 / +0.0522 | +0.1619 / +0.1422 |
| $S_4$ (even) | +0.1772 | +0.2391 | +0.0626 / +0.0464 | +0.1507 / +0.1292 |
| $S_5$ (odd) | +0.1662 | +0.2202 | +0.0595 / +0.0429 | +0.1419 / +0.1201 |
| $S_6$ (even) | +0.1579 | +0.2066 | +0.0568 / +0.0404 | +0.1345 / +0.1132 |
| $Q$ | +0.0414 | — | +0.1705 / +0.1604 | — |
| $Q_{\rm diag}$ | +0.0808 | — | +0.1487 / +0.1354 | — |
| $Q_{\rm off}$ | +0.0316 | — | +0.2009 / +0.1912 | — |

All 18 fresh per-$k$ effects for the raw $S_q$ were positive in both replicates.
The effects decline smoothly with exponent. $Q_{\rm off}$ has the largest raw
fresh association, whereas $S_1$ has the largest raw and conditional association
among distance rungs. The census has a different ranking: all six distance rungs
exceed the $Q$ components. There is no stable parity winner and no universal
single-statistic winner across these ensembles.

## 5. Width dependence is a maximum/scale effect

Fresh $\rho(D,S_q\mid m)$ meta effects are shown as seed 1 / seed 2:

| rung | $D/4$ | $D/2$ | full |
|---|---:|---:|---:|
| $S_1$ | +0.8439 / +0.8389 | +0.8829 / +0.8764 | +0.9192 / +0.9156 |
| $S_2$ | +0.8884 / +0.8845 | +0.9124 / +0.9075 | +0.9336 / +0.9311 |
| $S_3$ | +0.9101 / +0.9066 | +0.9280 / +0.9242 | +0.9472 / +0.9452 |
| $S_4$ | +0.9228 / +0.9194 | +0.9378 / +0.9352 | +0.9589 / +0.9574 |
| $S_5$ | +0.9309 / +0.9279 | +0.9447 / +0.9426 | +0.9681 / +0.9671 |
| $S_6$ | +0.9365 / +0.9338 | +0.9495 / +0.9480 | +0.9752 / +0.9743 |

For comparison, total-$Q$ effects were $-0.0083/-0.0140$ at $D/4$,
$+0.0344/+0.0351$ at $D/2$, and undefined at full width because $Q$ is constant.
The corresponding census sequences $S_1,\ldots,S_6$ were
$0.4147\to0.5154$ at $D/4$, $0.5787\to0.6506$ at $D/2$, and
$0.7185\to0.8785$ at full width.

The reversal between this increasing pattern and the decreasing natural-width
pattern follows the cutoff structure: high powers favour the longest active
distance when that distance scales with $D$, while the natural cutoff bounds all
active lengths independently of $D$. It does not separate odd from even rungs.

## 6. Dilation-invariant shape check

The large raw correlations should not be called a new shape invariant. As a
post-hoc diagnostic with no explicit $D$ in the statistic, define

$$
P_q=\frac{S_qm^{q-1}}{S_1^q},\qquad q=2,\ldots,6.
$$

$P_q$ is unchanged if all active distances are multiplied by a common factor.
Controlling for $m,S_1$ asks whether concentration beyond the first moment still
tracks diameter.

At natural width, $\rho(D,P_q\mid m,S_1)$ for $q=2,\ldots,6$ was:

* census: $-0.0493,-0.0522,-0.0535,-0.0539,-0.0540$;
* fresh seed 1 meta: $-0.0214,-0.0268,-0.0300,-0.0323,-0.0336$;
* fresh seed 2 meta: $-0.0461,-0.0458,-0.0450,-0.0438,-0.0423$.

After additionally controlling for $Q$, the census values were
$-0.0693,-0.0717,-0.0725,-0.0724,-0.0721$, and the two fresh ranges were
$-0.0482\ldots-0.0367$ and $-0.0611\ldots-0.0567$. These effects replicate in
sign but are small, again with no parity separation. By contrast, full-width
fresh $\rho(D,P_6\mid m,S_1)$ was $+0.8132/+0.8102$, as expected when higher
powers approach the maximum-distance cue.

An initially computed normalization $N_q=S_q/(mD^q)$ is retained in the CSVs.
It gave large negative natural-width effects (fresh approximately $-0.67$ to
$-0.83$), but its explicit $D^{-q}$ denominator makes it part-whole coupled to
the response; it is not evidence for a shape law. $P_q$ removes that explicit
denominator. Both diagnostics and all unrounded values are disclosed.

## 7. Answer to Front 2

1. **Do these rungs contain information that the single $Q$ rung does not?**
   Yes, in the exact structural sense that full/relative $Q$ discards dilation
   scale whereas $S_q$ measures it, and full $Q$ is constant while high rungs
   approach $D$. Nonzero $\rho(D,S_q\mid m,Q)$ also replicates in the tested
   finite ensembles. This is not evidence of a new physical “inertia” channel.
2. **Which parity carries shortness information?** Both, and neither uniquely.
   Raw effects vary smoothly with $q$ and change their $q$-ordering with width.
   At natural width the first moment is the strongest distance rung; after
   removing scale with $P_q$, remaining higher-order effects are small and
   negative. The fresh natural-width raw $Q_{\rm off}$ association is stronger,
   but this ranking reverses on the census.
3. **Is odd/even the same split as $Q_{\rm diag}/Q_{\rm off}$?** No. The matrix
   definitions differ, the 31 homometry classes give explicit counterexamples,
   and full-window $Q$ is constant while both parity subladders determine the
   maximum distance in the limit. The owner's physical analogy may suggest
   statistics, but it is not an identity in the ruler model.

## 8. Verification and artifacts

The independent verifier does not import the production metric function. It
regenerated all **900,000** saved fresh integer statistics from raw marks using
set intersections, checked Sidon uniqueness and all 18,000 coordinates,
recomputed every saved value for all 61 `RULERS_01` rows, checked 30 exact
scale-identity cases, regenerated three selected census correlations, and
recomputed every homometry-class moment and $Q$ split. Status: **PASS**.

* `ladder_parity.py`: exact generation and primary correlation analysis.
* `fresh_exact.csv.gz`: 18,000 raw rulers and exact integer statistics.
* `census_correlations.csv`, `fresh_correlations.csv`, `fresh_meta.csv`: all
  primary values, including fixed-$m$ sensitivities and $N_q$ diagnostics.
* `shape_analysis.py`, `shape_correlations.csv`: all $P_q$ values.
* `natural_shape_q.py`, `natural_shape_q.csv`: $P_q$ conditional on $Q$.
* `rulers01_exact.csv`: exact statistics for all supplied seeds.
* `homometric_counterexamples.json`: all 31 classes, not a selected subset.
* `verify_independent.py`, `independent_verification.json`, and its log: audit.
* `results.json`: protocol, input hashes, and verification metadata;
  `SHA256SUMS`: artifact hashes.

Replay with

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 ladder_parity.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 shape_analysis.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 natural_shape_q.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_independent.py
sha256sum -c SHA256SUMS
```

The primary script reuses the saved fresh raw file when present. No source
outside this member's directory is modified.
