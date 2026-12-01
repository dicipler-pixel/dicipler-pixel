# SCRIPT: anchored_slots
# Kill one-mark conditional capacity as a detector at a suboptimal D if an exact global mixture survives.
from itertools import combinations
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import linprog
from fractions import Fraction as F
import json
def enumerate_anchored(k,D):
    def extend(a,anchor,used):
        if len(a)==k-1:
            yield (*a,D)
            return
        for x in range(a[-1]+1,D-(k-2-len(a))):
            anchored={x,D-x}
            if len(anchored)<2 or anchored&(used|anchor):continue
            interior={x-y for y in a[1:]}
            if interior&(anchor|anchored):continue
            yield from extend(a+(x,),anchor|anchored,used|interior)
    return list(extend((0,),{D},set()))
def check(k,D):
    atoms=enumerate_anchored(k,D)
    counts=[Counter(y-x for x,y in combinations(a,2)) for a in atoms]
    # Minimize a common additive slack on conditional inequalities using
    # unnormalized event mass, so zero slack is equivalent to feasibility.
    groups={}
    for j,a in enumerate(atoms):
        for t,x in enumerate(a[1:-1],1):groups.setdefault((t,x),[]).append(j)
    keys=[];I=[];J=[];V=[]
    for (t,x),indices in groups.items():
        for d in sorted({d for j in indices for d,n in counts[j].items() if n>1}):
            i=len(keys);keys.append((t,x,d))
            for j in indices:
                c=counts[j][d]-1
                if c:I.append(i);J.append(j);V.append(c)
            I.append(i);J.append(len(atoms));V.append(-1)
    if not atoms:print(k,D,'empty anchored set');return
    obj=np.zeros(len(atoms)+1);obj[-1]=1
    A=csr_matrix((V,(I,J)),shape=(len(keys),len(obj)))
    opt=linprog(obj,A_ub=A,b_ub=np.zeros(len(keys)),A_eq=[1-obj],b_eq=[1],method='highs')
    assert opt.success
    prices={keys[i]:F(round(-v*10**10),10**10) for i,v in enumerate(opt.ineqlin.marginals) if v<-1e-9}
    support={j:F(float(v)).limit_denominator(10**8) for j,v in enumerate(opt.x[:-1]) if v>1e-9}
    lower=min(sum(w*(counts[j][d]-1) for (i,x,d),w in prices.items() if a[i]==x) for j,a in enumerate(atoms))/max(F(1),sum(prices.values()))
    feasible=sum(support.values())==1 and all(sum(w*(counts[j][d]-1) for j,w in support.items() if atoms[j][i]==x)<=0 for i,x,d in keys)
    verdict='INFEAS' if lower>0 else 'FEAS' if feasible else 'UNKNOWN'
    print(k,D,len(atoms),len(keys),verdict,lower,'size',len(prices) if lower>0 else len(support),flush=True)
    (Path(__file__).parent/f'anchored_{k}_{D}.json').write_text(json.dumps({'k':k,'D':D,'verdict':verdict,'lower':str(lower),'prices':[[i,x,d,str(w)] for (i,x,d),w in prices.items()],'primal':[[atoms[j],str(w)] for j,w in support.items()] if feasible else []}))
if __name__=='__main__':
    for k,D in [(5,10),(5,11),(8,32),(8,33),(8,34),(9,43),(9,44)]:check(k,D)
