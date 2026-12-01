# SCRIPT: Codex_Slot_Marginal_v1
# Certify a finite slot-capacity optimum only via exact primal or Farkas arithmetic.
# This LP uses pair marginals, positive rank-ordered supports, and slot capacities.
# It is intentionally a separate model from adding rank-three conditional no-goods.
from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def run(k,D):
 n=k-1; ins=range(1,n)
 sets={i:range(i,D-n+i+1) for i in ins}
 atoms=[()]+[((i,a),) for i in ins for a in sets[i]]
 for i,j in combinations(ins,2):
    atoms.extend(((i,a),(j,b)) for a in sets[i] for b in sets[j] if b-a>=j-i)
 idx={a:i for i,a in enumerate(atoms)}
 E=[];U=[]
 for i in ins:E.append([(0,-1)]+[(idx[((i,a),)],1) for a in sets[i]])
 for i,j in combinations(ins,2):
    for h,t in [(i,j),(j,i)]:
        for a in sets[h]:
            row=[(idx[((h,a),)],-1)]
            for b in sets[t]:
                key=tuple(sorted(((h,a),(t,b))))
                if key in idx:row.append((idx[key],1))
            E.append(row)
 for d in range(1,D+1):
    row=defaultdict(int);row[0]=int(d==D)-1
    for i,a in (v[0] for v in atoms if len(v)==1):
        row[idx[((i,a),)]]+=int(a==d)+int(D-a==d)
    for key in atoms:
        if len(key)==2:
            (i,a),(j,b)=key
            if b-a==d:row[idx[key]]+=1
    U.append([(j,a) for j,a in row.items() if a])
 def mat(rs):
    ix=[];jx=[];v=[]
    for i,row in enumerate(rs):
        for j,a in row:ix.append(i);jx.append(j);v.append(a)
    return csr_matrix((v,(ix,jx)),shape=(len(rs),len(atoms)))
 obj=np.zeros(len(atoms));obj[0]=-1
 res=linprog(obj,A_eq=mat(E),b_eq=[0]*len(E),A_ub=mat(U),b_ub=[0]*len(U),bounds=[(0,1)]+[(0,None)]*(len(atoms)-1),method='highs-ipm')
 if not res.success:print(k,D,'UNKNOWN',res.message);return
 def rr(v):return {i:F(float(x)).limit_denominator(10**8) for i,x in enumerate(v) if abs(x)>1e-10}
 if res.fun>-.5:
    y=rr(res.eqlin.marginals);u=rr(res.ineqlin.marginals);s=defaultdict(F)
    for i,p in y.items():
        for j,a in E[i]:s[j]+=p*a
    for i,p in u.items():
        for j,a in U[i]:s[j]+=p*a
    valid=s[0]+sum(max(F(0),p) for j,p in s.items() if j) <0 and all(p<=0 for p in u.values())
    cert={'y':{str(i):str(a) for i,a in y.items()},'u':{str(i):str(a) for i,a in u.items()}};status='INFEAS'
 else:
    x=defaultdict(F,rr(res.x))
    valid=x[0]==1 and all(p>=0 for p in x.values()) and all(sum(x[j]*a for j,a in row)==0 for row in E) and all(sum(x[j]*a for j,a in row)<=0 for row in U)
    cert={'x':{str(i):str(a) for i,a in x.items() if a}};status='FEAS'
 if not valid:print(k,D,'UNKNOWN rationalization');return
 (Path(__file__).resolve().parent/'sa_cert'/f'slots_k{k}_D{D}.json').write_text(json.dumps(cert))
 print(k,D,status,len(atoms),len(E),len(U))
if __name__=='__main__':
 for d in range(int(sys.argv[2]),int(sys.argv[3])+1):run(int(sys.argv[1]),d)
