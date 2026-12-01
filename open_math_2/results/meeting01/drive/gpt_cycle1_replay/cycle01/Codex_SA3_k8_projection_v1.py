# SCRIPT: Codex_SA3_k8_projection_v1
# Kill iff the rational projection dual excludes a joint mass of one.
from Codex_SA3_support_v1 import reduce
from itertools import combinations
from collections import defaultdict
from fractions import Fraction
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from pathlib import Path
import numpy as np, sys,json
def projection(k,D):
    P,T=reduce(k,D,full=True);atoms=[()] 
    for i in range(1,k-1):
        vals=set()
        for (a,b),vv in P.items():
            if i in (a,b):vals.update(v[(a,b).index(i)] for v in vv)
        atoms.extend([((i,x),) for x in sorted(vals)])
    for ij,rows in sorted(P.items()):
        atoms.extend(tuple(zip(ij,v)) for v in sorted(rows))
    for ijk,rows in sorted(T.items()):
        atoms.extend(tuple(zip(ijk,v)) for v in sorted(rows))
    index={a:i for i,a in enumerate(atoms)}; nv=len(atoms)
    children=defaultdict(list)
    for j,a in enumerate(atoms):
        for h,(i,_) in enumerate(a):
            children[(a[:h]+a[h+1:],i)].append(j)
    eq=[]
    for a in atoms:
        if len(a)==3:break
        for i in range(1,k-1):
            if i in dict(a):continue
            eq.append([(index[a],-1)]+[(j,1) for j in children.get((a,i),[])])
    ii=[];jj=[];vv=[]
    for i,rr in enumerate(eq):
        for j,a in rr:ii.append(i);jj.append(j);vv.append(a)
    mat=csr_matrix((vv,(ii,jj)),shape=(len(eq),nv))
    return atoms,index,children,eq,mat

def solve(k,D):
    atoms,index,children,eq,mat=projection(k,D);nv=len(atoms)
    obj=np.zeros(nv);obj[0]=-1
    # Max root mass <=1. Infeasibility of mass one is equivalent to optimum zero by homogeneity.
    res=linprog(obj,A_eq=mat,b_eq=np.zeros(len(eq)),bounds=[(0,1)]+[(0,None)]*(nv-1),method='highs')
    if not res.success:return 'UNKNOWN'
    if res.fun<-.5:return 'UNKNOWN (projection has mass one)'
    dual={i:Fraction(float(v)).limit_denominator(10**7) for i,v in enumerate(res.eqlin.marginals) if abs(v)>1e-8}
    reduced=defaultdict(Fraction)
    for i,p in dual.items():
        for j,a in eq[i]:reduced[j]+=p*a
    if reduced[0]>-1 or any(reduced[j]>0 for j in range(1,nv)):return 'UNKNOWN (rationalization)'
    # Then a nonnegative marginal vector with mass one would force 0<=-1.
    path=Path(__file__).resolve().parent/'sa_cert'/f'k{k}_D{D}_sa3project.json'
    path.write_text(json.dumps({str(i):str(p) for i,p in dual.items()}))
    return 'EXCLUDED'
if __name__=='__main__':
 for d in range(int(sys.argv[1]),int(sys.argv[2])+1):
    print(8,d,solve(8,d),flush=True)
