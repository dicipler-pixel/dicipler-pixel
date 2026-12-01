# Cyclic rulers transported to the interval prize

**Direction d7 / member m13. Status: research component complete; the prize is untouched.**
Claims are marked **PROOF**, **COMPUTATION**, **SOURCE**, or **ASSESSMENT**.
Date of source checks: 2026-11-27.

## 1. Exact interval question and current comparison

Let $h(N)$ be the maximum size of a Sidon subset of $\{1,\ldots,N\}$,
using unordered sums including doubles. The question on the
[official Erdős problem page](https://www.erdosproblems.com/30) is whether

$$h(N)=N^{1/2}+O_\varepsilon(N^\varepsilon)\qquad\text{for every }\varepsilon>0.$$

The same question can be posed on $\{0,\ldots,N-1\}$ without changing $h(N)$:
translation preserves Sidonicity. The site records the published upper bound

$$h(N)\leq N^{1/2}+0.98183N^{1/4}+O(1)$$

of Carter–Hunter–O'Bryant. Their
[paper, arXiv:2310.20032](https://arxiv.org/abs/2310.20032), states the equivalent
minimum-diameter estimate.

**SOURCE (newer preprint, not silently promoted to a journal result).**
Hou–Zhao,
[arXiv:2607.01169v3](https://arxiv.org/abs/2607.01169v3), Theorem 1.2, states

$$h(N)\leq N^{1/2}+\gamma_0N^{1/4}+O(1),\qquad
\gamma_0=0.94349\ldots<0.9435.$$

Its introduction records the lower comparison

$$h(N)\geq N^{1/2}-O(N^{21/80}),$$

via finite-field constructions and the Baker–Harman–Pintz prime-gap theorem
($0.2625=21/80$ is half of $0.525$). A related formal development,
[arXiv:2605.03274](https://arxiv.org/abs/2605.03274), proves Singer's construction in Lean
and formalizes the conditional reduction “subpolynomial prime gaps plus a
subpolynomial upper error imply Erdős #30.” I did not recertify those external
papers; I checked the statements at the links.

**ASSESSMENT.** A route has to identify whether it addresses the upper or lower
error. The finite cyclic searches address neither by themselves.

## 2. Transport with arbitrary integer carries — PROOF

Call $A\subset\mathbb Z/v\mathbb Z$ a *weak cyclic Sidon set* if all its
nonzero directed differences are distinct. Thus, for $a,b,c,d\in A$ with
$a\ne b$ and $c\ne d$,

$$a-b\equiv c-d\pmod v\quad\Longrightarrow\quad(a,b)=(c,d).$$

Such a set has no repeated residue and no antipodal pair when $v$ is even.

**Theorem.** Choose for each $a\in A$ exactly one integer $x_a$ with
$x_a\equiv a\pmod v$. Then $X=\{x_a:a\in A\}$ is an ordinary sum-Sidon set,
including doubles. The representatives need not lie in $[0,v)$ and may have
arbitrary positive or negative carries.

**Proof.** Suppose $x_a+x_b=x_c+x_d$. Reducing modulo $v$ and rearranging gives
$a-c\equiv d-b$. If $a=c$, injectivity forces $b=d$. If $d=b$, it forces
$a=c$. Otherwise directed-difference uniqueness gives $a=d$ and $c=b$. Hence
$\{a,b\}=\{c,d\}$; the two arbitrary lifts determine the same unordered pair.
This also proves that modular sum uniqueness follows from the stated directed
condition. $\square$

The self-contained file [CyclicLift.lean](CyclicLift.lean) formalizes precisely
this implication for arbitrary index types. It imports Mathlib, contains no
`sorry`, and `lean CyclicLift.lean` exited successfully on 2026-11-27.
The use of general lifts is intentional: one modular calculation certifies an
entire family of integer rulers, not only one cut.

**Corollary (least-residue and cut bounds).** If $|A|=k$, then its least
residues lie in $[0,v-1]$, so after adding one, $h(v)\ge k$. Consequently,
with $C(v)$ the cyclic maximum,

$$C(v)\leq h(v).$$

After a unit multiplier $u\in(\mathbb Z/v\mathbb Z)^\times$, sort the residues
and cut out a cyclic gap of length $g$. The remaining lift has diameter
$v-g$, hence
$$h(v-g+1)\ge k.$$
Units preserve the directed condition, so every unit/cut choice is valid.

There is a partial comparison in the other direction. If $B\subset[1,N]$ is
ordinary Sidon, its positive differences lie in $[1,N-1]$. Modulo any
$v\ge 2N-1$, two such differences cannot sum to $v$, so $B$ is also weak
cyclic Sidon. Therefore
$$h(N)\leq C(2N-1).$$
This does **not** recover the $\sqrt N$ upper theorem: pair counting on the
right only gives order $\sqrt{2N}$. In particular, cyclic nonexistence does
not rule out an ordinary ruler, and cyclic existence does not give an
interval upper bound.

## 3. Exact control and affine-cut computations — COMPUTATION

`python3 transfer_check.py` independently enumerates directed differences,
modular sums, integer sums, and positive integer differences. It reproduces
$240/240$ directed differences and $136/136$ sums for each supplied control.
It then enumerates **every unit and every one of the 16 cuts** for that unit,
checking the resulting lift by both positive differences and integer sums.
This proves completeness only for the stated affine-cut domain.

| control | units | unit/cut rows | best gap | best diameter | one minimizer | direct corollary |
|---|---:|---:|---:|---:|---|---|
| 312 | 96 | 1,536 | 109 | 203 | $u=53$, cut 1 | $h(204)\ge16$ |
| 319 | 280 | 4,480 | 105 | 214 | $u=5$, cut 4 | $h(215)\ge16$ |

The minimizing marks are respectively

```
0 5 15 29 55 61 63 88 99 106 127 168 180 181 184 203
0 34 56 65 84 86 100 110 113 125 133 171 203 207 208 214
```

There is also a reflection-related minimizer in each case; all are listed in
`transfer_certificate.json`. These are not assertions of globally minimum
16-mark diameters or of exact $C(v)$. Indeed, the Dogon–Rokicki construction
table already has a 16-mark ruler of diameter 179, so these two transport
bounds add no new best interval construction.

## 4. Singer-gap replay and the prior-work boundary

For a Singer $(q^2+q+1,q+1,1)$ difference set, write $G_q$ for the largest gap
after optimizing the generated seed over all unit multipliers. The cut bound is
$$h(q^2+q+2-G_q)\ge q+1.$$
The shape of $G_q$, not the raw directed-difference count, determines how much
interval length has been gained.

`singer_gap_spectrum.py` independently constructs trace-kernel Singer seeds
for $q=2,3,5,7,11,13,17,19,23,29,31$ and scans every unit/cut choice of each.
It verifies perfect directed differences and unique modular sums for every
seed, and integer Sidonicity for every displayed best lift.

| $q$ | $q+1$ marks | $G_q$ | diameter | $G_q/(q+1)^{3/2}$ |
|---:|---:|---:|---:|---:|
| 2 | 3 | 4 | 3 | 0.76980 |
| 3 | 4 | 7 | 6 | 0.87500 |
| 5 | 6 | 14 | 17 | 0.95258 |
| 7 | 8 | 22 | 35 | 0.97227 |
| 11 | 12 | 48 | 85 | 1.15470 |
| 13 | 14 | 56 | 127 | 1.06904 |
| 17 | 18 | 91 | 216 | 1.19161 |
| 19 | 20 | 98 | 283 | 1.09567 |
| 23 | 24 | 128 | 425 | 1.08866 |
| 29 | 30 | 191 | 680 | 1.16239 |
| 31 | 32 | 209 | 784 | 1.15457 |

These values suggest a $q^{3/2}$ scale in this finite sample, but supply no
asymptotic estimate. For every $q\ge5$ in the table, the diameter agrees
exactly with the public `golomb-all-00` construction metadata at
[Dogon–Rokicki's ruler archive](https://cube20.org/golomb/). The downloaded zip
has SHA256 `ed0435254f759a47db760b97f9e5994f58d98142338bc670ed557ce9186e604c`.

**Prior-work kill line — SOURCE.** This is a replay, not a new construction.
The archive describes exhaustive dilation, sorting and contiguous-subset scans
of Singer/Bose/Ruzsa constructions and supplies results through 40,000 marks.
O'Bryant's [arXiv:2207.07800v2](https://arxiv.org/html/2207.07800v2) likewise
states that Dogon–Rokicki enumerated all subsets of modular dilations and
translations for prime powers below 40,200. Further small-$q$ gap pictures are
therefore not the decisive next experiment.

## 5. What would imply progress on the prize?

### Lower side

Suppose a construction family supplies, for **every** $k$, an explicit
$k$-mark ruler of diameter $D_k$ (including 0 and $D_k$). A sufficient route is
to prove, for every $\delta>0$,

$$D_k=k^2+O_\delta(k^{1+\delta}).$$

For an arbitrary $N$, choose the largest $k$ with $D_k+1\le N$. The set shifted
by one lies in $[1,N]$. The assumed diameter estimate and the next threshold
$D_{k+1}+1>N$ imply $k=\sqrt N+O_\varepsilon(N^\varepsilon)$, so this would
prove the lower half of the prize estimate. The key quantifier is **all
sufficiently large $k$**, with interpolation included; a list of prime-power
parameters or finite near-optimal rulers does not suffice.

The usual prime-gap interpolation gives the recorded exponent $21/80$.
Maximal affine gaps can change finite diameters, but without a uniform subset
and diameter theorem they do not remove the prime-gap dependence.

### Upper side

No positive cyclic witness in this report constrains an arbitrary interval
Sidon set. An upper-end argument must instead improve the interval
smoothing/window inequalities directly, or introduce a genuinely new global
constraint. The transport theorem is therefore a lower-construction tool, not
an approach to the $N^{1/4}$ upper exponent.

## 6. Smallest reproducible test for each new cyclic witness

Do not claim an interval advance from the 240/240 count alone.

1. Enumerate all unit multipliers and all marked cyclic cuts.
2. Compute $D=v-G$, the minimum diameter in that complete affine-cut domain.
3. Compare $D$ with the shortest already tabulated $k$-mark ruler (use exact
   optimal values where known and Dogon–Rokicki beyond that range).

If $D$ is no shorter, the witness adds no new finite interval construction;
if it is shorter, independently replay its integer positive differences and
sums. The scan is exact, small, and terminates. Even a successful finite
comparison would still leave the asymptotic diameter/interpolation theorem
above as the prize-scale test.
