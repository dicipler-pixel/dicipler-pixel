# Reciprocal Face Lab at \(Z_{319}\): exact walls, transfer, and return tests

## Outcome

The reciprocal chart does **not** reveal a larger nearest-wall clearance for the supplied object under a fixed, gauge-independent Euclidean convention. In the lossless circular chart,

- the doubled-class wall is active in both charts (distance \(0\));
- excluding that active wall, the exact nearest original collision wall has distance \(\sqrt{1/13}=0.2773500981\);
- the nearest reciprocal **tangent-hyperplane** clearance is only \(0.03151984368\);
- a 100-digit numerical root places a positive point on that curved reciprocal wall \(0.03150892647\) away (an upper bound on true nonlinear distance, not a certified global minimum).

The associated exact and numerical computations found no 16-mark Sidon set in \(Z_{319}\). This is not a global nonexistence result and does not extend Hamming rigidity.

The central transfer conclusion is stronger than a failed search: reciprocation is invertible and loses no wrap-around data. But **Sidon of a ruler and Sidon of its reciprocal ruler are different predicates**. For the supplied \(S\), the normalised reciprocal gaps define a *real* ruler with all 240 directed arc lengths distinct. For the affinely equivalent ruler \(3S\), the reciprocal real ruler has only 236 distinct directed arc lengths, although both original rulers have 238. Thus the required Piccirillo preservation test fails for naive reinterpretation.

## Evidence labels

- **PROOF:** algebraic formulas below and the Lean facts in `SidonReciprocalCert.lean`, checked by Lean 4 with `native_decide` and no `sorry`.
- **EXACT COMPUTATION:** complete finite wall enumeration and integer/rational rankings in `reciprocal_face_lab.py`; independently repeated with sparse endpoint-generated arcs in `independent_wall_audit.py`; exact reciprocal arc censuses in `reciprocal_quantization_search.py`; exact primitive lift in `reciprocal_integral_lift.json` and Lean.
- **NUMERICAL WITNESS:** the 100-decimal-digit curved-wall calculation in `verify_nonlinear_wall.py`.
- **FINITE SEARCH (not a negative proof):** normal-guided return and quantisation experiments. No claim of completeness is attached to them.

## 1. The necessary chart correction

The consecutive cyclic gaps of

\[
S=(0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317)
\]

are

\[
g=(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7,2),\qquad \sum_i g_i=319.
\]

The final \(2=319-317\) is the wrap gap. A full circular fixed-circumference chart therefore has **16 gaps and a 15-dimensional tangent space**. The requested 15-gap/14-dimensional chart is the internal interval chart

\[
g^{\rm int}=(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7),\qquad \sum_i g_i^{\rm int}=317.
\]

Both must be considered. The 15 internal gaps determine 120 ordinary positive intervals, all with distinct lengths for this \(S\), but the target cyclic collision is

\[
g_0+g_1=14+40=54=45+7+2=g_{13}+g_{14}+g_{15}.
\]

Thus an internal-only wall list is blind to the actual target. Reciprocation did not cause this blindness; dropping wrap-crossing arcs did.

### Complete wall generation

For the circular chart there are \(16\cdot15=240\) nontrivial directed consecutive arcs. For every unordered pair of arcs, subtract their gap-indicator vectors and retain the result up to sign. This gives exactly **9,304 distinct collision walls** from 28,680 comparisons. Exactly one is active at \(S\), namely

\[
w_*=(1,1,0,\ldots,0,-1,-1,-1),
\]

with positives in positions \(0,1\) and negatives in positions \(13,14,15\). Its witness is \(0\to54\) versus \(265\to0\); the reversed orientation is the same wall after using \(\sum g_i=319\).

The internal chart similarly has 120 arcs, 7,140 comparisons, **4,319 walls**, and no active wall. These are exhaustive wall enumerations, not random normal samples. Consequently no high-dimensional convex-hull approximation is needed for the exact original distance: enumerating all walls subsumes the face-lab nearest-plane calculation and its sampling error.

## 2. Reciprocal walls and normals

To avoid the arbitrary raw scale, use the projectively normalised reciprocal map on \(\{g>0:\sum g_i=N\}\):

\[
R(g)_i=p_i=\frac{N}{g_iH},\qquad H=\sum_j\frac1{g_j}.
\]

It satisfies \(\sum p_i=N\) and \(R(R(g))=g\). Raw coordinates \(h_i=C/g_i\) are \(p_i=(Nh_i/\sum h)\), so \(C\) disappears after normalisation. Raw Euclidean distances otherwise scale with the meaningless choice of \(C\), and raw \(h\) does not stay on the fixed-sum simplex.

