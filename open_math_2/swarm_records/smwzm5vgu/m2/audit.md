# Interval Sidon audit · second pass

27 November 2026 · Prepared for Jeromie Beasley and Open Math

**Result.** The optimal continuous choice of positive scale weights for the endpoint charging rule gives √(2+√3)/2 ≈ 0.965926. The earlier handoff gave 0.998729. This is a sharper bound and a precise stopping point for this particular family; the 0.945 benchmark and the prize exponent are both beyond it.

## What was checked

| Item | Audit action | Outcome |
|---|---|---|
| Previous interval handoff | Executed all four Python blocks from the attached copy | Reproduced the 21,712 six-mark checks, rank-subset and weight tests, fractional tables, and 31 signed-window comparisons. |
| Public GitHub coverage | First pass inventoried 58 public repos returned by the connector and read opening sections of 55 root READMEs | Repository inventory. A README check is separate from inspecting a theorem or rebuilding it. |
| New source work | Two source readers inspected Lean files, recorded blob hashes, named declarations and checked their hypotheses. The file-level entries follow below. | 27 source-file entries representing 25 distinct Git blobs after removing overlap between the two readers. No new Lean compilation or complete repo-history review. |
| Operator-first research master | Retrieved all 13 project pages and 18 card texts linked by its register/index, plus five guides/indexes | File inventory follows. These are project pages and cards. Source kernels or papers mentioned by them have their own evidence status. |
| Diameter inequality | Derived a stronger one-charge endpoint rule, then pooled all consecutive scales. A second mathematician checked the budget proof, asymptotics and optimization. | Equal weights give √15/4. Optimizing the continuum profile gives √(2+√3)/2. No claim of originality or strongest literature bound. |
| Diagnostic transfers | Tested cut cancellation, parity reconstruction, matrix commutator and Gram controls | Explicit scope and controls appear in the source appendices. Distinguishing ends, signs or rulers alone gives no uniform diameter estimate. |
| Still open | Complete contents of every publication and version, builds of the listed Lean sources, uniform sub-quarter-power estimate, lower-side prize estimate | Keep open. The source register states that its publication census is incomplete. |

## Consecutive scales give a stronger bound

For an integer Sidon ruler with k ordered marks a₁<…<aₖ let D=aₖ−a₁. The positive distances between distinct marks are all distinct. Set T(n)=n(n+1)/2 for n≥0. At scale t select every pair of index gap at most t. There are Mₜ=tk−T(t) such pairs. Let Sₜ be the sum of their lengths. The two nonnegative losses and their sum are

    Pₜ = Sₜ−T(Mₜ),    Eₜ = T(t)D−Sₜ,    Qₜ = Pₜ+Eₜ.

The earlier two-scale handoff yielded the interval coefficient 16507/16528, about 0.99873. The concentric two-scale refinement in the appendix gives about 0.97832. Pooling every scale from 1 to U gives √15/4 ≈ 0.96825. The 2026 Carter–O'Bryant–Tao preprint gives a stronger explicit 0.945 coefficient and additive constant 0.447. Erdős 30 still asks for h(N)=√N+Oε(N^ε) for every ε>0. Sources: https://arxiv.org/abs/2610.36207 and https://www.erdosproblems.com/30 .

### Finite inequality

Assume 2U≤k. At either end look at the m-th mark from that end, 2≤m≤U. At scale t there are (m−t−1)₊ eligible pairs joining that mark to an earlier mark from the same end. Each such distance d was omitted at scale t. All omitted distances d≤Mₜ displace distinct occupied slots to lengths at least Mₜ+1. Hence Pₜ can pay (Mₜ+1−d)₊ once for each omitted d.

Let Lₘ be the combined diameters of the first and last m marks. Counting crossings of each consecutive gap gives Eᵤ=Σₘ₌₂ᵘ (u−m+1)Lₘ. Pooling u≤U makes T(U−m+1) copies of Lₘ available at this frontier. One copy covers the lengths of a chosen pair on each end. Together with the omitted-slot payments this yields at least 2(Mₜ+1) per paired choice. The halves are disjoint; within any one Pₜ, an edge belongs to exactly one frontier, and distinct edges have distinct lengths. Charging the same edge at two different t uses two separately included Pₜ budgets.

At m allocate the available copies of Lₘ to eligible t in descending order until supply or budget runs out. Larger t have larger Mₜ. Denote the resulting counts by nₘₜ. This proves

    Σₜ₌₁ᵁ [T(t)D−T(Mₜ)] ≥ 2 Σₘ,ₜ (Mₜ+1)nₘₜ.

The verifier below uses two independent expressions for the right side. As examples the finite inequality alone gives D≥57,909 at k=256,U=24 and D≥16,274,370 at k=4096,U=99.

### Taking the limit with the rounding error included

On one end, the number of choices at m credited to indices t≥i is the smaller of T((m−i−1)₊) and T(U−m+1). This follows by summing the available pairs over those indices. The increment in reward Mᵢ+1 over the preceding reward is k−i for i>1 and k for i=1. Rescale x=m/U and s=i/U. Dividing these triangular counts by U² gives (x−s)₊²/2 and (1−x)²/2 with uniform error O(1/U). Their minimum has integral over x∈[0,1] equal to (1−s)³/24; the two parabolas cross at x=(1+s)/2. Integrating over s gives 1/96. The integrands are Lipschitz on the unit square. The right side of the finite inequality therefore equals kU⁴/48 + O(kU³+U⁵), including both ends.

Write A=ΣT(t)=U³/6+O(U²). Direct expansion gives Σ[T(t)k²−T(Mₜ)] = k²U²/4+kU⁴/8+O(k²U+kU³+U⁵). The finite inequality now bounds A(k²−D) from above by that expression minus the pooled reward. With U=floor(β√k), division gives

    D ≥ k² − [3/(2β)+5β/8] k^(3/2) − O(k).

At β=√(12/5) the bracket is √15/2. Inversion, using D≤N−1 for a ruler on N sites, yields h(N)≤√N+(√15/4)N^(1/4)+O(1). This derivation shows where the exponent persists: both the endpoint allowance and the missing-distance allowance are still combined at the k^(3/2) diameter scale. The following section optimizes the distribution of scale weights within this charging rule.

# Optimal positive scale weights for the pooled endpoint inequality

