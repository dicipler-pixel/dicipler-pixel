# MEETING 04 — m1: bridge-first test of the nonlocal quartic aggregate

## Verdict — FLAG the canonical unit-weight aggregate

**The map can be named exactly, but the coefficient fails and the map gives no new upper-bound theorem.** The full nonlocal parallelogram aggregate is defined on every integer ruler, and on the accepted 3-compatible scaled-seed extensions it is exactly half the collision number. It therefore distinguishes true Sidon extensions from the obstructions. However, its unit coefficient list has $\Theta(N^3)$ formal support; on the Behrend/residue-filtered obstruction families its active support is at least $N^{3-o(1)}$, and even compression into repeated-length rows leaves at least $N^{1-o(1)}$ active rows. The same lower-bound argument applies to M4's global-endpoint-interior variant.

On a true Sidon $k$-set in $W_N=\{0,\dots,N-1\}$, the natural Cauchy conversion of this aggregate proves only
$$\binom{k}{2}\le N-1,$$
the elementary difference count. It does not reprove the known $\sqrt N+O(N^{1/4})$ bound, much less $h(N)=\sqrt N+O_\epsilon(N^\epsilon)$. Renormalizing by $N^3$ changes the coefficient but supplies neither the lost support nor the missing conversion inequality.

This is a no-go for the **canonical unit-weight full/interior parallelogram aggregates under the preregistered support accounting**. It is not a no-go for every future nonlocal weighting, symmetry character, or action-based functional.

## 1. THE MAP — integer configurations to integer rulers (PROOF)

For a finite integer configuration $A$, let $N_d(A)$ be the number of unordered pairs at positive distance $d$, and define
$$Q(A)=\sum_d\binom{N_d(A)}2,$$
$$T(A)=\#\{p<q<r\in A:p+r=2q\},\qquad
P(A)=\#\{p<q<r<s\in A:p+s=q+r\}.$$
Every repeated-distance pair uses either three marks, forming one 3-AP, or four marks, forming one parallelogram. A four-mark parallelogram has exactly the two repeated-distance pairs
$$q-p=s-r,\qquad r-p=s-q.$$
Consequently
$$\boxed{Q(A)=T(A)+2P(A)},\qquad
Q(A)=0\Longleftrightarrow A\text{ is Sidon}.$$
Thus there is an exact, translation-invariant map on the actual prize world:
$$h(N)=\max\{|A|:A\subseteq[1,N],\ Q(A)=0\}.$$
This is an exact support reformulation, not a new upper bound. In the residual class $T(A)=0$, $P(A)=0$ suffices; $P=0$ alone does not detect 3-APs.

### Extension form used on the obstruction families

Let $S$ be a Sidon seed and let $D+B$ be candidate new marks. Assume 3-compatibility: every union using at most three members of $B$ is Sidon. Any collision in $S\cup(D+B)$ would involve a union using at most four new marks; by assumption it cannot involve fewer than four. Hence
$$\boxed{Q(S\cup(D+B))=Q(B)=2P(B)=2P(S\cup(D+B))}.$$
In particular, all collisions are genuinely quartic and wholly new. This is the named map from the candidate aggregate to all integer seed/extension pairs and, on Sidon outputs, to all $k$ and all intervals $[1,N]$.

The independent script checked the full extension identity on every one of the 42 supplied scaled witnesses. It also checked $Q=T+2P$ on all 32,766 subsets of $W_N$ for $1\le N\le14$.

## 2. THE COEFFICIENT — support cannot be hidden by aggregation (PROOF)

### Unit and compressed coefficients

The first candidate is $P$ with coefficient 1 on every parallelogram class, equivalently $Q/2$ with coefficient $1/2$ on every collision pair in an AP-free configuration. The endpoint-interior M4 candidate excludes classes containing either global endpoint.

For the full aggregate on $W_N$, the number of formal unit-weight classes is exactly
$$F(N)=\sum_{a=1}^{\lfloor(N-2)/2\rfloor}\binom{N-2a}{2}=\Theta(N^3).$$
Indeed, every parallelogram has the unique form
$$(p,p+a,p+a+b,p+2a+b),\qquad a,b\ge1,$$
and summing the possible values of $p$ gives the formula. Restricting to $p>0$ and $p+2a+b<N-1$ only replaces $N$ by $N-2$, so the interior formal list is also $\Theta(N^3)$.

