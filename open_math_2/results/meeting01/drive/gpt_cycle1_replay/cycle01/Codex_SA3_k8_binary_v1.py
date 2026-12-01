# SCRIPT: Codex_SA3_k8_binary_v1
# An LP verdict is accepted only with exact checked primal or dual. Unsupported patterns remain UNKNOWN.
from Codex_SA3_k8_projection_v1 import projection
from itertools import combinations
from collections import defaultdict
from fractions import Fraction as F
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from pathlib import Path
import numpy as np,sys,json,gzip
def solve(D,round_cap):
    k=8;atoms,index,children,eq,matrix=projection(k,D);nv=len(atoms);ins=set(range(1,k-1))
    refl=[index[tuple(sorted((k-1-i,D-k+1-a) for i,a in c))] for c in atoms]
    sym=[[(i,1),(j,-1)] for i,j in enumerate(refl) if i<j]
    rows=[];cols=[];data=[]
    for h,row in enumerate(sym):
        for j,p in row:rows.append(h);cols.append(j);data.append(p)
    matrix=vstack([matrix,csr_matrix((data,(rows,cols)),shape=(len(sym),nv))],format='csr')
    eq.extend(sym)
    base=[a for a in atoms if len(a)<3 and index[a]<=refl[index[a]]]

    quartic=[]
    for (i,j),(u,v) in combinations(combinations(range(k),2),2):
        if abs((j-i)-(v-u))<=1 and {i,j,u,v}<=ins and len({i,j,u,v})==4:
            quartic.append((i,j,u,v))
    short=set()
    for (i,j),(u,v) in combinations(combinations(range(k),2),2):
        if abs((j-i)-(v-u))>1:continue
        scope=tuple(sorted(set((i,j,u,v)) & ins))
        if len(scope)==4:continue
        cf=defaultdict(int)
        for h,a in [(j,1),(i,-1),(v,-1),(u,1)]:cf[h]+=a
        short.add((scope,tuple(cf[h] for h in scope),cf[k-1]*D,False))
    for i in range(1,k-2):
        # a_i + i >= a_j + j means a strict-order violation.
        short.add(((i,i+1),(1,-1),0,True))
    def separate(z,exact=False):
        cuts=set()
        def val(c,i,a):
            if i in dict(c):return index[c] if dict(c)[i]==a else None
            return index.get(tuple(sorted((*c,(i,a)))))
        for c in base:
            ci=index[c];mass=z[ci]
            if mass<=(0 if exact else 1e-9):continue
            cd=dict(c)
            support={}
            for i in ins:
                if i in cd:support[i]=[(cd[i],ci)]
                else:
                    support[i]=[(dict(atoms[j])[i],j) for j in children.get((c,i),[]) if z[j]>(0 if exact else 1e-9)]
            for scope,cf,const,ordering in short:
                todo=sorted(zip(scope,cf),key=lambda p:len(support[p[0]]))
                def go(h,slack,S,ids):
                    if h==len(todo):
                        if (S>=0 if ordering else S==0):
                            if exact:raise AssertionError(('violated short',c,scope))
                            row=defaultdict(int);row[ci]=1-len(scope)
                            for idx in ids:row[idx]+=1
                            cuts.add(tuple(sorted((t,v) for t,v in row.items() if v)))
                        return
                    i,coef=todo[h]
                    for a,idx in support[i]:
                        remain=slack+z[idx]-mass
                        if remain>(0 if exact else 1e-8):
                            go(h+1,remain,S+coef*(i+a),ids+(idx,))
                go(0,mass,const,())
            for pos in quartic:
                # An event on four distinct labels is impossible. Its base no-good is their sum<=3.
                # Eliminate the largest support via linear equation, visit only sums with total deficit<mass.
                coeff={pos[0]:-1,pos[1]:1,pos[2]:1,pos[3]:-1}
                i,j,u,v=sorted(pos,key=lambda a:len(support[a]))
                for a,ia in support[i]:
                    for b,ib in support[j]:
                        margin=z[ia]+z[ib]-mass
                        if margin<=(0 if exact else 1e-9):continue
                        for f,jf in support[u]:
                            avail=margin+z[jf]-mass
                            if avail<=(0 if exact else 1e-9):continue
                            h=-coeff[v]*(coeff[i]*(i+a)+coeff[j]*(j+b)+coeff[u]*(u+f))-v
                            jh=val(c,v,h)
                            if jh is None or avail+z[jh]-mass<=(0 if exact else 1e-8):continue
                            if exact:raise AssertionError(('violated',c,pos))
                            row=defaultdict(int);row[ci]=-3
                            for t in (ia,ib,jf,jh):row[t]+=1
                            cuts.add(tuple(sorted((t,val) for t,val in row.items() if val)))
        return cuts
    ckpt=Path(__file__).resolve().parent/'sa_cert'/f'k8_D{D}_symbincuts.json.gz'
    if ckpt.exists():
        with gzip.open(ckpt,'rt') as f:cuts={tuple((int(j),int(v)) for j,v in row) for row in json.load(f)}
    else:cuts=set()
    # Preload every residual binary clause obtained after conditioning:
    # the two new labels plus the conditioning sites witness a primitive no-good.
    # An exact replayer checks each row at certificate extraction.
    for c in base:
        ci=index[c];cv=dict(c);known={0:0,k-1:D,**{i:i+a for i,a in c}}
        free=sorted(ins-set(cv))
        for i,j in combinations(free,2):
            sites=sorted((*known,i,j))
            es=list(combinations(sites,2));forms=set()
            for (a,b),(u,v) in combinations(es,2):
                if abs((b-a)-(v-u))>1:continue
                cf=defaultdict(int)
                for h,w in [(a,-1),(b,1),(u,1),(v,-1)]:cf[h]+=w
                if not cf[i] or not cf[j]:continue
                forms.add((cf[i],cf[j],sum(cf[h]*x for h,x in known.items())))
            mapj={j+dict(atoms[jr])[j]:jr for jr in children[c,j]}
            for ir in children[c,i]:
                x=i+dict(atoms[ir])[i]
                ys={-(a*x+w)//b for a,b,w in forms if (a*x+w)%b==0}
                if j==i+1:ys.update(y for y in mapj if y<=x)
                for y in ys:
                    if y not in mapj:continue
                    row=tuple(sorted(((ci,-1),(ir,1),(mapj[y],1))))
                    cuts.add(min(row,tuple(sorted((refl[h],v) for h,v in row))))
    print('preloaded lifted binary clauses',len(cuts),flush=True)
    obj=np.zeros(nv);obj[0]=-1
    for it in range(round_cap):
        ordered=sorted(cuts)
        if ordered:
            ii=[];jj=[];vv=[]
            for i,row in enumerate(ordered):
                for j,v in row:ii.append(i);jj.append(j);vv.append(v)
            U=csr_matrix((vv,(ii,jj)),shape=(len(ordered),nv))
        else:U=None
        res=linprog(obj,A_eq=matrix,b_eq=np.zeros(len(eq)),A_ub=U,b_ub=np.zeros(len(ordered)) if ordered else None,bounds=[(0,1)]+[(0,None)]*(nv-1),method='highs-ipm',options={'time_limit':90})
        if not res.success:print('UNKNOWN solver',res.message,flush=True);return
        if res.fun>-.5:
            ys={i:F(float(v)).limit_denominator(10**8) for i,v in enumerate(res.eqlin.marginals) if abs(v)>1e-9}
            lam={i:F(float(v)).limit_denominator(10**8) for i,v in enumerate(res.ineqlin.marginals) if abs(v)>1e-9}
            S=defaultdict(F)
            for i,p in ys.items():
                for j,a in eq[i]:S[j]+=p*a
            for i,p in lam.items():
                for j,a in ordered[i]:S[j]+=p*a
            # Every moment z_j <= z_empty by exact marginal consistency. Thus a
            # small positive residual in a dual column can be paid for from the
            # strictly negative root coefficient without any floating tolerance.
            residual=S[0]+sum(max(S[j],F(0)) for j in range(1,nv))
            if not(residual<0 and all(p<=0 for p in lam.values())):
                print('UNKNOWN rational dual');return
            cert={'y':{str(i):str(p) for i,p in ys.items()},'U':[[ordered[i],str(p)] for i,p in lam.items()]}
            decision='INFEAS'
        else:
            rr=separate(res.x)
            added={min(row,tuple(sorted((refl[j],v) for j,v in row))) for row in rr}-cuts
            print(D,it,nv,len(ordered),len(added),flush=True)
            if added:
                cuts.update(added)
                with gzip.open(ckpt,'wt',compresslevel=1) as f:json.dump(sorted(cuts),f,separators=(',',':'))
                continue
            p=[F(float(v)).limit_denominator(10**8) for v in res.x]
            if min(p)<0 or p[0]!=1 or any(sum(a*p[j] for j,a in row) for row in eq):
                print('UNKNOWN rational primal',flush=True);return
            separate(p,True)
            # Check all non-quartic no-goods under all conditioning events c:
            # the base support restrictions alone do not imply their conditioned
            # sum inequality when c is disjoint and |c|+arity>3. Do not claim
            # FEAS for the full model before an independent exact check.
            cert={'primal':{str(i):str(a) for i,a in enumerate(p) if a}}
            decision='FEAS'
        path=Path(__file__).resolve().parent/'sa_cert'/f'k8_D{D}_sa3_symmetric.json';path.write_text(json.dumps(cert))
        print(D,decision,flush=True);return
    print('UNKNOWN round cap')
if __name__=='__main__':solve(int(sys.argv[1]),int(sys.argv[2]))
