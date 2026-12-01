# Open Math expedition · Compatible capacity in ordinary interval Sidon sets

## Launch instruction

Run this as a research investigation on Erdős problem 30. Let h(N) be the largest cardinality of a Sidon subset of {0,…,N−1}, with all unordered pair sums, including doubles, distinct. The prize asks whether h(N)=√N+Oε(N^ε) for every ε>0. Attack the upper estimate first on this route. A finite cyclic witness or a smaller coefficient of N^(1/4) answers a different question. Keep such results with their actual scope.

Give every member the same materials: the Light Ledger, Gravity Ledger, VOTKP, matrix work, Operator-First Atlas and end guides, geometry instruments, and the Sidon controls. Let each member choose a route and bring back every checked mechanism, failed detector, unexplained observation and unresolved proof step. Pair each construction with a critic. Maintain one common record of sign conventions, seed coordinates, interval endpoints, coordinate symmetries, and the definition of replacement. Work on intervals throughout, with 312 and 319 as positive cyclic controls.

## The baseline shortcut

The picture gives (100−3)(100−6)=100(100−3−6)+18. The transferable operation is to evaluate a known baseline and account exactly for its deficit. For an interval Sidon seed A of size k, let X have as columns the zero-extended indicators of A+j for j=0,…,m−1. Let D contain the positive differences of A and put Hᵢⱼ=1 when i≠j and |i−j| is absent from D, zero otherwise. With J the all-ones matrix,

**XᵀX = (k−1)I + J − H.**

The diagonal counts k marks. An off-diagonal overlap is 0 or 1 by Sidonicity. If b=X1 records all window occupancies, then Σb=km and Σb²=km+m(m−1)−2Σ₍₁≤d<m,d∉D₎(m−d). This recovers a pair-overlap ledger of the kind seen in classical smoothing bounds. Homometric seeds have identical Gram matrices for every m. Every eigenvalue-only or Gram-only reading must agree on them. Comparing spectra of individual matrices will not restore their lost endpoint labels.

Light Ledger contributes the choice of probe after a scalar response is silent. Gravity Ledger edition 7 §9 contributes the baseline and Gram-form question: specify exactly what an operator statistic is invariant under. VOTKP §§20.5 and 25.3 contribute the distinction between shared resource, distinguishable channels and jointly attainable channels. Here the chosen probe is a triangle count, the resource is unused distances, and the intervention is adding marks inside a fixed interval. No physical force, energy conversion or bath model is assumed.

## Define the target of the measurement

For a fixed integer window W and Sidon seed A⊂W, let cⱼ count unordered j-element subsets S⊂W∖A for which A∪S is Sidon. Thus c₀=1, c₁ counts individual options, c₂ counts compatible pairs, and max{j:cⱼ>0} is the remaining attainable capacity with the seed held fixed. Keep enough data to reconstruct which options survived, even when two counts agree.

Control in [0,39]: A={0,1,5,7,15,18}, B={0,1,3,8,14,18}. Both have 24 unused positive distance bins and five legal next marks. A has c₂=0; B has c₂=1, witnessed by {30,39}. The labelled count of triangles (x,x+1,x+5) separates them.

Harder control in [−10,41] (equivalently translate everything by 10): A={0,2,7,18,22,31}, B={0,2,15,20,24,31}. Both have the same full pair spectrum, nine admissible next marks and zero triangles at the (1,5) and (−1,−5) probes. A has c₂=0. B has one compatible pair, {−6,34}. Their maximum attainable total sizes are respectively seven and eight, since two distinct compatible pairs would already be necessary for any triple. Neither result gives h(52) for unrestricted seeds.

## What our run actually covered

Enumerate six distinct marks of integer diameter 15 through 40 inclusive. Fix the first mark at zero, the last at its diameter D, and take the lexicographically smaller of each ruler and its reflection. Group by the full list of positive differences. We found 66,457 Sidon rulers up to these symmetries, 66,426 different spectra, and 31 ambiguous spectra, each shared by two representatives. Use the symmetric window [−p,D+p] for both members. This makes the extension counts invariant under reflection. The probe is the sorted pair of triangle counts in both orientations.