Compression by distance gives $Q(B)=\sum_d\binom{n_d(B)}2$. I count separately (i) active quartic support $P(B)$ and (ii) repeated-length support
$$s(B)=\#\{d:n_d(B)\ge2\}.$$
Calling either formula “one row” would hide these coefficients; a symbolic evaluation algorithm is a different budget model and was not assumed.

### Exact active-support lower bounds

**Theorem.** Suppose $B$ is 3-AP-free, $r=|B|$, $M=\binom r2$, and $H=\max B-\min B$ (with $H>0$). Write $n_d=n_d(B)$ and $Q=Q(B)$. Then
$$\boxed{Q\ge\frac{M^2}{2H}-\frac M2},\qquad
\boxed{s\ge\frac{Q}{\binom{\lfloor r/2\rfloor}2}\quad\text{when }Q>0}.$$

**Proof.** Cauchy on $M=\sum_{d=1}^H n_d$ gives $\sum_dn_d^2\ge M^2/H$, while $2Q=\sum_dn_d^2-M$. For fixed $d$, two distinct pairs of difference $d$ cannot share a mark: sharing a mark would make three marks an AP with gap $d$. The pairs with difference $d$ therefore form a matching and $n_d\le\lfloor r/2\rfloor$. Since $Q=\sum_{d:n_d\ge2}\binom{n_d}2$, each active length contributes at most $\binom{\lfloor r/2\rfloor}2$, proving the support bound. $\square$

Because $B$ is AP-free, $Q(B)=2P(B)$. Using $H\le w$ and $\binom{\lfloor r/2\rfloor}2\le r^2/8$ yields the convenient exact bounds
$$Q\ge\frac{r^2(r-1)^2}{8w}-\frac{r(r-1)}4,\qquad
s\ge\frac{(r-1)^2}{w}-\frac{2(r-1)}r.$$

Now fix a base ruler $A_0$ and use the accepted scaled construction: $w=\Theta_{A_0}(t)$, $N=\Theta_{A_0}(t)$, and a Behrend fibre followed by residue filtering gives a 3-compatible AP-free $B$ with $r=t^{1-o(1)}$. Substitution proves
$$\boxed{P(B)=Q(B)/2\ge N^{3-o(1)}},\qquad
\boxed{s(B)\ge N^{1-o(1)}}$$
on that family. These are lower bounds with the $o(1)$ convention $r=t\exp(-O_{A_0}(\sqrt{\log t}))$, not fitted exponents.

For M4's interior aggregate, apply the identical argument to $B\setminus\{\max B\}$. Its parallelograms avoid both global endpoints of the extended ruler, and replacing $r$ by $r-1$ leaves both asymptotic conclusions unchanged.

## 3. Exact finite replay (COMPUTATION; exact integers/Fractions)

Using only the Python standard library and positive differences, I independently regenerated all 42 rows from the accepted scaled-seed CSV data:

* every base ruler is Sidon and every displayed $B$ is 3-compatible through arities 1, 2 and 3;
* every collision in every full extended configuration uses four distinct new marks;
* $Q=2P$ throughout, with direct ordered-quadruple enumeration of $P$;
* global-interior support agrees with direct enumeration after deleting the largest new mark;
* every exact Cauchy and repeated-support inequality holds.

Selected $t=64$ rows (all entries are exact integers):

| base | $N$ | $r=|B|$ | $Q$ | full $P$ | interior $P$ | $s$ | formal $F(N)$ |
|:--|--:|--:|--:|--:|--:|--:|--:|
| Golomb $k=4$ | 705 | 27 | 560 | 280 | 262 | 88 | 29,014,128 |
| Golomb $k=6$ | 2,113 | 52 | 3,016 | 1,508 | 1,450 | 292 | 784,498,000 |
| Golomb $k=8$ | 4,289 | 61 | 3,216 | 1,608 | 1,565 | 437 | 6,567,969,264 |
| Golomb $k=11$ | 9,153 | 63 | 3,248 | 1,624 | 1,615 | 453 | 63,869,806,000 |
| Singer cut $q=11$ | 10,817 | 63 | 3,684 | 1,842 | 1,805 | 455 | 105,428,627,408 |
| Singer cut $q=17$ | 27,585 | 63 | 3,248 | 1,624 | 1,615 | 453 | 1,748,907,614,128 |

For example, in the first row the sharper diameter-$H$ Cauchy lower bound is the exact Fraction $73359/284$ for $Q$, and the support bound is $280/39$ for $s$; all such rationals are retained in `quartic_bridge_rows.csv`. The finite greedy witnesses illustrate the identities; the asymptotic flag rests on the proof in Section 2, not on these small trends.

