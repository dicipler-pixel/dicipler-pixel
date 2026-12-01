# SCRIPT: global1
# Reject any integer threshold without exact primal feasibility and a strictly greater-than D-1 rational dual bound.
from fractions import Fraction as F
from math import ceil
from itertools import combinations
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import linprog
import json,sys

def verify_primal(k,x):
    g=[x[min(i,k-2-i)] for i in range(k-1)]
    marks=[F(0)]
    for z in g:marks.append(marks[-1]+z)
    D=marks[-1]; ds=sorted(y-x for x,y in combinations(marks,2))
    for seq in (ds,[D+1-v for v in reversed(ds)]):
        s=0
        for j,v in enumerate(seq,1):
            s+=v
            if s<j*(j+1)//2:return False
    return min(g)>=0

def solve(k):
    idx=[min(i,k-2-i) for i in range(k-1)]
    c=np.bincount(idx); edges=list(combinations(range(k),2))
    A=np.array([np.bincount(idx[i:j],minlength=len(c)) for i,j in edges])
    rows={}; inputs={}
    def add(order,upper,n,v):
        sig=tuple(int(i) for i in v)
        rhs=n*(n-1 if upper else n+1)//2
        if rhs>rows.get(sig,-1):
            rows[sig]=rhs;inputs[sig]=(int(upper),list(map(int,order[:n])))
    for e in range(k-1):
        u=edges.index((e,e+1));add([u],False,1,A[u])
    for iteration in range(1000):
        aa=np.array(list(rows));bb=np.array(list(rows.values()))
        sol=linprog(c,A_ub=-aa,b_ub=-bb,bounds=(0,None),method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        x=sol.x; vals=A@x; order=np.argsort(vals,kind='stable')
        added=False
        for up in (False,True):
            oq=order[::-1] if up else order
            mat=(c-A[oq]) if up else A[oq]
            weights=np.cumsum(mat,axis=0)
            value=weights@x
            n=np.arange(1,len(oq)+1)
            need=n*(n-1 if up else n+1)//2
            for j in np.flatnonzero(value<need-1e-6):
                sig=tuple(weights[j])
                if need[j]>rows.get(sig,-1):
                    add(oq,up,j+1,weights[j]);added=True
        if not added:break
    else:raise RuntimeError('cut budget')
    dual=[(tuple(map(int,a)),F(round(max(0,-w)*10**9),10**9)) for a,w in zip(aa,sol.ineqlin.marginals) if w < -1e-10]
    scale=max([F(1)]+[sum(w*a[j] for a,w in dual)/int(c[j]) for j in range(len(c))])
    dual=[(a,w/scale) for a,w in dual]
    bound=sum(rows[a]*w for a,w in dual)
    D=ceil(bound)
    # Rational rounding upward keeps every inequality monotone. Use exact
    # reconstruction first when the optimum itself is an integer.
    for j in (1000,100000,10**8,10**12):
        x0=[F(float(z)).limit_denominator(j) for z in x]
        total=sum(int(v)*z for v,z in zip(c,x0))
        x0=[z*D/total for z in x0]
        if verify_primal(k,x0):break
    else:raise RuntimeError(('no verified primal',k,D,float(bound),sol.fun))
    assert D-1<bound<=D and sum(int(v)*z for v,z in zip(c,x0))==D
    dest=Path(__file__).with_name('global1_cert');dest.mkdir(exist_ok=True)
    (dest/f'{k}.json').write_text(json.dumps({'k':k,'D':D,'gap_half':list(map(str,x0)),'dual':[[str(w),*inputs[a]] for a,w in dual]},separators=(',',':')))
    print(k,D,k*k-D,len(rows),len(dual),iteration+1,flush=True)
if __name__=='__main__':
    print('k optimum_integer_D deficit generated_rows positive_dual_rows iterations',flush=True)
    for k in range(int(sys.argv[1]),1+int(sys.argv[2])):solve(k)
