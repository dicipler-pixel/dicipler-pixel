# SCRIPT: b_full_anchor.py
"""Complete full-gap L1 support comparison for the exact-diameter k=6,D=17 anchor."""
from b_gap import *
from sympy import Matrix
k,D=6,17;n=k-1
H=set()
for line in (root/'b_census/6_17.txt').read_text().splitlines():
 A=list(map(int,line.split()));g=tuple(int(y-x) for x,y in zip(A,A[1:]));H.add(g);H.add(g[::-1])
rays=set()
for h in H:
 rows=[tuple(y-x for x,y in zip(h,p)) for p in H if p!=h]
 rows += [tuple(int(j==i) for j in range(n)) for i in range(n)]
 for ix in itertools.combinations(rows,n-1):
  z=Matrix(ix).nullspace()
  if len(z)!=1:continue
  u=[F(int(t.p),int(t.q)) for t in z[0]];m=math.lcm(*(t.denominator for t in u));vs=[int(v*m) for v in u];gg=math.gcd(*vs)
  for sign in [-1,1]:
   w=tuple(v*sign//gg for v in vs)
   if all(sum(a*(b-c) for a,b,c in zip(w,p,h))<=0 for p in H):rays.add(w)
def full_support(M,w):
 # support() takes symmetric layer weights by default, expose a general objective.
 return M.support(w,False)
out=[];winner=None;maxgap=F(-1);M=Mean(k,D)
for w in sorted(rays):
 val,c=full_support(M,w);hr=max(sum(x*y for x,y in zip(w,p)) for p in H);norm=sum(map(abs,w));gap=(val-hr)/norm
 out.append({'w':w,'s':str(val),'h':hr,'certificate':c})
 if gap>maxgap:maxgap=gap;winner=w
data={'k':k,'D':D,'gap':str(maxgap),'weights_normalized':[str(F(y,sum(map(abs,winner)))) for y in winner],'rays':len(rays),'supports':out}
(root/'b_full_6_17.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
print(data['gap'],data['weights_normalized'],len(rays))
