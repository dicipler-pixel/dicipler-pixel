# SCRIPT: Codex_Cycle_C_Adjacent_v1
# Kill an adjacent-rank-only proof if an explicit distribution respecting every
# sampled constraint and every global subset inequality on its means has a
# quarter-power discrepancy. The preregistered source is the increasing
# nonmultiples-of-three gap sequence and the equiprobable reversed sequence.
from fractions import Fraction
from itertools import accumulate
from collections import Counter

def triangular(n):
    return n*(n+1)//2

def profile(k,b):
    n=k-1
    gaps=[3*(i//2)+(i%2)+1+3*b for i in range(n)]
    d=sum(gaps)
    assert gaps[0]>0
    means=[Fraction(gaps[i]+gaps[n-i-1],2) for i in range(n)]
    spanmeans=[Fraction(0),*accumulate(means)]
    mu=sorted(spanmeans[j]-spanmeans[i] for i in range(k) for j in range(i+1,k))
    for tail in [mu,[d+1-x for x in reversed(mu)]]:
        if any(total<triangular(h) for h,total in enumerate(accumulate(tail),1)):
            return None
    collisions=[]
    for a in (list(accumulate(gaps,initial=0)),list(accumulate(reversed(gaps),initial=0))):
        last=set()
        all_spans=[]
        for r in range(1,k):
            spans=[j-i for i,j in zip(a,a[r:])]
            cur=set(spans)
            assert len(cur)==len(spans) and cur.isdisjoint(last)
            last=cur;all_spans+=spans
        collisions.append(len(all_spans)-len(set(all_spans)))
    assert collisions[0]==collisions[1] and spanmeans[-1]==d
    return d,k*k-d,min(means),max(means),collisions[0]

print('k b D deficit min_mean max_mean excess_collisions')
for k in list(range(8,41))+[65,129,257]:
    for b in range(k):
        row=profile(k,b)
        if row:
            print(k,b,*row)
            break
    else:
        raise AssertionError(k)
