# Metric audit of reciprocal gap coordinates

**Result.** Reciprocation is an isometry of the **projective Hilbert metric**, not of the Euclidean metric on a fixed-sum gap simplex. Thus Euclidean wall clearances may shrink, grow, or reverse their rankings after reciprocation. They are useful coordinate diagnostics, but they are not invariant geometric evidence. The arbitrary constant `C` does **not** survive diameter normalization.

**Scope.** This is a metric/correctness result, not an existence or nonexistence proof for a 16-mark Sidon set. It does not repeat the reciprocal-wall optimization or Hamming-shell enumeration. All numbered claims below are proved; executable checks use exact rational arithmetic, and the main theorem and witnesses are checked in Lean 4 with zero `sorry`.

## 1. The two metrics must not be identified

For strictly positive vectors `x,y` with coordinates indexed by a nonempty finite set, put

\[
M(x,y)=\max_i{x_i\over y_i},\qquad m(x,y)=\min_i{x_i\over y_i},\qquad
d_H(x,y)=\log{M(x,y)\over m(x,y)}.
\]

This is the Hilbert projective metric. It is unchanged by replacing `x,y` independently by positive scalar multiples. Indeed, scaling multiplies both `M` and `m` by the same factor.

Coordinatewise inversion sends `x_i/y_i` to `y_i/x_i`. Consequently,
\[
M(x^{-1},y^{-1})=m(x,y)^{-1},\qquad
m(x^{-1},y^{-1})=M(x,y)^{-1},
\]
and therefore
\[
{M(x^{-1},y^{-1})\over m(x^{-1},y^{-1})}={M(x,y)\over m(x,y)}.
\]
So inversion preserves `d_H`.

By contrast, `d_H` invariance says nothing about Euclidean distances between points, distances to a wall, Euclidean proximity to a tangent plane, or the ordering of those quantities. A second calculation is required for each of those.

## 2. The scale-correct reciprocal map on a fixed-diameter simplex

Let
\[
\Delta_{n,D}=\{x\in\mathbb R_{>0}^n:\sum_i x_i=D\},\qquad S(x)=\sum_i{x_i}^{-1}.
\]
The raw map `r_i=C/x_i` generally leaves the fixed-sum affine plane. To compare points on the same simplex, normalize it:
\[
\widehat R_{C,D}(x)_i
 = {D(C/x_i)\over\sum_j(C/x_j)}
 = {D\over x_iS(x)}. \tag{1}
\]
This proves two exact facts:

* **The arbitrary constant cancels:** the normalized map is independent of `C`. A reported dependence on `C` after normalization would be a coding error.
* **The normalized map is an involution:** if `y_i=D/(x_iS(x))`, then `S(y)=S(x)`, hence `\widehat R_{C,D}(y)=x`.

Without normalization, `C` scales every raw Euclidean displacement and length by `C`. This is only an off-simplex scale artifact. With normalization, projective scaling and the calculation in Section 1 give
\[
d_H(\widehat R_{C,D}(x),\widehat R_{C,D}(y))=d_H(x,y).
\]
The Lean theorem `crossRatio_projectiveReciprocal` proves this in arbitrary nonempty finite dimension, including independent scale factors for `x` and `y`.

## 3. The supplied Face Lab's original Euclidean formula is correct

Take a linear wall `wᵀx=0` and restrict to the fixed-sum plane. Let `T=1⊥`, and let `Q` be an `n × (n−1)` matrix whose columns are an orthonormal basis of `T`. Then
\[
P_T=QQ^T=I-{1\over n}\mathbf1\mathbf1^T,
\qquad \|Q^Tw\|^2=\|P_Tw\|^2=\|w\|^2-{(\mathbf1^Tw)^2\over n}.
\]
The squared-norm-minimizing displacement from `x` to the wall within the fixed-sum plane is
\[
u=-{w^Tx\over\|P_Tw\|^2}P_Tw,
\]
so the exact fixed-span wall distance is
\[
\operatorname{dist}_T(x,W)={|w^Tx|\over\|Q^Tw\|}. \tag{2}
\]
This is exactly the formula used in `Sidon_Face_Lab-2.html` with `Q=H`. If `Q^Tw=0`, the formula does not apply: the wall contains the whole fixed-sum plane or is parallel to it. The supplied interval-wall construction excludes those nested-support cases.

For a coordinate wall `x_i=0`, equation (2) specializes to
\[
\operatorname{dist}_T(x,\{x_i=0\})=x_i\sqrt{n\over n-1}. \tag{3}
\]
For sampled unit face directions `s`, writing `b=max_s |(Q^Tw)·s|/\|Q^Tw\|`, the sampled value `(2)/b` overestimates unless `b=1`. Including all relevant wall normals is sufficient for zero overestimate for those linear walls. That alignment property is representation-dependent and is not transferred automatically by a nonlinear coordinate change.

## 4. Exact counterexample: Euclidean distance is not preserved

