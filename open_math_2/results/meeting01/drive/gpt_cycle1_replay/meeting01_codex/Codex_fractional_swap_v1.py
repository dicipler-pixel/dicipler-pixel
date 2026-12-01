# SCRIPT: Codex_fractional_swap_v1
# Upper side. Kill novelty if the relaxation equals the published subset LP.
# Reject a numerical optimum unless exact primal and dual rational objectives agree.
from fractions import Fraction as F
from itertools import combinations,accumulate
from math import ceil
import numpy as np
from scipy.optimize import linprog
from MEETING_01_Codex_v1 import certify,T
def solve(k):
    edges=list(combinations(range(k),2)); n=k-1
    cuts={tuple(int(h==i) for h in range(n)):1 for i in range(n)}
    for iteration in range(200):
        aa=list(cuts); bb=[cuts[a] for a in aa]
        res=linprog(np.ones(n),A_ub=-np.array(aa),b_ub=-np.array(bb),bounds=(0,None),method='highs')
        if not res.success: raise RuntimeError(res.message)
        gaps=[F(float(z)).limit_denominator(10**6) for z in res.x]
        assert min(gaps)>=0
        pos=[F(0),*accumulate(gaps)]
        order=sorted(edges,key=lambda ij:pos[ij[1]]-pos[ij[0]])
        total=F(0); occ=[0]*n; introduced=False
        for m,(i,j) in enumerate(order,1):
            total+=pos[j]-pos[i]
            for h in range(i,j):occ[h]+=1
            if total<T(m) and cuts.get(tuple(occ),0)<T(m):
                cuts[tuple(occ)]=T(m);introduced=True
        if introduced:continue
        assert all(s>=T(m) for m,s in enumerate(accumulate(sorted(pos[j]-pos[i] for i,j in edges)),1))
        dual=[F(float(-z)).limit_denominator(10**6) for z in res.ineqlin.marginals]
        assert min(dual)>=0 and all(sum(d*a[h] for d,a in zip(dual,aa))<=1 for h in range(n))
        assert sum(gaps)==sum(d*b for d,b in zip(dual,bb))
        return sum(gaps), gaps
    raise RuntimeError("unresolved")
for k in range(4,17):
    value,gaps=solve(k);binary=certify(k)[1]
    print(k,binary,value,value-binary,ceil(binary),ceil(value),','.join(map(str,gaps)))
# Constant-spacing feasible primal, independent of sampled marks.
def constant_gap(k):
    return max(F(T(r*k-T(r)),r*(r+1)*(3*k-2*r-1)//6) for r in range(1,k))
for k in (64,256,1024,4096):
    g=ceil(constant_gap(k));d=(k-1)*g
    print("constant",k,g,d,k*k-d)
# Replay the standard controls to supply context. The fractional optimum itself depends on k only.
from MEETING_01_Codex_v1 import main
import io,contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf):main()
print('\n'.join(line for line in buf.getvalue().splitlines() if line.startswith('SUMMARY')))
