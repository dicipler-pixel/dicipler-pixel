# SCRIPT: b_v7_verify.py
"""Construct y,z exactly from probability weights on common atoms and check every v7 row."""
from collections import defaultdict,Counter
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
import json
P=Path(__file__).parent
for p in sorted([*P.glob('b_v7_ap_*.json'),*P.glob('b_v7_benchmark_*.json')]):
 j=json.loads(p.read_text());k,D=j['k'],j['D'];Y=defaultdict(Counter);Z=defaultdict(Counter);r=Counter();mass=F(0);L=F(0)
 for a,s in j['weights']:
  wt=F(s);assert wt>0 and len(a)==k and a==sorted(set(a)) and a[0]==0 and a[-1]==D;mass+=wt
  g=[y-x for x,y in zip(a,a[1:])];L+=wt*(2*(g[0]+g[-1])+g[1]+g[-2])
  for i,h in combinations(range(k),2):d=a[h]-a[i];Y[i,h][d]+=wt;r[d]+=wt
  for i,h,l in combinations(range(k),3):
   d,e=a[h]-a[i],a[l]-a[h];assert d!=e;Z[i,h,l][d,e]+=wt
 assert mass==1 and max(r.values())<=1 and all(sum(x.values())==1 for x in Y.values()) and Y[0,k-1]=={D:1}
 for (i,h,l),z in Z.items():
  left=Counter();right=Counter();total=Counter()
  for (d,e),v in z.items():assert d>0 and e>0 and d!=e;left[d]+=v;right[e]+=v;total[d+e]+=v
  assert left==Y[i,h] and right==Y[h,l] and total==Y[i,l]
 if 'L' in j:assert L==F(j['L'])
 print(k,D,'atoms',len(j['weights']),'spans',len(Y),'triangles',len(Z),'maxload',max(r.values()),'E[L]',L)

# An independent combinatorial upper bound using exactly 22 named spans.
edges=[(i,i+r) for r in (1,2,3) for i in range(9-r)]+[(2,6)]
cross=[sum(i<=h<j for i,j in edges) for h in range(8)]
assert len(set(edges))==22 and cross==[3,5,7,7,7,7,5,3]
upper=F(7*48-22*23//2,2)
assert upper==F(83,2) and F(json.loads((P/'b_v7_benchmark_9_48.json').read_text())['L'])==upper
print('v7 calibration exact optimum',upper)
