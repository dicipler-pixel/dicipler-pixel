# SCRIPT: Codex_multilift_tail_seek_v1
# Stop with a witness only after directly checking all bounded subset tails, all label collisions,
# and a strictly positive signed gain at sixteen copies. A bounded failure has no exclusion meaning.
from pathlib import Path
from itertools import combinations
from math import gcd
import numpy as np
root=Path(__file__).resolve().parent.parent
for line in (root/'Codex_supplement_v1.txt').read_text().splitlines():
    if '_p251 ' not in line:continue
    name,_,_,data=line.split()
    v={'Singer':63253,'Bose':63000,'Ruzsa':62750}[name.split('_')[0]]
    a=np.array(list(map(int,data.split(','))),dtype=np.int64);n=len(a);t=16;stride=3
    K=n+t; j=(t-1)*stride
    ii,jj=np.triu_indices(K,1);m=len(ii)
    T=(np.arange(1,m+1,dtype=np.int64)*np.arange(2,m+2,dtype=np.int64))//2
    units=np.array([u for u in range(1,v) if gcd(u,v)==1]); np.random.default_rng(3007).shuffle(units)
    best=None;N=0
    for u in units:
        row=np.sort((a*u)%v);deltas=np.roll(row,-j)-row;deltas[-j:]+=v
        cand=np.flatnonzero(v+deltas<K*K)
        for i in cand:
            r=row[i]; ar=np.sort((row-r)%v);chosen=ar[:j+1:stride]
            D=v+chosen[-1];xs=np.r_[ar,v+chosen]
            ds=xs[jj]-xs[ii]; sd=np.sort(ds)
            low=np.cumsum(sd)-T;high=np.cumsum(D+1-sd[::-1])-T
            N+=1
            if low.min()>=0 and high.min()>=0:
                expected={int(y-x) for x,y in combinations(chosen,2)}|{v}
                vals,cnts=np.unique(ds,return_counts=True)
                assert set(vals[cnts>1])==expected and cnts[vals==v][0]==t
                for z in expected:
                    h=np.sort((jj-ii)[ds==z])
                    assert np.all(np.diff(h)>=stride-1)
                rec=(int(K*K-D),int(u),int(r),int(D))
                if best is None or rec>best:
                    best=rec
                    print(name,'checked',N,'witness',rec,'K',K,'scale',rec[0]/K**1.5,flush=True)
            if N>=6000:break
        if N>=6000:break
    print(name,'total',N,'best',best,flush=True)
