# SCRIPT: Codex_Global2_interior_mix_v1
# An actual rational mixture satisfying every SA3 clause certifies an upper bound.
# Failure to find such a mixture leaves pseudo-marginal feasibility open.
import itertools,json,sys
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import linprog
def run(D,slots):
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
        if len(scope)<=2:at[max(scope,default=0)].append(clause)
    pos=[0]*k;pos[-1]=D;atoms=[]
    def fill(i):
        if i==n:
            spans=sorted(pos[b]-pos[a] for a,b in pairs)
            lo=hi=0
            for i,val in enumerate(spans,1):
                lo+=val;hi+=D+1-spans[-i];t=i*(i+1)//2
                if min(lo,hi)<t:return
            atoms.append(tuple(pos[1:-1]));return
        for x in range(pos[i-1]+1,D-n+i+1):
            pos[i]=x
            if all(pos[b]-pos[a]!=pos[d]-pos[c] for _,(a,b),(c,d) in at[i]):fill(i+1)
    fill(1)
    print('D',D,'atoms',len(atoms),flush=True)
    if not atoms:return
    # Any forbidden tuple not occurring on any support atom already satisfies
    # its no-good pointwise and after every conditioning. Generate remaining
    # conditional rows only on cylinders meeting a violating atom.
    constraints=set()
    moments=defaultdict(set)
    for col,marks in enumerate(atoms):
        a=(0,*marks,D)
        c0=tuple(enumerate(marks,1))
        for l in range(3):
            for c in itertools.combinations(c0,l):moments[c].add(col)
        violations=set()
        for scope,(i,j),(u,v) in clauses:
            if len(scope)>2 and a[j]-a[i]==a[v]-a[u]:
                violations.add(tuple((h,a[h]) for h in scope))
        for l in range(2):
            for c in itertools.combinations(c0,l):
                for v in violations:constraints.add((c,v))
    rows=[]
    def moments_for(c,e):
        d=dict(c);i,x=e
        if i in d:return moments[c] if d[i]==x else ()
        return moments[tuple(sorted((*c,e)))]
    for c,f in sorted(constraints):
        row=defaultdict(int)
        for col in moments[c]:row[col]=1-len(f)
        for e in f:
            for col in moments_for(c,e):row[col]+=1
        rows.append(tuple((j,v) for j,v in row.items() if v))
    if slots:
        for d in range(1,D+1):
            row=[]
            for j,inner in enumerate(atoms):
                a=(0,*inner,D);load=sum(a[v]-a[u]==d for u,v in pairs)-1
                if load:row.append((j,load))
            rows.append(tuple(row))
    rows=list(set(rows));ii=[];jj=[];vv=[]
    for i,row in enumerate(rows):
        for j,v in row:ii.append(i);jj.append(j);vv.append(v)
    print('distinct conditional rows',len(rows),flush=True)
    A=csr_matrix((vv,(ii,jj)),shape=(len(rows),len(atoms)))
    valid=set(range(len(atoms)))
    while True:
        delete=set()
        for row in rows:
            if not any(j in valid and v<0 for j,v in row):
                delete.update(j for j,v in row if v>0)
        nxt=valid-delete
        if nxt==valid:break
        valid=nxt
    print('surviving atoms',len(valid),flush=True)
    if not valid:return
    cols=sorted(valid);inv={j:i for i,j in enumerate(cols)}
    active=[row for row in rows if any(j in valid and v>0 for j,v in row)]
    # Index rows by center-normalized constraints for interior feasibility.
    ix=[];jx=[];data=[]
    for i,row in enumerate(active):
        for j,v in row:
            if j in valid:ix.append(i);jx.append(inv[j]);data.append(v)
        ix.append(i);jx.append(len(cols));data.append(1)
    C=csr_matrix((data,(ix,jx)),shape=(len(active),len(cols)+1))
    obj=np.zeros(len(cols)+1);obj[-1]=-1
    eq=np.ones(len(cols)+1);eq[-1]=0
    res=linprog(obj,A_ub=C,b_ub=np.zeros(len(active)),A_eq=[eq],b_eq=[1],bounds=(0,None),method='highs-ipm',options={'time_limit':60})
    if not res.success:print('UNKNOWN mixture',res.message);return
    print('margin',res.x[-1],flush=True)
    if res.x[-1]<1e-9:print('UNKNOWN no interior');return
    expanded=np.zeros(len(atoms))
    for j,prob in zip(cols,res.x[:-1]):expanded[j]=prob
    from types import SimpleNamespace
    res=SimpleNamespace(x=expanded)
    p=[F(float(v)).limit_denominator(10**8) for v in res.x]
    if sum(p)!=1:
        j=max(range(len(p)),key=lambda i:p[i]);p[j]+=1-sum(p)
    def check(p):return sum(p)==1 and min(p)>=0 and not any(sum(p[j]*v for j,v in row)>0 for row in rows)
    if not check(p):
        from scipy.linalg import qr
        from sympy.polys.matrices import DomainMatrix
        from sympy import ZZ
        supp=np.flatnonzero(res.x>1e-9)
        if len(supp)>640:
            print('UNKNOWN rational support too large',len(supp));return
        tight=np.flatnonzero(np.abs(A@res.x)<1e-8)
        M=np.vstack((np.ones(len(supp),dtype=int),A[tight,:][:,supp].toarray().astype(int)))
        M=M[np.any(M,axis=1)]
        # Linear independent tight rows from a numerical basis; exact integer
        # matrix solve followed by direct verification gives the final verdict.
        _,diag,piv=qr(M.T,mode='economic',pivoting=True)
        h=len(supp);rr=piv[:h];sub=M[rr,:]
        rhs=[[int(i==0)] for i in rr]
        print('basis reconstruction',h,flush=True)
        if 0 not in rr:
            print('UNKNOWN absent normalization');return
        op=DomainMatrix.from_list(sub.tolist(),ZZ)
        try: num,den=op.solve_den(DomainMatrix.from_list(rhs,ZZ),method='rref')
        except Exception as ex:
            print('UNKNOWN exact solve',type(ex).__name__);return
        vals=[F(int(x[0]),int(den)) for x in num.to_list()]
        p=[F(0)]*len(atoms)
        for i,x in zip(supp,vals):p[i]=x
        if not check(p):print('UNKNOWN reconstructed basis failed');return
    cert=[(atoms[i],str(x)) for i,x in enumerate(p) if x]
    (Path(__file__).resolve().parent/'sa_cert'/f'k8_D{D}_global2mixslots{int(slots)}.json').write_text(json.dumps(cert))
    print('FEAS global SA2',D,'active atoms',len(cert))
if __name__=='__main__':run(int(sys.argv[1]),'--slots' in sys.argv)
