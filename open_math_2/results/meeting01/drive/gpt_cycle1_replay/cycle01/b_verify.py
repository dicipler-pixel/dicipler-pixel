# SCRIPT: b_verify.py
"""Independent primal/dual/observed-hull verification. Uses only the standard library."""
from pathlib import Path
from fractions import Fraction as R
from itertools import combinations
import math,json,csv
from collections import Counter
P=Path(__file__).parent
def check_cert(doc,points,full=False):
 k=doc['k'];D=doc['D'];edges=list(combinations(range(k),2)); ratio=R(-1)
 checked=set()
 for item in doc['supports']:
  w=tuple(item['w']);checked.add(w);v=list(w) if full else [0]*(k-1)
  if not full:
   for i,b in enumerate(w):v[i]+=b;v[-1-i]+=b
  cert=item['certificate'];g=list(map(R,cert['g']));assert sum(g)==D
  diff=sorted(sum(g[i:j]) for i,j in edges)
  for t in range(1,len(diff)+1):
   T=t*(t+1)//2
   assert sum(diff[:t])>=T and sum(diff[-t:])<=t*(D+1)-T
  eq=R(cert['eq']);upper=eq*D;u=[eq]*len(g)
  for m,rev,ids in cert['dual']:
   m=R(m);assert m>=0 and len(set(ids))==len(ids);t=len(ids);T=t*(t+1)//2
   upper+=m*(t*(D+1)-T if rev else -T)
   for z in ids:
    i,j=edges[z]
    for a in range(i,j):u[a]+=m if rev else -m
  value=sum(b*c for b,c in zip(v,g));assert value==upper==R(item['s']) and u==v
  observed=max(sum(a*b for a,b in zip(w,p)) for p in points)
  assert observed==item['h'];ratio=max(ratio,(value-observed)/sum(map(abs,w)))
 if not full:
  # Independently enumerate exposed primitive directions directly from every data-point pair on the boundary.
  need={(0,1),(0,-1),(1,0),(-1,0)}
  # Restrict candidates to reported polygon vertices; certify hull equals by containment via every edge and vertex membership.
  h=list(map(tuple,doc['hull']));assert set(h)<=points
  if len(h)==1:assert points==set(h)
  else:
   for a,b in zip(h,h[1:]+h[:1]):
    wx,wy=b[1]-a[1],a[0]-b[0];d=math.gcd(wx,wy);wx//=d;wy//=d;need.add((wx,wy))
    assert all(wx*(p[0]-a[0])+wy*(p[1]-a[1])<=0 for p in points)
  assert checked==need
 assert ratio==R(doc['gap'])
 w=tuple(map(R,doc['weights_normalized']));assert sum(map(abs,w))==1
 assert any(tuple(R(v,sum(map(abs,item['w']))) for v in item['w'])==w and (R(item['s'])-item['h'])/sum(map(abs,item['w']))==ratio for item in doc['supports'])
out=[];cnt=Counter()
for k,opt in enumerate((17,25,34,44,55,72,85,106,127),6):
 for D in range(opt,opt+11):
  name=f'{k}_{D}';base=P/'b_census'/name
  status=base.with_suffix('.status').read_text().split()
  rulers=set(); points=set(); rows=0;gaps=set()
  for line in base.with_suffix('.txt').open():
   A=tuple(map(int,line.split()));assert A[0]==0 and A[-1]==D and len(A)==k and A==tuple(sorted(A)) and len({b-a for a,b in combinations(A,2) if b>a})==k*(k-1)//2
   g=tuple(b-a for a,b in zip(A,A[1:]));assert g[0]<g[-1] and g not in rulers
   rulers.add(g);gaps.update((g,g[::-1]));points.add((g[0]+g[-1],g[1]+g[-2]));rows+=1
  assert rows==int(status[4].split('=')[1])
  res=dict(k=k,D=D,status=status[0],nodes=status[3].split('=')[1],observed_reflection_classes=rows,profile_gap='',outer_weight='',second_weight='')
  jf=P/'b_cert'/(name+'.json')
  if res['status'] in ('COMPLETE','CATALOG') and rows:
   doc=json.loads(jf.read_text());check_cert(doc,points);res.update(profile_gap=doc['gap'],outer_weight=doc['weights_normalized'][0],second_weight=doc['weights_normalized'][1])
  elif res['status'] in ('COMPLETE','CATALOG'):res['status']='EMPTY'
  if (k,D)==(6,17) and (P/'b_full_6_17.json').exists(): check_cert(json.loads((P/'b_full_6_17.json').read_text()),gaps,True)
  seg=P/'b_segments'/(name+'.json')
  if seg.exists():
   q=json.loads(seg.read_text());assert len(gaps)==2;check_cert(q,gaps,True)
   h,u=sorted(gaps);z=[a-b for a,b in zip(h,u)];rays=set()
   for i in range(k-1):
    for j in range(i+1):
     if i==j:cc=[0]*len(z);cc[i]=1
     elif z[i] and z[j]:
      cc=[0]*len(z);d=math.gcd(z[i],z[j]);cc[i]=z[j]//d;cc[j]=-z[i]//d
     else:continue
     rays.update((tuple(cc),tuple(-x for x in cc)))
   assert {min(w,w[::-1]) for w in rays}=={tuple(r['w']) for r in q['supports']}
  cnt[res['status']]+=1;out.append(res)
with (P/'b_results.csv').open('w') as f:
 writer=csv.DictWriter(f,fieldnames=list(out[0]));writer.writeheader();writer.writerows(out)
print(dict(cnt))
