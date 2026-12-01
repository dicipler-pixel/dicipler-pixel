# Dilation gaps as modular box problems

## Scope and status

This note concerns **explicit lower-bound certificates**, not maximality and not
an infinite-family theorem. Every finite example is checked separately in the
JSON files. No upper bound for $h(N)$ is claimed anywhere in this work.

## 1. Exact lattice formulation (PROOF)

Let $D\subset\mathbb Z/v\mathbb Z$, $v=q^2+q+1$, $k=q+1$, and let $U$ be a
unit modulo $v$. For each $d\in D$ define
$$T_{U,d}=\{(U(a-d))\bmod v:a\in D\}\subset\{0,\ldots,v-1\}.$$
Translation by $-Ud$ and multiplication by a unit preserve cyclic gaps.
Consequently $UD$ has a cyclic gap of distance at least $G$ if and only if
there are a unit $U$, an anchor $d\in D$, and $N\le v-G+1$ such that
$$T_{U,d}\subset[0,N-1].$$
Indeed, if $t=\max T_{U,d}$, the points $t+1,\ldots,v-1$ are empty and the
forward distance from $Ud+t$ to $Ud$ is $v-t\ge v-N+1$. Conversely, cut
immediately after the right endpoint of an empty run.

Suppose that $s=b-d$ is a unit for some $b\in D$, and set
$$W=s^{-1}(D-d)\pmod v.$$
Then $0,1\in W$. Replacing $U$ by the unit $Us$ changes no gap question.
Discard the zero coordinate and list the remaining elements of $W$ with $1$
first: $(w_0,w_1,\ldots,w_{q-1})$, $w_0=1$; here the omitted zero gives
$|W|-1=q$ coordinates. For integers $z,t_1,\ldots,t_{q-1}$ define
$$r=z w+v(0,t_1,\ldots,t_{q-1}).$$
The set of all such $r$ is the lattice
$$\mathcal L_W=\mathbb Z(w_0,\ldots,w_{q-1})
  +\sum_{i=1}^{q-1}\mathbb Z\,v e_i.$$
It has rank $q$, basis given by those $q$ vectors, and determinant exactly
$v^{q-1}$, because $w_0=1$. A coordinate vector $r\in\mathcal L_W$ has
$r_0=z=U$ as an integer, and $r_i\equiv U w_i\pmod v$ for every $i$.
Therefore
$$r\in[0,N-1]^q,\qquad \gcd(U,v)=1$$
is an exact, independently verifiable certificate of a gap at least
$v-N+1$. The unit condition is essential: without it, multiplication need not
be injective and the Sidon property need not survive.

This proves that an inhomogeneous closest-vector or bounded-enumeration
algorithm can return compact certificates. It does **not** prove that any
particular approximation algorithm must find one.

## 2. Why centred Minkowski pigeonhole gives no super-average gap (PROOF)

Minkowski's convex-body theorem applied to $[-L,L]^q$ requires
$L^q>v^{q-1}$ and gives a lattice vector with $L>v^{1-1/q}$. Its residues
would lie in a centred circular arc of length $2L+1$. For $q\ge5$,
$q^2+q+1<2^q$ (true at $q=5$, then induction), hence
$$v^{1-1/q}>v/2.$$
The certified centred arc is therefore longer than $v$, so this application
is vacuous for every $q\ge5$. Direct evaluation at $q=2,3,4$ gives bounds
below the trivial average-gap bound. Thus a logarithmic result cannot be
obtained by merely citing symmetric Minkowski on this lattice; the
**one-sided** box is essential.

This is an obstruction to that particular argument, not an impossibility
proof for lattice methods.

## 3. Exact finite decision criterion via enumeration (PROOF)

Set $N\ge1$ and $m=\lfloor N/2\rfloor$, with target $(m,\ldots,m)$. Every
integer vector $r\in[0,N-1]^q$ satisfies
$$\sum_i(r_i-m)^2\le q m^2.$$
Thus exhaustive lattice enumeration through squared Euclidean radius $qm^2$
checks every possible box vector. Rejecting nonunits and checking the residue
box gives a finite decision procedure for that normalized anchor and $N$.
Trying all anchors (with a general Hermite-normal-form basis where no unit
difference exists) and binary searching $N$ would decide the exact optimum,
but the enumeration can be exponentially expensive. No complexity theorem is
claimed.

