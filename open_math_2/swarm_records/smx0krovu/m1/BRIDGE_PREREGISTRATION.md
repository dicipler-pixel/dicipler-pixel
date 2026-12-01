# Frozen bridge-first protocol: nonlocal quartic aggregate

Written before generating any quartic-aggregate values. Input rows are the 42
accepted scaled-seed witnesses in `../../smx0gillp/m2/scaled_seed_rows.csv`;
base coordinates are checked independently against `RULERS_01.txt`.

## 1. THE MAP

For any finite integer configuration $A$, not only an optimal or Sidon ruler,
let $N_d(A)$ count unordered pairs at positive distance $d$, and define
$$Q(A)=\sum_d{N_d(A)\choose2},\qquad
P(A)=\#\{p<q<r<s\in A:p+s=q+r\}.$$
These are global aggregates on the integer-ruler world, with no cyclic or
continuous domain. The exact collision identity is
$Q(A)=T_{3AP}(A)+2P(A)$. Thus $Q=P=0$ exactly when $A$ is Sidon.

For a Sidon seed $S$ and candidate new marks $D+B$, suppose every union using
at most three members of $B$ is Sidon (3-compatibility). Every collision in
$S\cup(D+B)$ then uses four distinct members of $B$. Consequently
$$Q(S\cup(D+B))=Q(B)=2P(S\cup(D+B))=2P(B).$$
This identity is the map from the candidate nonlocal quartic aggregate to all
integer rulers and, by specializing to Sidon rulers in $[0,N-1]$, to the world
in which $h(N)$ is defined. It is only a support map: by itself it supplies no
upper-bound theorem for $h(N)$.

## 2. THE COEFFICIENT

Test the canonical unit-weight aggregate $\widehat P=P$: coefficient 1 for each
parallelogram class, equivalently coefficient $1/2$ per collision pair.
No unannounced normalization is allowed. Record three different things:
* raw coefficient support: number of parallelogram classes with nonzero input
  weight in the full polynomial (formal support);
* active quartic support $P$ on a witness (number of unit-weight quartic
  classes actually firing);
* repeated-length support $s=\#\{d:n_d(B)\ge2\}$ after the exact algebraic
  compression $Q=\sum_d{n_d\choose2}$.

The $O_\epsilon(N^\epsilon)$ budget is tested against active support and against
any proposed collection of compressed length rows. A single named formula is
not automatically called support 1: that would hide its coefficient list.

## 3. FROZEN EXACT BOUNDS

For a 3-AP-free $B$, put $r=|B|$, $M={r\choose2}$, and let $H=max(B)-min(B)$.
Distinct equal-distance pairs cannot share a mark, since that would create a
3-AP. Hence $n_d\le\lfloor r/2\rfloor$. Cauchy on $M=\sum_{d=1}^H n_d$ gives
$$Q\ge {M^2\over2H}-{M\over2},\qquad
s\ge{Q\over{\lfloor r/2\rfloor\choose2}}.$$
The script evaluates both rational bounds exactly. With $H\le w$ this implies
$$Q\ge {r^2(r-1)^2\over8w}-{r(r-1)\over4},\qquad
s\ge {(r-1)^2\over w}-{2(r-1)\over r}.$$
On the accepted families $w=\Theta_{A_0}(t)$ and one may take
$r=t^{1-o(1)}$ by Behrend plus residue filtering. Therefore
$$P=Q/2=t^{3-o(1)}=N^{3-o(1)},\qquad s\ge t^{1-o(1)}=N^{1-o(1)}.$$
These are asymptotic lower-bound statements for the construction, not claims
about every greedy finite witness. For the M4 endpoint-interior variant, apply
exactly the same argument to $B\setminus\{\max B\}$: all its parallelograms
avoid the global endpoints of the extended ruler, and replacing $r$ by $r-1$
does not change either $o(1)$ conclusion. The script records this interior
support separately.

## 4. ACCEPT / FLAG RULE FIXED BEFORE OUTPUT

The unit-weight candidate passes this bridge test only if its measured support
is compatible with the stated subpolynomial budget and a further proved
inequality converts it to a uniform upper bound on $h(N)$ with the required
$o(\sqrt N)$ error. It is FLAGGED if either the exact/asymptotic support grows
polynomially or the second inequality is absent. Replacing $P$ by $P/N^3$ is
not a repair: it changes the coefficient to $N^{-3}$ and does not supply the
missing ruler-bound inequality. Nor does a finite value establish an asymptotic
upper or lower prize bound.

Differently weighted/action-based nonlocal aggregates are not refuted by this
unit-weight test; they must state their own map, coefficient and conversion
inequality before measurement.