Scope. The bound below optimizes the continuous coefficient obtained by the specified pooled charges on nested end blocks. No barrier for other Sidon inequalities follows. All sums and limits concern the interval problem.

## Finite charge inequality

Let A have k ordered marks and diameter D. Define T(t)=t(t+1)/2, M_t=tk−T(t). Let S_t be the sum of the distances with index gap ≤t, P_t=S_t−T(M_t), E_t=T(t)D−S_t, and Q_t=P_t+E_t. For each m put L_m=(a_m−a_1)+(a_k−a_{k−m+1}); E_t=Σ_m(t−m+1)_+ L_m, summing m≥2. Choose weights w_t≥0 supported on 1≤t≤U≤k/2.

For every m=2,…,U and t<m−1, m−t−1 distances ending at prefix mark m have index gap >t. The corresponding suffix group has the same size. Each group pair charged uses at most L_m in total length and contributes 2(M_t+1) minus its length to the lower bound on P_t. This follows because every unused distance d≤M_t can be matched to a distinct selected length at least M_t+1, and charges for d>M_t are nonpositive. All distances used within one scale are distinct. With fractional coefficients each within w_t times its unit charge, the finite conclusion is

    Σ_t w_t Q_t ≥ 2 Σ_m Σ_t (M_t+1)n_mt,

where 0≤n_mt≤w_t(m−t−1)_+ and Σ_t n_mt≤Σ_t w_t(t−m+1)_+. Fractional n means taking points in the convex hull of equally sized subsets on each side or choosing every eligible pair with the same fractional coefficient. Greedy selection from highest index t down optimizes this right-hand side since M_t increases in t.

## Scaling functional

Let ν be a compactly supported nonnegative distribution of scale parameters s; normalize its mass to one. Let S_j=∫s^j dν(s). For a threshold y, define f_y(x)=∫_{s≥y}(x−s)_+dν(s) and g(x)=∫(s−x)_+dν(s). The continuous greedy reward is F=∫_y∫_x min(f_y(x),g(x)) dx dy. After common dilation by ℓ>0 the coefficient on N^(1/4) is [ℓ(S₃−4F)+S₁/ℓ]/(2S₂). Thus its optimum squared is C²=S₁(S₃−4F)/S₂².

To see the normalization, bin s into intervals of width 1/U on [0,1]; choose w_t=Uν(((t−1)/U,t/U]) and U≈ℓ√k. The triangle terms in both discrete supply and capacity across m,i are U² times f or g plus O(U), uniformly for bounded densities, by the Lipschitz distance kernel and binning. At bin boundary y=(i−1)/U use the corresponding tail, absorbing endpoint changes into O(U) for bounded densities. The increment M_i−M_{i−1}=k−i replaces the reward by k with error O(U) per layer. The continuum integral substitution in the double sum has O(1/U) relative-scale error for bounded density: f and g are Lipschitz on the unit square. The total contribution of all errors is O(kU³+U⁵). For fixed ℓ and U≈√k this is O(k^(5/2)); the diameter coefficient Σw_t T(t) has size Θ(U³), giving O(k) error in diameter, or O(1) after inversion. Finite atomic distributions can instead be scaled at fixed atom count before passing to limits.

## Evaluate and optimize

For each tail y of positive mass H(y)=ν([y,∞)), set μ_y=∫_{s≥y}s dν/H(y). It lies above y. The two functions cross at x=μ_y since for x≥y, g(x)−f_y(x)=H(y)(μ_y−x). Integrate the supply until μ_y and the capacity thereafter. The reward for this threshold is exactly half its unnormalized tail variance, ∫min(f_y,g)dx=(1/2)∫_{s≥y}(s−μ_y)² dν(s).

Put I(y)=∫_y^∞ H(z)dz and m(y)=I(y)/H(y) where H>0. Then μ_y=y+m(y). Tonelli's formula gives 2F=S₃−∫(y+m)² H and ∫ y I(y)dy=½∫y²H(y)dy, ∫y²H=S₃/3. Consequently

    S₃−4F = ∫ (y²+2m(y)²)H(y)dy.

With Y of density H/S₁, we have E[m(Y)]=E[Y] and E[Ym(Y)]=E[Y²]/2. Divide Y and m by E[Y] and let v be the resulting variance of Y. Cauchy–Schwarz for the covariance gives Var(m)≥(v−1)²/(4v). Hence

    C² = (E[Y²]+2E[m²])/4 ≥ (2+3v/2+1/(2v))/4 ≥ (2+√3)/4.

Here the middle expression uses normalized variables. For H(y)=(1−y)_+^p with p=√3, m=(1−y)/(p+1) on its support, and Var(Y)/E[Y]²=(p+1)/(p+3)=1/√3. Both inequalities are therefore equalities. The optimal common dilation on the unit support is √(2+√3). This proves that the sharp coefficient of this particular continuum inequality is

    C = √(2+√3)/2 ≈ 0.965925826.

It neither reaches the published 0.945 coefficient nor improves the quarter-power exponent. It does improve the uniform consecutive-scale profile (C²=15/16) and yields an exclusion criterion for reweighting these charges alone. For p=2 the scale density 2(1−s) is linear, the discrete bin weights are rational, and C²=14/15. For p=7/4 one gets 195/209; for p=26/15 one gets 2716/2911. These numbers follow directly from substituting v=(p+1)/(p+3).

### Uniform expansion at small ranks

To eliminate a division by t at the origin, expand the triangular numbers before summation. The exact identity is

    2Q_t = 2T(t)(D−k²) + tk² + 2tkT(t) − T(t)² − tk + T(t).

For the bounded-density bin weights, Σ_t w_t t^j=U^(j+1) S_j+O(U^j) for j=1,2,3. It follows that 2Σw_t Q_t = (Σ2w_t T(t))(D−k²) + k² U² S₁ + k U⁴ S₃ + O(k²U + kU³+U⁵); the diameter multiplier is U³ S₂+O(U²). The doubled finite lower bound is 4kU⁴F+O(kU³+U⁵). Consequently, taking U=⌊ℓ√k⌋ gives D≥k²−[(ℓ(S₃−4F)+S₁/ℓ)/S₂] k^(3/2)−O(k), uniformly for the chosen fixed bounded density and fixed positive dilation. This proof of attainability applies in particular to p=√3 and p=2. The variational lower bound on C is purely integral, and holds for any nonnegative compactly supported ν with S₁>0.


