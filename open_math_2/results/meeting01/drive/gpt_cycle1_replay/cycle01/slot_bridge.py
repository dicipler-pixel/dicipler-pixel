# SCRIPT: slot_bridge
# Kill the weak slot bridge if a certified mixture beats the true L cap. Require exact dual upper and primal lower or report a bracket.
from itertools import combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def atoms(k,D,band):
    out=[]
    def dfs(a,rows):
        if len(a)==k:
            ds=[y-x for x,y in combinations(a,2)]
            for seq in (sorted(ds), sorted(D+1-x for x in ds)):
                s=0
                for z,d in enumerate(seq,1):
                    s+=d
                    if 2*s<z*(z+1):return
            out.append((a,Counter(ds),a[1]+a[2]+2*D-a[-2]-a[-3]))
            return
        n=len(a)
        for x in ([D] if n==k-1 else range(a[-1]+1,D-(k-2-n))):
            add={n-i:1<<(x-y) for i,y in enumerate(a)}
            if any(v&rows.get(h,0) for r,v in add.items() for h in range(max(1,r-band),r+band+1)):continue
            dfs(a+(x,),{r:rows.get(r,0)|v for r,v in add.items()})
    dfs((0,),{})
    return out

def solve(k,D,band,cond,data):
    dead=set()
    if cond:
        for j,(a,counts,L) in enumerate(data):
            if any(counts[d]>1 for t in a[1:-1] for d in (t,D-t)):dead.add(j)
    # A fixed endpoint and a mark condition already force each such slot to be used.
    ds=[v for i,v in enumerate(data) if i not in dead]
    if not ds:return
    groups=defaultdict(list)
    for j,(a,c,L) in enumerate(ds):
        groups[-1,0].append(j)
        if cond:
            for r,t in enumerate(a[1:-1],1):groups[r,t].append(j)
    vals=[L for a,c,L in ds]
    keys=[];I=[];J=[];V=[]
    for event,indices in groups.items():
        over={d for j in indices for d,n in ds[j][1].items() if n>1}
        for d in sorted(over):
            i=len(keys);keys.append((*event,d))
            for j in indices:
                v=ds[j][1][d]-1
                if v:I.append(i);J.append(j);V.append(v)
    A=csr_matrix((V,(I,J)),shape=(len(keys),len(ds)),dtype=float)
    sol=linprog(-np.array(vals),A_ub=A,b_ub=np.zeros(len(keys)),A_eq=np.ones((1,len(ds))),b_eq=[1],method='highs')
    assert sol.success
    primal={j:F(float(x)).limit_denominator(10**7) for j,x in enumerate(sol.x) if x>1e-10}
    def coefficient(key,atom):
        i,x,d=key
        return (atom[1][d]-1) if i<0 or atom[0][i]==x else 0
    ok=sum(primal.values())==1 and min(primal.values())>=0 and all(sum(w*coefficient(key,ds[j]) for j,w in primal.items())<=0 for key in keys)
    price={i:F(float(-x)).limit_denominator(10**7) for i,x in enumerate(sol.ineqlin.marginals) if x<-1e-10}
    U=max(atom[2]-sum(w*coefficient(keys[i],atom) for i,w in price.items()) for atom in ds)
    L=sum(w*ds[j][2] for j,w in primal.items()) if ok else max(v for a,c,v in ds if max(c.values())==1)
    print(k,D,band,cond,len(data),len(dead),len(ds),len(keys),L,U,'CERTIFIED' if L==U else 'BRACKET',flush=True)
    record={'k':k,'D':D,'band':band,'condition':cond,'lower':str(L),'upper':str(U),'dual':[[keys[i],str(w)] for i,w in price.items()],'primal':[[ds[j][0],str(w)] for j,w in primal.items()] if ok else []}
    (Path(__file__).parent/f'slot_bridge_{k}_{D}_{band}_{cond}.json').write_text(json.dumps(record))
if __name__=='__main__':
    print('k D band mark_condition base_count forced_zero survivors capacity_rows lower upper status',flush=True)
    for D,b in ([(int(z.split("/")[0]),int(z.split("/")[1])) for z in sys.argv[1:]] or [(48,1),(48,2),(50,2)]):
        ds=atoms(9,D,b)
        for cond in (0,1):solve(9,D,b,cond,ds)
