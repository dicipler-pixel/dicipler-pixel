# SCRIPT: global1_verify
# Accept only a realizable first moment vector at D and a valid nonnegative dual charging strictly above D-1.
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,accumulate
from math import log
base=Path(__file__).resolve().parent
rows=[]
for k in range(8,41):
    rec=json.loads((base/'global1_cert'/f'{k}.json').read_text())
    D=rec['D']; v=list(map(F,rec['gap_half']));g=[v[min(i,k-2-i)] for i in range(k-1)]
    a=[0,*accumulate(g)];assert sum(g)==D and min(g)>=1
    E=list(combinations(range(k),2))
    d=[a[j]-a[i] for i,j in E]
    for tail in [sorted(d),sorted(D+1-x for x in d)]:
        for j,s in enumerate(accumulate(tail),1):assert s>=j*(j+1)//2
    loads=[F(0)]*len(v);bound=F(0);weight=[0]*len(v)
    for i in range(k-1):weight[min(i,k-2-i)]+=1
    for lam,up,ids in rec['dual']:
        lam=F(lam);assert lam>=0 and len(ids)==len(set(ids))
        m=len(ids);bound+=lam*m*(m-1 if up else m+1)/2
        for t in range(k-1):
            l=sum(E[e][0]<=t<E[e][1] for e in ids)
            loads[min(t,k-2-t)]+=lam*(m-l if up else l)
    assert all(x<=c for x,c in zip(loads,weight)) and D-1<bound<=D
    for i in range(1,k-1):
        S=[n for n in range(i,D-(k-1-i)+1) if not(abs(2*i-(k-1))<=1 and 2*n==D)]
        assert F(sum(S[:2]),2)<=a[i]<=F(sum(S[-2:]),2)
    rows.append((k,k*k-D))
print('exact optimum certificates',len(rows))
for rr in (rows,rows[12:]):
    xx=[log(x) for x,y in rr];yy=[log(y) for x,y in rr]
    xm=sum(xx)/len(xx);ym=sum(yy)/len(yy)
    print('descriptive slope',rr[0][0],rr[-1][0],sum((x-xm)*(y-ym) for x,y in zip(xx,yy))/sum((x-xm)**2 for x in xx))
