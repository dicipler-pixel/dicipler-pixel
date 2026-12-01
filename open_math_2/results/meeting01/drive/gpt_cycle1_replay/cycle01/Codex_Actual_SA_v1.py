# SCRIPT: Codex_Actual_SA_v1
# Kill a claimed exact LP value if either a smaller integer diameter is unchecked
# or any rational primal / Farkas certificate fails against the integer rows.
from itertools import combinations, product
from fractions import Fraction as F
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
import argparse, json, sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, csr_matrix, eye, vstack, hstack

class Levels:
    def __init__(self,k,D,lvl,global_rows=False):
        self.k,self.D,self.r=k,D,lvl
        self.ins=tuple(range(1,k-1)); self.dom=tuple(range(D-k+2))
        self.globals=global_rows
        self.keys=[]
        for l in range(min(lvl,len(self.ins))+1):
            for scope in combinations(self.ins,l):
                for vals in product(self.dom,repeat=l):self.keys.append(tuple(zip(scope,vals)))
        self.idx={a:j for j,a in enumerate(self.keys)}
        self.eq=[];self.ub=[];self.us=set()
    def add_ub(self,terms):
        # rows in homogeneous form <=0; normalization is single inhomogeneous row
        data=tuple(sorted((a,b) for a,b in terms.items() if b))
        if not data or data in self.us:return
        self.us.add(data);self.ub.append(data)
    def moment(self,c,i,x):
        for j,y in c:
            if j==i:return self.idx[c] if x==y else None
        return self.idx[tuple(sorted((*c,(i,x))))]
    def setup(self):
        k,D,r=self.k,self.D,self.r
        edges=list(combinations(range(k),2))
        forb=set()
        for i,j in combinations(self.ins,2):
            if j!=i+1:continue
            for a,b in product(self.dom,repeat=2):
                if a>b:forb.add(((i,a),(j,b)))
        for (i,j),(u,v) in combinations(edges,2):
            if abs((j-i)-(v-u))>1:continue
            scope=sorted(set((i,j,u,v)) & set(self.ins))
            for vals in product(self.dom,repeat=len(scope)):
                pos={0:0,k-1:D,**{a:a+b for a,b in zip(scope,vals)}}
                if pos[j]-pos[i]==pos[v]-pos[u]:forb.add(tuple(zip(scope,vals)))
        # eliminate clause supersets if a smaller forbidden tuple occurs.
        red=[]
        for f in sorted(forb,key=len):
            if any(q in forb for h in range(len(f)) for q in combinations(f,h)):continue
            red.append(f)
        for c in self.keys:
            if len(c)>=r:break
            cdict=dict(c); ci=self.idx[c]
            for i in self.ins:
                if i in cdict:continue
                row={ci:-1}
                for a in self.dom:row[self.moment(c,i,a)]=1
                self.eq.append(tuple(row.items()))
            for f in red:
                if any(i in cdict and cdict[i]!=a for i,a in f):continue
                row=defaultdict(int);row[ci]-=len(f)-1
                for i,a in f:row[self.moment(c,i,a)]+=1
                self.add_ub(row)
    def separate_global(self,z):
        extra=0; k,D=self.k,self.D
        for c in self.keys:
            if len(c)>=self.r:break
            ci=self.idx[c]
            if z[ci]<1e-9:continue
            positions=[0.]
            for i in self.ins:
                val=i*z[ci]+sum(a*z[j] for a in self.dom if (j:=self.moment(c,i,a)) is not None)
                positions.append(val)
            positions.append(D*z[ci])
            spans=sorted((positions[j]-positions[i],i,j) for i,j in combinations(range(k),2))
            for upper,order in [(False,spans),(True,spans[::-1])]:
                total=0; row=defaultdict(int)
                for n,(mu,i,j) in enumerate(order,1):
                    total+=(D+1)*z[ci]-mu if upper else mu
                    # row represents T(n)*p(c) - sum selected (possibly complementary) distances
                    for h,sgn in [(j,1 if upper else -1),(i,-1 if upper else 1)]:
                        row[ci]+=sgn*(D if h==k-1 else h)
                        if h in self.ins:
                            for a in self.dom:
                                jj=self.moment(c,h,a)
                                if jj is not None:row[jj]+=sgn*a
                    if upper:row[ci]-=D+1
                    row[ci]+=n
                    if total+1e-7<n*(n+1)//2*z[ci]:
                        before=len(self.ub);self.add_ub(row);extra+=len(self.ub)-before
        return extra
    def check_global(self,p):
        if not self.globals:return
        k,D=self.k,self.D
        for c in self.keys:
            if len(c)>=self.r:break
            w=p[self.idx[c]]
            if not w:continue
            pos=[F(0)]+[i*w+sum(a*p[j] for a in self.dom if (j:=self.moment(c,i,a)) is not None) for i in self.ins]+[D*w]
            mu=sorted(pos[j]-pos[i] for i,j in combinations(range(k),2))
            for order in (mu,[(D+1)*w-x for x in reversed(mu)]):
                t=F(0)
                for n,v in enumerate(order,1):
                    t+=v;assert t>=w*n*(n+1)//2
    def solve(self):
        self.setup(); nv=len(self.keys); self.eq.insert(0,((0,1),))
        def matrix(rows):
            ii=[];jj=[];data=[]
            for i,row in enumerate(rows):
                for j,v in row:ii.append(i);jj.append(j);data.append(v)
            return csr_matrix((data,(ii,jj)),shape=(len(rows),nv))
        E=matrix(self.eq);be=[1]+[0]*(len(self.eq)-1)
        while True:
            U=matrix(self.ub)
            # phase-I common geometric slack; on equality normalization, zero
            # is equivalent to feasibility. Equality marginals can be arbitrary.
            obj=np.zeros(nv+1);obj[-1]=1
            e=hstack([E,csr_matrix((E.shape[0],1))],format='csr')
            u=hstack([U,csr_matrix(-np.ones((U.shape[0],1)))],format='csr')
            res=linprog(obj,A_ub=u,b_ub=np.zeros(U.shape[0]),A_eq=e,b_eq=be,bounds=(0,None),method='highs')
            if not res.success:return 'UNKNOWN',{'status':res.message}
            if res.fun<1e-8 and self.globals and self.separate_global(res.x[:nv]):continue
            break
        def rats(vec):return {i:F(float(v)).limit_denominator(10**7) for i,v in enumerate(vec) if abs(v)>1e-9}
        if res.fun<1e-8:
            witness=rats(res.x[:nv]);p=defaultdict(F,witness)
            assert min(witness.values())>=0
            assert all(sum(a*p[i] for i,a in rr)==b for rr,b in zip(self.eq,be))
            assert all(sum(a*p[i] for i,a in rr)<=0 for rr in self.ub)
            self.check_global(p)
            return 'FEAS',{'primal':{str(i):str(a) for i,a in witness.items()}}
        y=rats(res.eqlin.marginals);lam=rats(res.ineqlin.marginals)
        assert y[0]>0 and all(v<=0 for v in lam.values())
        sums=defaultdict(F)
        for i,val in y.items():
            for j,a in self.eq[i]:sums[j]+=val*a
        for i,val in lam.items():
            for j,a in self.ub[i]:sums[j]+=val*a
        assert all(v<=0 for v in sums.values())
        return 'INFEAS',{'eq':{str(i):str(a) for i,a in y.items()},
                'ineqrows':[[[(j,v) for j,v in self.ub[i]],str(a)] for i,a in lam.items()]}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('k',type=int);ap.add_argument('dmax',type=int);ap.add_argument('--levels',default='1,2,3');ap.add_argument('--global-rows',action='store_true');ap.add_argument('--dmin',type=int)
    args=ap.parse_args(); directory=Path(__file__).resolve().parent/'sa_cert';directory.mkdir(exist_ok=True)
    for r in map(int,args.levels.split(',')):
        for d in range(args.dmin or args.k-1,args.dmax+1):
            model=Levels(args.k,d,r,args.global_rows)
            try:decision,cert=model.solve()
            except AssertionError:
                decision,cert='UNKNOWN',{'status':'rational verification failed'}
            name=f'k{args.k}_D{d}_l{r}_glob{int(args.global_rows)}';(directory/(name+'.json')).write_text(json.dumps(cert,separators=(',',':')))
            print(name,decision,'moments',len(model.keys),'eq',len(model.eq),'ub',len(model.ub),flush=True)
            if decision=='FEAS':break
if __name__=='__main__':main()