| Padding p | Homometric pairs tested | Equal c₁ | Equal c₁ and different c₂ | Of those, missed by the (1,5) probe |
|---:|---:|---:|---:|---:|
| 5 | 31 | 18 | 8 | 7 |
| 10 | 31 | 21 | 14 | 13 |
| 15 | 31 | 23 | 16 | 15 |
| 20 | 31 | 20 | 16 | 13 |
| 25 | 31 | 22 | 20 | 17 |

A second test selected probes greedily on the 14 ambiguous spectra of diameter ≤30. Maximize the number of remaining pairs separated, breaking ties by smaller upper offset and then smaller lower offset. The probes (2,8), (3,14), (4,10), (1,8) separated all 14 training pairs and just 3 of the 17 larger-diameter pairs. This measures discrimination between seeds; it is not a trained predictor for c₂. These are exhaustive bounded populations, not random samples, and larger-diameter dilations can be related. Absolute offsets transfer poorly in this test.

An independent fixed-endpoint control uses [0,36]: {0,2,6,16,28,36} and {0,2,10,14,30,36}. Each has ten single additions, and only the second admits a pair, {17,35}. Do not fold reflections of a seed inside an asymmetric extension window without also reflecting the window.

## Exact next instrument: the hypergraph of forbidden additions

Start with the c₁ individually legal candidate sites U. For every inclusion-minimal S⊂U that breaks Sidonicity of A∪S, store S, the colliding mark pairs, and the old endpoints involved. Each collision is an equality between two different unordered sums. Its support contains at most four total marks. Consequently every minimal forbidden set of additions has size at most four, and cⱼ is precisely the number of j-element subsets avoiding every stored forbidden set. This is an exact finite reduction. Constructing or controlling the hypergraph uniformly is the hard step.

Pairs alone can miss a forbidden triple: take A={0,3}, candidates {1,7,8}. All pairs fit, but 0+8=1+7. Even testing every triple can miss a forbidden quadruple: A={0,2}, candidates {8,9,12,13}. Every proper subset fits, but 8+13=9+12. Use both as unit tests.

A concrete bound worth testing: if the minimal forbidden sets admit a matching of ν pairwise disjoint edges in U, every feasible extension omits at least ν sites. Thus its size is ≤|U|−ν. For matched sizes e₁,…,eν the coefficient of zʲ in (1+z)^(|U|−Σeᵢ) times the product of ((1+z)^eᵢ−z^eᵢ) bounds cⱼ from above. This follows by counting choices that avoid the matched edges alone. Overlaps between obstructions can make this bound very weak. Measure that slack. The elementary reduction and bound carry no literature-priority claim.

## Directions and kill tests for the next team

1. Independently replay the two capacity controls, census, and hypergraph examples with a verifier using unordered sums including doubles. Freeze a larger test band before choosing additional probes. Group tests by dilation family and window placement, and distinguish seed identification from prediction of future capacity.
2. Use geometry to choose relative or adaptive triangle probes. Compare against fixed offsets, endpoint-labelled incidences and a full reconstruction baseline. Report probe budget and per-query cost. A full-distance anchor can encode the whole ruler; account for information used.
3. Build minimal forbidden sets and compare three bounds against exact cⱼ on small windows: the pair-conflict graph alone, the full rank-four hypergraph, and a matching or fractional cover bound. Return examples where pairs tie and larger obstructions split the outcome.
4. Pursue the uniform step. In an interval of N sites every putative large ruler contains many smaller seeds. For s<k, the exact identity Σ over all s-mark Sidon seeds A of cₖ₋ₛ(A) = binom(k,s) times the number of k-mark rulers counts every ruler with a distinguished seed. Specify how to force that sum to vanish above a proposed threshold, or obtain a sufficiently sharp upper bound below binom(k,s). A single trapped seed says nothing about all k-mark rulers.
5. Try the signed spectral, shared-fold, cyclic-cut, packing, moment and multiscale routes in the existing atlas. Require a witnessed failure mode, a positive control, and a target inequality with quantifiers. Keep free-choice routes open. Preserve parameters of every complete search and distinguish timeouts from exhausted families.

## Interpreting the attached Open Math transcript