For any wall vector \(w\), write

\[
T=\sum_i\frac1{p_i},\qquad g_i=\frac{N}{T\,p_i}.
\]

Then

\[
w\cdot g=\frac NT\sum_i\frac{w_i}{p_i},
\]

so the exact reciprocal collision surface is

\[
\mathcal H_w(p):=\sum_i\frac{w_i}{p_i}=0.
\]

In particular, \(g_1=g_2+g_3\) becomes \(1/p_1=1/p_2+1/p_3\), equivalently \(p_2p_3=p_1(p_2+p_3)\). The zero set is preserved; it is merely curved.

Let \(P=I-\frac1K\mathbf1\mathbf1^T\) project to the fixed-sum tangent space. Original Euclidean clearance is exactly

\[
d_{\rm orig}(g,w)^2=\frac{(w\cdot g)^2}{\|Pw\|^2}.
\]

At \(p\),

\[
\nabla\mathcal H_w(p)_i=-\frac{w_i}{p_i^2},\qquad
n_w(p)=\frac{P\nabla\mathcal H_w(p)}{\|P\nabla\mathcal H_w(p)\|},
\]

and the local tangent-hyperplane clearance is

\[
d_{\rm tan}(p,w)=
\frac{|\mathcal H_w(p)|}{\|P\nabla\mathcal H_w(p)\|}.
\]

These normals and distances are computed for every wall, not just the examples below. The JSON stores the active-wall and winning-wall unit normals in Cartesian gap coordinates.

### Why Hilbert clearance cannot improve

Coordinate reciprocation sends \(g_i/f_i\) to \((f_i/g_i)\) times a common scalar. Hence

\[
\frac{\max_i R(g)_i/R(f)_i}{\min_i R(g)_i/R(f)_i}
=\frac{\max_i f_i/g_i}{\min_i f_i/g_i}
=\frac{\max_i g_i/f_i}{\min_i g_i/f_i}.
\]

Taking logarithms proves \(d_H(R(g),R(f))=d_H(g,f)\). Since \(R\) is bijective and sends every wall \(W\) to its complete image \(R(W)\),

\[
\operatorname{dist}_H(g,W)=\operatorname{dist}_H(R(g),R(W)).
\]

This is an exact global statement about distance to the whole wall set, not a tangent approximation. Any larger clearance is therefore specific to a non-invariant Euclidean choice, not a Hilbert-metric escape.

## 3. Exact clearance results

### Circular 16-gap chart

Including the active wall, both minima are zero. The following exclude precisely that wall and include all other collision walls. Coordinate-collapse walls were also checked and do not lower either listed minimum.

| readout | nearest wall / residual at \(S\) | exact squared distance | distance |
|---|---|---:|---:|
| original | \(54\to230\) gives 176; \(240\to96\) gives 175 | \(1/13\) | 0.277350098112615 |
| reciprocal tangent | \(14\to193\) gives 179; \(193\to54\) gives 180 | \(41364687245200704/41635293944419956643\) | 0.031519843677988 |

The original winner can be read directly as

\[
42+22+31+44+34+3=176,
\]
\[
8+11+1+5+45+7+2+14+40+42=175.
\]

For the reciprocal tangent winner, `verify_nonlinear_wall.py` brackets a root on a fixed-sum unit gradient ray. At 100-digit working precision it returns a positive point \(q\) with \(\sum q_i=319\), residual \(w\cdot R(q)=3.2\times10^{-89}\), and

\[
\|q-R(g)\|=0.0315089264686794313\ldots.
\]

This is a numerical point on the nonlinear wall up to the displayed residual, so it supplies a numerical **upper bound**, not an interval-arithmetic certificate or a certified global nonlinear minimum. I did not certify the global nonlinear minimum over all 9,304 curved surfaces.

The normalised reciprocal gap vector itself is approximately

\[
(8.24252,2.88488,2.74751,5.24524,3.72243,2.62262,3.39398,38.46509,
11.53953,14.42441,10.49048,115.39526,23.07905,2.56434,16.48504,57.69763),
\]
with exact rationals in `face_lab_results.json`.

### Internal 15-gap chart (included to test the requested 14D convention)

No wall is active. The nearest original wall is \(0\to118\) versus \(193\to310\), residuals 118 and 117:

\[
d_{\rm orig}^2=15/164,\qquad d_{\rm orig}=0.302429189454567.
\]

The reciprocal tangent nearest clearance is smaller again:

\[
d_{\rm tan}^2=2482061077692735/1442683103536595104,
\qquad d_{\rm tan}=0.041478281950373.
\]

