# The outside-wall theorem (formal proof and finite stress tests)

**Status: PROOF.** The general results below are machine-checked in
`WallTheorem.lean` with Lean 4.35.0 and Mathlib. The file compiles with

```bash
lean WallTheorem.lean
```

No `sorry`, axioms added by this file, or finite-set restriction occurs in the
general theorems. `verify_wall.py` supplies independent exact-integer tests.

## Definitions and conventions

For $S\subseteq\mathbb Z$, `Sidon S` means that whenever
$a,b,c,d\in S$ and $a+b=c+d$, either $(a,b)=(c,d)$ or $(a,b)=(d,c)$.
Thus sums are over **unordered pairs with repetition**, and doubles are
included. Define

$$
\begin{aligned}
W_A(x,y)&\iff \exists a,b\in A,\quad x+y=a+b,\\
C_A(x,y)&\iff \exists a,b\in A,\quad x+a=y+b,\\
L_A(x,y)&\iff \exists a\in A,\quad 2x=y+a,\\
R_A(x,y)&\iff \exists a\in A,\quad 2y=x+a.
\end{aligned}
$$

The existential representation of $W$ retains the responsible marks $a,b$;
`a = b` is allowed.

## 1. General two-mark collision classification

**PROOF (`sidon_joint_iff`).** Let $x,y\notin A$, $x\ne y$, and suppose both
$A\cup\{x\}$ and $A\cup\{y\}$ are Sidon. Then

$$
A\cup\{x,y\}\text{ is Sidon}
\iff \neg W_A(x,y)\land\neg C_A(x,y)
  \land\neg L_A(x,y)\land\neg R_A(x,y).
$$

For sufficiency, consider any nontrivial equality $a+b=c+d$ in the joint set.
If $y$ does not occur among $a,b,c,d$, legality of $A\cup\{x\}$ identifies the
two unordered summand pairs; similarly if $x$ is absent. Hence a nontrivial
collision must contain both new marks. Up to interchanging entries within a
sum and interchanging the two sums, the only possibilities are $W,C,L,R$ with
old witnesses in $A$. Any extra occurrence of $x$ or $y$ either cancels to a
forbidden membership $x\in A$ or $y\in A$, forces $x=y$, or identifies the
original two summand pairs. Conversely, each of $W,C,L,R$ gives two distinct
unordered summand pairs with equal sums. Lean performs the finite orientation
check after proving the required occurrences of $x,y$ separately.

## 2. Outside geometry deletes every non-wall obstruction

Let $0,D\in A\subseteq[0,D]$ (pointwise integer bounds), $x<0$, and $y>D$, with
both one-mark extensions Sidon.

* $C$ is impossible: $x+a=y+b$ implies $a-b=y-x>D$, whereas
  $a,b\in[0,D]$ implies $|a-b|\le D$.
* $L$ is impossible: $2x<0$, while $y+a>D+a\ge D\ge0$.
* $R$ is impossible: $2y>2D$, whereas $x+a<D$.

Consequently the general classification specializes to the wall theorem
(`outside_wall_iff`):

$$
\boxed{\quad A\cup\{x,y\}\text{ is Sidon}\iff\neg W_A(x,y).\quad}
$$

Equivalently, the only possible joint collision is $x+y\in A+A$, with unordered
seed sums and doubles included.

### Boundary precision in the proposed geometric shorthand

The wall theorem itself is correct, but three strict inequalities in the
brief's shorthand need weakening at boundary witnesses:

1. The valid general distance estimate is $|a-b|\le D$, not $|a-b|<D$;
   $a=0,b=D$ gives equality. Since $y-x>D$, the non-strict bound suffices.
2. $2x=y+a$ gives $y=2x-a\le2x$, with equality possible at $a=0$; the direct
   sign contradiction above proves impossibility without the claimed strict
   $y<2x$.
3. $2y=x+a$ gives $x=2y-a\ge2y-D>D$, not necessarily $x>2y-D$ when $a=D$;
   again this already contradicts $x<0$.

