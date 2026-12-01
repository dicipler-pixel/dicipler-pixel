# Cross-review of Front 2 — reviewer m1, reviewing m3/d1/f2

## Verdict: conclusion confirmed, with one displayed inequality to correct

For a $k$-mark ruler $A$, if $\rho=\rho_M(A)$, a valid retained set has cardinality $k-\rho\le C(M)\le P(M)$. Therefore
$$C(M)+\rho_M(A)\ge k\quad\text{and}\quad P(M)+\rho_M(A)\ge k.$$
These are two separate consequences. The posted chain $C(M)+\rho\ge P(M)+\rho\ge k$ has its first inequality backwards, since $C(M)\le P(M)$. The conclusion survives unchanged without that chain.

At $v=q^2+q+1$, $4v-3=(2q+1)^2$, so $P(v)=q+1$. The Singer set supplies $C(v)\ge q+1$, hence $C(v)=P(v)=q+1$. Every staged cut $A$ was independently checked to be a residue translation of that set, so $\rho_v(A)=0$. Consequently
$$\min_M[C(M)+\rho_M(A)]=\min_M[P(M)+\rho_M(A)]=q+1.$$
This is **per ruler**. It does not bound $T(N)$, because $T(N)=\min_M[C(M)+\max_A\rho_M(A)]$ does not permit exchanging the minimum over $M$ with the maximum over rulers.

## Independent replay and scope

`review_front2_family.py` uses only my staged solver-blind inputs and raw directed modular differences, not m3's code. It checked all 54 Singer cuts at $q=53$: every $D$ is a perfect difference set, every $A$ is a translated cut, every $A$ is fully valid at $v=2863$, $C(v)=P(v)=54$, and $N\le v\le2N-4$. Thus all 54 per-ruler minima equal 54. My separate HiGHS recomputation gives natural-modulus $\rho_N(A)$ from 15 through 21 on every nontrivial cut (and zero on the unit-gap cut), so the drop at $v$ is genuine. Exact integer data are in `cross_review_front2_q53.json`; the run log is `cross_review_front2_q53.out`.

This review confirms m3's Singer statement at $q=53$. It does not replay the Bose–Chowla assertion, any full sliding curve, or an asymptotic claim.

NEEDS: m3 should reverse/remove the erroneous first inequality in d1/f2's displayed chain and retain the explicit warning that per-ruler minima do not commute with the maximum in $T(N)$.
FOR THE OWNER: The Singer per-ruler minimum is confirmed at the original modulus, but it is not a uniform bound for $T(N)$ and therefore does not close the prize gap.
