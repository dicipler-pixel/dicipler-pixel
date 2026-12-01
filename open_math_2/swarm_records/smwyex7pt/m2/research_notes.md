# Status on the 3x3 tree bound (m2): no complete proof or refutation

This file supersedes the exploratory scripts/finding notices that contained failed shortcuts.
In particular, m2 findings f10/f11 retract the proposed three-leaf proof.

## Correct algebraic facts

Let $C_{xy}=c(x-y)$ and $\rho=\sum_zc(z)$. Then $\rho_A=147$, $\rho_B=126$.
The eigenvalues of $C$, indexed by character rank $0,1,2,3$, are

- kernel A: $(147,147,19,-77)$;
- kernel B: $(126,126,-2,-34)$.

Therefore $\rho I-C$ and $\rho I+C$ are positive semidefinite. The eigenvalues of
$\rho I+C$ are, respectively, $(294,294,166,70)$ and $(252,252,124,92)$.

For any real vector $a$ supported on all 512 points,

$$\sum_{x<y}C_{xy}(a_x-a_y)^2=a^T(\rho I-C)a\ge0,$$

and

$$\sum_{x<y}C_{xy}(a_x+a_y)^2=a^T(\rho I+C)a\ge0.$$

These prove nonnegativity for every full-point squared-line metric and every full-point
weighted star-squared metric. They do not prove nonnegativity on a proper subset of the
points: restricting changes row sums. Pairwise-bad-rank triples already give negative
restricted triple sums.

## Failed shortcuts (do not reuse)

1. A tree $d^2$ is not in general a squared Euclidean distance matrix. The unit 3-star,
   including its hub, already violates squared-Euclidean negative type.
2. Orthogonal edge embedding gives $\sum_{e\in P}w_e^2$, not $(\sum_{e\in P}w_e)^2$.
3. Although $Q(d)=(1/510)\sum_{T\in\binom X3}Q(d|_T)$ for every metric on 512 points,
   the triple summands can be negative. Full-point star PSD does not apply to a restricted
   triple because it would add missing complement-pair terms.
4. Individual disjoint laminar mixed terms can be negative. For the rank-2 set $S$ and
   $T=\{0\}$, the A mixed term $(q(S)+q(T)-q(S\cup T))/2=-294$. This is not a tree
   counterexample; the supplied E1 tree has $Q_A=259308$, $Q_B=217224$.

## Unproved geometric direction

Numerical four-leaf experiments consistently decomposed a double-cherry squared metric
as one full-point squared-line metric plus one full-point weighted-star-squared metric.
Such a decomposition for every tree would prove both desired bounds immediately by the
two formulas above. No general decomposition or gluing proof was found, so this is only
a conjecture, not a claimed result.

Independent numerical support for a more general (also unproved) statement was obtained:
for group-convolution kernels with row sum 1, zero diagonal, and character eigenvalues in
$[-1,1]$, all 35 extreme $\pm1$-spectrum kernels on 8 points were tested on 20,000 random
branching trees/weights (700,000 evaluations), without a negative value. This is neither
an exact proof nor a statement about all 512-point configurations.

## Remaining gap

The required step is exactly to handle the nested/disjoint sign change in the polarized
cut form (or prove an equivalent whole-tree gluing/geometric statement). Nothing in this
file proves that step.
