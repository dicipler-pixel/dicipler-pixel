# SCRIPT: b_slots.py
"""Pairwise position laws and a genuine global mixture, with exact per-slot congestion checks."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
P=Path(__file__).parent

def solve(k,D,model,cap):
 S=[set(range(i,D-k+2+i)) for i in range(k)]
 S[0]={0};S[-1]={D}
 cols=[];rhs=[];aliases=[]
 def eq(alias,b):aliases.append(alias);rhs.append(b);return len(rhs)-1
 def var(name,e,d):cols.append((name,e,d))
 if model=='global':
  unit=eq('mass',1)
  for A in combinations(range(1,D),k-2):
   a=(0,*A,D);var(a,[(unit,1)],Counter(y-x for x,y in combinations(a,2)))
 else:
  unit=[eq(('mass',i),1) for i in range(k)]
  edges=list(combinations(range(k),2));glue={}
  for i,j in edges:
   for t in (i,j):
    for x in sorted(S[t]):glue[i,j,t,x]=eq(('pair-to-one',i,j,t,x),0)
  for i in range(k):
   for x in sorted(S[i]):
    e=[(unit[i],1)]+[(glue[a,b,i,x],-1) for a,b in edges if i in (a,b)]
    var(('one',i,x),e,{})
  for i,j in edges:
   for x in sorted(S[i]):
    for y in sorted(S[j]):
     if y-x>=j-i:var(('pair',i,j,x,y),[(glue[i,j,i,x],1),(glue[i,j,j,y],1)],{y-x:1})
 h=len(rhs);e_i=[];e_j=[];e_v=[];d_i=[];d_j=[];d_v=[]
 for a,(_,eqs,d) in enumerate(cols):
  for r,v in eqs:e_i.append(r);e_j.append(a);e_v.append(v)
  for r,v in d.items():d_i.append(r-1);d_j.append(a);d_v.append(v)
 n=len(cols);E=coo_matrix((e_v,(e_i,e_j)),shape=(h,n+1)).tocsr()
 U=coo_matrix((d_v+[-1]*D,(d_i+list(range(D)),d_j+[n]*D)),shape=(D,n+1)).tocsr()
 c=np.zeros(n+1);c[-1]=1
 lp=linprog(c,A_ub=U,b_ub=np.zeros(D),A_eq=E,b_eq=rhs,bounds=(0,None),method='highs')
 assert lp.success
 def rat(x):return F(float(x)).limit_denominator(10**7)
 v=rat(lp.fun);x={j:rat(z) for j,z in enumerate(lp.x[:-1]) if z>1e-9}
 y={r:rat(z) for r,z in enumerate(lp.eqlin.marginals) if abs(z)>1e-9}
 z={r+1:rat(-q) for r,q in enumerate(lp.ineqlin.marginals) if -q>1e-9}
 # In addition to exact optimality, try one-sided stringent certificates by rounding dual slot prices, solving no further LP.
 pr=[F(0)]*h; loads=Counter()
 for j,w in x.items():
  for i,a in cols[j][1]:pr[i]+=a*w
  for i,a in cols[j][2].items():loads[i]+=a*w
 primal=pr==rhs and max(loads.values(),default=0)<=v and all(w>=0 for w in x.values())
 dual=(sum(z.values())<=1 and all(q>=0 for q in z.values()) and sum(rhs[r]*w for r,w in y.items())==v and all(sum(y.get(i,0)*a for i,a in e)<=sum(z.get(i,0)*a for i,a in d.items()) for _,e,d in cols))
 print(model,k,D,'variables',n,'t',str(v),'exact_primal',primal,'exact_dual',dual,flush=True)
 import json
 if primal and dual:
  data={'model':model,'k':k,'D':D,'t':str(v),'primal':[[cols[j][0],str(q)] for j,q in x.items()],'y':[[aliases[j],str(q)] for j,q in y.items()],'prices':[[i,str(q)] for i,q in z.items()]}
  (P/f'b_slots_{model}_{k}_{D}.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
if __name__=='__main__':
 import sys
 for m in ['pair','global']:
  for D in range(9,13):solve(5,D,m,1)
 if len(sys.argv)>1:
  for D in (28,30,32,33,34):solve(8,D,'pair',1)