### Exact replay of the finite inequality

Python 3 standard library. The examples are lower bounds produced by the certificate; constructing a ruler of that diameter is a separate problem.

```python
from fractions import Fraction
from itertools import combinations
from math import isqrt
def T(n): return n*(n+1)//2
def pooled(k,U):
    # Finite lower bound on the total slack, computed with no ruler coordinates.
    score=0
    for m in range(2,U+1):
        budget=T(U-m+1)
        for t in range(m-2,0,-1):
            count=min(budget,m-t-1)
            score+=count*(k*t-T(t)+1)
            budget-=count
    return 2*score
def closed(k,U):
    return 2*sum((k-i+(i==1))*min(T(max(m-i-1,0)),T(U-m+1))
                 for m in range(2,U+1) for i in range(1,m-1))
def check(a,U):
    k=len(a); D=a[-1]-a[0]
    assert 2*U<=k and len({y-x for x,y in combinations(a,2)})==T(k-1)
    lhs=sum(T(t)*D-T(k*t-T(t)) for t in range(1,U+1))
    assert lhs>=pooled(k,U)==closed(k,U)
for k in range(6,36):
    a=[2*k*k*i+i*i for i in range(k)]
    for U in range(3,k//2+1):check(a,U)
a=[0,18,22,41,57,72,81,89,115,118,125,167,180,194,200,205]
for U in range(3,9):check(a,U)
for k in (256,4096,10000):
    U=isqrt(12*k//5); rhs=pooled(k,U)
    d=Fraction(rhs+sum(T(k*t-T(t)) for t in range(1,U+1)),sum(map(T,range(1,U+1))))
    print(k,U,(d.numerator+d.denominator-1)//d.denominator)
assert Fraction(3,2)*Fraction(5,8)==Fraction(15,16)
```
## Independent audit of the concentric inequality

Let 1≤t, t+2≤u≤floor(k/2), M_t=tk−t(t+1)/2, and L_t be the distinct positive lengths of spans with index gap at most t. Define P_t=Σ_{d∈L_t}d−T(M_t) and E_u=T(u)D−Σ_{d∈L_u}d, where T(x)=x(x+1)/2. Normalize the first mark to zero. E_u is exactly Σ_{s=2}^u(u−s+1)(a_s−a_1+a_k−a_{k+1−s}). This follows by telescoping each index gap h and summing over h≤u.

For each s=t+2,…,u, take z_s=min(s−t−1,u−s+1) spans ending at a_s and starting at a_1,…,a_z. Take their reflections in *index order* on the right. The spans have rank greater than t. No span index pair is counted twice because the two endpoint regions are disjoint; Sidonicity makes all the resulting lengths distinct. Each selected length on the left is at most a_s−a_1 and the right behaves likewise, so their sum is bounded above by E_u. If d is a missing label for L_t, it contributes (M_t+1−d)_+ to a lower bound for P_t: sort all lengths in L_t and use the bijection between missing labels in [1,M_t] and excess lengths above M_t. Each paired excess length is at least M_t+1. Thus the distinct selected labels receive complementary charges from E_u and P_t totalling at least M_t+1 apiece. Since Σ z_s=floor((u−t)²/4), the proposed inequality follows. The range u≤floor(k/2) is sufficient and handles both parities.

**Coefficient.** Write t∼a√k, u∼b√k, r=b/a>1, and D=k²−c k^(3/2). The elementary upper bound P_t+E_u≤T(t)D−T(M_t)+T(u)D−T(M_u), together with the preceding lower bound, yields

    c ≤ [a+a³+b+b³−a(b−a)²]/(a²+b²) + o(1).

Rounding fixed positive optimal scales produces O(k) errors in the resulting diameter bound. Equivalently one can solve the finite inequality directly for D first, eliminating the need to assume a bounded c. Minimize over a>0, using AM–GM on the 1/a and a terms. The squared cardinality coefficient after inversion is 1−((r−1)/(1+r²))². The maximum of (r−1)/(1+r²) for r>1 occurs at r=1+√2. The resulting bound is sqrt(1+2√2)/2 ≈ 0.978318. This improves the coefficient 1 in the chosen starting argument and remains above the published 0.945 estimate. The scope is this particular two-scale use of the inequalities.

**Unequal weights.** Even optimizing P_t+wE_u with a fixed w>0 gives the same infimum for this charging argument. At frontier s assign weight at most 1 to each left eligible span and take total weight min(s−t−1,w(u−s+1)). Mirror in index order on the right. Integer parity disappears in the leading term: the sum of these weights on one side is [w/(2(1+w))](u−t)²+O(u−t) by summing the two linear sides. The normalized bound on c is obtained from P_t+wE_u≤[T(t)D−T(M_t)]+w[T(u)D−T(M_u)]. After minimizing over a its squared cardinality coefficient is

    C²=(1+wr)[1+wr³−(2w/(1+w))(r−1)²]/(1+wr²)².

The gain 1−C²=w(r−1)²(rw−r+2)/[(w+1)(r²w+1)²]. Its positive maximum is in the interior: for r→∞ positivity implies w≥1−2/r and the gain is O(1/r) uniformly there; for bounded r the boundaries w→0 and w→∞ give zero uniformly, as does r→1 on bounded positive w. The exact differentiation and elimination below leave only w=1,r=1+√2 in the interior. This scope permits independent constant-scale weights; it proves no barrier for other packings, many scales, or additional structural information.

```python
import sympy as s
r, w = s.symbols("r w")
gain = w*(r-1)**2*(r*w-r+2)/((w+1)*(r*r*w+1)**2)
def num(var):
    return s.together(s.diff(gain,var)).as_numer_denom()[0]
f = s.cancel(num(w)/(r-1)**2)
g = s.cancel(num(r)/(w*(r-1)))
assert s.factor(s.resultant(f,g,r) - 4*w**2*(w-1)**2*(w+1)**8) == 0
assert s.factor(s.resultant(f,g,w) + 4*r**3*(r-1)**8*(r**2-2*r-1)) == 0
```