A separate exhaustive run checked every subset of every $W_N$ through $N=14$: 32,766 configurations, including 4,732 AP-free configurations, with zero identity or support-bound mismatches.

**Verification status:** these new quartic rows are currently single-worker computations and need a named second-worker replay under owner rule 1. The proofs are self-contained above.

## 4. Prize path and the exact place it stops

A surviving aggregate $F_{k,N}$ would need both parts below, uniformly over all integer $k$-mark rulers:

1. **Map:** a proved conversion from the aggregate's defining domain to Sidon rulers in $[1,N]$, such as the exact $Q=0$ reformulation above.
2. **Coefficient and conversion:** a specified weight/support budget together with a proved inequality that yields
   $$D_k\ge k^2-O(k^{1+\epsilon})\quad\text{for each }\epsilon>0,$$
   equivalently $h(N)\le\sqrt N+O_\epsilon(N^\epsilon)$.

The canonical aggregate has part 1 as a support map but not part 2. More precisely, when $A$ is Sidon, $Q(A)=0$. The Cauchy bound therefore gives
$$0=Q(A)\ge\frac{\binom{|A|}2^2}{2H}-\frac12\binom{|A|}2
\quad\Longrightarrow\quad \binom{|A|}2\le H\le N-1.$$
This is only $h(N)\le\sqrt{2N}+O(1)$. Positivity of $P$ also carries no diameter scale: $\{0,t,3t,4t\}$ has one parallelogram at arbitrarily large diameter. No uniform near-$k^2$ forcing statement follows.

**REPAIR:** do not add arity, rename $P/N^3$, or count the whole formula as support 1. A replacement must introduce its action/position weighting explicitly, state its coefficient budget, and prove a conversion stronger than the binomial distance count. It should then be tested first on the same scaled family and separately on adversarial $k_{\rm seed}=\lfloor\sqrt N\rfloor$ seeds. The present negative at fixed base size does not refute that critical-size conjecture.

This fits the accepted $\alpha_3$ report rather than repeating it: that report eliminated local arity and demanded a nonlocal quartic object; this report tests the canonical global quartic object and finds the same units failure in its coefficients.

## 5. Required independent verification of another front

I reviewed **m5, direction d1, finding f1 (Eye 3)** using separate code and filed `CROSS_REVIEW_EYE3.md`. All checks passed:

* $\tau(d)=2-4d^2$ is injective on positive integers, so unordered traces are exactly the difference multiplicity function $(R_d)$ re-encoded.
* The two noncongruent Sidon rulers $(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$ have the same unordered trace multiset but different labelled squared-distance tables.
* Labelled squared distances determine the integer configuration up to translation/reflection; absolute offset is lost.
* $(0,2,3,9)$ is Sidon and $(0,3,6,9)$ is not, yet both scalar trace sums equal exactly $-708$.

This confirms m5's information split and supplies my named second-worker response to another front. It does not assert the uniform repeat theorem.

## 6. Reproducible artifacts

Preregistered map, coefficients and accept/flag rule: `BRIDGE_PREREGISTRATION.md`.

```bash
python3 quartic_small_exhaustion.py > quartic_small_exhaustion.out
python3 quartic_bridge_test.py > quartic_bridge_test.out
python3 cross_eye3_verification.py > cross_eye3_verification.out
sha256sum -c SHA256SUMS
```

* `quartic_bridge_test.py`, `quartic_bridge_rows.csv`, `quartic_bridge_summary.json`: independent 42-row replay and exact Fraction bounds.
* `quartic_small_exhaustion.py`, `quartic_small_exhaustion.json`: exhaustive identity/support checks through $N=14$.
* `cross_eye3_verification.py`, `cross_eye3_verification.json`, `CROSS_REVIEW_EYE3.md`: independent Eye 3 review.
* `SHA256SUMS`: hashes of the report, source and raw outputs.

The bridge replay reads the accepted inputs `../../smx0gillp/m2/scaled_seed_rows.csv` and `../../../results/meeting01/RULERS_01.txt`; no generator code is imported. No floating-point certificate, diameter asymptotic, $h(N)$ improvement, or priority claim is made.

## NEEDS:

A named second worker or the coordinator should rerun `quartic_bridge_test.py` and check the two-line Cauchy/support derivation; any successor proposing a non-unit aggregate must supply its conversion inequality before another capacity run.

## FOR THE OWNER:

The canonical nonlocal quartic aggregate detects real integer-ruler collisions but its support grows polynomially and its natural bridge only recovers the binomial bound, so it does not yet move the prize.
