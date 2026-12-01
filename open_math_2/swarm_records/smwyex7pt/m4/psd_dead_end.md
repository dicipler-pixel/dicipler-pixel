# FAILED ARGUMENT -- retained only to document the normalization obstruction

# Proof of the 3x3 tree bound (both kernels)

Let $G=(\mathbb F_2)^{3\times3}$ and write $\delta_S(x,y)=|u_S(x)-u_S(y)|$ for the cut semimetric of $S\subseteq G$, where $u_S$ is its indicator. For either kernel put
$$C_{xy}=c(x-y),\qquad r=\sum_{z\in G}c(z),\qquad L=rI-C.$$
For every real vector $f:G\to\mathbb R$, define
$$\mathcal B(f)=f^TLf=r\sum_x f(x)^2-\sum_{x,y}c(x-y)f(x)f(y).$$
(The second sum is ordered; diagonal terms vanish.) Its Walsh transform is $\widehat f(\chi)=\sum_xf(x)(-1)^{\langle\chi,x\rangle}$.

## 1. The cut form is positive semidefinite on all real vectors

The supplied rank-graph spectra give the following eigenvalues of $L$, indexed by the rank of $\chi$:

| character rank | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $L_A$ | 0 | 0 | 128 | 224 |
| $L_B$ | 0 | 0 | 128 | 160 |

For example, for $A$, $r_A=9\cdot49-294=147$, and the eigenvalues of $C_A$ are $147,147,19,-77$; for $B$, $r_B=6\cdot49-168=126$, and those of $C_B$ are $126,126,-2,-34$. Plancherel therefore gives, for **every real** $f$,
$$\mathcal B_A(f)=\frac{128\sum_{\operatorname{rank}\chi=2}\widehat f(\chi)^2+224\sum_{\operatorname{rank}\chi=3}\widehat f(\chi)^2}{512}\ge0,$$
and similarly $\mathcal B_B(f)$ has $160$ instead of $224$. This is stronger than nonnegativity on indicators.

For two cuts $S,T$, polarizing $\mathcal B$ and using $(u_S-u_T)(x)^2=|u_S(x)-u_T(x)|$ gives
$$u_S^TLu_T=\frac{q(S)+q(T)-q(S\triangle T)}2,$$
where $q(S)=\sum_{\{x,y\}}c(x-y)\delta_S(x,y)$. Also, on every unordered pair $\{x,y\}$,
$$\delta_S\delta_T=\frac{\delta_S+\delta_T-\delta_{S\triangle T}}2,$$
so $u_S^TLu_T=\sum_{\{x,y\}}c(x-y)\delta_S(x,y)\delta_T(x,y)$. No laminarity hypothesis is needed.

## 2. Sum the cut indicators before applying the quadratic form

Suppose $d=\sum_ew_e\delta_{S_e}$ for arbitrary cuts and real weights. Choose a side indicator $u_e$ for each cut and set $f=\sum_ew_eu_e$. Then
$$\begin{aligned}
Q(d)
&=\sum_{\{x,y\}}c(x-y)\left(\sum_ew_e\delta_{S_e}(x,y)\right)^2\\
&=\sum_{e,f}w_ew_f\,u_e^TLu_f
=\left(\sum_ew_eu_e\right)^TL\left(\sum_ew_eu_e\right)\\
&=\mathcal B(f)\ge0.
\end{aligned}$$
Thus both $Q_A(d)$ and $Q_B(d)$ are nonnegative for every cut-decomposable ($\ell_1$) semimetric $d$. Every weighted tree metric has such a decomposition using its edge cuts, so the claimed tree bound follows. Laminarity, nonnegative weights, and the two proposed laminar-pair inequalities are unnecessary.

For a tree one can also give $f$ explicitly: root the tree and orient each edge cut towards the descendant subtree. Then $f(x)=\sum_ew_eu_e(x)$ is just the distance from the root to $x$.

# Obstruction

This argument is invalid: `B(u-v)` is not `q(S triangle T)`; one must use `B(abs(u-v))`, whose off-diagonal terms differ. `verify_tree_psd.py` gives an exact counterexample to the claimed equality. See finding f9.