These are corrections to the intermediate inequalities, not to the wall
classification.

## 3. Equal distances and the Smith ratio

For the same old witnesses $a,b$,

$$
x+y=a+b\iff a-x=y-b.
$$

Thus `Wall` and `DistanceWall` are equivalent. Put $P=a-x$ and $Q=y-b$.
Outside geometry gives $P>0$ and $Q>0$, so $P+Q\ne0$ and

$$
\frac{P-Q}{P+Q}=0\iff P=Q\iff x+y=a+b.
$$

The nonzero-denominator hypothesis matters: in a field, division by zero is
zero in Lean's convention, so the ratio assertion without that side condition
would not be equivalent to $P=Q$. Here positivity supplies it automatically.
The witnesses $a,b$ remain attached to the equation (`wall_iff_distanceWall`,
`smith_ratio_iff`).

## 4. Dilation, translation, and reflection

For $f(z)=kz+t$ with $k,t\in\mathbb Z$ and $k\ne0$, $f$ is injective and

$$
f(a)+f(b)=f(c)+f(d)\iff a+b=c+d.
$$

Therefore `sidon_affine_image` proves
$\operatorname{Sidon}(f[A])\iff\operatorname{Sidon}(A)$, and
`wall_affine_image_iff` transports the actual wall witnesses.
`outside_wall_iff_affine` combines these to give the wall criterion after any
nonzero integer dilation and translation. If $k>0$, outside positions and the
endpoints transform to $f(x)<t$ and $f(y)>kD+t$; if $k<0$, left and right swap.
No sign restriction is needed for the transported collision criterion.

## 5. What changes for marks inside the interval

The wall-only implication is false in general for interior marks. The general
four-form classification still applies; $C,L,R$ are no longer geometrically
excluded. The following are formal counterexamples, with both individual
extensions proved Sidon in `WallTheorem.lean`:

| Type | Seed $A$ | $(x,y)$ | Responsible collision | $x+y$ absent from $A+A$ |
|---|---|---|---|---|
| $L$ | $\{0,5\}$ | $(1,2)$ | $2\cdot1=2+0$ | $3\notin\{0,5,10\}$ |
| $R$ | $\{0,5\}$ | $(1,3)$ | $2\cdot3=1+5$ | $4\notin\{0,5,10\}$ |
| $C$ | $\{0,1,8\}$ | $(5,6)$ | $5+1=6+0$ | $11\notin\{0,1,2,8,9,16\}$ |

The individual extension sets are respectively
$\{0,1,5\},\{0,2,5\}$; $\{0,1,5\},\{0,3,5\}$; and
$\{0,1,5,8\},\{0,1,6,8\}$, all certified by the lemmas
`sidon_015`, `sidon_025`, `sidon_035`, `sidon_0158`, and `sidon_0168`.
The negative scope is exactly these displayed counterexamples and the general
necessity of all four forms inside; no claim is made that every inside pair is
illegal.

## 6. Independent replayable finite tests

**COMPUTATION, exact integer arithmetic.** Run

```bash
python3 verify_wall.py
```

The script passed with the following COMPLETE scopes:

* all endpoint-normalized Sidon seeds with $1\le D\le12$ and
  $x\in\{-3,-2,-1\}$, $y\in\{D+1,D+2,D+3\}$: 204 seeds, 361 placements passing
  both individual checks; 223 wall-killed and 138 survivors. Direct joint
  Sidon enumeration agreed with the wall criterion in every case. Eighteen
  affine maps per placement also agreed, including negative dilations.
* all $0<x<y<D$ for $2\le D\le9$ with both individual extensions legal:
  158 ordered-by-size inside pairs. The four-form criterion agreed with direct
  enumeration throughout. Non-Sidon incidence counts (types may overlap) were
  wall 68, cross 28, left-double 40, right-double 40.

These tests are finite stress tests only. They do not establish any asymptotic
statement about $h(N)$, any uniform wall-loss bound, or any result about cyclic
Sidon sets.
