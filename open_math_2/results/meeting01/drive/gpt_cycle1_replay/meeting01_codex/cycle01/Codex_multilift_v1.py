# SCRIPT: Codex_multilift_v1
# Kill the rank-window construction if direct recomputation finds an unpredicted repeated span or an in-band repeat.
# Classify positive signed examples as finite observations unless a uniform positive scaled deficit is proved on an infinite subsequence.
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt
import re
root=Path(__file__).resolve().parent.parent

def audit(a,v,t,stride):
    n=len(a); j=(t-1)*stride; K=n+t
    L,start=min(((a[(i+j)%n]-a[i])%v,i) for i in range(n))
    ar=sorted((x-a[start])%v for x in a); chosen=ar[0:j+1:stride]
    marks=ar+[v+x for x in chosen]; D=marks[-1]; assert D==v+L and len(marks)==K
    rep=defaultdict(list); lens=[]
    for i,z in enumerate(marks):
        for i0 in range(i):
            d=z-marks[i0];rep[d].append(i-i0);lens.append(d)
    dup={z:sorted(h) for z,h in rep.items() if len(h)>1}
    assert len(dup)==t*(t-1)//2+1 and len(dup[v])==t
    assert set(dup)=={v}|{y-x for x,y in combinations(chosen,2)}
    assert all(y-x>=stride-1 for hs in dup.values() for x,y in zip(hs,hs[1:]))
    low=hi=0
    for i,d in enumerate(sorted(lens),1):
        low+=d
        if low<i*(i+1)//2:break
    low_ok=(low>=i*(i+1)//2 and i==len(lens))
    for i,d in enumerate(sorted(lens,reverse=True),1):
        hi+=D+1-d
        if hi<i*(i+1)//2:break
    hi_ok=(hi>=i*(i+1)//2 and i==len(lens))
    return L,low_ok and hi_ok

print('source n v b t arc K D signed_gain scaled_gain exact_tail_check')
checks=0;records=0;summary=defaultdict(list);near=defaultdict(list)
for file in ('RULERS_01.txt','Codex_supplement_v1.txt'):
    for line in (root/file).read_text().splitlines():
        if not line or line.startswith('#'):continue
        name,ks,ds,blob=line.split()
        family=name.split('_')[0].lower()
        if family not in ('singer','bose','ruzsa'):continue
        p=int(re.findall(r'\d+',name)[-1])
        v={'singer':p*p+p+1,'bose':p*p-1,'ruzsa':p*(p-1)}[family]
        a=list(map(int,blob.split(','))); n=len(a)
        assert len({(x-y)%v for x in a for y in a if x!=y})==n*(n-1)
        for b in (1,2,3):
            data=[]
            for t in range(2,min(2*isqrt(n)+2,(n-1)//(b+2))+2):
                j=(t-1)*(b+2)
                if j>=n or t*t>4*n:continue
                arc=min((a[(i+j)%n]-a[i])%v for i in range(n))
                K=n+t;D=v+arc;gain=K*K-D
                data.append((t,arc,K,D,gain));records+=1
            if not data:continue
            # For positive gains largest gain/K^(3/2) can be compared by squaring.
            best=max(data,key=lambda row:(row[4]>=0, (1 if row[4]>=0 else -1)*Fraction(row[4]*row[4],row[2]**3)))
            at_sqrt=min(data,key=lambda row:abs(row[0]**2-n))
            summary[family,b].append((n,best[4]/best[2]**1.5,best))
            near[family,b].append((n,at_sqrt[4]/at_sqrt[2]**1.5,at_sqrt))
            for r in data:
                t,arc,K,D,gain=r
                status='-'
                if r==best or r==at_sqrt:
                    exact,tail=audit(a,v,t,b+2)
                    assert exact==arc;checks+=1;status=str(int(tail))
                print(name,n,v,b,t,arc,K,D,gain,f'{gain/K**1.5:.6f}',status)
print('TOTAL',records,'direct_checks',checks)
for key in sorted(summary):
    n,s,r=max(summary[key],key=lambda z:z[0]);_,s2,r2=max(near[key],key=lambda z:z[0])
    print('ENDPOINT',*key,'n',n,'best_t_gain_scaled',r[0],r[4],f'{s:.6f}','sqrt_t_gain_scaled',r2[0],r2[4],f'{s2:.6f}')
