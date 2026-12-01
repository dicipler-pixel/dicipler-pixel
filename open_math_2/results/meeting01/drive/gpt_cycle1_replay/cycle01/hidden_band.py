# SCRIPT: hidden_band
# Reject single-mark global capacity as a support test even with integral band checks and pointwise tails if a distribution of wholly invalid configurations satisfies all three.
from fractions import Fraction as F
from itertools import product,combinations
from math import lcm
from collections import Counter,defaultdict
def geometry(b):
    old=tuple(map(F,[0,10,12,17,19,50]))
    want=Counter({F(2):2,F(7):2})
    for _ in range(b):
        n=1
        while True:
            done=False
            for j in range(1,2**n,2):
                x=17+F(j,2**n)
                if x in old:continue
                a=tuple(sorted((*old,x)))
                ds=Counter(y-x for x,y in combinations(a,2))
                if Counter({s:v for s,v in ds.items() if v>1})==want:
                    old=a;done=True;break
            if done:break
            n+=1
    return old
def test(b,q):
    base=geometry(b);k=len(base);M=k*(k-1)//2;C=lcm(*(z.denominator for z in base))*(M+2*q+1)
    groups=defaultdict(Counter);sizes=Counter();n=0
    for u,v,w in product(range(q),repeat=3):
        z=v+w-u
        if z not in range(q):continue
        e={10:u,12:v,17:w,19:z}
        a=[int(C*x)+e.get(x,0) for x in base];D=a[-1];labels=defaultdict(list)
        for i,j in combinations(range(k),2):labels[a[j]-a[i]].append(j-i)
        dup=[sorted(l) for l in labels.values() if len(l)>1]
        assert len(dup)==2 and all(len(l)==2 and l[1]-l[0]==b for l in dup)
        ds=sorted(d for d,rs in labels.items() for _ in rs)
        for tail in [ds,[D+1-x for x in reversed(ds)]]:
            tot=0
            for j,d in enumerate(tail,1):
                tot+=d;assert 2*tot>=j*(j+1)
        for i,x in enumerate(a):
            sizes[i,x]+=1
            groups[i,x].update(ds)
        n+=1
    assert all(max(counts.values())<=sizes[key] for key,counts in groups.items())
    print('rank window',b-1,'separation',b,'k',k,'D',D,'atoms',n,'mark events',len(groups),'every atom non-Sidon')
if __name__=='__main__':
    for b in (1,2,3,4,8):test(b,4)
