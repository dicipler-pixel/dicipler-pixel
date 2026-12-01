# Virtual-pendant routing identity (partial; no proof of the main claim)

Let a full tree have every one of the 16 points on a pendant edge, allowing zero-length pendants. Let `A` index the positive edges of a putative minimum-edge negative representation, normalized by `sum_A w=1`, and put all other edge weights to zero. At an interior minimum on that support,
`(Mw)_e=Q<0` for every active `e`; proper faces are safe by minimality. On inactive coordinates the simplex KKT inequality is `(Mw)_f >= Q`.

For a pair `xy`, let `Z_e(xy)=1` when edge `e` is on its tree path. Then
`(M beta)_e = sum_xy c_xy Z_e(xy) sum_{f on path xy} beta_f`.

Choose `beta=9/20` on every pendant edge and `beta=epsilon>0` on all remaining edges, where `K` is the largest number of nonpendant edges on a pair path and `10 K epsilon <= 1`. Every relevant path has at least two pendants, so its load is at least `9/10`; rank-2 loads are at most `9/10+K epsilon <= 1`. Rank-1 loads are at least `9/10`. If `n_r(e)` counts rank-r pairs cut by `e`, it follows that
`(M beta)_e >= 9(n_1(e)-n_2(e)) >= 0`,
using the already established exhaustive split count `n_1>=n_2`.

Consequently `w^T M beta >= 0`. But also, with S = sum_{f inactive} beta_f ((Mw)_f-Q) >= 0,
`w^T M beta = Q sum_all beta + S`.
Thus every negative critical support would have to satisfy the exact slack inequality

    S >= (-Q) sum_all beta > 0.

This is only a necessary condition, not a contradiction. If beta vanishes on inactive edges, one recovers the already posted active-support Farkas criterion and its sufficient proof. Allowing virtual zero-length pendant multipliers does not close it, because their unknown KKT slack exactly balances the attempted sign argument.

`routing_check.py` directly checks the path inequalities and the coefficient inequality on 20 nontrivial hierarchies.

Command and output:

    python3 routing_check.py
    PASS: 20 hierarchies; path-load bounds and (M beta)_e >= 9(n1-n2) >= 0
    construction: beta(pendant)=9/20, beta(other)=1/(10K), K=max internal path length

No nonnegative lower bound for `Q` on an arbitrary tree and no negative tree were obtained. The remaining problem is unchanged: prove the original bound on residual supports, or control the inactive slack above by a new laminarity-specific inequality. A numerical search is not claimed as a proof.
