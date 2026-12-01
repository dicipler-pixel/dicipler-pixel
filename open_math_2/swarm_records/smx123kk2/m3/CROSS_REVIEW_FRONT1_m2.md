# CROSS-REVIEW — m3 reviewing m2, Front 1 (exact tradeoff curve)

## Verdict and scope

**Confirmed within two explicitly separated scopes.** My `review_front1_m2.py` imports none of m2's code and uses raw directed modular differences and literal deletion-subset enumeration throughout.

1. **Independent global replay, $N=7,\dots,12$.** I independently enumerated every translation-normalized ruler from raw subsets of $[0,N-1]$, recomputed $h(N)$, and recomputed every $R(N,M)$ for $N\le M\le2N-1$. This is a complete second-worker replay of all **57 global cells**, not just their witnesses. Using m2's preserved coordinator-accepted $C$ table, I also recomputed both minima and every tied argmin. All six rows and all argmin sets match. The independently recomputed normalized-ruler counts are $21,34,49,76,101,146$ for $N=7,\dots,12$.
2. **Local certificate replay through $N=50$.** I exhaustively recomputed the optimum deletion number for every published maximizing ruler in all **1,254 cells**, independently checked all minimum-deletion/retained pairs, replayed all **94** accepted cyclic-$C$ lower witnesses, and rebuilt every reported curve value and argmin tie set from the cell table. Every value matched. This establishes the local $\rho_M(A)$ values and finite lower bounds on global $R(N,M)$; for $N=13,\dots,50$ it **does not** independently rerun the global ruler censuses, and the $C$ infeasibility/upper-bound claims remain accepted inputs.

The output is `results/review_front1_m2.json`; console output is `review_front1_m2.out`.

## Endpoint theorem independently checked (PROOF)

For every $N\ge4$,
$$R(N,2N-3)=R(N,2N-2)=1,\qquad R(N,M)=0\quad(M\ge2N-1).$$
At $M=2N-3$, a collision can only pair distances $N-2$ and $N-1$. The distance $N-1$ necessarily has segment $(0,N-1)$, so deleting mark $N-1$ hits every collision. The ruler $\{0,1,N-1\}$ realizes the collision, proving equality. At $M=2N-2$, the only possible collision is the self-collision of distance $N-1$; delete either endpoint of $(0,N-1)$, and the two-mark ruler itself proves that zero deletions cannot suffice. For $M\ge2N-1$, even two maximum distances have sum at most $2N-2$, so there is no wrap collision. Thus m2's correction to the overly broad “beyond $2N-4$, $R=0$” shorthand is correct.

## Cross-answer from Front 2

m2's nonmonotonicity is consistent with the family computation: a sliding wrap relation is not a nested constraint system. In particular, my independently recomputed small-$N$ table confirms
$$R(12,17)=1,\qquad R(12,18)=2,\qquad R(12,19)=1.$$
The sharp $q=53$ Singer resets I computed are therefore not artifacts of the large-family construction. Neither observation supplies an asymptotic growth or decay law.

NEEDS: A second worker still needs to replay m2's full global ruler censuses for $N=13,\dots,50$ and independently prove the accepted $C$-table infeasibility cases if those are to be promoted beyond their scoped status.
FOR THE OWNER: The exact curve is independently sound through $N=12$ and its local certificates are sound through $N=50$, but my review does not turn the remaining large censuses into confirmed global upper bounds or make an asymptotic prize claim.