Work on the sum-one triangle and write `R` for the normalized reciprocal (1). Set
\[
p=({1\over2},{1\over4},{1\over4}),\qquad c=({1\over3},{1\over3},{1\over3}).
\]
Then
\[
R(p)=({1\over5},{2\over5},{2\over5}),\qquad R(c)=c.
\]
Direct exact computation gives
\[
\|p-c\|^2={1\over24},\qquad
\|R(p)-R(c)\|^2={2\over75}={16\over25}\|p-c\|^2.
\]
Thus Euclidean distance contracts by `4/5`. Meanwhile,
\[
{M(p,c)\over m(p,c)}={(3/2)/(3/4)}=2,
\qquad
{M(R(p),c)\over m(R(p),c)}={(6/5)/(3/5)}=2,
\]
so both Hilbert distances are `log 2`.

This is a counterexample to any inference that Hilbert isometry makes the reciprocal picture Euclidean-clearance preserving.

## 5. Exact counterexample: nearest-wall rankings reverse

Set
\[
q=({2\over5},{2\over5},{1\over5}),\qquad
R(q)=({1\over4},{1\over4},{1\over2}).
\]
Let `δ(x)` be the minimum of the three coordinate-wall distances (3). On the sum-one triangle, `δ(x)=√(3/2)·min_i x_i`. Therefore
\[
\begin{array}{c|c|c}
z & \min_i z_i & \delta(z)\\ \hline
p&1/4&\sqrt6/8\\
q&1/5&\sqrt6/10\\
R(p)&1/5&\sqrt6/10\\
R(q)&1/4&\sqrt6/8
\end{array}
\]
In particular,
\[
\delta(p)>\delta(q),\qquad \delta(R(p))<\delta(R(q)).
\]
So even the proposition “this point has greater nearest-wall clearance than that point” can fail to survive reciprocation. Squared versions checked exactly in the programs are `3/32, 3/50, 3/50, 3/32`, respectively.

There is also a scale-normalized explanation. For positive `x`,
\[
\min_i R(x)_i={1\over S(x)\max_i x_i}.
\]
This need not be monotone in `min_i x_i`; the displayed pair realizes precisely that failure.

## 6. Exact tangent-metric transformation for a reciprocal Face Lab

For the diameter-one normalized map, let `y=R(x)`, let `u` be a tangent displacement (`∑u_i=0`), and define `v_i=-u_i/x_i`. Differentiating `y_i=(x_iS(x))^{-1}` gives the exact Jacobian formula
\[
(DR_xu)_i=y_i\left(v_i-\sum_j y_jv_j\right). \tag{4}
\]
The subtraction makes the output tangent: `∑_i(DR_xu)_i=0`. At the uniform point `x=y=(1/n)\mathbf1`, one has `v=-nu` and `∑y_jv_j=0`, so `DR_xu=-u`. This local coincidence at the uniform point does not make the map a global Euclidean isometry; Section 4 rules that out.

An original tangent hyperplane with covector `a` consequently has reciprocal tangent covector `(DR_x)^{-T}a`, not a constant normal obtained by applying the same fixed face list. Curved-wall tangent normals vary with the basepoint. Hence any zero-overestimate guarantee for an adapted linear-wall solid must be re-proved in reciprocal coordinates; it cannot be inherited from Hilbert isometry.

Finally, Hilbert distance itself does not supply a drop-in finite replacement for the displayed Euclidean boundary clearance: every coordinate boundary is infinitely far in Hilbert distance from the interior. Interior collision walls require a separate geodesic variational calculation if a Hilbert point-to-wall distance is wanted.

## 7. Consequences for the 16-mark construction

1. Calculate Euclidean clearances with equation (2), using an `n × (n−1)` orthonormal basis `Q` of `1⊥` for `n` positive gaps; equation (2) is independent of the basis chosen. The proposed 15-gap **interval** model uses `15 × 14`. A cyclic 16-mark ruler instead has 16 consecutive circular gaps, including the wrap gap, and therefore uses `16 × 15`; the metric audit is the same in either model.
2. Use the normalized map (1) when a fixed-diameter comparison is intended. Do not tune `C`; it cancels. Raw `C/x` distances introduce only an arbitrary scale factor.
3. It is legitimate to report original and reciprocal Euclidean clearances as two diagnostics. It is not legitimate to call a larger one an **invariant gain in clearance**, or to infer that the Hilbert-isometry theorem predicts it. Sections 4–5 are exact counterexamples to those inferences.
4. A finite face solid's zero-overestimate result for original linear walls does not automatically transfer to reciprocal curved walls. Equation (4) gives the required tangent transformation for a new audit.
5. No claim here establishes a Sidon move, fixes the `54` collision, or extends Hamming rigidity. Any integer candidate found elsewhere still needs direct directed-difference verification.

## Verification artifacts

* `MetricAudit.lean` — general finite-dimensional reciprocal and scale invariance; the normalized three-dimensional witnesses; Euclidean contraction and strict wall-ranking reversal. Checked using `lean MetricAudit.lean`; exit status 0; no `sorry` or added axioms.
* `verify_metric.py` — exact `Fraction` checks of formulas (2)–(3), the witnesses above, involution and `C`-cancellation for 1,000 triples, and the supplied Face Lab matrix identities `HᵀH=I` and `1ᵀH=0`. Checked using `python3 verify_metric.py`; all assertions passed.

**Status labels:** Sections 1–6 are PROOF. The script's finite sanity sweep is COMPUTATION. There are no GUESS statements or unverified numerical claims in this report.
