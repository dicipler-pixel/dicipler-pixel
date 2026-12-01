# Target A: the finite moment-identifiability fence

## Plain mathematics: the owner's block method

Let $D_i$ be a $q_i\times q_i$ complex matrix and $B_i$ an $r\times q_i$ complex matrix. Hermitian generators are the intended application but are not needed for the algebra. Put

$$M_i(n)=B_iD_i^nB_i^*,\qquad K_i(t)=B_i e^{-itD_i}B_i^*.$$

For $Q=q_1+q_2$, the exact recovery statement is

$$\boxed{\quad(\forall t\in\mathbb R,\ K_1(t)=K_2(t))
\quad\Longleftrightarrow\quad
(\forall n<Q,\ M_1(n)=M_2(n)).\quad}$$

Form the $(q_1+q_2)$-dimensional hidden system

$$D=\operatorname{diag}(D_1,D_2),\qquad
B=(B_1,-B_2),\qquad C=(B_1,B_2)^*.$$

Block multiplication gives the signed identities

$$BD^nC=M_1(n)-M_2(n),\qquad
Be^{-itD}C=K_1(t)-K_2(t).$$

Cayley–Hamilton writes $D^Q$ in terms of $I,D,\ldots,D^{Q-1}$; multiplying by $D^{j-Q}$ and sandwiching between $B$ and $C$ propagates silence below $Q$ to silence at every order. Equivalently, every coefficient of the Laurent resolvent

$$B(zI-D)^{-1}C=\sum_{j\ge0}z^{-j-1}BD^jC$$

at infinity vanishes once the first $Q$ coefficients vanish. The exponential series then gives

$$Be^{-itD}C=\sum_{j\ge0}\frac{(-it)^j}{j!}BD^jC=0.$$

Conversely, equality of the kernels gives equality of every moment: the zeroth moment is evaluation at $t=0$, and repeated differentiation at $t=0$ supplies all higher moments. Thus $Q$ records determine the whole future, and the converse in fact proves agreement at every natural-number order, not merely below $Q$.

### Sharpness and an endpoint distinction

The paper's example uses **two-dimensional hidden blocks**, not one-dimensional ones: $q_1=q_2=2$, $r=1$, and both observation maps are $B=(1,1)/\sqrt2$. With spectra $(0,2)$ and $(1,1)$,

$$M_i(0)=M_i(1)=1\ \text{for both channels},\qquad
M_1(2)=2,\quad M_2(2)=1,$$

while $K_1(\pi)=1$ and $K_2(\pi)=-1$. Here $Q=4$. This refutes a rule using only the first two moments.

Strictly, that displayed pair does **not itself** refute the stronger three-moment rule $n<Q-1=3$, because its second moments differ. The separate critic certificate closes that endpoint explicitly. Take

$$B_1=(1,1),\quad \operatorname{spec}D_1=(7,-7),$$
$$B_2=(7/5,1/5),\quad \operatorname{spec}D_2=(1,-49).$$

Both have moments $(2,0,98)$ at orders $0,1,2$, but their third moments are $0$ and $-4704$, and their kernels at $\pi/2$ are respectively $0$ and $-48i/25$. Hence no general criterion using only $n<Q-1$ suffices in this two-channel class either. These concrete checks are `[COMPUTATION; PROOF]`; the finite-horizon equivalence is `[PROOF]`.

## Erdős reading: a data-threshold fence

The capacity reformulation under consideration asks, for each $\varepsilon>0$, for a constant $C_\varepsilon$ such that every $\lfloor\sqrt N\rfloor$-mark seed in the construction has capacity at most $C_\varepsilon N^\varepsilon$. Any proposed certificate based on a finite channel observation must state which derivative/moment records enter it. Below the applicable recovery horizon, the algebra above permits different exponential futures with exactly the same records. A valid certificate therefore has to reach the stated order, add an independent anchor, or prove that the remaining ambiguity cannot affect the capacity conclusion.

The counterexamples already found by the programme are readings of this same identifiability gap:

- **sum-reconstruction, m8:** retained sum data do not by themselves reconstruct every continuation;
- **B102, equal normalized loss:** matching normalized-loss records do not recover the maps without an additional anchor;
- **the identical-books pair:** identical present books need not determine different later behavior from the retained books alone.

The matrix theorem supplies the general finite-dimensional fence behind that reading; it does not by itself formalize any one of those application-specific pairs. Nor does it prove or refute the capacity reformulation. It forces a candidate proof to be honest about its data horizon.

The related prize problem is [Erdős Problem #30](https://www.erdosproblems.com/30), whose page states a **$1000 prize**. This fence note claims no new asymptotic bound for that Sidon problem and no solution of the capacity reformulation.