In particular, a *nearest* vector need not lie in the box even when another
lattice vector does. The observed $q=19$, $d=23$, $N=284$ example illustrates
this: the closest point returned had a coordinate $299$ and was outside the
box, while exhaustive enumeration through squared radius $144793$ returned a
sixth, inside-box point with normalized unit $94$. So a failed Babai or CVP
call is not a certificate of absence.

## 4. Determinant thresholds at the logarithmic scale (GUESS / heuristic)

For fixed $d$, treating the $q$ residue coordinates over all $U$ as if they
were independent would predict about
$$v\left(\frac Nv\right)^q$$
units in one box. Its volume relative to $\det\mathcal L_W$ is $N^q/v^{q-1}$.
For $N=v-G$ and $G=o(v)$,
$$\log\left(\frac{N^q}{v^{q-1}}\right)
 =\log v+q\log(1-G/v)
 =\log v-qG/v+O(qG^2/v^2).$$
The threshold one **for a fixed anchor** is therefore
$$G\sim\frac vq\log v\sim 2q\log q.$$

$A_v$, however, maximizes over gap endpoints as well. There are $q+1$ choices
of $d$. Taking a union over these anchored boxes in the same heuristic gives
$$(q+1)N^q/v^{q-1}$$
candidate boxes and the threshold
$$G\sim\frac vq\bigl(\log v+\log(q+1)\bigr)\sim3q\log q.$$
Neither threshold is a rigorous lower or upper bound. In particular, computed
maxima above the fixed-anchor value $2q\log q$ are not a contradiction, and
finite maxima above the anchored threshold $3q\log q$ would not refute the
heuristic. Dependencies between anchors have also been ignored. Independence
has not been proved, so all of this is **only a random lattice-class extreme
value heuristic**, labelled GUESS. It is not evidence against another
unexamined difference-set family.

## 5. Singer witnesses and the Sidon cut (PROOF for each checked certificate)

The Singer sets are constructed as
$$D=\{i\in\mathbb Z/v\mathbb Z:\operatorname{Tr}_{GF(p^3)/GF(p)}
(\beta^i)=0\},$$
for prime $p$, where $\beta=x$ in an explicitly stored primitive-cubic model
and $v=p^2+p+1$. Reducing exponents modulo $v$ is valid because
$\beta^v\in GF(p)^*$ and the trace is $GF(p)$-linear. Multiplying a trace-zero
element by a nonzero base-field scalar preserves trace zero.

If a gap witness has left endpoint $\ell$ and right endpoint $r=Ud$, with
$d=(r-\ell)\bmod v$, then
$$S=\{(Ua-r)\bmod v:a\in D\}\subset[0,v-d]$$
has $k$ marks in $N=v-d+1$ integers. We sort $S$ and check all unordered pair
sums directly for every exhibited certificate. Hence each file independently
certifies the finite statement $h(N)\ge k$. This direct check also avoids an
off-by-one ambiguity caused by calling a gap the number of empty residues
instead of the endpoint distance.

## 6. Conditional asymptotic consequence (PROOF of implication only)

If an infinite sequence of prime powers admits a unit and a gap
$$G\ge c(v/k)\log k$$
with one absolute $c>0$, then $G=cq\log q+O(1)$ and
$$N=v-G+1,\qquad \sqrt N=q+\frac12-\frac c2\log q+o(1).$$
The cut above consequently gives
$$h(N)-\sqrt N\ge q+1-\sqrt N
  =\frac12+\frac c2\log q+o(1).$$
Since $\log N\sim2\log q$, this would imply the lower-construction statement
$h(N)\ge\sqrt N+\Omega(\log N)$ along the obtained $N$. My finite examples do
not establish the needed uniform infinite-family hypothesis. This would be a
**lower-order improvement of the lower construction**, not the prize
$h(N)=\sqrt N+O_\varepsilon(N^\varepsilon)$; no statement here makes progress
on that upper-bound problem.

## 7. Construction bug caught and repaired

Using $\alpha=\beta^{p-1}$ works only when it generates the projective
quotient. If $3\mid(p-1)$, its image has index three in that quotient; the
cardinality check failed at $p=7$ ($9$ rather than $8$ exponents). The code now
uses primitive $\beta$ itself, as described above, and checks the complete
ordered-difference identity before accepting any baseline set.
