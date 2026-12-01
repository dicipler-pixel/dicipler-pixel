# SCRIPT: pointwise
# Reject adjacent bans plus pointwise mean-test rows as a proof of L<=32 if any accepted tuple exceeds it.
from collections import Counter
from itertools import combinations
from fractions import Fraction

def run(k,D):
    stats=Counter()
    targets={}
    best={}
    def extend(a,rows):
        if len(a)==k:
            vals=sorted(y-x for x,y in combinations(a,2))
            M=len(vals)
            def tail_ok(seq):
                s=0
                for j,x in enumerate(seq,1):
                    s+=x
                    if 2*s<j*(j+1):return False
                return True
            feasible=tail_ok(vals) and tail_ok([D+1-v for v in reversed(vals)])
            b=min((j-i for i in rows for j in rows if j>i and rows[j]&rows[i]),default=k)-1
            g=[y-x for x,y in zip(a,a[1:])]
            L=2*(g[0]+g[-1])+g[1]+g[-2]
            for width in range(1,min(b,3)+1):
                for mode in range(1+feasible):
                    t=width,mode
                    stats[t]+=1
                    if t not in best or L>best[t]:
                        best[t]=L;targets[t]=a
            return
        n=len(a)
        for x in ([D] if n==k-1 else range(a[-1]+1,D-(k-2-n))):
            new={n-i:1<<(x-v) for i,v in enumerate(a)}
            if any(f & (rows.get(r,0)|rows.get(r-1,0)|rows.get(r+1,0)) for r,f in new.items()):continue
            extend(a+(x,),{r:rows.get(r,0)|f for r,f in new.items()})
    extend((0,),{})
    for key in sorted(stats):print(k,D,*key,stats[key],best[key],*targets[key])
print('k D bandwidth pointwise rows maximum_L witness')
run(9,48)
