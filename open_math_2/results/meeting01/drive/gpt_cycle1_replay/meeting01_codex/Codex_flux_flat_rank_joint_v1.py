# SCRIPT: Codex_flux_flat_rank_joint_v1
# Reject the combined obstruction if any sampled phase fails rank injection, ordering, or the exact global lower/upper inequalities on the means.
from itertools import combinations
from fractions import Fraction
from math import ceil,isqrt

def check(p):
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    k=p+1
    def threshold(r):
        n=r*k-r*(r+1)//2
        total=r*(r+1)*(3*k-2*r-1)//6
        return Fraction(n*(n+1),2*total)
    g_min=ceil(max(Fraction(3*(k+1),8),max(threshold(r) for r in range(1,k))))
    g=max(g_min,p-isqrt(3*p)+2)
    D=p*g
    means=[r*g for r in range(1,k) for _ in range(k-r)]
    for seq in (means,[D+1-z for z in reversed(means)]):
        total=0
        for m,x in enumerate(seq,1):
            total+=x
            assert 2*total>=m*(m+1)
    sums=[0]*k
    collision_counts=[]
    quadratic=[i*i%p for i in range(p)]
    for phase in range(p):
        a=[i*g+quadratic[(i+phase)%p]-quadratic[phase] for i in range(k)]
        assert (a[0],a[-1])==(0,D) and all(x<y for x,y in zip(a,a[1:]))
        for h in range(1,k):
            assert len({a[i+h]-a[i] for i in range(k-h)})==k-h
        sums=[s+x for s,x in zip(sums,a)]
        collision_counts.append(len(means)-len({y-x for x,y in combinations(a,2)}))
    assert all(s==p*i*g for i,s in enumerate(sums))
    return k,g_min,g,D,min(collision_counts),max(collision_counts)

print('k lower_upper_threshold slope D min_duplicate_entries max_duplicate_entries')
for p in (7,11,19,31,43,59,127,251):
    print(*check(p))