The pasted log is a collection of member reports. The repository sources, certificate files, checksums and formal build for smwzciamz were not attached here. No remote verdict was issued in this run.

- m7: treat the reported 0.942809491151629 as an attributed certificate replay pending source and scope verification. Record the precise definition of γ, normalization, inequalities checked, error term, theorem connecting them to h(N), Lean dependencies and original author/version. An improved quarter-power coefficient still has quarter-power error. Compare the 2026 Carter–O’Bryant–Tao preprint at https://arxiv.org/abs/2610.36207 with the journal baseline at https://doi.org/10.1007/s10474-024-01499-8. Do not credit the swarm with originating a certificate it replayed.
- m14: distinguish the mark polynomial F from its power polynomial FF*, which already has a factorization. Any uniqueness proof based on irreducibility of F applies to the specified ordinary difference data and those particular controls. That proof cannot exclude homometric pairs at all comparable sizes. For winding, first fix the translation convention and exclude unit-circle zeros.
- m13: we re-enumerated unit multipliers and all cuts of the actual 312 and 319 rulers. Minimum interval diameters were 203 and 214 respectively. A cut of diameter D occupies D+1 interval sites. For the claimed general transfer, inspect what “weak Sidon” means in the Lean file: a definition allowing doubles to collide is insufficient. Cyclic Sidonicity including doubles does transfer to integer lifts of distinct residues.
- m4, m5, m9: preserve the separate scopes of finite exact values, filters for unrealizable autocorrelations, and exclusions of affine symmetry. Verify files before promoting the quoted searches to checked results. None of those reported statements raises or lowers the interval exponent.

## Matching-bound pilot on the hard control

The replay below also computes the maximum matching exactly by dynamic programming over used vertices and enumerates every independent subset. For the two diameter-31 seeds in the displayed order:

minimal obstructions by size, pair upper bound, exact, matching upper bound: ([36, 0, 0], 1, 1, 5)
minimal obstructions by size, pair upper bound, exact, matching upper bound: ([35, 0, 0], 2, 2, 5)

A matching need not explain the full loss of capacity. An upper bound claiming sharpness has to survive this comparison.

## Reproduce this expedition

Copy the following Python 3 block to run.py and run python run.py. It uses the standard library. The tests use exact integer arithmetic. The script prints the census, transfer scores, controls and independent consistency checks.


