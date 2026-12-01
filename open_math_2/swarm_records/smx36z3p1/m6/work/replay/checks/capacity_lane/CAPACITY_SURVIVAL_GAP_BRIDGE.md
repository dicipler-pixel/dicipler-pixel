# Capacity, survival, and positive operator gaps: exact transfer and failed templates

Jeromie Beasley research programme — 30 November 2026.

## What this lane actually did

Read the current LEAD, STATUS, live board v23 and lead note; the recovered complete capacity-certificate report; Beasley's source `user_sources/CERTIFICATE_MANIFEST.md`; and the actual downloaded `ym_schur.lean` and `ym_tail.lean` definitions and proof statements. The manifest records finite Schur/tail/floor proofs and the exact Collatz exceptional-cylinder threshold. Their old build receipts are source evidence here; this lane did not rebuild Lean.

Executed three standard-library Python scripts. They preserve all old files and produce exact JSON receipts in this directory:

1. `compute_capacity_gap.py`: reconstructs the final 886-row hard certificate on its 2,490 coordinate atoms; computes a relative capacity gap **6/79**, with supply/demand ratio at most **73/79**. This is a new diagnostic of an existing finite certificate, not a new exclusion or a transition probability.
2. `price_shape_controls.py`: tests two proposed simple price families on all **17,633** original post-six candidates. **2,867** atoms defeat every nonnegative nonincreasing distance price, even allowing arbitrary event conditioning. **891** atoms defeat the specified forty dyadic gap-band rows and every nonnegative combination of those rows.
3. `positive_map_controls.py`: exact rational checks of a valid positive-map-to-symmetric-gap transfer, Schur return, outside-supplier false control, a multi-demand weakening false control, and the finite integer-count threshold.

No new uniform interval Sidon upper bound is established. The tests identify both a legitimate connection to Beasley's other proofs and an actual restriction on simple price-template attempts.

## 1. The order structure that must be preserved

Let the exact capacity system be

\[
Rw\le0,\qquad w\ge0,
\]

where columns are complete coordinate atoms. Split entries without changing a sign:

\[
C=R_+\ge0,\quad B=(-R)_+\ge0,\quad R=C-B.
\]

Thus the system says total demands `Cw` are bounded by their available supplies `Bw`. This is a pair of nonnegative rectangular operators. The correct spectral-type quantity is a relative price quotient:

\[
\gamma_*=
\inf_{\lambda\ge0,\ C^T\lambda>0}
\max_i\frac{(B^T\lambda)_i}{(C^T\lambda)_i}.
\]

A particular price vector with quotient strictly below one proves `w=0`. Indeed put `a=C^T lambda`, `b=B^T lambda`. Then

\[
a^Tw\le b^Tw\le\gamma a^Tw,
\]

so `(1-gamma)a^T w<=0`; all summands are nonnegative and all entries of `a` are positive. Conversely, finite-dimensional separation/Farkas gives a nonnegative `lambda` with `R^T lambda>0` whenever there is no nonzero feasible `w`; that lambda has quotient below one. The quotient is therefore an exact re-expression of the finite feasibility issue, not an independent proof of a uniform gap.

This belongs to classical generalized Collatz–Wielandt theory for nonnegative matrix pairs. The name does not connect it to the Collatz iteration problem. The relevant primary reference is Shmuel Friedland, *The Collatz-Wielandt quotient for pairs of nonnegative operators*, Applications of Mathematics 65 (2020), 557–597, doi:10.21136/AM.2020.0260-19, https://dml.cz/bitstream/handle/10338.dmlcz/148366/AplMat_65-2020-5_3.pdf .

### Exact value from the old hard certificate

For the 886 integer prices already used to exclude the final 2,490 atoms,

\[
\min_i\frac{a_i-b_i}{a_i}=\frac6{79},
\qquad b\le\frac{73}{79}a.
\]

The unique tight atom has index 1613 in the ordered residual CSV:

`(0,1,10,12,36,55,63,70,83,86,112,113,117,131,150)`.

