# SCRIPT: b_gap.py
"""Exact checked projected Hausdorff gap, two endpoint layers, L1-normalized gap weights.
Every LP support solve is checked by rational primal and dual equality and global separation."""
import sys,json,math,itertools
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy.optimize import linprog
root=Path(__file__).parent
def hull(points):
 pts=sorted(set(points))
 def half(it):
  h=[]
  for p in it:
   while len(h)>=2:
    a,b=h[-2:];z=(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    if z>0:break
    h.pop()
   h.append(p)
  return h
 if len(pts)<=1:return pts
 return half(pts)[:-1]+half(pts[::-1])[:-1]
def dirs(h):
 w={(0,1),(0,-1),(1,0),(-1,0)}
 for x,y in zip(h,h[1:]+h[:1]):
  a,b=y[1]-x[1],x[0]-y[0];g=math.gcd(a,b)
  if g:w.add((a//g,b//g))
 return sorted(w)
class Mean:
 def __init__(self,k,D):
  self.k=k;self.D=D; self.n=k-1
  self.pairs=[(i,j) for i in range(k) for j in range(i+1,k)]
  self.rows={}
  for i in range(k-1):self.cut([self.pairs.index((i,i+1))],False)
 def cut(self,ss,up):
  t=len(ss);n=self.n
  v=[0]*n
  for l in ss:
   a,b=self.pairs[l]
   for i in range(a,b):v[i]+=1 if up else -1
  rhs=t*(self.D+1)-t*(t+1)//2 if up else -t*(t+1)//2
  self.rows[(tuple(v),rhs)]=(up,tuple(ss))
 def deficits(self,g,exact):
  D=self.D;s=[0]
  for x in g:s.append(s[-1]+x)
  z=[s[j]-s[i] for i,j in self.pairs];args=sorted(range(len(z)),key=z.__getitem__)
  for up,it in [(False,args),(True,args[::-1])]:
   total=0;seen=[]
   for t,L in enumerate(it,1):
    seen.append(L);total+=D+1-z[L] if up else z[L]
    if total<t*(t+1)//2-(0 if exact else 1e-7):yield list(seen),up
 def support(self,w,symmetric=True):
  n=self.n; cost=[0]*n
  if symmetric:
   for l,a in enumerate(w):cost[l]+=a;cost[-l-1]+=a
  else:cost=list(w)
  while True:
   keys=list(self.rows);A=np.array([r for r,b in keys]);b=np.array([b for r,b in keys])
   lp=linprog(-np.array(cost),A_ub=A,b_ub=b,A_eq=[np.ones(n)],b_eq=[self.D],bounds=(None,None),method='highs')
   assert lp.success,lp.message
   bad=list(self.deficits(lp.x,False))
   if not bad:break
   before=len(self.rows)
   for cut,up in bad:self.cut(cut,up)
   if len(self.rows)==before:raise ArithmeticError("separation repeated a violated active row")
  rat=lambda x:F(float(x)).limit_denominator(1000000)
  g=list(map(rat,lp.x)); eq=rat(-lp.eqlin.marginals[0]);dual=[]
  for i,x in enumerate(-lp.ineqlin.marginals):
   if x>1e-9:dual.append((i,rat(x)))
  assert sum(g)==self.D and not list(self.deficits(g,True)),g
  value=sum(x*y for x,y in zip(g,cost))
  assert value==eq*self.D+sum(a*keys[i][1] for i,a in dual)
  assert all(cost[j]==eq+sum(a*keys[i][0][j] for i,a in dual) for j in range(n))
  return value,{'g':list(map(str,g)),'eq':str(eq),'dual':[[str(a),*self.rows[keys[i]]] for i,a in dual]}
def run(k,D):
 key=f'{k}_{D}';base=root/'b_census'/key
 if base.with_suffix('.status').read_text().split()[0] not in ('COMPLETE','CATALOG'):return
 points=set();n=0
 for line in base.with_suffix('.txt').open():
  A=list(map(int,line.split()));assert A[0]==0 and A[-1]==D and len(A)==k and len({b-a for a,b in itertools.combinations(A,2)})==k*(k-1)//2
  g=np.diff(A);points.add(tuple(int(g[i]+g[-1-i]) for i in [0,1]));n+=1
 if not n:return
 h=hull(points);M=Mean(k,D);cert=[];maxgap=F(-1);winner=None
 for w in dirs(h):
  val,c=M.support(w);hr=max(w[0]*a+w[1]*b for a,b in h);norm=sum(map(abs,w));gap=(val-hr)/norm
  cert.append({'w':w,'s':str(val),'h':int(hr),'certificate':c})
  if gap>maxgap:maxgap=gap;winner=w
 data={'k':k,'D':D,'rulers':n,'points':len(points),'hull':h,'gap':str(maxgap),'weights_normalized':[str(F(y,sum(map(abs,winner)))) for y in winner],'supports':cert}
 out=root/'b_cert';out.mkdir(exist_ok=True);(out/(key+'.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
if __name__=='__main__':run(*map(int,sys.argv[1:]))
