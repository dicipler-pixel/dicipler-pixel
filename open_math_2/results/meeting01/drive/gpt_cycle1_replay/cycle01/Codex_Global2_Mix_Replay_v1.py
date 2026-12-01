# SCRIPT: Codex_Global2_Mix_Replay_v1
# Reject a mixture unless the file alone implies every claim in exact arithmetic.
import sys,json
from itertools import combinations,accumulate
from fractions import Fraction as F
from collections import defaultdict
def replay(path):
 slots='slots1' in path
 cert=json.load(open(path));atoms=[((0,*a,33),F(p)) for a,p in cert];assert all(p>0 for _,p in atoms) and sum(p for _,p in atoms)==1
 k=8;n=7;slot_mass=defaultdict(F);mass=defaultdict(F);checks=set()
 for a,p in atoms:
    assert list(a)==sorted(set(a)) and len(a)==8
    s=[]
    for i,j in combinations(range(k),2):
        d=a[j]-a[i];slot_mass[d]+=p;s.append(d)
    for tail in [sorted(s),sorted(34-x for x in s)]:
        assert all(total>=h*(h+1)//2 for h,total in enumerate(accumulate(tail),1))
    stages=[()]+[((i,a[i]),) for i in range(1,n)]
    for h in range(3):
        for c in combinations(((i,a[i]) for i in range(1,n)),h):mass[c]+=p
    pairs=list(combinations(range(k),2))
    for (i,j),(u,v) in combinations(pairs,2):
        if abs(j-i-v+u)>1 or a[j]-a[i]!=a[v]-a[u]:continue
        f=tuple((q,a[q]) for q in sorted({i,j,u,v}-{0,n}))
        for c in stages:checks.add((c,f))
 if slots:assert max(slot_mass.values())<=1
 for c,f in checks:
    lhs=F(0);cd=dict(c)
    for h,v in f:
        if h not in cd:lhs+=mass[tuple(sorted((*c,(h,v))))]
        elif cd[h]==v:lhs+=mass[c]
    assert lhs<=mass[c]*(len(f)-1)
 print('D33 level2 verified atoms',len(atoms),'conditional collision clauses tested',len(checks),'slots required',slots,'max slot mass',max(slot_mass.values()))
for p in sys.argv[1:]:replay(p)