Its weighted demand is 79 and weighted supply is 73. Absolute scores range from 5 to 69. The JSON records both input SHA-256 hashes. **73/79 is a ratio between two price accounts. It is not a measured retention fraction, Markov probability, or justification for a geometric `q^t` survival law.**

### Literal instantiation of the user's nonuniform tail theorem

`ym_tail.lean`, declaration `CrossTheorem.gap_transfer_of_nonuniform_tail`, consumes a base lower margin and an upper bound on each adverse tail, with the same positive scale. It can be instantiated at each atom `i` using:

| Source parameter | Capacity instance |
|---|---|
| `base` | `a_i=(C^T lambda)_i` |
| `scale` | `a_i>0` |
| `delta` | 1 |
| `tail r` | `lambda_r B_{ri}` |
| `eps r` | `lambda_r B_{ri}/a_i` |
| total adverse budget | `b_i/a_i<=73/79` |

The conclusion is the pointwise floor `a_i-b_i>=6a_i/79`. This preserves every supplier and the source's normalization. It is a valid instance of the user's finite transfer theorem. It does not make the experimentally discovered row prices uniform in `k,D`.

`CrossTheorem.schur_congruence` in `ym_schur.lean` additionally requires a real symmetric hidden block and a symmetric explicit two-sided inverse. A nonsymmetric capacity matrix does not satisfy those assumptions by its name. Section 2 below gives an actual symmetrization route when the required positive potentials are supplied.

### Why an arbitrary PSD replacement is invalid

The one-row matrices `R=[1]` and `R=[-1]` have the same Gram matrix `R^T R=[1]`. The former forces `w=0`; the latter permits every `w>=0`. Consequently a positive smallest eigenvalue of `R^T R` cannot certify capacity infeasibility. The sign orientation is indispensable. This is exactly the information that a scalar or unsigned compression can discard.

## 2. A valid route to Beasley's symmetric gap machinery

Suppose a faithful reduction has produced a nonnegative **square** map `P` with the necessary condition

\[
w\le Pw,\qquad w\ge0.
\]

This reduction must be proved. The capacity system generally has several positive demands in a row, so it is not automatically of this form.

Assume there are positive vectors `p,ell` and a number `0<=q<1` such that

\[
Pp\le qp,\qquad P^T\ell\le q\ell.
\]

Define the diagonal form from these order potentials:

\[
D=\operatorname{diag}(\ell_i/p_i)>0.
\]

For every real vector `x`, weighted Cauchy–Schwarz gives

\[
\begin{aligned}
\sum_i\frac{\ell_i}{p_i}(Px)_i^2
&\le\sum_i\frac{\ell_i}{p_i}
 (\sum_jP_{ij}p_j)(\sum_jP_{ij}x_j^2/p_j)\\
&\le q\sum_j\frac{x_j^2}{p_j}(P^T\ell)_j
\le q^2\sum_j\frac{\ell_j}{p_j}x_j^2.
\end{aligned}
\]

Hence

\[
P^TDP\preceq q^2D.
\]

With `M=I-P`, a second Cauchy–Schwarz estimate yields the symmetric floor

\[
\boxed{\frac{DM+M^TD}{2}\succeq(1-q)D.}
\]

If `Mw<=0` and `w>=0`, then `w^T DMw<=0`, whereas the displayed floor makes it strictly positive for nonzero `w`. Thus `w=0`. This is an honest order-to-quadratic-gap transfer: its metric-like weighting `D` is derived from positive potentials, and no spacetime metric or gravitational force enters.

There is also an exact diagonal-dominance version. If `Mu>0`, `M^T v>0` for positive `u,v` and `M=I-P`, put `D=diag(v/u)` and `S=diag(u)`. The symmetric Z-matrix

\[
S(DM+M^TD)S
\]

has row sums `v_i(Mu)_i+u_i(M^T v)_i>0`, hence is strictly diagonally dominant with positive diagonal and is positive definite. This gives integer/rational certificates whenever `u,v,P` are rational.

