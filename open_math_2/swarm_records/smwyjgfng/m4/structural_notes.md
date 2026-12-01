# Structural results for the sixteen-matrix tree question

**Status: no general proof and no counterexample was obtained.** The finite pair calculations below are exact; the refinement and ratio searches are explicitly only searches.

Kernel: $c(z)=10$ if rank$(z)=1$, $-9$ if rank$(z)=2$, and $c(0)=0$. For $S\subseteq X$, put
$$q(S)=\sum_{x\in S,y\notin S}c(x-y).$$
For functions on $X$, $E(f)=\sum_{x<y}c(x-y)(f_x-f_y)^2$. The exact Walsh diagonalization gives
$$E(f)=\frac1{16}\left(8\sum_{\operatorname{rank}w=1}\widehat f(w)^2+84\sum_{\operatorname{rank}w=2}\widehat f(w)^2\right)\ge0.$$

## 1. Correct cut decomposition (and where the naive PSD proof fails)

Root the tree and orient each edge cut toward its descendant side $S_e$. Let $f=\sum_e w_e1_{S_e}$. Define
$$H(S,T)=\sum_{x<y}c(x-y)\delta_S(x,y)\delta_T(x,y)=\frac{q(S)+q(T)-q(S\triangle T)}2.$$
$H$ is signed, not a nonnegative quantity. For nested cuts, the Laplacian and squared-distance cross terms agree. For disjoint cuts they have opposite signs in the Laplacian term. Thus
$$Q=E(f)+4\sum_{\{e,f\}:S_e\cap S_f=\varnothing}w_ew_fH(S_e,S_f).$$
Dropping the second sum is invalid and explains the failure of the old general $\ell_1$ PSD argument.

Every compatible two-edge principal block is nevertheless PSD:
- Disjoint $A,B$: $E(a1_A-b1_B)=a^2q(A)+b^2q(B)+2abH(A,B)\ge0$ for all real $a,b$.
- Nested $S\subset T$: $E(a1_T-b1_S)=a^2q(T)+b^2q(S)-2abH(S,T)\ge0$.
Consequently $H^2\le q(S)q(T)$ in either case. This implication is exact but does not establish copositivity of larger forms.

## 2. Exhaustive laminar-pair calculation

`analyze_laminar.cpp` first checks the Fourier formula for $q(S)$ against direct summation at every one of the 65,536 subsets. It then enumerates, exactly:
- 42,915,650 ordered disjoint pairs;
- 42,981,185 ordered nested pairs.

For both classes:
$$\max\frac{q(S\triangle T)}{q(S)+q(T)}=\frac{22}{13},\qquad \min 2H=-136.$$
The ratio is attained in the disjoint enumeration by $S=48,T=12$, with $q(S)=q(T)=52,q(S\cup T)=176$. Over the negative mixed coefficients, the exact maximum of $H^2/(q(S)q(T))$ is $9/16=0.5625$, attained by disjoint `S,T=4096,3238` with $q=36,144$ and $q(S\cup T)=288$; together with the PSD display above this handles both signs of $H$.

Command:
```sh
g++ -O3 -std=c++17 analyze_laminar.cpp -o analyze_laminar
./analyze_laminar > laminar_output.txt
```
The program also prints the size profile of every negative mixed coefficient. These occur beyond small cuts, so a small-cut degree argument is not available.

## 3. Exact rook-grid form

Two rank-two spread lines are $U=\{0,6,11,13\}$ and $V=\{0,7,9,14\}$, and $X=U\oplus V$. Writing the elements as $u\oplus v$ gives the grid
$$\begin{matrix}0&7&9&14\\6&1&15&8\\11&12&2&5\\13&10&4&3\end{matrix}.$$
A direct check of all 120 pairs proves: rank two iff the two elements share a row or a column; rank one iff they differ in both. Thus the rank-two graph is the $4\times4$ rook graph $L_2(4)$, with spectrum $6^1,2^6,(-2)^9$. On distinct pairs,
$$c(x-y)=10-19\,\mathbf1_{\operatorname{rank}(x-y)=2},$$
so
$$Q=10\sum_{\{x,y\}}d(x,y)^2-19\sum_{\text{same row or column}}d(x,y)^2.$$
This is an exact reformulation, not a proof of its nonnegativity.

## 4. Targeted refinement search (not exhaustive over deeper trees)

`refine_zero_stars.py` took all 16 exact equality stars with a seven-point hub and three three-point legs, refined each class by every nontrivial bipartition, and generated all labeled five-hub trees by Prufer sequences. There were 644 distinct four-edge internal split matrices after deduplication. Active-support minimization found no negative; the smallest printed number was $-2.9605947323337506\times10^{-16}$, roundoff and therefore zero under the kill condition. There were 74 numerical zero forms.

Command/output:
```text
python3 refine_zero_stars.py > refine_zero_stars.log
zero stars 16 unique refined internal forms 644
FORMS 644 NUMERIC NEGATIVES 0 NUMERIC ZEROS 74 BEST -2.9605947323337506e-16
```
This uses floating-point linear algebra in its search and must not be cited as a proof of those forms, still less of arbitrary deeper trees. No negative candidate from it needs integer verification.

## 5. Checked shortcuts that fail

- The normalized negative-interaction matrix is not PSD for general laminar families; `normalized_scan.py` found eigenvalue below $-1.51$. Positive cross terms cannot simply be discarded.
- A proposed internal-gradient scalar bound using the pendant copositivity identity fails badly; `test_internal_gradient.py` found ratios above 10. Its nonzero internal $Q$ values stayed nonnegative in its search, so this is not a counterexample.
- Pendant-ratio optimization on that example and rank-two-$K_4$ searches did not find a negative full form. These are searches with no exhaustive claim.
- Exhaustive one-cut ratio checks gave maxima $9/16$ for one-leaf pendant test vectors and $25/27$ for uniform rank-two-$K_4$ test vectors. The second rules out a proposed uniform $9/16$ bound.

The unresolved statement remains exactly the original one for arbitrary weighted trees. Nothing here turns numerical near-zero output into a negative witness or an exhaustive negative result into a general theorem.