This chart omission explains how the object can look interval-Sidon while remaining only 238/240 cyclically.

## 4. Piccirillo transfer: exactly what survives

1. **Coordinates survive.** \(R\) is an involution. Given the full circular vector and \(N\), no endpoint, arc, or wrap information is lost. The inverse recovers every original gap exactly.
2. **The collision target survives only if its equations are transformed.** Sidon of \(g\) is equivalent to \(p=R(g)\) avoiding every surface \(\mathcal H_w=0\). It is not equivalent to testing naive consecutive sums of \(p\).
3. **Naive reciprocal Sidon is not affine-gauge invariant.** Exact rational enumeration gives:
   - \(S\): original 238 directed differences; reciprocal real arcs 240 distinct;
   - \(3S\): original 238 directed differences; reciprocal real arcs 236 distinct.

   Yet multiplication by 3 is an automorphism of \(Z_{319}\), so the two original rulers represent the same affine target quality. This is a direct counterexample to composing reciprocation with an unadjusted extension or Sidon test.
4. **The omitted wrap wall matters independently of inversion.** The internal \(S\) has 120/120 positive differences, while the cyclic \(S\) has 238/240. Retaining \(N\) and the endpoint convention makes the wrap recoverable; testing only the 120 internal arcs throws away the relevant cyclic predicate.

Thus the original coordinates do not contain magical information unavailable from reciprocal coordinates. Rather, the additive integer wall equations and the complete set of 240 directed arcs must be retained. Reinterpreting reciprocal coordinates without those equations changes the observable and the target.

### Real Sidon is not an integer certificate at modulus 319

All 240 exact rational arc sums of \(R(g)\) are distinct. Clearing denominators and primitivising yields the integer gaps

\[
(1043460,365211,347820,664020,471240,332010,429660,4869480,
1460844,1826055,1328040,14608440,2921688,324632,2086920,7304220),
\]

whose sum is \(40,383,740\), not 319. Their cumulative marks, listed in `reciprocal_integral_lift.json`, have 240 distinct directed differences modulo \(40,383,740\), verified independently in Lean. Reducing those lift marks modulo 319 gives only 170 distinct directed differences. This completely separates a real/proportional-lift success from the required \(Z_{319}\) statement.

## 5. Return-to-integer experiments (finite searches only)

### Normal-guided inverse return

`reciprocal_return_search.py` uses the active-wall normal and both nearest nonactive-wall normals. It forms 98 two-sided normal combinations, samples 4,802 positive continuous points, always applies the explicit inverse \(R^{-1}=R\), rounds to 16 positive integer gaps summing to 319, and recomputes the directed-difference census.

- 1,251 distinct integer candidates;
- no Sidon candidate;
- unchanged \(S\) remained best at 238;
- best changed candidate had 220 distinct directed differences and Hamming replacement distance 11.

This is evidence about these paths only, not a Hamming-shell completeness proof.

### Log-path quantisation over affine gauges and cuts

`reciprocal_quantization_search.py` tests the projective log path

\[
g^{(t)}\propto g^{1-t}R(g)^t,\qquad t\in\{0,0.05,\ldots,1\},
\]

for every one of the 280 modular units and every one of 16 cuts (4,480 configurations). Of the reciprocal real endpoints, exactly 3,040 configurations have all 240 arc sums distinct. The experiment rounded exactly \(4,480\times21=94,080\) path points and retained 89,616 deduplicated integer candidates.

- no 240/240 candidate;
- no candidate above 238 distinct directed differences.

This finite negative result does not bound other constructions.

## 6. Reproduction and scope

Run from this directory:

```bash
python3 reciprocal_face_lab.py --output face_lab_results.json
python3 independent_wall_audit.py
OPENBLAS_NUM_THREADS=1 python3 reciprocal_return_search.py
OPENBLAS_NUM_THREADS=1 python3 reciprocal_quantization_search.py
python3 verify_nonlinear_wall.py
lean SidonReciprocalCert.lean
```

All scripts and the Lean check passed in this environment. `face_lab_results.json` contains wall vectors, concrete arc witnesses, exact squared distances, and normals. `reciprocal_return_results.json`, `reciprocal_quantization_results.json`, `reciprocal_nonlinear_witness.json`, and `reciprocal_integral_lift.json` contain the remaining outputs.

Not done here: a certified global minimum to curved reciprocal surfaces, Hamming-4/5 exhaustive rigidity, a Fourier nonexistence certificate, or any general nonexistence claim for 16-mark Sidon sets in \(Z_{319}\).
