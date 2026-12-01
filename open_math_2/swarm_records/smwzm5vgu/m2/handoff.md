# Erdős 30 · Coupling two interval counts

Research handoff for Jeromie Beasley and Open Math, 27 November 2026. Four collaborators worked on the GitHub sources, index-gap inequalities, fractional relaxations and independent observer tests. This note puts the results on the interval upper side of the $1,000 problem.

## Prior art and certificate attribution

**Cyclic modulus 134.** Cariboni’s table for OEIS A260999 records C(134)=10. Buratti and Stinson (2020), Table 1, explicitly list nonexistence of an 11-mark modular Golomb ruler at v=134. The counting bound is B(134)=12 since 12·11≤133<13·12. Thus δ(134)=2, and the published tables already refute the universal claim C(v)≥B(v)−1. Any swarm replay at this modulus is independent verification. [OEIS A260999](https://oeis.org/A260999) · [Cariboni’s table](https://oeis.org/A260999/b260999.txt) · [Buratti–Stinson, Table 1](https://arxiv.org/pdf/2007.01908#page=7)

**Interval coefficients.** Tao’s constants page lists John Akwei’s 0.9428095* (unrefereed) and credits Arseniy Varlamov with an independent certificate in the same symmetric Hou–Zhao framework. Varlamov obtained γ ≤ 0.942809491151629 with boundary depth 12, verifying 12,289 covering inequalities in exact integer arithmetic. This attribution follows the source record. [Tao’s constants page](https://teorth.github.io/optimizationproblems/constants/5a.html) · [Varlamov’s certificate](https://github.com/ArseniyVarlamov/sidon-c5a-certificate)

**Explicit theorem for large sets.** Carter, O’Bryant and Tao, Corollary 1.2, prove that a Sidon subset of [1,N] with k≥483 marks satisfies k≤√N+0.94304 N^(1/4)+0.44466. Their all-size bound uses 0.945 and additive constant 0.447. [Carter–O’Bryant–Tao, Corollary 1.2](https://arxiv.org/pdf/2610.36207)

## Outcome

For a Sidon subset of N consecutive integers, a two-scale argument below gives h(N) ≤ √N + (16507/16528)N^(1/4) + O(1). This is an independently derived calibration of the method. Stronger estimates are already available: the Carter–O'Bryant–Tao preprint proves an explicit coefficient 0.945 with additive constant 0.447, and a stronger large-cardinality diameter estimate. The rational number here demonstrates that coupling the endpoint and distance counts actually improves the coefficient 1 obtainable from the specific one-scale rank-weight relaxation. No priority or record claim is made. The upper-side prize goal remains a diameter bound D ≥ k² − Oη(k^(1+η)) for every η>0. The lower side also belongs to the full problem.

Sources: https://www.erdosproblems.com/30 and https://arxiv.org/abs/2610.36207 .

## How we got here

The 314 cyclic witness produced a finite interval lower bound. Exterior walls gave exact local extension counts. Multi-mark counterexamples required retaining the colliding mark labels. The triple-window experiment recovers an index gap for each used distance. An important correction: the classical collision-free turnpike classification implies uniqueness of a ruler with at least seven marks from its entire difference multiset, up to translation and reflection. The six-mark examples test sensitivity of a readout. The hard asymptotic issue is obtaining a strong inequality from those data. Source: Bekir and Golomb, https://doi.org/10.1109/TIT.2007.899468 .

## Two scales: an exact inequality

Write the k marks as a₁<…<aₖ, with diameter D. Put T(n)=n(n+1)/2. For 1≤t≤k/2, select all Mₜ=tk−T(t) pairs with index gap at most t and let Sₜ be the sum of their lengths. Define two nonnegative integer losses

    Pₜ = Sₜ − T(Mₜ),           Eₜ = T(t)D − Sₜ.

The first counts excess over packing distinct lengths into the first Mₜ slots. The second counts what the upper estimate loses at the two ends. Counting how many selected pairs cross each adjacent spacing gives the exact formula

    Eᵤ = Σ_{m=2}^u (u−m+1) Lₘ,
    Lₘ = (aₘ−a₁) + (aₖ−aₖ₋ₘ₊₁).

For integers t+2≤j≤u≤k/2, set B=T(j−t−1) and H=T(u−j+1). Then

    H Pₜ + B Eᵤ ≥ 2 H B (Mₜ+1).                         (1)

Proof. Each of the first and last j marks contains B pairs whose index gap exceeds t. Their 2B distances are distinct, and none is selected at scale t. For any unselected distance d≤Mₜ, Pₜ pays at least Mₜ+1−d, simultaneously over all such distances: match each missing slot to a distinct selected length above Mₜ. On either end every one of the B distances is at most that end's span. Consequently Pₜ≥2B(Mₜ+1)−B Lⱼ, valid also when the right side is negative. The expression for Eᵤ and monotonicity of Lₘ give Eᵤ≥H Lⱼ. Combining proves (1). This is where the same physical endpoints enter both counts.

## Rational consequence and calibration

Let Qₜ=Pₜ+Eₜ=T(t)D−T(Mₜ). Thus Qₜ+(B/H)Qᵤ≥2B(Mₜ+1), an explicit finite lower bound on D. Choose t=floor(a√k), j=floor(s√k), u=floor(b√k) with (a,s,b)=(3/8,7/8,1). For a scale t=a√k+O(1), the baseline T(Mₜ)/T(t) is k²−(a+1/a)k^(3/2)+O(k), by expanding the two triangular numbers. Also B/H=λ+O(k^(−1/2)), λ=((s−a)/(b−s))²=16. Solving the finite inequality yields D≥k²−c k^(3/2)+O(k), with

    c = [a²(a+1/a) + λ b²(b+1/b) − 2a(s−a)²]/[a²+λ b²]
      = 16507/8264.

Inverting yields the stated interval coefficient c/2. All asymptotic constants here use fixed a,s,b. Checks below include every six-mark ruler with fixed endpoints 0,40 and parameter tests through 64 marks. These checks supplement the algebraic proof.

## Which next calculation can change the result?

Couple more than two scales with a single ledger for each missing distance. For a fixed short scale t and missing slot d, credit Mₜ+1−d at most once across all charged blocks. Retain which prefix cut a distance crosses. First derive bounds with disjoint block pairs or a fractional cover that verifies this one-charge rule. Evaluate the resulting finite inequalities with exact rational arithmetic and compare their limiting coefficient to the published benchmark. Any proof of the prize needs a change of exponent on both sides of the original question. The rank-weight optimum and mean-assignment obstruction below explain why a computation that simply changes weights or enforces additivity on averages has limited reach.

## A separate phase control

In a sliding width-w window, consecutive mark labels alternate +1,−1. The square of their signed sum equals the indicator of an odd occupancy. Consequently the odd-window count is k w + 2Σᵢ<ⱼ (−1)^(j−i)(w−aⱼ+aᵢ)₊. It distinguished all 31 six-mark controls. However, given only the parity at each of L=D+w sites and the total occupancy, a minimum-variance nonnegative integer vector has range at most 2: transfer 2 from a site to one at least 3 smaller. This preserves each parity and the total and decreases the variance. Its sum of squared deviations is at most L. Thus single-scale parity by itself cannot force a variance of order kw at w comparable to k^(3/2) and D comparable to k². Actual adjacent windows have further shared constraints.

## Independent integer replay of (1)

```python
from itertools import combinations
from fractions import Fraction as F
def tri(n):
    return n*(n+1)//2

def ledger(a,t):
    k=len(a)
    used=[a[j]-a[i] for i in range(k) for j in range(i+1,min(k,i+t+1))]
    m=t*k-tri(t)
    assert len(set(used))==len(used)==m
    pack=sum(used)-tri(m)
    end=tri(t)*(a[-1]-a[0])-sum(used)
    direct=sum((t-j+1)*(a[j-1]-a[0]+a[-1]-a[-j]) for j in range(2,t+1))
    assert end==direct
    return pack,end,m

def check(a,t,j,u):
    assert t+2<=j<=u<=len(a)//2
    P,_,m=ledger(a,t)
    _,E,_=ledger(a,u)
    B=tri(j-t-1)
    H=tri(u-j+1)
    assert H*P+B*E >= 2*H*B*(m+1)

tested=0
for mid in combinations(range(1,40),4):
    a=(0,*mid,40)
    if len({y-x for x,y in combinations(a,2)})==15:
        check(a,1,3,3)
        tested+=1
for k in (9,16,36,64):
    a=[2*k*k*i+i*i for i in range(k)]
    for u in range(3,min(11,k//2)+1):
        for j in range(3,u+1):
            for t in range(1,j-1):
                check(a,t,j,u)
a,j,b=F(3,8),F(7,8),F(1)
lam=((j-a)/(b-j))**2
c=(a*a*(a+1/a)+lam*b*b*(b+1/b)-2*a*(j-a)**2)/(a*a+lam*b*b)
assert c/2==F(16507,16528)
print(tested,'six-mark checks; interval coefficient',c/2)
```
## Optimizing the index-gap weights in the short-difference argument

For an integer Sidon ruler a₁<⋯<aₖ, set D=aₖ−a₁. The classical Lindström argument selects endpoint pairs of index difference r=j−i up to a cutoff t. Here is the optimum when that cutoff is replaced by arbitrary nonnegative real weights wᵣ. The result concerns a specified diameter relaxation and makes no priority claim. A reference for the classical setup is https://www.cs.toronto.edu/~apostol/golomb/main.pdf (chapter 3).

## Two inequalities in the relaxation

Form L=Σᵢ<ⱼ wⱼ₋ᵢ(aⱼ−aᵢ). Relax the lengths to distinct positive integers for the lower estimate. Minimizing assigns length 1 to a pair of largest weight, then length 2 to a next-largest one, and so on. For an upper estimate write each length as a sum of adjacent spacings. A spacing after the h-th mark belongs to min(r,k−r,h,k−h) pairs of index difference r. The central cut achieves maxₕ simultaneously for every r. Thus

    L ≤ D Σᵣ wᵣ min(r,k−r).

The upper estimate uses only the total diameter and nonnegativity of the adjacent spacings.

## Exact optimum

For S⊂{1,…,k−1} put Mₛ=Σᵣ∈ₛ(k−r), Cₛ=Σᵣ∈ₛmin(r,k−r). At level u the upper coefficient and lower estimate are Cₛ and Mₛ(Mₛ+1)/2 with S={r:wᵣ≥u}. Integration for u>0 gives the exact estimates just described, because the decreasingly sorted individual weights have nested initial segments. Their ratio cannot exceed its best level ratio. Every level ratio is attained by taking w to be an indicator. The best certified real lower bound on D is therefore

    B = max over nonempty S of Mₛ(Mₛ+1)/(2Cₛ).

Let an optimum occur at S with M=Mₛ. For any T, convexity of z(z+1) gives (2M+1)Mₜ−M² ≤ Mₜ(Mₜ+1) ≤ 2BCₜ, with equality throughout for S. So S maximizes the linear score Σᵣ∈ₜ ((2M+1)(k−r)−2B min(r,k−r)). A zero-scoring rank could be toggled, changing Mₜ and forcing strict inequality in the first step while its linear score stayed maximal, a contradiction. S contains exactly the positive-score ranks. The slopes (k−r)/min(r,k−r) decrease strictly before the midpoint and equal 1 thereafter. The optimizer is a prefix with t<k/2 or the entire rank set.

For a short prefix its objective is

    t/(t+1) · (k−(t+1)/2)² + (k−(t+1)/2)/(t+1).

The full set gives k²/2+O(k). The short-prefix deficit from k² is (k²−k)/(t+1)+kt−t(t+1)/4+1/2. Taking t near √k gives deficit 2k^(3/2)+O(k). An optimizer must have t of order √k, since t≪√k makes the reciprocal term too large, and t≫√k makes the linear term too large. In that range the quadratic correction is O(k), and AM–GM applied to (k²−k)/(t+1)+k(t+1) gives the matching lower estimate on the deficit. Thus B=k²−2k^(3/2)+O(k). Inversion gives the classical coefficient 1 in the N^(1/4) term.

Enforcing each adjacent spacing ≥1 in the upper step raises any single certificate by at most k−1: subtract the 1 from every spacing, then the added term in its diameter lower estimate is the sum of (C−cₕ)/C over all k−1 cuts, where cₕ is the weighted cut load and C its maximum. This integer-floor refinement preserves the asymptotic ceiling.

The equality aⱼ−aᵢ=(aₘ−aᵢ)+(aⱼ−aₘ) ties a particular length to a particular pair and split point. The rearrangement step discards those labels. The theorem supplies a stop rule for reweighting ranks within these two inequalities and leaves endpoint-dependent weights or coupled relaxation constraints open. It does not bound Carter–O’Bryant–Tao's method or the swarm's separate kernel optimum.

## Exact replay

Python standard library. Tested all nonempty subsets up to k=17 and all weights from {0,1,2,3} up to k=7. (k,t,B) examples are (10,2,51), (100,9,8132) and (1000,31,3752115/4).

```python
from fractions import Fraction as F
from itertools import combinations, product

def value(k, selected):
    count = sum(k-r for r in selected)
    capacity = sum(min(r,k-r) for r in selected)
    return F(count*(count+1), 2*capacity) if capacity else F(0)

def prefix_best(k):
    return max((value(k,range(1,t+1)),t)
               for t in [*range(1,(k+1)//2),k-1])

def verify_subsets(k):
    best = max(value(k,s) for t in range(1,k)
               for s in combinations(range(1,k),t))
    assert best == prefix_best(k)[0]

def verify_weights(k):
    for weights in product(range(4),repeat=k-1):
        if not any(weights): continue
        individual = sorted((weights[r-1] for r in range(1,k)
                             for _ in range(k-r)),reverse=True)
        lower = sum(i*w for i,w in enumerate(individual,1))
        upper = sum(min(r,k-r)*weights[r-1] for r in range(1,k))
        assert F(lower,upper) <= prefix_best(k)[0]

for k in range(2,18): verify_subsets(k)
for k in range(2,8): verify_weights(k)
print("all subsets k=2..17 and all weights 0..3 for k=2..7 passed")
for k in [10,100,1000]:
    print(k,prefix_best(k))
```

## An endpoint-dependent certificate that clears the finite ceiling

Take ten marks indexed 0,…,9. Use every pair of indices inside each of {0,1,2,3}, {3,4,5,6}, {6,7,8,9}, and add the pairs (2,4), (5,7). This gives 20 distinct positive distances. Their sum is at least 210. The nine cut loads are 3,4,4,4,4,4,4,4,3, so the same sum is at most 4D. Thus D≥53. The uncorrected rank-weight relaxation tops out at 51 for this k. The endpoint-dependent selection uses exactly the same two inequalities. This finite separation justifies testing labelled weights; its size as k grows remains undetermined.

## An obstruction to using only the mean of each span

Consider k labelled marks. In each random sample assign a different integer from 1 through D to every one of the M=k(k−1)/2 index pairs. Denote these random lengths by Xᵢⱼ. Impose the triangle equation E[Xᵢⱼ]+E[Xⱼₗ]=E[Xᵢₗ] for every i<j<l. A real ruler gives a deterministic feasible assignment. This relaxation lets samples violate additivity, provided they balance in expectation. Its constraints do not include joint order, position-specific support bounds or second moments.

**Proposition.** This relaxation admits D=k²−(2/√3)k^(3/2)+O(k), even with the means E[Xᵢⱼ]=(j−i)G for an integer G and endpoint X₁ₖ=D. Thus an upper bound deduced from feasibility of this relaxation alone must allow a subsequence with k−√D=(1/√3)D^(1/4)+O(1).

**Which mean vectors are feasible?** Write Tₜ=t(t+1)/2. For D≥M, a proposed vector of means lies in the convex hull of the distinct assignments precisely when, for every t, its t lowest entries sum to at least Tₜ and its t highest sum to at most t(D+1)−Tₜ. Necessity follows by sorting each assignment. For sufficiency, take an arbitrary linear functional. Its largest value among assignments uses the highest labels for the positive coefficients in decreasing order and the lowest labels for the negative coefficients in increasing order of coefficient. These groups occupy disjoint labels since D≥M. The proposed vector has no greater value: the positive-coefficient contribution is a nonnegative combination of subset upper bounds by summation by parts; likewise negate the negative coefficients and use subset lower bounds. Finite-dimensional separation proves convex hull membership. The t=M upper and lower inequalities together force D≥M.

**Exact threshold.** Take D=(k−1)G. Means of rank j occur k−j times. In the increasing list of means, each constant block has a linear cumulative sum. Subtracting the convex Tₜ leaves a concave function within that block, whose minimum occurs at an endpoint. The first r complete blocks have size sᵣ=rk−r(r+1)/2 and sum G Rᵣ, where Rᵣ=r(r+1)(3k−2r−1)/6. Lower inequalities amount to G Rᵣ≥Tₛᵣ for r=1,…,k−1. Apply the same calculation to the complementary means D+1−E[Xᵢⱼ]. Their j-th block consists of j copies of 1+G(j−1). The endpoint inequalities reduce to G≥3(r+2)/8 for r≥2, since Σⱼ≤ᵣ j(j−1)=r(r+1)(r−1)/3. For k≥3 the minimal integer G on this constant-gap slice is therefore

    ceil(max(3(k+1)/8, max over r of Tₛᵣ/Rᵣ)).

All mean triangle equations hold identically. X₁ₖ has mean D, its maximum possible value, and therefore equals D in every sample.

**Asymptotics.** Put Fᵣ=Tₛᵣ/Rᵣ. Direct expansion gives

    2(kRᵣ−Tₛᵣ)/r = k²−4k/3 + kr²/3 − r³/4 − r²/2 + r/4 + 1/2.

For k≥12 and r≤k, the right side is at least k²/2+kr²/24, since r³≤kr² and r²/2≤kr²/24. As 2Rᵣ/r≤(r+1)k, this gives k−Fᵣ≥k/(4r)+r/48. At r nearest √(3k), the exact formula gives k−Fᵣ=O(√k), so any maximizing rank is of order √k, bounded above and below by positive constant multiples thereof. Uniformly on that range, division gives k−Fᵣ=k/r+r/3+O(1). The displayed leading terms have minimum (2/√3)√k by AM–GM, attained within O(1) by integer rounding. The complementary-mean bound is smaller for large k. This proves G=k−(2/√3)√k+O(1) and the claimed D. The constant here describes the constant-gap slice; other mean profiles can be feasible at smaller D.

| k | Binding rank | G | Feasible D | k²−D |
|---:|---:|---:|---:|---:|
|64|13|55|3,465|631|
|256|27|238|60,690|4,846|
|1,024|55|988|1,010,724|37,852|
|4,096|110|4,023|16,474,185|303,031|

**Exact verifier.** The first loop computes the table from rational comparisons. The second independently checks every prefix on both tails, including the infeasible parameter choices, for 3≤k≤29.

```python
from fractions import Fraction
from math import ceil

def threshold(k):
    bounds = []
    for r in range(1, k):
        size = r*k - r*(r+1)//2
        rank_sum = r*(r+1)*(3*k-2*r-1)//6
        bounds.append((Fraction(size*(size+1), 2*rank_sum), r))
    bound, rank = max(bounds)
    return ceil(max(bound, Fraction(3*(k+1), 8))), rank

for k in [64, 256, 1024, 4096]:
    g, rank = threshold(k)
    diameter = (k-1)*g
    print(k, rank, g, diameter, k*k-diameter)

for k in range(3, 30):
    ranks = [r for r in range(1, k) for _ in range(k-r)]
    g_min, _ = threshold(k)
    for g in range(1, k+2):
        diameter = (k-1)*g
        feasible = diameter >= len(ranks)
        means = [g*r for r in ranks]
        for sorted_tail in [means, [diameter+1-x for x in reversed(means)]]:
            total = 0
            for size, value in enumerate(sorted_tail, 1):
                total += value
                feasible &= total >= size*(size+1)//2
        assert feasible == (g >= g_min)
```

A more faithful relaxation would retain a joint law on each triangle and force support on additive triples. Equivalently, for a true joint distribution on all spans one can require E[(Xᵢⱼ+Xⱼₗ−Xᵢₗ)²]=0, which forces every triangle equality sample by sample. Locally compatible laws may still require a separate proof of global consistency.

## How short an index interval can detect an actual collision?

Cancel the common gaps between two equal positive span sums. Containment is impossible for distinct equal sums of positive gaps, so either the intervals were disjoint or cancellation leaves two nonempty disjoint intervals. Their index lengths sum to at most k−1. At least one has rank at most floor((k−1)/2). Thus checking all equalities with one interval up to that rank suffices for exact Sidon verification.

This cutoff is sharp. With k=2r+1 choose the first 2r−1 consecutive gaps to be distinct powers 5⁰,…,5^(2r−2), putting the largest on the left of the center. Set the last gap equal to the sum of the r left gaps minus the sum of the r−1 already chosen right gaps. It is positive. Any equality of intervals yields coefficients 0 or ±1. Eliminating the last gap leaves power-of-five coefficients of magnitude at most 2. Largest-term dominance forces each coefficient to vanish, so the original nonzero relation is precisely the equality of the two rank-r halves, up to sign. Appending a mark beyond twice the diameter to a ruler starting at zero gives the even-k analogue. Example: (0,1,4,13,18,20,26) has just one repeated positive distance, the length 13 between 0 and 13 and between 13 and 26. The result concerns checking an individual ruler. Short-rank inequalities can still yield diameter bounds.

## Parity test replay

```python
from itertools import combinations
from collections import defaultdict,Counter
from math import comb
def parity(A):return {b-a:(-1)**(j-i) for i,a in enumerate(A) for j,b in enumerate(A[i+1:],i+1)}
def read(A,w):
    p=parity(A)
    pred=len(A)*w+2*sum((w-d)*v for d,v in p.items() if d<w)
    obs=sum(sum(t-w<a<=t for a in A)%2 for t in range(A[-1]+w))
    assert pred==obs
    return obs
gs=defaultdict(list)
for D in range(15,41):
    for mid in combinations(range(1,D),4):
        a=(0,*mid,D)
        if a>tuple(D-x for x in reversed(a)): continue
        p=parity(a)
        if len(p)==15:gs[tuple(sorted(p))].append(a)
g=[v for v in gs.values() if len(v)>1]
print(len(g),sum(parity(a)!=parity(b) for a,b in g))
for a,b in g:
    for w in range(1,a[-1]+2): read(a,w);read(b,w)
a,b=g[0]
print(a,b,[(w,read(a,w),read(b,w)) for w in range(2,9)])

```

## Jeromie Beasley’s GitHub sources for the interval Sidon problem

GitHub origin dicipler-pixel, inspected 27 November 2026. The connected account listed 61 owned repositories, 58 public. The first 80 lines of the default-branch README.md were retrieved for 55 public repositories. This inventory includes forks and unrelated subjects. The master paper register explicitly identifies its own incomplete coverage of publications. The full archive and every proof were not individually audited. All links here are public.

## Which methods transfer and what they require

| Source file actually read | Method | Exact use or boundary in the interval problem |
|---|---|---|
| [VOTKP Observer](https://github.com/dicipler-pixel/votkp-lean/blob/main/VOTKP/Observer.lean) | For finite-dimensional linear dynamics and a specified observation, same future iff the difference lies in the unobservable subspace. | Freeze the observed coordinates and try two distinct labelled rulers with the same output. Ruler extension is nonlinear and does not inherit the linear observability theorem. |
| [VOTKP Smith](https://github.com/dicipler-pixel/votkp-lean/blob/main/VOTKP/Smith.lean) | The positive ratio is recoverable from its signed Smith reading. All interior readings are attainable. | Reparameterizing a ratio already known from differences cannot reveal hidden endpoints. Retain the face label and denominator. |
| [Light Ledger Census](https://github.com/dicipler-pixel/light-ledger-lean/blob/main/LightBridges/Census.lean) | A per-item charge floor on an explicit transition band gives a count from its total budget. | For any uniform Sidon bound obtained this way, identify the charged set, prove a floor per item, and account for every uncharged candidate or rank. |
| [Spectral Stress on a Conservative Matrix Field](https://github.com/dicipler-pixel/spectral-stress-lean/blob/main/SpectralStress/Basic.lean) | Antisymmetric pair terms have zero total. | For short Sidon differences orient each pair by position. Summing at endpoints cancels. Restrict the sum to an index cut to keep the positive crossings; see below. |
| [Gravity Ledger Overlap](https://github.com/dicipler-pixel/gravity-ledger-lean/blob/main/GravityOverlap.lean) | A real trace overlap and its quadratic variation, conditional on idempotence and fixed trace, with a counterexample for the sign of a cap. | Test each proposed sign or positivity assumption in the actual Sidon object. A trace identity for projectors gives no independent Sidon upper bound. |
| [What Transport Keeps](https://github.com/dicipler-pixel/what-transport-keeps-lean/blob/main/WTK/Transport.lean) | A dual pairing is preserved when both vector and observer are transported. | Reflect both the ruler and its probing window; reflecting only the ruler tests a different placement. |

## A concrete cut identity for the index-gap experiment

Let a₁<⋯<aₖ. Choose any nonnegative length weight f. Send f(aⱼ−aᵢ) units from i to j for i<j. Let Fₛ be the net flow out of the prefix 1,…,s. Every internal edge cancels, hence Fₛ=Σᵢ≤ₛ<ⱼ f(aⱼ−aᵢ). Each edge crosses j−i prefix boundaries, so ΣₛFₛ=Σᵢ<ⱼ(j−i)f(aⱼ−aᵢ). Taking f(d)=max(w−d,0), the right side is the sum of the window pair and triple counts M₂(w)+M₃(w). The full list of k−1 prefix flows retains the cut index. For any one cut, Fₛ≤s(k−s)max f. These elementary facts apply to arbitrary integer rulers. Distinctness of the used distances must still produce a genuinely uniform near-extremal inequality for the prize. The conservative-matrix paper motivates recording each oriented contribution before summing; its spectral hypotheses are absent here.

For the triangular weights, the second width difference of F₁ is the indicator of the distances from the left endpoint. Using every width at that cut reconstructs the entire translated ruler. As a separation test it is tautological. At a specified cut, g=aₛ₊₁−aₛ is a lower bound for every crossing distance. They are distinct, so for t=s(k−s), Fₛ(w) ≤ Σₘ₌₀ᵗ⁻¹ max(w−g−m,0). The substantive question is whether several adjacent cuts obey a joint bound stronger than their separate budgets at a restricted range of widths.

## The four numbered cards

Read the [207-card machine-readable coverage ledger](https://github.com/dicipler-pixel/relational-atlas-lean/blob/main/atlas/coverage/coverage.json) for the continuous v4/v7 [published edition](https://doi.org/10.5281/zenodo.23590925). The following card numbering belongs to this edition. All four entries list full_card_certified=false, including entries with a mapped kernel.

| Card | Source grade | Coverage | Use in a Sidon test |
|---|---|---|---|
| B9, winding at a defect | theorem | local kernel | Two functionals can react differently to one configuration. No phase winding is asserted for an integer ruler. |
| B27, cost of turning | theorem | local kernel | A positive cost and specified path are prerequisites for applying length-squared over duration. |
| B35, phase at an amplitude wall | measured | external kernel | The aggregate survives while component readings fail. Inspect aggregate and cut-resolved data separately. |
| B55, degeneracy of the metric | theorem | local kernel | Classify a blind observation separately from a genuine collision of represented distances. |

## Public GitHub inventory

[Author profile and ORCID](https://github.com/dicipler-pixel/dicipler-pixel/blob/main/README.md) · [Master publication register](https://github.com/dicipler-pixel/operator-first/blob/main/catalog/README.md). The links below identify the exact inspected metadata source. Entries with no README retrieved are linked at repository root.

- [-connection-energy-lean](https://github.com/dicipler-pixel/-connection-energy-lean/blob/main/README.md) · Non-Normality Is Connection Energy — Lean proofs
- [acwindow-lean](https://github.com/dicipler-pixel/acwindow-lean/blob/main/README.md) · acwindow-lean
- [arithmetic-kakeya-finite-bridges](https://github.com/dicipler-pixel/arithmetic-kakeya-finite-bridges/blob/main/README.md) · Arithmetic Kakeya — finite bridges in Lean
- [cmao-combined-lean](https://github.com/dicipler-pixel/cmao-combined-lean/blob/master/README.md) · cmao-combined-lean
- [coboundary-k3-lean](https://github.com/dicipler-pixel/coboundary-k3-lean/blob/main/README.md) · The Permutation Coboundary Constant of the Complete Complex Is k/3 for Every k ≥ 4 — Lean proofs
- [companion-matrix-lean](https://github.com/dicipler-pixel/companion-matrix-lean/blob/main/README.md) · The Companion-Matrix Projector Diagnostic — Lean proofs
- [count-me-as-one-lean](https://github.com/dicipler-pixel/count-me-as-one-lean/blob/main/README.md) · count-me-as-one-lean
- [coxeter-rank2-lean](https://github.com/dicipler-pixel/coxeter-rank2-lean/blob/main/README.md) · Rank-two Coxeter groups — Lean proofs
- [dicipler-pixel](https://github.com/dicipler-pixel/dicipler-pixel/blob/main/README.md) · Jeromie Beasley
- [dicipler-pixel.github.io](https://github.com/dicipler-pixel/dicipler-pixel.github.io) · README.md unavailable at default-branch root
- [dirac-time-d25-lean](https://github.com/dicipler-pixel/dirac-time-d25-lean/blob/master/README.md) · dirac-time-d25-lean
- [dirac-time-lean](https://github.com/dicipler-pixel/dirac-time-lean/blob/main/README.md) · The Dirac Time of the Gigantefermion — Lean proofs
- [earth-moon-kakeya-certificates](https://github.com/dicipler-pixel/earth-moon-kakeya-certificates/blob/main/README.md) · Certified Obstructions and Exact Forcing
- [EJ-base-prime-pattern](https://github.com/dicipler-pixel/EJ-base-prime-pattern/blob/main/README.md) · Machine-checked fragments of a base-10 prime pattern
- [electron-screening-lean](https://github.com/dicipler-pixel/electron-screening-lean/blob/main/README.md) · Electron Screening in Metal Deuterides: Measurement Systematics, Evolving Target State, and an Experimental Arbitration Protocol — Lean proofs
- [elemental-peeling-lean](https://github.com/dicipler-pixel/elemental-peeling-lean/blob/main/README.md) · Elemental Peeling, What the Boundary Retains, and the Loop Wall
- [emergent-transport-lean](https://github.com/dicipler-pixel/emergent-transport-lean/blob/main/README.md) · Intrinsic Emergent Transport Geometry: Emergent Metrics from Spectral Projector Hierarchies — Lean proofs
- [event-horizon-lean](https://github.com/dicipler-pixel/event-horizon-lean/blob/main/README.md) · Beyond the Event Horizon: What Survives at a Rigidity Wall — Lean proofs
- [filament-fracture-lean](https://github.com/dicipler-pixel/filament-fracture-lean/blob/main/README.md) · Five-Dimensional Non-Normal Stability Operator with Gradient-Driven Interface Coupling for Zero-Precursor Filamentary Fractures — Lean proofs
- [foft-lean](https://github.com/dicipler-pixel/foft-lean/blob/main/README.md) · Foundational Operator Field Theory on Stratified Manifolds — Lean proofs
- [formula-pictures](https://github.com/dicipler-pixel/formula-pictures/blob/main/README.md) · Formula pictures
- [geometric-flux-magnetic-charge-lean](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/blob/main/README.md) · From Geometric Flux to Magnetic Charge — Lean proofs
- [gravity-ledger-lean](https://github.com/dicipler-pixel/gravity-ledger-lean/blob/main/README.md) · The Ledger Outlives the Metric — Lean proofs
- [iqgt-core-lean](https://github.com/dicipler-pixel/iqgt-core-lean/blob/main/README.md) · IQGT core — Lean 4 + Mathlib
- [iqgt-grassmannian-lean](https://github.com/dicipler-pixel/iqgt-grassmannian-lean/blob/main/README.md) · Intrinsic Quantum Geometric Tensor on the Grassmannian and Spectral Lower Bounds on Dissipation — Lean proofs
- [light-ledger-lean](https://github.com/dicipler-pixel/light-ledger-lean/blob/main/README.md) · Light Keeps the Ledger — Lean proofs
- [mathlib4](https://github.com/dicipler-pixel/mathlib4/blob/master/README.md) · mathlib4
- [matter-at-a-scale-lean](https://github.com/dicipler-pixel/matter-at-a-scale-lean/blob/main/README.md) · Matter at a Scale: Zero, Span, and the Logarithm Between Them — Lean proofs
- [maxwell-lean](https://github.com/dicipler-pixel/maxwell-lean/blob/main/README.md) · Maxwell's own electromagnetism, in Lean
- [narrator-animation-kit](https://github.com/dicipler-pixel/narrator-animation-kit/blob/main/README.md) · README retrieved
- [neutrinos-leave-lean](https://github.com/dicipler-pixel/neutrinos-leave-lean/blob/main/README.md) · When the Neutrinos Leave: Lean proofs
- [nonnormality-connection-energy-lean](https://github.com/dicipler-pixel/nonnormality-connection-energy-lean/blob/main/README.md) · Non-normality is connection energy — Lean 4 formalization
- [Oceans-Journey](https://github.com/dicipler-pixel/Oceans-Journey) · README.md unavailable at default-branch root
- [offset-lean](https://github.com/dicipler-pixel/offset-lean/blob/main/README.md) · The Offset Belongs to the Boundary — Lean proofs
- [operator-first](https://github.com/dicipler-pixel/operator-first/blob/main/README.md) · Operator-first research master
- [price-of-a-direction-lean](https://github.com/dicipler-pixel/price-of-a-direction-lean/blob/main/README.md) · The Price of a Direction — Lean proofs
- [ramanujan-challenge-lean](https://github.com/dicipler-pixel/ramanujan-challenge-lean/blob/main/README.md) · Ramanujan Challenge submissions — Lean proofs of the exact algebra
- [ramanujan-normality-diagnostic](https://github.com/dicipler-pixel/ramanujan-normality-diagnostic/blob/main/README.md) · Companion-Matrix Normality Diagnostic for Candidate Recurrences
- [relational-atlas-lean](https://github.com/dicipler-pixel/relational-atlas-lean/blob/main/README.md) · The Operator-First Relational Atlas — Lean proofs
- [rhythm-game](https://github.com/dicipler-pixel/rhythm-game) · README.md unavailable at default-branch root
- [rhythm-game-one](https://github.com/dicipler-pixel/rhythm-game-one/blob/main/README.md) · rhythm-game-one
- [seiberg-witten-lean](https://github.com/dicipler-pixel/seiberg-witten-lean/blob/main/README.md) · Seiberg–Witten Lean
- [small-diophantine-lean](https://github.com/dicipler-pixel/small-diophantine-lean/blob/main/README.md) · Small Diophantine equations — Lean certificates
- [spectral-stability-lean](https://github.com/dicipler-pixel/spectral-stability-lean/blob/main/README.md) · Spectral Stability Across Obstruction Interfaces in Geometric Transport Systems — Lean proofs
- [spectral-stress-lean](https://github.com/dicipler-pixel/spectral-stress-lean/blob/main/README.md) · Spectral Stress on a Conservative Matrix Field — Lean proofs
- [sqrt-lower-bound-lean](https://github.com/dicipler-pixel/sqrt-lower-bound-lean/blob/main/README.md) · Square-root growth of operator entanglement — the lower bound in Lean
- [square-case-lean](https://github.com/dicipler-pixel/square-case-lean/blob/main/README.md) · The Square Case — four-body wall proofs in Lean
- [suns-lean](https://github.com/dicipler-pixel/suns-lean/blob/main/README.md) · Transient Structure at Solar Rigidity Interfaces and the Exceptional Point of the Dynamo Wave: An Operator-First Study of the Sun — Lean proofs
- [TauCeti](https://github.com/dicipler-pixel/TauCeti/blob/main/README.md) · Tau Ceti
- [TauCetiRoadmap](https://github.com/dicipler-pixel/TauCetiRoadmap/blob/main/README.md) · Tau Ceti Roadmap
- [three-body-lean](https://github.com/dicipler-pixel/three-body-lean/blob/main/README.md) · The Three-Body Problem, Operator-First: A Complete Spectral Anatomy of Relational Transport on the Shape Sphere — Lean proofs
- [upg-lean](https://github.com/dicipler-pixel/upg-lean/blob/main/README.md) · Universal Projector Geometry — Lean proofs
- [votkp-lean](https://github.com/dicipler-pixel/votkp-lean/blob/main/README.md) · VOTKP: The Vector of Traits Kept under Peeling — Lean proofs
- [what-russell-saw-lean](https://github.com/dicipler-pixel/what-russell-saw-lean/blob/main/README.md) · What Russell Saw — Lean proofs
- [what-tesla-saw-lean](https://github.com/dicipler-pixel/what-tesla-saw-lean/blob/main/README.md) · What Tesla Saw — Lean proofs
- [what-the-neutrino-state-must-keep](https://github.com/dicipler-pixel/what-the-neutrino-state-must-keep/blob/main/README.md) · What the Neutrino State Must Keep
- [what-transport-keeps-lean](https://github.com/dicipler-pixel/what-transport-keeps-lean/blob/main/README.md) · What Transport Keeps — Lean proofs
- [yang-mills-lean](https://github.com/dicipler-pixel/yang-mills-lean/blob/main/README.md) · Retained Geometry and Certified Gauge Cutoffs

