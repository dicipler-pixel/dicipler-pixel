# SCRIPT: replication
# Reject the claimed rank distribution on any discrepancy with exact multiplicities, family properties or endpoint census.
from pathlib import Path
from math import isqrt
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import combinations
import subprocess,sys
here=Path(__file__).resolve().parent
before=here.parent/'meeting01_codex'
subprocess.run([sys.executable,str(before/'Codex_flux_nine_v1.py')],check=True)
print('p k G D min excess max excess adjacent_pairs two_apart_pairs',flush=True)
for p in range(7,252,4):
    if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
    k=p+1
    T=lambda n:n*(n+1)//2
    G=-(-max([F(3*(k+1),8)]+[F(T(h*k-T(h)),h*(h+1)*(3*k-2*h-1)//6) for h in range(1,k)])//1)
    G=max(int(G),p-isqrt(3*p)+2); D=p*G
    vals=[h*G for h in range(1,k) for i in range(k-h)]
    for seq in [vals,[D+1-v for v in reversed(vals)]]:
        t=0
        for m,v in enumerate(seq,1):
            t+=v
            assert t>=T(m)
    sums=[0]*k;hist=Counter(); excess=[]
    for s in range(p):
        a=[i*G+((i+s)**2%p)-(s*s%p) for i in range(k)]
        assert a[0]==0 and a[-1]==D and all(x<y for x,y in zip(a,a[1:]))
        sums=[x+y for x,y in zip(sums,a)]
        seen={}
        for h in range(1,k):
            for i in range(k-h):
                d=a[i+h]-a[i]
                if d in seen:
                    for j in seen[d]:hist[h-j]+=1
                    seen[d].append(h)
                else:seen[d]=[h]
        excess.append(T(k-1)-len(seen))
    assert set(hist)<={1,2} and sums==[p*G*i for i in range(k)]
    print(p,k,G,D,min(excess),max(excess),hist[1],hist[2],flush=True)
    if p==251:assert (min(excess),max(excess),hist[1],hist[2])==(4119,4334,1059047,644)