**Adversarial numerical replay.** The dense-ruler replay below creates 468 ruler instances by three unit multipliers and every marked cut on Ruzsa modular controls, checks their Sidonicity from scratch, then tests every allowed (t,u). Counts of scale checks for sizes 6,10,12,16,18,22,30,42 respectively were 18,180,360,1,008,1,512,2,970,8,190,23,940. Across all 38,178 checks the pair selection was injective, the endpoint cost covered the selected lengths, and the packing loss covered their complementary missing-label costs. The existing diameter-205 interval ruler gave 21 further successful checks. These counts allow repeated or equivalent cut representatives.
## Operator-first index coverage

Each entry below was retrieved in full. A project page is a guide to a publication, not a manuscript audit. The 18 cards are those linked by this repository index, distinct from the 207-card continuous atlas edition. A blob fingerprint identifies the exact bytes checked.

| File | Blob SHA | Heading |
|---|---|---|
| [catalog/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/catalog/README.md) | `2142afc18060941f4e8729b171835de471e8f931` | Master paper register |
| [atlas/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/README.md) | `5647dece08fae9b54ca5572dd9c14c717a5a012e` | Reusable results and tools Atlas |
| [MASTER_STATUS.md](https://github.com/dicipler-pixel/operator-first/blob/main/MASTER_STATUS.md) | `6febd53fce2f697e236654a6caf7dc34b076cb88` | Current project master — 10 September 2026 |
| [DIRECT_DEPOSIT/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/DIRECT_DEPOSIT/README.md) | `ca8d97845eead870a2d98d517c1fdc8d0e4d4f68` | DIRECT DEPOSIT — Lean-Certified Results Hub |
| [tools/compound-eye/START_HERE.md](https://github.com/dicipler-pixel/operator-first/blob/main/tools/compound-eye/START_HERE.md) | `72465668484e4c1cd529c345d574057ba50bb577` | Compound Eye Universal 3.2 — synchronized master release |
| [papers/light/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/light/README.md) | `9856f78fd0c35be52a18eb0062902b27a899ca37` | Light Keeps the Ledger |
| [papers/offset/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/offset/README.md) | `de996274c9d8a027919dd77a46101a099ebf7dda` | The Offset Belongs to the Boundary |
| [papers/gravity/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/gravity/README.md) | `c1ea959b373dea6480875c7d8d0553be8686005b` | Gravity / finite projector overlap |
| [papers/arithmetic-kakeya/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/arithmetic-kakeya/README.md) | `84d2b3bc1bcc60e2f7b9f37f4328d4bd44e345dc` | Arithmetic Kakeya |
| [papers/earth-moon/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/earth-moon/README.md) | `db141ecaf76c931e63d5d526ee3fa59c9c6f5b1b` | Earth–Moon / biplanarity obstructions |
| [papers/cmf-transport/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/cmf-transport/README.md) | `f8d51c2370983690cb4b5eff5ee4b35646c303d0` | CMF calibration / What Transport Keeps |
| [papers/upg/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/upg/README.md) | `194623c4f11e58d902624fcbd0c9f59c62f00a4e` | Universal Projector Geometry from Electrical Measurements |
| [papers/three-body/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/three-body/README.md) | `6de56d80df9dcc674124c574d41eea5e01a194b9` | The Three-Body Problem, Operator-First |
| [papers/matter/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/matter/README.md) | `fb5d5070db60dfaab5e1b634ab7845210c54ef87` | Matter at a Scale |
| [papers/peeling-cascade/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/peeling-cascade/README.md) | `dcafe94703ec4d131eddbd72b666236e93ccef79` | Peeling Cascades and What They Leave Behind |
| [papers/compound-eye/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/compound-eye/README.md) | `e05c3900bfd82c23a022d4cc9d8d10377f3a5db2` | Compound Eye Universal |
| [papers/diophantine-eye/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/diophantine-eye/README.md) | `65678d7048d9743ccdf8e14e1b9c4e8c75faa985` | Diophantine evolution: persistent sections and integer gates |
| [papers/horizon-comparison/README.md](https://github.com/dicipler-pixel/operator-first/blob/main/papers/horizon-comparison/README.md) | `3c39a1f9ed328d1967602f5ef724e34e0f2053fc` | Sun, black-hole and boundary comparison |
| [atlas/ALG-WEIGHTED-KERNEL.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/ALG-WEIGHTED-KERNEL.md) | `4ee36b26263bf2343069c4950686b5c4c917fe1b` | Positive weighted-Gram kernel |
| [atlas/ALG-FORCING-DUAL.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/ALG-FORCING-DUAL.md) | `dc9e90b87a4181bf9ae338af066e6aa13efc095d` | Forcing and a linear dual obstruction |
| [atlas/ALG-BOUNDARY-DEGREE.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/ALG-BOUNDARY-DEGREE.md) | `ae387262c9bb5434bfe56bbafb5b83b3cf87b351` | Laurent determinant column budgets |
| [atlas/GEO-OVERLAP.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/GEO-OVERLAP.md) | `57328ecd532a036095c78bd3f7d7ce976e2566cc` | Finite projector overlap and differentiability |
| [atlas/GRAPH-SUBGRAPH-CAPACITY.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/GRAPH-SUBGRAPH-CAPACITY.md) | `156d8d8dc280dcd91cf5c1f9ee196d7b53e56ddf` | Two-layer subgraph capacity obstruction |
| [atlas/OPT-TWO-FREQUENCY.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/OPT-TWO-FREQUENCY.md) | `24195e4e4dbaedfecf0062f97e9c3d51ce6c4902` | Two-frequency silent-subspace test |
| [atlas/OBS-PROBE-SPAN.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/OBS-PROBE-SPAN.md) | `bff882e1285341bd548a6dcbd6464cade4f20720` | Probe reconstruction or an invisible perturbation |
| [atlas/UPG-FEEDBACK.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/UPG-FEEDBACK.md) | `f85682f8176b0f07860c0af1c04d7091b04d274d` | Hermitian redistribution and elimination memory |
| [atlas/UPG-GLUING-SIGN.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/UPG-GLUING-SIGN.md) | `b04fc728893f78efc72f4e7c16a47cad25c7fad9` | Sign-correct positive-block gluing |
| [atlas/UPG-GAP-RANK.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/UPG-GAP-RANK.md) | `dc4f741f438dec887934fb5b3c29c35dfedd3ea1` | Projector susceptibility and the separating gap |
| [atlas/UPG-CURRENCY-GUARDS.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/UPG-CURRENCY-GUARDS.md) | `12baf5aee62c49a1c06d5524de4cd7dfb22dddbb` | Winding, signature and eta remain distinct |
| [atlas/CASCADE-FOUR-RECORDS.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/CASCADE-FOUR-RECORDS.md) | `457748d0fe3a45032287e730fa248210cf6f22d3` | Four records of a reduction |
| [atlas/DIO-SECTION-INTEGRAL.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/DIO-SECTION-INTEGRAL.md) | `3ab012cc846e2470c59ecc2d11bfbaef7bbae1aa` | Persistent rational section with finite integer image |
| [atlas/DIO-TRACE-BOUNDARY.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/DIO-TRACE-BOUNDARY.md) | `7585d16af6b6d76abf06728c25da182c61ae022b` | Finite-field transfer with the omitted domain point |
| [atlas/DIO-SEARCH-LIMITS.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/DIO-SEARCH-LIMITS.md) | `b70f8f326313e1b8b579ea70190b66377bd3d501` | Candidate evolution without false rank certificates |
| [atlas/HORIZON-METRIC-WALL.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/HORIZON-METRIC-WALL.md) | `f263f249925a5797caa28d05b7ba727f8822bdd9` | Declared metric and finite wall path |
| [atlas/OBS-INTERIOR-AMBIGUITY.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/OBS-INTERIOR-AMBIGUITY.md) | `e5956a957fd501bc02fbbdd62c398573715e7439` | Different interiors with identical exterior response |
| [atlas/DISPLAY-EYE-MIXER.md](https://github.com/dicipler-pixel/operator-first/blob/main/atlas/DISPLAY-EYE-MIXER.md) | `7bd24daf5606ed339392de209103a2f14d8a2a14` | Reproducible composition of chosen eye traces |
# Second GitHub pass · actual source files and scope

Inspected default-branch contents with GitHub, not just README descriptions. Links point to default branches. The SHA beside each path is the Git **file blob** fingerprint returned with the bytes. No Lean compilation was executed in this pass. The Sidon application below has its own independent mathematical argument and Python replay.

- [arithmetic-kakeya-finite-bridges/OperatorFirst/KakeyaCut.lean](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/OperatorFirst/KakeyaCut.lean) · blob `d5b265a2b93baeb4c661fc87f0821898bccbab7a`. Column restriction cancels internal edges and preserves entering labels. Specializes directly to prefix incidence.
- [arithmetic-kakeya-finite-bridges/OperatorFirst/KakeyaCutCompletion.lean](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/OperatorFirst/KakeyaCutCompletion.lean) · blob `b7907756a13750752ece1a8b445ac924f79e0baa`. Completion by a supported integer forcing rule implies two surviving independent labels on each initially unknown cut. No such forcing rule for Sidon extension was established.
- [arithmetic-kakeya-finite-bridges/OperatorFirst/KakeyaDenominators.lean](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/OperatorFirst/KakeyaDenominators.lean) · blob `ad46c07b20d43f819e14c2c44572a551a1fd332a`. Rational row combinations with zero pattern and nonzero target are equivalent to integer combinations after a common positive rescaling. Does not enforce unit coefficient, nonnegative weights, or binary marks.
- [arithmetic-kakeya-finite-bridges/OperatorFirst/KakeyaCutAssumptionControl.lean](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/OperatorFirst/KakeyaCutAssumptionControl.lean) · blob `163205e3f8218faf91d81c4fccfe882c8e1d4254`. The forbidden label (1,−1) forces a single site while keeping rank one. Transfer of the completion screen requires admissibility.
- [arithmetic-kakeya-finite-bridges/OperatorFirst/RestrictionBridge.lean](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/OperatorFirst/RestrictionBridge.lean) · blob `8ee1bf203fe695bc01675b55c99942942debccf8`. Antisymmetric internal exchanges sum to zero; restricted covers give a two-layer budget under separate layer bounds. Prefix Sidon flux realizes its restriction identity directly.
- [arithmetic-kakeya-finite-bridges/OperatorFirst/KakeyaForcingLinear.lean](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/OperatorFirst/KakeyaForcingLinear.lean) · blob `e98d818c6506e2b558d7696d1a1372f146e1ac73`. CanForce(A,b) iff ker A is not contained in ker b, with dual obstruction. Compare finite linear ledgers by row-space membership before asking whether the integer feasible locus agrees.
- [price-of-a-direction-lean/PriceOfDirection/Basic.lean](https://github.com/dicipler-pixel/price-of-a-direction-lean/blob/main/PriceOfDirection/Basic.lean) · blob `cf37b715959f7b18fdf5d79b93c27a157d13431c`. For unit vectors u,v, projector overlap equals (u·v)² and half their squared Frobenius distance equals 1−(u·v)². A two-channel determinant can test dependence of measured features; no count bound follows without normalization and a quantitative separation hypothesis.
- [companion-matrix-lean/CompanionMatrix/LemmaA.lean](https://github.com/dicipler-pixel/companion-matrix-lean/blob/main/CompanionMatrix/LemmaA.lean) · blob `fe3631e2603db0b162350526e607052381559b22`. The squared self-commutator is twice Φ and nonnegative for every real square matrix. Exact integral Sidon incidence specialization is tested below.
- [companion-matrix-lean/CompanionMatrix/Dominance.lean](https://github.com/dicipler-pixel/companion-matrix-lean/blob/main/CompanionMatrix/Dominance.lean) · blob `ef4596381f8f681b9f4bd98058782cc0cdc7f5fb`. Convergence of maximizing right singular lines follows under rank-one approximation with a vanishing relative error. No such approximation follows from distinct differences.
- [iqgt-grassmannian-lean/IqgtGrassmannian/Core.lean](https://github.com/dicipler-pixel/iqgt-grassmannian-lean/blob/main/IqgtGrassmannian/Core.lean) · blob `844ed61c72097216bb5e6de94f5270b826c6332e`. Noncommutative-ring identities for idempotents and their tangents. A general finite Sidon incidence matrix is not an idempotent; projector formulas require a real constructed projection.
- [matter-at-a-scale-lean/MatterAtAScale/Basic.lean](https://github.com/dicipler-pixel/matter-at-a-scale-lean/blob/main/MatterAtAScale/Basic.lean) · blob `6bf5caf0e780be685f1cc545af99c044b38e4470`. Explicit closure identities track which quantities remain invariant under fixed-unit scaling; finite spectral eigenspaces under affine changes are audited separately. Interval padding must scale with dilation to compare like observations. This is a comparison convention, not an analytic improvement.
- [spectral-stability-lean/SpectralStability/Coupling.lean](https://github.com/dicipler-pixel/spectral-stability-lean/blob/main/SpectralStability/Coupling.lean) · blob `ec7e2606bd18566772bfe3ed70cfbdd0aa646f4d`. The anticommutator of symmetric 2×2 M and the fixed J detects only trace, whereas their commutator kills the isotropic part. For Sidon rank profiles use the contrast as a falsification test for compressed observables; no universal spectral wall follows.
- [elemental-peeling-lean/LoopWall/TwoFace.lean](https://github.com/dicipler-pixel/elemental-peeling-lean/blob/main/LoopWall/TwoFace.lean) · blob `c0a46e5f080b768727516b68e977294eb63b7988`. Two rational closing tests coincide at a particular cutoff because (1−x)(1−y)−xy=1−x−y. A tested alternate cutoff separates them. Require an explicit algebraic equivalence before changing Sidon cutoff convention.
- [offset-lean/OffsetLean/Headline.lean](https://github.com/dicipler-pixel/offset-lean/blob/main/OffsetLean/Headline.lean) · blob `9506f8deb4d9d31594e386b49fbb07b7c18e4810`. Endpoint offset, transfer-domain, and finite covariance theorems; includes bounded convergence without monotonicity. Identifies conditions to check before citing an endpoint average as a global monotone constraint.
- [upg-lean/UPGDiracRefraction.lean](https://github.com/dicipler-pixel/upg-lean/blob/main/UPGDiracRefraction.lean) · blob `81637b30f8dcfa98382b9c74f62a34cc32b2640a`. Interface refraction theorem uses continuity of the tangential quantity with explicit rigidity/potential factors. A Sidon search needs its own travel cost and conservation hypothesis before borrowing a Snell steering law.
- [square-case-lean/OperatorFirst/ProjectionTraceBridge.lean](https://github.com/dicipler-pixel/square-case-lean/blob/main/OperatorFirst/ProjectionTraceBridge.lean) · blob `b3aa19c9072df0e27e012f542076b971d3f759d9`. For orthogonal projectors the Frobenius distance squared is Tr P+Tr Q−2Tr(PQ). Hamming counts follow for diagonal occupancy projections. Restating the count preserves its information content.
- [-connection-energy-lean/ConnectionEnergy/Holonomy.lean](https://github.com/dicipler-pixel/-connection-energy-lean/blob/main/ConnectionEnergy/Holonomy.lean) · blob `03191fc4b5d87980d80b769a514c29d665f7e8ab`. Unit-phase scalar edge transport reduces each edge energy to squared differences; loop holonomy commutes with the parallel section under unitary transport. In the interval setting, index and length labels add around concatenated subpaths, a separate elementary conservation statement.
- [small-diophantine-lean/SectionIntegrality.lean](https://github.com/dicipler-pixel/small-diophantine-lean/blob/main/SectionIntegrality.lean) · blob `39cb2b91e8d1b2a78080ffeaea641d8cc74c3305`. For an explicit rational section bounds its coordinate and isolates the integer-valued parameters. A smooth or rational witness can have a drastically smaller integer image. The particular surface has no Sidon map established here.
- [acwindow-lean/lean/acc/ACWindow.lean](https://github.com/dicipler-pixel/acwindow-lean/blob/main/lean/acc/ACWindow.lean) · blob `6c92a989ea95d37c6772c3a59c2ed6520324475c`. A specified finite word-model verifies transformations on exact ordinary moves and several finite controls. An analogy for separately recording the allowed Sidon moves and scope of exhaustion, with no inherited arithmetic forcing theorem.

## A direct experiment from the companion-matrix paper

For a ruler a₁<⋯<aₖ, form Bᵢⱼ=1 when i<j and aⱼ−aᵢ<w and zero otherwise. Read Q=‖BBᵀ−BᵀB‖²_F, twice the paper’s unnormalized non-normality. Reflection transposes B up to reversing the indices, so Q is invariant. All inputs are integers. For the 31 tied pairs from the complete six-mark difference census (diameters 15–40), the width profile of Q separates 31/31. At width 5, the classic pair (0,1,4,10,12,17) and (0,1,8,11,13,17) gives 14 and 4. This is a diagnostic, not a new exponent.

For any upper-triangular real B with zero diagonal, put C=BBᵀ−BᵀB. Then Cᵢᵢ is the outgoing squared-weight sum minus the incoming squared-weight sum. Hence Σᵢ(i−(k+1)/2)Cᵢᵢ=−Σᵢ<ⱼ(j−i)Bᵢⱼ². Squaring and applying Cauchy–Schwarz, for k≥2,

    Q ≥ 12 [Σᵢ<ⱼ (j−i)Bᵢⱼ²]² / [k(k²−1)].

If Bᵢⱼ²=max(w−(aⱼ−aᵢ),0) for i<j, the sum is exactly M₂(w)+M₃(w). Distinctness does not enter the inequality. A Sidon-specific upper bound on Q, quantitatively strong at the scale of the diameter conjecture, would be needed for use in the prize bound. For binary B, the two Gram entries count shared later and earlier neighbours. The difference is therefore sensitive to local orientation in a way that a global quadratic convolution need not be.

## Numerical reproduction

```python
from itertools import combinations
from collections import defaultdict
def signature(a):
    return tuple(sorted(y-x for x,y in combinations(a,2)))
def charge(a,w):
    # Bit-set dot products give the two directed Gram matrices exactly
    k=len(a)
    out=[sum(1<<j for j in range(i+1,k) if a[j]-a[i]<w) for i in range(k)]
    inc=[sum(1<<j for j in range(i) if a[i]-a[j]<w) for i in range(k)]
    # twice the paper's Phi; no floating normalization
    return sum(((out[i]&out[j]).bit_count()-(inc[i]&inc[j]).bit_count())**2
               for i in range(k) for j in range(k))
classes=defaultdict(list)
for D in range(15,41):
    for m in combinations(range(1,D),4):
        a=(0,*m,D)
        if a>tuple(D-x for x in reversed(a)):continue
        s=signature(a)
        if len(set(s))==15:classes[s].append(a)
pairs=[t for t in classes.values() if len(t)>1]
print(len(pairs))
separated=0
for a,b in pairs:
    diffs=[(w,charge(a,w),charge(b,w)) for w in range(1,a[-1]+2) if charge(a,w)!=charge(b,w)]
    if separated==0:print(a,b,diffs[:4])
    if diffs: separated+=1
print(separated)

```

# Second source pass — interval observers

Read-only GitHub review. Each SHA below identifies the file blob, not a repository commit. The named source results are Lean declarations inspected via GitHub. No Lean claim was recompiled on this pass. Arithmetic and interval reductions belong to this experiment.

- [offset-lean/OffsetLean/Headline.lean](https://github.com/dicipler-pixel/offset-lean/blob/main/OffsetLean/Headline.lean) · blob `9506f8deb4d9d31594e386b49fbb07b7c18e4810` · `asymmetry_eq_tanh_half_offset`. The two positive channel powers m=|{odd windows}| and p=|{even windows}| give Γ=(m−p)/(m+p); if either channel vanishes, use the raw pair. At width 5 the canonical six-mark controls have (m,p)=(14,8),(10,12), hence Γ=3/11,−1/11. Reflection sign conventions must name the channels.
- [acwindow-lean/lean/acc/ACCWell.lean](https://github.com/dicipler-pixel/acwindow-lean/blob/main/lean/acc/ACCWell.lean) · blob `dd26cb39f4e19176d4d5b6e4fb7ae3bbe122ebca` · `target_absent_forces_cap_exit`. Logical scope control. The source proves a length-capped path in a relator graph must exit its cap if every capped path is excluded. Interval analogues require an explicitly chosen move graph and exhaustive search inside its cap; no implication for global Sidon nonexistence follows. Hypothesis scan only.
- [nonnormality-connection-energy-lean/NonNormality/AntiHolonomy.lean](https://github.com/dicipler-pixel/nonnormality-connection-energy-lean/blob/main/NonNormality/AntiHolonomy.lean) · blob `3d8871a86921cb9b2fe48f6b2027f3dcfc9bc95f` · `isParallel_iff_isAntiParallel_of_bipartite`. On the sorted index path with scalar identity transport the even/odd partition meets the source bipartite condition. Its sign flip gives q_i=(−1)^i. Any contiguous interval then contains a run whose sum is 0 or ±1. This is the source most closely linked to the signed-window transfer.
- [relational-atlas-lean/RelationalAtlas/AtlasFormalCore.lean](https://github.com/dicipler-pixel/relational-atlas-lean/blob/main/RelationalAtlas/AtlasFormalCore.lean) · blob `999337e43bc847770eedd4763ff3e49a03cdf8eb` · `refraction_turning_barrier`. The actual theorem assumes g≥0, s²≤1 and g s²=C, concluding C≤g. For the normalized correlation s=<n,u>/√(||n||²||u||²), g=||n||² and C=<n,u>²/||u||², it specializes to a Cauchy–Schwarz check; on the two examples C=2/7,0 while g=50. Snell supplies no stronger Sidon inequality in this specialization.
- [iqgt-grassmannian-lean/IqgtGrassmannian/Basic.lean](https://github.com/dicipler-pixel/iqgt-grassmannian-lean/blob/main/IqgtGrassmannian/Basic.lean) · blob `9092ff5cce65f828257fb58630bbc104e02381ff` · `gram_det_nonneg`. Diagonal real window matrices diag(n),diag(u) give Gram determinants 696,500 on the six-mark controls at width 5. Their positivity is exact. The matrix-to-window specialization requires only finite Cauchy–Schwarz. Tangency to a Grassmannian projector is unnecessary here and was not assumed.
- [spectral-stability-lean/SpectralStability/Coupling.lean](https://github.com/dicipler-pixel/spectral-stability-lean/blob/main/SpectralStability/Coupling.lean) · blob `ec7e2606bd18566772bfe3ed70cfbdd0aa646f4d` · `comm_formula`. For window-channel Gram M=[[a,b],[b,d]] and J=[[0,−1],[1,0]], MJ−JM has entries [[2b,d−a],[d−a,−2b]]. Squared off-axis size (2b)²+(d−a)² equals (a+d)²−4det(M); it is determined by the Gram and does not escape a Gram-only bound. Exact census checked the identity.
- [sqrt-lower-bound-lean/RequestProject/Main.lean](https://github.com/dicipler-pixel/sqrt-lower-bound-lean/blob/main/RequestProject/Main.lean) · blob `2038a63528d38efd140e7c735a3c3b4d6071975f` · `standalone_rectangular_lower_sqrt_bound`. Inspected the hypotheses and output: the conclusion lower-bounds rectangular von Neumann entropy over an odd characteristic finite field with nontrivial additive character. No interval-set cardinality or diameter occurs. Transferring the square-root coefficient would require a map with an entropy-to-cardinality comparison; none is available here.
- [geometric-flux-magnetic-charge-lean/FluxCharge/Seam.lean](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/blob/main/FluxCharge/Seam.lean) · blob `9a11da8eb61b8e13775038185b25572dce785038` · `matrix_to_integer`. The integer 1 is the sphere-integrated curvature divided by 2π for the stated idempotent projector, with angular dependence sin θ / 2. An interval window uses a one-dimensional finite support with zero exterior data, so these sphere hypotheses do not hold. We instead count transitions directly with no flux normalization.

## Fixed-width parity reconstruction

For any finite nonnegative ruler anchored at zero let f_t=1_A(t), p_t=(Σ_{j=0}^{w−1} f_{t−j}) mod 2. With zeros for negative indices, f_t=p_t XOR p_{t−1} XOR f_{t−w}. The two windows differ only at endpoints, proving reconstruction from a single width and the ordered parities. The total number of toggles, including the exterior zeros, is |A △ (A+w)|=2(k−ν_A(w)), where ν_A(w) counts positive pairs with difference w and is 0 or 1 for a Sidon ruler. For even k the prefix parity set E is the union of alternate half-open gaps; p has support E △ (E+w). These statements are elementary finite identities. Retaining the entire ordered word is lossless and by itself provides no quantitative diameter restriction beyond Sidonicity. A uniform estimate must exploit compatibility between widths or the run structure.

The ordered-parity replay below checks reconstruction, transition count, parity energy, the even-k set identity, Gram positivity and the commutator norm identity. Census: every Sidon ruler in [0,13] with first mark zero, size 2–6, w=1,…,D+1. 293 rulers and 3,448 ruler–width instances, plus two larger controls. The control outputs (O,toggles,Gram triple,det) are (14,10,(50,2,14),696) and (10,10,(50,0,10),500).

## Weighted finite replay and three rational profiles

```python
from fractions import Fraction as F
from itertools import combinations
def tri(n):return n*(n+1)//2

def verify(a,weights):
    k=len(a); D=a[-1]-a[0]; U=len(weights)
    assert 2*U<=k and len({y-x for x,y in combinations(a,2)})==tri(k-1)
    edge_labels=[{} for _ in weights]
    reward=0
    for m in range(2,U+1):
        remaining=sum(weights[u-1]*(u-m+1) for u in range(m,U+1))
        for t in range(m-2,0,-1):
            for i in range(1,m-t):
                take=min(weights[t-1],remaining)
                remaining-=take
                if not take:continue
                for x in (a[m-1]-a[i-1], a[-i]-a[-m]):
                    assert x not in edge_labels[t-1]
                    edge_labels[t-1][x]=take
                reward+=2*take*(k*t-tri(t)+1)
    slack=sum(w*(tri(t)*D-tri(k*t-tri(t))) for t,w in enumerate(weights,1))
    assert slack>=reward
a=[0,18,22,41,57,72,81,89,115,118,125,167,180,194,200,205]
for U in range(3,9):
    verify(a,[2*(U-t)+1 for t in range(1,U+1)])
    verify(a,[F(1+(t*t%7),t+1) for t in range(1,U+1)])
for p,result in [(F(1),F(15,16)),(F(2),F(14,15)),(F(26,15),F(2716,2911))]:
    y=1/(p+2); y2=2/((p+2)*(p+3)); m2=(1-2*y+y2)/(p+1)**2
    assert (y2+2*m2)/(4*y*y)==result
print("12 weighted finite certificates and 3 exact profile coefficients passed")

```

## Dense ruler replay

```python
from collections import Counter
from itertools import combinations
from math import gcd

def tri(x):
    return x*(x+1)//2

def sidon(a):
    return len({y-x for x,y in combinations(a,2)})==tri(len(a)-1)

def check(a):
    assert sidon(a)
    k=len(a)
    u_max=k//2
    D=a[-1]-a[0]
    labels={a[j]-a[i]: j-i for j in range(k) for i in range(j)}
    sz=0
    for t in range(1,u_max-1):
        included={length for length,rank in labels.items() if rank<=t}
        m=len(included)
        P=sum(included)-tri(m)
        assert m==k*t-tri(t)
        for u in range(t+2,u_max+1):
            E=tri(u)*D-sum(length for length,rank in labels.items() if rank<=u)
            # Independent pairing order uses the longest allowed spans first.
            selected=[]
            for j in range(t+1,u): # zero-based right endpoint
                copies=min(j-t,u-j)
                for i in range(copies):
                    selected.extend((a[j]-a[i], a[-i-1]-a[-j-1]))
            assert len(set(selected))==len(selected)==2*((u-t)**2//4)
            assert included.isdisjoint(selected)
            assert sum(selected)<=E
            assert sum(max(0,m+1-s) for s in selected)<=P
            assert P+E>=(m+1)*len(selected)
            sz+=1
    return sz
cases=Counter()
for p,g in [(7,3),(11,2),(13,2),(17,3),(19,2),(23,5),(31,3),(43,3)]:
    residues=[pow(g,i,p) for i in range(p-1)]
    assert len(set(residues))==p-1
    v=p*(p-1)
    a=[i+(p-1)*((i-x)%p) for i,x in enumerate(residues)]
    for u in [1, v-1, next(t for t in range(2, v) if gcd(v,t)==1)]:
        for b in a:
            marks=tuple(sorted((u*(x-b))%v for x in a))
            cases[p-1]+=check(marks)
a=(0,18,22,41,57,72,81,89,115,118,125,167,180,194,200,205)
print(sorted(cases.items()),'scale tests=',sum(cases.values()),'314 ruler=',check(a))

```

## Ordered parity and Gram replay

```python
from itertools import combinations
from collections import Counter
def rec(A,w):
 D=A[-1]; k=len(A); f=set(A)
 n=[sum(t-w<a<=t for a in A) for t in range(D+w)]
 u=[sum((-1)**i for i,a in enumerate(A) if t-w<a<=t) for t in range(D+w)]
 p=[z%2 for z in n]
 assert all(v*v==z for v,z in zip(u,p))
 z=[]
 for t,cur in enumerate(p):
    z.append(cur^(p[t-1] if t else 0)^(z[t-w] if t>=w else 0))
 assert {j for j,v in enumerate(z) if v}==f
 transitions=sum(x!=y for x,y in zip([0]+p,p+[0]))
 assert transitions==2*(k-sum(a+w in f for a in A))
 if k%2==0:
    E={t for a,b in zip(A[::2],A[1::2]) for t in range(a,b)}
    assert sum(p)==len(E ^ {t+w for t in E})
 a,b,d=sum(x*x for x in n),sum(x*y for x,y in zip(n,u)),sum(x*x for x in u)
 assert a*d>=b*b
 assert (2*b)**2+(d-a)**2==(a+d)**2-4*(a*d-b*b)
 return (sum(p),transitions,(a,b,d),a*d-b*b)
examples=((0,1,4,10,12,17),(0,1,8,11,13,17))
for A in examples: print(A,rec(A,5))
n=0;c=0
for k in range(2,7):
 for t in combinations(range(1,14),k-1):
    A=(0,*t)
    if len({b-a for a,b in combinations(A,2)})!=k*(k-1)//2: continue
    c+=1
    for w in range(1,A[-1]+2):
       rec(A,w);n+=1
print(c,n)

```