### Executed rational control

Take

\[
P=\begin{pmatrix}0&2\\1/3&0\end{pmatrix},
\quad p=(9,4),\quad\ell=(4,9),\quad q=8/9.
\]

Then `Pp<=qp` and `P^T ell<=q ell`. With `D=diag(4/9,9/4)` and `S=diag(9,4)`, exact arithmetic gives

\[
S(DM+M^TD)S=\begin{pmatrix}72&-59\\-59&72\end{pmatrix},
\]

whose eigenvalues are 13 and 131. The script also checks `q^2D-P^TDP=diag(295/2916,0)` exactly.

The hypotheses, not the numerical resemblance to another spectral gap, are the transferable part of the Yang–Mills finite operator stack.

## 3. Schur elimination retains return paths and outside suppliers

Partition the states into retained `R` and internal `I`, and suppose `rho(P_II)<1`. From `w<=Pw` we obtain

\[
w_I\le(I-P_{II})^{-1}P_{IR}w_R,
\]

because the inverse is the nonnegative Neumann series. Substitution gives

\[
w_R\le P_{\rm eff}w_R,
\quad
P_{\rm eff}=P_{RR}+P_{RI}(I-P_{II})^{-1}P_{IR}.
\]

The extra term retains all internal return paths. It has a plus sign in the positive transfer map; the corresponding Schur complement of `I-P` has the usual minus sign. It is not permissible to drop this term or assume its sign makes a gap larger.

For affine outside supply `b`, the retained supply becomes

\[
b_R+P_{RI}(I-P_{II})^{-1}b_I.
\]

For the rational control above, eliminating the second coordinate gives `a<=2a/3`, forcing zero. But the system `a<=2b+c`, `3b<=a` admits `(a,b,c)=(3,1,1)`. Removing `c` would impose an unjustified absorbing/Dirichlet boundary and falsely certify extinction. The script keeps this control.

### Several demands cannot be silently replaced by separate targets

The rows

\[
a+b\le c,\qquad 10c\le9a+9b
\]

force all three masses to zero: nonnegative row prices `(19,2)` give `a+b+c<=0`. Replacing the first row by the weaker separate conditions `a<=c`, `b<=c` permits `(1,1,1)`. Thus a one-state survival graph may lose exactly the collective capacity information that improved GAP-08. The full rectangular pair `(C,B)` should remain the default unless a square-map reduction is proved adequate.

## 4. The exact Collatz finite-count transfer

Beasley's manifest records the elementary but useful rule that an integer exceptional count vanishes once its fraction is strictly below one cylinder's resolution. The precise finite Sidon version is:

If a complete initial pool has `M` coordinate atoms, and actual sound deletion steps yield

\[
|S_t|\le M\prod_{j<t}(1-\delta_j)<1,
\]

then `S_t` is empty. This uses integrality of an actual survivor count. It is not valid for arbitrary normalized LP masses, whose positive values have no `1/M` floor. Merely small exceptional mass is not emptiness without the source's counting/resolution hypothesis.

A noncircular sufficient survival criterion is available when an actual substochastic transfer map exists. If `P1<=1`, write `d=1-P1>=0`. Suppose every state reaches some state with `d_j>=epsilon` in at most `m` steps, along a directed path whose transition-product is at least `eta`. Then

\[
1-P^{m+1}1=\sum_{t=0}^mP^td\ge\eta\epsilon\,1.
\]

Thus `P^(m+1)1<=(1-eta epsilon)1`. If every edge on the chosen paths has weight at least `b>0`, one may use `eta>=b^m`. These are explicit reachability and local-deficit hypotheses; the desired conclusion was not assumed. For Sidon, one still has to construct the faithful map and prove these parameters uniformly throughout the allegedly too-dense range. The user's Collatz source itself preserves the analogous missing escape hypothesis, so this transfer must preserve it too.

## 5. Tested simple price families fail on real residual candidates

### All nonincreasing short-distance prices

