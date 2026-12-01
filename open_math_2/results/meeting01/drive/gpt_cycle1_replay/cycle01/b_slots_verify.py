# SCRIPT: b_slots_verify.py
"""Independent rational/integer checks. Requires only Python 3 standard library."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
from math import comb
import json
P=Path(__file__).parent
def loads(a):
 c=Counter(y-x for x,y in combinations(a,2));return c
def getj(p):return json.loads(p.read_text())
def local(d):
 k,D,t=d['k'],d['D'],F(d['t']);ys={tuple(x) if isinstance(x,list) else x:F(v) for x,v in d['y']};z={i:F(v) for i,v in d['prices']};assert min(z.values())>=0 and sum(z.values())<=1
 s=[{0}]+[set(range(i,D-k+2+i)) for i in range(1,k-1)]+[{D}];edges=list(combinations(range(k),2))
 if d['model']=='global':
  A={tuple(x):F(v) for x,v in d['primal']};assert sum(A.values())==1 and min(A.values())>0
  C=Counter()
  for a,p in A.items():
   assert tuple(sorted(set(a)))==a and a[0]==0 and a[-1]==D and len(a)==k
   C.update({i:r*p for i,r in loads(a).items()})
  assert max(C.values())==t and ys['mass']==t
  for b in combinations(range(1,D),k-2):
   a=(0,*b,D);assert sum(z.get(y-x,0) for x,y in combinations(a,2))>=t
  return
 U=Counter();E=Counter();C=Counter()
 for row,f in d['primal']:
  p=F(f);assert p>0
  if row[0]=='one':
   _,i,x=row;assert x in s[i];U[i,x]+=p
  else:
   _,i,j,x,y=row;assert (i,j) in edges and x in s[i] and y in s[j] and j-i<=y-x;E[i,j,i,x]+=p;E[i,j,j,y]+=p;C[y-x]+=p
 assert max(C.values())==t
 for i,S in enumerate(s):
  assert sum(U[i,x] for x in S)==1
  for x in S:
   b=ys.get(('mass',i),0)
   for a,j in edges:
    if i not in (a,j):continue
    assert E[a,j,i,x]==U[i,x];b-=ys.get(('pair-to-one',a,j,i,x),0)
   assert b<=0
 assert sum(ys.get(('mass',i),0) for i in range(k))==t
 for i,j in edges:
  for x in s[i]:
   for y in s[j]:
    if y-x>=j-i:assert ys.get(('pair-to-one',i,j,i,x),0)+ys.get(('pair-to-one',i,j,j,y),0)<=z.get(y-x,0)
for model in ['pair','global']:
 for file in sorted(P.glob('b_slots_'+model+'_*.json')):local(getj(file))
# Global D32 lower certificate.
d=getj(P/'b_slots_joint_lower_8_32.json');w=d['prices'];score=min(sum(w[y-x-1] for x,y in combinations((0,*b,32),2)) for b in combinations(range(1,32),6))
assert score==d['minimum']>sum(w);print('global (8,32) lower',score,sum(w),comb(31,6))
# Global D33 feasible mixture, plus conditional overload witnesses.
d=getj(P/'b_slots_joint_8_33.json');mass=F(0);C=Counter();flag=F(0);part=F(0)
for a,weight in d['weights']:
 assert len(a)==8 and a[0]==0 and a[-1]==33 and a==sorted(set(a));u=F(weight);assert u>0
 mass+=u;r=loads(a);C.update({i:n*u for i,n in r.items()})
 if a[3]==11:flag+=u;part+=r[19]*u
assert mass==1 and max(C.values())==1 and part==2*flag and flag==F(6412,59147)
print('global (8,33) pass',len(d['weights']),'one-event overload',flag,part/flag)
# Conditional D33 price certificate: symmetrized score with no symmetry assumption on the law.
d=getj(P/'b_slots_conditioned_8_33.json');rows=defaultdict(list);sw=0
for (i,x,j),w in d['costs']:
 assert w>=0;rows[i,x].append((j,w));sw+=w
v=33;m=d['minimum_score'];clean=0;allcount=0;mn=None
for middle in combinations(range(1,33),6):
 a=(0,*middle,33);allcount+=1;r=loads(a)
 if any(r[x]>1 or r[v-x]>1 for x in middle):continue
 clean+=1
 s=sum(w*(r[j]-1) for b in (a,tuple(v-x for x in a[::-1])) for i in (1,2,3) for j,w in rows[i,b[i]])
 mn=s if mn is None else min(mn,s)
assert mn==m>0 and clean==2*d['number_of_canonical_configurations'] and allcount==906192
print('conditional (8,33) excluded',allcount,clean,m,'global dirty penalty',2*sw+m)
print('all saved rational and integer certificates pass')
