# A critical-support Farkas criterion (partial, not a full proof)

Let $r(x-y)$ be the rank, $c=10$ on rank 1 and $c=-9$ on rank 2. For a tree with active edges $e$, let $Z_e(x,y)=1$ exactly when $e$ lies on the $x,y$ path. Write
$$Q=\sum_{x<y}c(x-y)d_{xy}^2,\qquad q_e=\sum_{x<y}c(x-y)Z_e(x,y).$$
The established cut calculation gives $q_e\ge24$ for every nonempty cut.

Suppose a negative example exists. Among all its positive-edge support representations choose one with the fewest edges, and minimize $Q$ on that support under $\sum w_e=1$, $w_e>0$. Minimality makes this an interior negative minimum. Lagrange stationarity and Euler's identity give, for every active edge,
$$T_e:=\sum_{x<y}c(x-y)d_{xy}Z_e(x,y)=Q<0.$$
If $d=0$ throughout a pair path, that pair contributes zero below.

## Exact rank-dependent multipliers

For any nonempty proper split, let $n_1,n_2$ count its rank-1 and rank-2 crossing pairs. Exhaustive integer enumeration in `verify_linear_ratio.py` proves
$$n_1\ge n_2,$$
with minimum ratio $n_1/n_2=1$ over splits with $n_2>0$. For a tree weighted by $w_e\ge0$, summing gives $T_1\ge T_2$, where $T_r=\sum_{rank=r}d_{xy}$.

Suppose there are $\alpha_e\ge0$ such that every pair with a nonempty support path satisfies
$$a_{xy}:=\sum_e\alpha_eZ_e(x,y)\begin{cases}\ge9/10&r(x-y)=1,\\ \le1&r(x-y)=2.\end{cases}$$
Then at the critical point above,
$$\begin{aligned}
Q\sum_e\alpha_e
&=\sum_e\alpha_eT_e
=\sum_{x<y}c(x-y)d_{xy}a_{xy}\\
&\ge\sum_{rank=1}9d_{xy}-\sum_{rank=2}9d_{xy}
=9(T_1-T_2)\ge0.
\end{aligned}$$
But $Q<0$ and $\sum\alpha_e>0$ (some distance is nonzero), a contradiction. **Such a multiplier vector rules out every negative minimum on that support.**

Equivalently, the path bounds directly imply $(M\alpha)_e\ge9(n_{1,e}-n_{2,e})\ge0$. Then $Mw=Q\mathbf1<0$ and $w>0$ give $Q\sum_e\alpha_e=w^TM\alpha>0$, again impossible. Thus the LP is a constructive Gordan alternative for a negative interior critical point. Simply taking $\alpha=\mathbf1$ is not general: an exact random-tree test found a singleton-cut row sum $-20$.

## Consequences and exact remaining gap

On a support with at least two edges in which every labelled point lies at a support leaf, take $\alpha_e=1/2$ on each pendant edge and zero elsewhere. Every nonzero-distance pair has path sum $1$, so the criterion applies. One-edge supports are safe by $q_e\ge24$. Hence a minimum-edge negative support must label an internal vertex (equivalently some zero pendant edges survive there).

Stars, including arbitrary clustered arms and internal central labels, are already covered by the ordinary-star theorem. Nested path supports are covered by their PSD signed-cut energy. Therefore the residual case for this method is precisely non-star, non-path supports with labels at internal vertices. Such supports can fail the multiplier LP: it is a sufficient certificate, not a necessary condition for copositivity.

`farkas_criterion.py` implements the LP filter. Its floating-point outputs are only searches; the multiplier inequalities and their contradiction above are exact. A feasible floating vector must be rationalized and checked before being used as a certificate for an individual support. No original-tree counterexample was found.

## Abstract kill condition

The two-cut PSD and proper-face conditions alone are insufficient, even in dimension 3. For
$$M=\begin{pmatrix}20&-16&-10\\-16&20&-14\\-10&-14&20\end{pmatrix},\quad w=(136,150,126),$$
all $2\times2$ principal determinants are $144,300,204>0$, yet
$$Mw=(-940,-940,-940),\qquad w^TMw=-387280.$$
Thus any completion must use laminarity beyond the pairwise blocks. This matrix is only an abstract obstruction, **not** a tree counterexample. `python3 verify_critical_obstruction.py` verifies all entries in integer arithmetic.
