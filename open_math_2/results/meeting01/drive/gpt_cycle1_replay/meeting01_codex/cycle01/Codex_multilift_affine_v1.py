# SCRIPT: Codex_multilift_affine_v1
# Reject any claimed affine minimum if direct integer difference counting fails.
# Compute the strongest arc over every affine map of three supplied prime-251 circles; every circular shift is included.
from pathlib import Path
from math import gcd,isqrt
from itertools import combinations
from collections import Counter
import numpy as np
root=Path(__file__).resolve().parent.parent
for line in (root/'Codex_supplement_v1.txt').read_text().splitlines():
    if '_p251 ' not in line:continue
    name,ks,ds,data=line.split()
    v={'Singer':63253,'Bose':63000,'Ruzsa':62750}[name.split('_')[0]]
    a=np.array(list(map(int,data.split(','))),dtype=np.int64);n=len(a)
    assert len({(int(x)-int(y))%v for x in a for y in a if x!=y})==n*(n-1)
    units=np.fromiter((u for u in range(1,v) if gcd(u,v)==1),dtype=np.int64)
    targets=[(b,t) for b in (1,2,3) for t in sorted({round(np.sqrt(n)/4),round(np.sqrt(n)/2),round(np.sqrt(n)),round(1.5*np.sqrt(n))})]
    best={key:(v,None,None) for key in targets}
    for lo in range(0,len(units),256):
        batch=units[lo:lo+256]
        rows=np.sort((batch[:,None]*a)%v,axis=1)
        for b,t in targets:
            j=(t-1)*(b+2)
            if j>=n:continue
            delta=np.roll(rows,-j,axis=1)-rows
            delta[:,-j:]+=v
            u,i=np.unravel_index(delta.argmin(),delta.shape)
            L=int(delta[u,i])
            if L<best[b,t][0]:best[b,t]=(L,int(batch[u]),int(rows[u,i]))
    for b,t in targets:
        L,u,r=best[b,t]
        orig=sorted((int(x)*u-r)%v for x in a)
        chosen=orig[:(t-1)*(b+2)+1:b+2]
        assert chosen[0]==orig[0]==0 and chosen[-1]==L
        final=orig+[v+x for x in chosen]; K=n+t; D=final[-1]
        groups={}
        for i,j in combinations(range(K),2):
            d=final[j]-final[i];groups.setdefault(d,[]).append(j-i)
        assert set(d for d,g in groups.items() if len(g)>1)=={v}|{y-x for x,y in combinations(chosen,2)}
        assert len(groups[v])==t and all(all(y-x>b for x,y in zip(sorted(g),sorted(g)[1:])) for g in groups.values())
        seq=sorted(d for d,rs in groups.items() for _ in rs)
        good=True
        for lis in [seq,[D+1-z for z in reversed(seq)]]:
            run=0
            for i,z in enumerate(lis,1):
                run+=z;good &= 2*run>=i*(i+1)
        print(name,'units',len(units),'n',n,'b',b,'t',t,'arc',L,'unit',u,'root',r,'gain',K*K-D,'scale',f'{(K*K-D)/K**1.5:.6f}','tails',int(good),flush=True)
