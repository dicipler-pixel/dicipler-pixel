"""Independent archived gap verifier; does not import the original mask/cover search."""
import hashlib,json,sys
from pathlib import Path
from itertools import combinations
from functools import lru_cache
R=json.loads(Path(sys.argv[2]).read_text())
A=Path(sys.argv[1]).read_bytes()
assert len(A)==10407173*13
assert hashlib.sha256(A).hexdigest()=='1fac8d239bcdb493a1d6357cbb6906ab80f73c49334fa9ce3068700cb9733ca6'
def pin(i,j):
    return (i==0 and (j==12 or 2<=j<=10)) or (j==12 and 2<=i<=10) or (4<=i<j<=7) or (5<=i<j<=8)
pairs=list(combinations(range(13),2))
assert len(set(tuple(p) for p in R['upper']))==8
assert all((i,j) in pairs and not pin(i,j) for i,j in R['upper'])
wanted={bytes(c) for c in R['cohort']}
assert len(wanted)==14
# The digest locks the source; require the exact fourteen canonical triples as well.
assert wanted=={bytes(map(int,c.split('-'))) for c in '27-47-56 33-51-64 34-51-70 34-52-66 36-42-55 37-50-51 40-46-58 41-45-61 41-51-66 42-52-59 44-50-60 46-51-68 47-48-63 51-52-68'.split()}
def repeated(x,d):
    if d>52:return False
    z=set(x)
    n=0
    for u in x:
        if u+d in z:
            n+=1
            if n==2:return True
    return False
total=0; per={}
for t in range(0,len(A),13):
    k=A[t+5:t+8]
    if k not in wanted:continue
    x=A[t:t+13]
    total+=1;per[k]=per.get(k,0)+1
    assert any(repeated(x,x[j]-x[i]) for i,j in R['upper']),list(x)
assert total==50447==R['size'] and set(per)==wanted
masks=[]
for w in R['lower']:
    idx=w['index'];x=tuple(w['ruler'])
    assert 0<=idx<len(A)//13 and tuple(A[13*idx:13*idx+13])==x
    assert bytes(x[5:8]) in wanted and x[0]==0 and x[-1]==105 and all(u<v for u,v in zip(x,x[1:]))
    assert all(not repeated(x,x[j]-x[i]) for i,j in pairs if pin(i,j))
    m=tuple(g for g,(i,j) in enumerate(pairs) if not pin(i,j) and repeated(x,x[j]-x[i]))
    assert m;masks.append(m)
masks.sort(key=lambda m:(len(m),m))
@lru_cache(None)
def cover(remaining,budget):
    if not remaining:return True
    if budget==0:return False
    for g in masks[remaining[0]]:
        if cover(tuple(i for i in remaining if g not in masks[i]),budget-1):return True
    return False
assert not cover(tuple(range(len(masks))),7)
print('archived records covered:',total,'in',len(per),'fibers')
print('verified coordinate witnesses:',len(masks),'; no seven or fewer cover them')
print('exact minimum: 8 (witnessed-gap rows on the declared archived orientations)')
