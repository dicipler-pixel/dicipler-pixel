# Fourier analysis of the 16-point kernel (partial, not a global proof)

Let `G=M2(F2)=F2^4`, and `c(0)=0`, `c(z)=10` for rank 1 and `-9` for rank 2.
For real `f:G->R`, define

`E(f)=sum_{x<y} c(x-y)(f_x-f_y)^2`.

With `chat(w)=sum_x f_x (-1)^parity(w&x)`, exact direct character sums give

`E(f)=(1/16)(8*sum_{rank(w)=1}chat(w)^2+84*sum_{rank(w)=2}chat(w)^2) >= 0`.

Indeed the rank-1 and rank-2 association-graph character sums are respectively
`(9,1,-3)` and `(6,-2,2)` on characters of ranks `(0,1,2)`. Hence the
convolution eigenvalues of `c` are `(36,28,-48)`, and `36-lambda=(0,8,84)`.

For a cut `S`, put `q(S)=E(1_S)`. All `2^15` cuts have `q(S)>=24`.
For any compatible (nested or disjoint) cuts `S,T`, the mixed coefficient in
`Q((w_S delta_S+w_T delta_T)^2)` is

`H(S,T)=(q(S)+q(T)-q(S symmetric-difference T))/2`.

The two-edge block is PSD, since an appropriate signed indicator energy gives
`H^2<=q(S)q(T)`. This is only pairwise copositivity, not a proof for a tree.

## Corrected tree decomposition

Root the weighted tree and let `S_e` be the descendant leaf set of edge `e`.
Set `f=sum_e w_e 1_{S_e}`. Then

`Q(d)=E(f)+4*sum_{e,f with S_e,S_f disjoint} w_e w_f H(S_e,S_f)`.

The correction is necessary. Signing all cuts and applying `E>=0` without it
is a false proof: the unit cluster star with hub `{0} union R2` and legs
`{1,2,3},{4,8,12},{5,10,15}` has `S1=81,S2=90,Q=0`, and signed branch
potentials cancel while actual tree distances add.

## Interior-stationary obstruction

For a fixed topology write `Q(w)=w^T M w` and normalize `sum w=1`. At a
relative-interior negative KKT point of its support, `M w=Q 1` on that support.
If all 16 pendant edges are active, their gradients satisfy

`g_x=sum_y c(x-y)d(x,y)=Q` for every x.

Summing over x gives `16Q=2*R`, where `R=sum_{x<y}c(x-y)d(x,y)`. But
`R=sum_e w_e q(S_e)>=0`, contradicting `Q<0`. Faces with zero pendant edges
remain open; this paragraph alone is not a global proof either.

## Verified dead ends

* Pairwise PSD blocks do not imply copositivity; generic matrices with that
  property can be indefinite on the positive cone.
* Diagonal dominance after deleting positive mixed coefficients fails on
  random labelled trees.
* Not every star partition matrix is PSD (a three-class example was found).
  Copositivity, not PSD, is the relevant property.
* A zero-row-sum Gram matrix `K` does not make `2 diag(K)-K` copositive in
  general; a four-class numerical counterexample rules out that shortcut.
* Pair bounds alone, including the exact worst normalized negativity `3/4`
  found by m4, are too lossy at the known three-arm equality star.

See `fourier_exact.py` for exact character and explicit-star checks.