For an atom `A`, set `s_d=N_d(A)-1` and `S_t=sum_{d<=t}s_d`. If `S_t<=0` for every `1<=t<=75`, then every nonnegative nonincreasing price sequence `lambda_1>=...>=lambda_75>=0` satisfies

\[
\sum_{d=1}^{75}\lambda_ds_d
=\lambda_{75}S_{75}+
\sum_{t=1}^{74}(\lambda_t-\lambda_{t+1})S_t\le0.
\]

This remains true when a different such sequence is chosen for each event and gap value: evaluating a point mass simply activates the sequence at its own value. Hence arbitrary conditioning cannot rescue this particular price restriction.

Exact counts from the original four complete pools:

| Central triple | Pool size | Atoms passing every prefix capacity | Atoms passing every dyadic band below |
|---|---:|---:|---:|
| (58,62,72) | 1,671 | 222 | 76 |
| (61,79,93) | 3,480 | 611 | 187 |
| (63,70,83) | 6,795 | 1,182 | 367 |
| (66,67,87) | 5,687 | 852 | 261 |
| Total | 17,633 | **2,867** | **891** |

For example

`(0,1,3,9,21,33,58,62,72,85,102,107,122,138,150)`

passes all 75 prefix capacities but repeats distance 12 three times, as well as other distances. Its full prefix-score vector is in the receipt. This is a direct counterexample to that template's ability to finish this finite pool.

This result concerns scalar nonincreasing prices in the distance index. It does not rule out a general matrix heat kernel, an addressed nonmonotone price, or every possible asymptotic bound from monotone inequalities.

### Forty gap-relative bands

For each of the eight original rank-gap events with value `h`, sum the capacity rows over each of five disjoint bands:

`2d<=h`; `h<2d and d<=h`; `h<d<=2h`; `2h<d<=4h`; `4h<d<=75`.

These are valid nonnegative sums of original keyed rows. Nevertheless 891 actual residual atoms have all forty scores nonpositive. No nonnegative combination of this fixed band dictionary can eliminate their point masses. The JSON supplies one explicit example per fiber and all forty scores.

The old four-distance certificate `{1,2,3,9}` is nonmonotone and more selective than these coarse bands. The experiment suggests retaining exact distance addresses in any scalable price search. It does not prove these templates cannot yield any useful global asymptotic inequality.

## 6. Why tensor powers do not yet make this uniform

For abstract nonnegative matrix pairs, product prices do multiply relative bounds: if `B_j^T lambda_j<=gamma_j C_j^T lambda_j`, then

\[
(B_1\otimes B_2)^T(\lambda_1\otimes\lambda_2)
\le\gamma_1\gamma_2
(C_1\otimes C_2)^T(\lambda_1\otimes\lambda_2).
\]

This would be useful if a faithful Sidon composition produced precisely these demand and supply pairs. Ordinary mixed-radix Cartesian products do not preserve Sidonness. If `L>2 diam(A)` and `S=A+LB`, the unique difference representation gives

\[
r_S(u+Lv)=r_A(u)r_B(v),\qquad r_B(0)=|B|.
\]

Every nonzero difference of `A` therefore repeats `|B|` times in `S`. The script checks `A=(0,1,3)`, `B=(0,2,7)`, `L=8`: both factors are Sidon, while their nine-point product repeats distance 1 three times. No uniform conclusion follows by applying tensor-product prices to an object that no longer obeys the Sidon hypotheses.

## What remains to win a prize bound

One needs a family of complete, faithful interval systems indexed by `k,D`, and a source-defined rule for their addressed prices or a faithful positive-map reduction, such that strict separation is proved for **every** parameter in the required too-dense range. The exact `6/79` ratio of one existing certificate, the finite prefix/band counterexamples, and the valid abstract survival/Schur transfers do not supply that family.

The positive result of this lane is a fully stated mathematical map between the user's finite operator methods and the capacity problem. The failed price-template tests identify concrete information that that map cannot discard. All claims stay at the scope actually proved or executed.
