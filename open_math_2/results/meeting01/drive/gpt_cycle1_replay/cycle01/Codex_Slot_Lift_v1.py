# SCRIPT: Codex_Slot_Lift_v1
# Use a rational certificate; failure to recover exact moments is UNKNOWN.
# Includes global slot capacities at degree two, one-site lifted local no-goods
# and one-site lifted global subset-mean inequalities. Pair order explicit.
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def run(k,D,slots=True,all_order=True):
 n=k-1;inside=tuple(range(1,n));ins=set(inside)
 dom={i:range(i,D-n+i+1) for i in ins}
 atoms=[()]+[((i,a),) for i in inside for a in dom[i]]
 for i,j in combinations(inside,2):
    atoms.extend(((i,a),(j,b)) for a in dom[i] for b in dom[j] if (not all_order and j>i+1) or b-a>=j-i)
 idx={a:i for i,a in enumerate(atoms)}; nv=len(atoms)
 children=defaultdict(list)
 for j,a in enumerate(atoms):
    for h,(i,_) in enumerate(a):children[a[:h]+a[h+1:],i].append(j)
 E=[]
 base=[a for a in atoms if len(a)<2]
 for c in base:
    for i in inside:
        if i in dict(c):continue
        E.append([(idx[c],-1)]+[(j,1) for j in children[c,i]])
 def cc(rr):return tuple(sorted((i,v) for i,v in rr.items() if v))
 U=set()
 for d in (range(1,D+1) if slots else []):
    row=defaultdict(int);row[0]=int(d==D)-1
    for j,a in enumerate(atoms[1:],1):
        if len(a)==1:row[j]+=int(a[0][1]==d)+int(D-a[0][1]==d)
        elif a[1][1]-a[0][1]==d:row[j]+=1
    U.add(cc(row))
 signed=set()
 for (i,j),(u,v) in combinations(combinations(range(k),2),2):
    if abs(j-i-v+u)>1:continue
    scope=tuple(sorted(set((i,j,u,v))&ins));cf=defaultdict(int)
    for h,a in [(j,1),(i,-1),(v,-1),(u,1)]:cf[h]+=a
    signed.add((scope,tuple(cf[h] for h in scope),D*cf[n]))
 def separate(z,exact=False):
    new=set()
    for c in base:
        ci=idx[c];mass=z[ci]
        eps=0 if exact else 1e-8
        if mass<=eps:continue
        dic=dict(c);sup={};pos=[0]
        for i in inside:
            if i in dic:sup[i]=[(dic[i],ci)]
            else:sup[i]=[(dict(atoms[j])[i],j) for j in children[c,i] if z[j]>eps]
            pos.append(sum(x*z[j] for x,j in sup[i]))
        pos.append(D*mass)
        for i,j in combinations(inside,2):
            if not all_order and j>i+1:continue
            for x,ix in sup[i]:
                for y,iy in sup[j]:
                    if y-x<j-i and z[ix]+z[iy]>mass+eps:
                        row=defaultdict(int);row[ci]=-1;row[ix]+=1;row[iy]+=1
                        new.add(cc(row))
        for scope,cf,b in signed:
            todo=sorted(zip(scope,cf),key=lambda p:len(sup[p[0]]))
            def rec(h,slack,total,ids):
                if h==len(todo):
                    if total==0:
                        row=defaultdict(int);row[ci]=1-len(scope)
                        for j in ids:row[j]+=1
                        new.add(cc(row))
                    return
                i,a=todo[h]
                for v,j in sup[i]:
                    s=slack+z[j]-mass
                    if s>eps:rec(h+1,s,total+a*v,ids+(j,))
            rec(0,mass,b,())
        spans=sorted((pos[j]-pos[i],i,j) for i,j in combinations(range(k),2))
        for high,seq in [(False,spans),(True,spans[::-1])]:
            total=0;row=defaultdict(int)
            for h,(mu,i,j) in enumerate(seq,1):
                total+=(D+1)*mass-mu if high else mu
                row[ci]+=h-(D+1 if high else 0)
                for t,sign in [(j,1 if high else -1),(i,-1 if high else 1)]:
                    if t in ins:
                        # Include the entire cylinder support in a cut even if
                        # a candidate probability on that support is zero.
                        terms=[(dic[t],ci)] if t in dic else [(dict(atoms[p])[t],p) for p in children[c,t]]
                        for value,p in terms:row[p]+=sign*value
                    elif t==n:row[ci]+=sign*D
                if total+eps<h*(h+1)//2*mass:new.add(cc(row))
    return new
 def mat(rs):
    ii=[];jj=[];vv=[]
    for i,rr in enumerate(rs):
        for j,a in rr:ii.append(i);jj.append(j);vv.append(a)
    return csr_matrix((vv,(ii,jj)),shape=(len(rs),nv))
 eq=mat(E);objective=np.zeros(nv);objective[0]=-1
 for it in range(40):
    ordered=sorted(U);res=linprog(objective,A_eq=eq,b_eq=np.zeros(len(E)),A_ub=mat(ordered),b_ub=np.zeros(len(ordered)),bounds=[(0,1)]+[(0,None)]*(nv-1),method='highs-ipm',options={'time_limit':60})
    if not res.success:print('UNKNOWN',res.message);return
    def rats(a):return {i:F(float(v)).limit_denominator(10**8) for i,v in enumerate(a) if abs(v)>1e-10}
    if res.fun>-.5:
        y=rats(res.eqlin.marginals);la=rats(res.ineqlin.marginals);re=defaultdict(F)
        for prices,rs in [(y,E),(la,ordered)]:
            for i,p in prices.items():
                for j,a in rs[i]:re[j]+=p*a
        if not(all(p<=0 for p in la.values()) and re[0]+sum(max(F(0),p) for j,p in re.items() if j)<0):print('UNKNOWN rational dual');return
        cert={'y':{str(i):str(p) for i,p in y.items()},'u':[[ordered[i],str(p)] for i,p in la.items()]};status='INFEAS'
    else:
        cuts=separate(res.x)-U;print('round',k,D,it,len(U),len(cuts),flush=True)
        if cuts:U.update(cuts);continue
        x=defaultdict(F,rats(res.x))
        if x[0]!=1 or min(x.values())<0 or any(sum(x[j]*v for j,v in row)!=0 for row in E) or any(sum(x[j]*v for j,v in row)>0 for row in U) or separate(x,True):
            print('UNKNOWN rational primal');return
        cert={'x':{str(i):str(v) for i,v in x.items() if v}};status='FEAS'
    (Path(__file__).resolve().parent/'sa_cert'/f'SlotLift_{int(slots)}_ord{int(all_order)}_k{k}_D{D}.json').write_text(json.dumps(cert))
    print(k,D,status,flush=True);return
 print('UNKNOWN rounds')
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]),'--no-slots' not in sys.argv,'--base-order' not in sys.argv)
