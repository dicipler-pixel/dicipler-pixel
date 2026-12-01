# SCRIPT: Codex_SA3_k8_mixture_v1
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
    # Any forbidden tuple not occurring on any support atom already satisfies
    # its no-good pointwise and after every conditioning. Generate remaining
    # conditional rows only on cylinders meeting a violating atom.
    constraints=set()
    moments=defaultdict(set)
    for col,marks in enumerate(atoms):
        a=(0,*marks,D)
        c0=tuple(enumerate(marks,1))
        for l in range(4):
            for c in itertools.combinations(c0,l):moments[c].add(col)
        violations=set()
        for scope,(i,j),(u,v) in clauses:
            if len(scope)==4 and a[j]-a[i]==a[v]-a[u]:
                violations.add(tuple((h,a[h]) for h in scope))
        for l in range(3):
            for c in itertools.combinations(c0,l):
                for v in violations:constraints.add((c,v))
    rows=[]
    def moments_for(c,e):
        d=dict(c);i,x=e
        if i in d:return moments[c] if d[i]==x else ()
        return moments[tuple(sorted((*c,e)))]
    for c,f in sorted(constraints):
        row=defaultdict(int)
        for col in moments[c]:row[col]=-3
        for e in f:
            for col in moments_for(c,e):row[col]+=1
        rows.append(tuple((j,v) for j,v in row.items() if v))
    rows=list(set(rows));ii=[];jj=[];vv=[]
    for i,row in enumerate(rows):
        for j,v in row:ii.append(i);jj.append(j);vv.append(v)
    print('distinct conditional rows',len(rows),flush=True)
    A=csr_matrix((vv,(ii,jj)),shape=(len(rows),len(atoms)))
    res=linprog(np.zeros(len(atoms)),A_ub=A,b_ub=np.zeros(len(rows)),A_eq=[np.ones(len(atoms))],b_eq=[1],bounds=(0,None),method='highs',options={'time_limit':60})
    if not res.success:print('UNKNOWN mixture',res.message);return
    p=[F(float(v)).limit_denominator(10**8) for v in res.x]
    if sum(p)!=1 or min(p)<0 or any(sum(p[j]*v for j,v in row)>0 for row in rows):
        print('UNKNOWN rational candidate');return
    cert=[(atoms[i],str(x)) for i,x in enumerate(p) if x]
    (Path(__file__).resolve().parent/'sa_cert'/f'k8_D{D}_sa3mix.json').write_text(json.dumps(cert))
    print('FEAS SA3',D,'active atoms',len(cert))
if __name__=='__main__':run(int(sys.argv[1]))