```python
from itertools import combinations
from collections import defaultdict, Counter
def signature(a):
 d=[y-x for x,y in combinations(a,2)]
 return tuple(sorted(d)) if len(set(d))==len(d) else ()
def triangle(a,u,w):
 return sum(x+u in a and x+w in a for x in a)
def census(a,lo,hi):
 def ok(t):return bool(signature(sorted((*a,*t))))
 v=tuple(x for x in range(lo,hi+1) if x not in a and ok((x,)))
 pairs=tuple(t for t in combinations(v,2) if ok(t))
 return v,pairs
def main():
 by=defaultdict(list); ns=0
 for D in range(15,41):
  for interior in combinations(range(1,D),4):
   a=(0,*interior,D)
   if a>tuple(D-x for x in reversed(a)):continue
   f=signature(a)
   if f:by[f].append(a);ns+=1
 families=[g for g in by.values() if len(g)>1]
 print('normalized',ns,'classes',len(by),'ambiguous families',len(families),'hist',dict(Counter(map(len,families))))
 for pad in (5,10,15,20,25):
  mode='symmetric'
  rows=[];tests=Counter()
  for g in families:
   for a,b in combinations(g,2):
    D=a[-1];lo,hi=-pad,D+pad
    va,pa=census(a,lo,hi);vb,pb=census(b,lo,hi)
    sig=lambda s:(triangle(s,1,5),triangle(s,-1,-5))
    # use an orientation-independent probe on reflection classes
    t=lambda s:tuple(sorted(sig(s)))
    eq1=len(va)==len(vb);eq2=len(pa)==len(pb);eq3=t(a)==t(b)
    tests['pairs']+=1;tests['same_c1']+=eq1;tests['different_c2_among_same_c1']+=eq1 and not eq2
    tests['same_probe_among_those']+=eq1 and not eq2 and eq3
    if eq1 and not eq2 and eq3:rows.append((D,a,b,len(va),len(pa),len(pb),t(a)))
  print(mode,pad,dict(tests),'first missed',min(rows) if rows else None)
 # Fit distance offsets on D<=30; freeze before scoring D>30.
 def response(a,u,w):
  return tuple(sorted((triangle(a,u,w),triangle(a,-u,-w))))
 train=[(g[0],g[1]) for g in families if g[0][-1]<=30]
 test=[(g[0],g[1]) for g in families if g[0][-1]>30]
 probes=[]
 left=train[:]
 while left:
  picks=[(sum(response(a,u,w)!=response(b,u,w) for a,b in left),-w,-u) for w in range(2,31) for u in range(1,w)]
  count,mw,mu=max(picks)
  if not count:break
  u,w=-mu,-mw;probes.append((u,w))
  left=[(a,b) for a,b in left if response(a,u,w)==response(b,u,w)]
 print('training',len(train),'probes',probes,'separated',len(train)-len(left))
 print('held out',len(test),'separated',sum(any(response(a,u,w)!=response(b,u,w) for u,w in probes) for a,b in test))
 a=(0,2,7,18,22,31);b=(0,2,15,20,24,31)
 print('hard witness',census(a,-10,41),census(b,-10,41))
 print('original',*[census(a,0,39) for a in [(0,1,5,7,15,18),(0,1,3,8,14,18)]])
def independent_checks():
 from itertools import combinations_with_replacement as sums
 from math import gcd
 def valid(a):
  return len({x+y for x,y in sums(a,2)})==len(a)*(len(a)+1)//2
 for a,voters in [((0,3),(1,7,8)),((0,2),(8,9,12,13))]:
  assert not valid(a+voters)
  assert all(valid(a+t) for t in combinations(voters,len(voters)-1))
 for a,lo,hi,expected in [
  ((0,1,5,7,15,18),0,39,()),((0,1,3,8,14,18),0,39,((30,39),)),
  ((0,2,7,18,22,31),-10,41,()),((0,2,15,20,24,31),-10,41,((-6,34),)),
  ((0,2,6,16,28,36),0,36,()),((0,2,10,14,30,36),0,36,((17,35),))]:
  unused=sorted(set(range(lo,hi+1))-set(a))
  assert tuple(t for t in combinations(unused,2) if valid(a+t))==expected==census(a,lo,hi)[1]
 for v,a,goal in [(312,[0,27,33,71,88,91,99,100,139,153,175,185,209,216,232,234],203),(319,[5,76,121,125,139,140,169,179,205,226,239,246,248,251,301,307],214)]:
  assert min(v-max((y-x)%v for x,y in zip(b,b[1:]+b[:1])) for u in range(1,v) if gcd(u,v)==1 for b in [sorted(u*x%v for x in a)])==goal
 print('Independent unordered-sum controls, sharp arity examples and both cyclic cut checks passed.')
if __name__=='__main__':
 main()
 independent_checks()

from itertools import combinations
from math import comb
def valid(a):
 return len({abs(x-y) for x,y in combinations(a,2)})==comb(len(a),2)
def benchmark(a):
 V=tuple(x for x in range(-10,42) if x not in a and valid(a+(x,)))
 E=[]
 for r in range(2,5):
  for t in combinations(V,r):
   if not valid(a+t) and not any(e.issubset(t) for e in E):E.append(frozenset(t))
 def alpha(edges):return max(r for r in range(len(V)+1) if any(all(not e.issubset(t) for e in edges) for t in combinations(V,r)))
 match={0:0}
 for e in E:
  bit=sum(1<<V.index(x) for x in e)
  for used,k in tuple(match.items()):
   if not used&bit:match[used|bit]=max(k+1,match.get(used|bit,0))
 return [sum(len(e)==r for e in E) for r in [2,3,4]],alpha([e for e in E if len(e)==2]),alpha(E),len(V)-max(match.values())
for a in [(0,2,7,18,22,31),(0,2,15,20,24,31)]:print('minimal obstructions by size, pair upper bound, exact, matching upper bound:',benchmark(a))

```
