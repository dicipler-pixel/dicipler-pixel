# SCRIPT: Codex_SA3_k8_pooled_mix_v1
# An actual rational mixture satisfying every SA3 clause certifies an upper bound.
# Failure to find such a mixture leaves pseudo-marginal feasibility open.
import itertools,json,sys
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import linprog
def run(D):
    k=8;n=7
    pairs=list(itertools.combinations(range(k),2))
    clauses=[]
    for a,b in itertools.combinations(pairs,2):
        if abs(a[1]-a[0]-(b[1]-b[0]))>1:continue
        scope=tuple(sorted((set(a)|set(b))-{0,n}))
        clauses.append((scope,a,b))
    at=[[] for _ in range(k)]
    for clause in clauses:
        scope=clause[0]
        if len(scope)<4:at[max(scope,default=0)].append(clause)
    pos=[0]*k;pos[-1]=D;atoms=[]
    def fill(i):
        if i==n:
            atoms.append(tuple(pos[1:-1]));return
        for x in range(pos[i-1]+1,D-n+i+1):
            pos[i]=x
            if all(pos[b]-pos[a]!=pos[d]-pos[c] for _,(a,b),(c,d) in at[i]):fill(i+1)
    fill(1)
    print('D',D,'atoms',len(atoms),flush=True)
    if not atoms:return
    # It suffices to condition on precisely two distinct mark variables.
    # Summing over their possible values recovers all lower-order rows.
    sources={}
    for i,x in enumerate(atoms):sources[x]=i
    rep={min(x,tuple(D-u for u in reversed(x))) for x in atoms}
    reps=sorted(rep);ind={x:i for i,x in enumerate(reps)}
    cgroup=defaultdict(list);broken=[]
    for col,marks in enumerate(atoms):
        a=(0,*marks,D);c0=tuple(enumerate(marks,1));fs=set()
        for scope,(i,j),(u,v) in clauses:
            if len(scope)==4 and a[j]-a[i]==a[v]-a[u]:fs.add(tuple((h,a[h]) for h in scope))
        broken.append(fs)
        for c in itertools.combinations(c0,2):cgroup[c].append(col)
    rows=set()
    for c,cols in cgroup.items():
        rc=tuple(sorted((7-i,D-v) for i,v in c))
        if c>rc:continue
        fs=set().union(*(broken[col] for col in cols))
        for f in fs:
            row=defaultdict(int)
            for j in cols:
                a=atoms[j];v=sum(a[i-1]==x for i,x in f)-3
                if v:
                    key=min(a,tuple(D-u for u in reversed(a)))
                    row[ind[key]]+=v*(2 if a==tuple(D-u for u in reversed(a)) else 1)
            row=tuple(sorted((j,v) for j,v in row.items() if v))
            if any(v>0 for j,v in row):rows.add(row)
    print('symmetric pool',len(reps),'relevant conditional rows',len(rows),flush=True)
    valid=set(range(len(reps)));rows=list(rows)
    while True:
        kill=set()
        for row in rows:
            if not any(j in valid and v<0 for j,v in row):kill.update(j for j,v in row if v>0)
        nxt=valid-kill
        if len(nxt)==len(valid):break
        valid=nxt
    print('surviving',len(valid),flush=True)
    if not valid:
        print('UNKNOWN no pooled extension',flush=True);return
    cols=sorted(valid);idx={j:i for i,j in enumerate(cols)}
    compact={tuple((idx[j],v) for j,v in row if j in valid) for row in rows if any(j in valid and v>0 for j,v in row)}
    rows=list(compact);ii=[];jj=[];vv=[]
    for i,row in enumerate(rows):
        for j,v in row:ii.append(i);jj.append(j);vv.append(v)
        ii.append(i);jj.append(len(cols));vv.append(1)
    C=csr_matrix((vv,(ii,jj)),shape=(len(rows),len(cols)+1))
    obj=np.zeros(len(cols)+1);obj[-1]=-1;eq=np.ones(len(cols)+1);eq[-1]=0
    res=linprog(obj,A_ub=C,b_ub=np.zeros(len(rows)),A_eq=[eq],b_eq=[1],bounds=(0,None),method='highs-ipm',options={'time_limit':60})
    if not res.success:
        print('UNKNOWN pooled solution',res.message,flush=True);return
    p=[F(float(v)).limit_denominator(10**8) for v in res.x[:-1]];jmax=max(range(len(p)),key=p.__getitem__);p[jmax]+=1-sum(p)
    if min(p)<0 or any(sum(v*p[j] for j,v in rr)>0 for rr in rows):
        from scipy.linalg import qr
        from sympy.polys.matrices import DomainMatrix
        from sympy import ZZ
        sup=np.flatnonzero(res.x[:-1]>1e-9)
        print('exact basis support',len(sup),flush=True)
        if len(sup)>700:print('UNKNOWN rational basis too large');return
        C0=C[:,:-1]
        tight=np.flatnonzero(np.abs(C0@res.x[:-1])<1e-8)
        M=np.vstack((np.ones(len(sup),dtype=int),C0[tight,:][:,sup].toarray().astype(int)))
        M=M[np.any(M,axis=1)]
        _,diag,piv=qr(M.T,mode='economic',pivoting=True);rr=piv[:len(sup)]
        if not 0 in rr:print('UNKNOWN missing normalization');return
        try:
            num,den=DomainMatrix.from_list(M[rr,:].tolist(),ZZ).solve_den(DomainMatrix.from_list([[int(i==0)] for i in rr],ZZ),method='rref')
        except Exception as ex:print('UNKNOWN exact solve',type(ex).__name__);return
        p=[F(0)]*len(cols)
        for j,v in zip(sup,num.to_list()):p[j]=F(int(v[0]),int(den))
        if sum(p)!=1 or min(p)<0 or any(sum(v*p[j] for j,v in rr)>0 for rr in rows):print('UNKNOWN exact basis');return
    out=[]
    for i,j in enumerate(cols):
        if not p[i]:continue
        a=reps[j];b=tuple(D-u for u in reversed(a))
        if a==b:out.append((a,str(p[i])))
        else:out.extend([(a,str(p[i]/2)),(b,str(p[i]/2))])
    (Path(__file__).resolve().parent/'sa_cert'/f'k8_D{D}_sa3mix.json').write_text(json.dumps(out))
    print('FEAS SA3',D,'actual atom count',len(out),flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
