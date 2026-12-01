# SCRIPT: Codex_Cycle_C_Conditional_v1
# Kill conditional-SA benchmark if a supported rational mixture satisfies every
# sampled subset row and realizes exact flat means at k=9,D=48.
from pathlib import Path
import subprocess, tempfile, itertools
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from collections import Counter
source = """
#include <cstdio>
#include <cstdint>
#include <algorithm>
using U=uint64_t;
int a[9]={}; U rows[9]={};
void dfs(int n){
 if(n==9){
   int s[36],c=0;
   for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)s[c++]=a[j]-a[i];
   std::sort(s,s+36);int l=0,h=0;
   for(int i=0;i<36;i++){
     l+=s[i];h+=49-s[35-i];int t=(i+1)*(i+2)/2;
     if(l<t || h<t)return;
   }
   for(int i=1;i<9;i++)std::printf("%d ",a[i]-a[i-1]);std::puts("");return;
 }
 for(int x=n==8?48:a[n-1]+1;x<=48-(8-n);x++){
   U add[9]={};bool ok=true;
   for(int i=0;i<n;i++){
     int h=n-i;add[h]=U(1)<<(x-a[i]);
     if(add[h]&(rows[h]|rows[h-1]|(h<8?rows[h+1]:0))){ok=false;break;}
   }
   if(!ok)continue;
   a[n]=x;for(int h=1;h<=n;h++)rows[h]|=add[h];
   dfs(n+1);for(int h=1;h<=n;h++)rows[h]^=add[h];
 }
}
int main(){dfs(1);}
"""
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'enumerate.cpp'; f.write_text(source)
    binary=Path(d)/'enumerate'
    subprocess.run(['g++','-O3','-std=c++17',str(f),'-o',str(binary)],check=True)
    out=subprocess.check_output([str(binary)],text=True)
g=[tuple(map(int,line.split())) for line in out.splitlines()]
def L(g):return 2*(g[0]+g[-1])+g[1]+g[-2]
print('conditional points',len(g),'maximum L',max(map(L,g)))
print('argmax L',max(g,key=L))
# Work with symmetric mixtures of each vector and its reversal.
pool=[x for x in g if x<=x[::-1]]
targets=[12]*3+[1]
mat=[[x[i]+x[-1-i] for x in pool] for i in range(3)]+[[1]*len(pool)]
opt=linprog(np.zeros(len(pool)),A_eq=mat,b_eq=targets,bounds=(0,None))
print('LP status',opt.status)
if opt.success:
    keep=[(x,Fraction(v).limit_denominator(10**6)) for x,v in zip(pool,opt.x) if v>0]
    assert sum(p for x,p in keep)==1
    assert all(sum(p*(x[i]+x[-1-i]) for x,p in keep)==12 for i in range(4))
    for x,p in keep:
        a=list(itertools.accumulate(x,initial=0))
        counts=Counter()
        All=[]
        for r in range(1,9):
            vals=[v-u for u,v in zip(a,a[r:])]
            assert len(vals)==len(set(vals))
            if r>1:assert set(vals).isdisjoint(last)
            last=vals;All+=vals
        assert a[-1]==48
        for term in (sorted(All),sorted(49-v for v in All)):
            assert all(total>=i*(i+1)//2 for i,total in enumerate(itertools.accumulate(term),1))
        print('mix pair',p,x)
for radius in [2,3]:
    legal=[]
    for x in g:
        a=list(itertools.accumulate(x,initial=0))
        byrank=[{v-u for u,v in zip(a,a[r:])} for r in range(1,9)]
        if all(byrank[r].isdisjoint(byrank[s]) for r in range(8) for s in range(r+1,min(8,r+radius+1))):
            legal.append(x)
    print('band',radius,'conditional points',len(legal),'Lmax',max(map(L,legal)),'argmax',max(legal,key=L))
# Examine minimal joint subset rank certificate. Enumerate all radius-two words
# without filtering on subset inequalities; identify all violated prefix tests.
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'enumerate.cpp'
    f.write_text(source.replace('if(l<t || h<t)return;','(void)t;'))
    binary=Path(d)/'enumerate'
    subprocess.run(['g++','-O3','-std=c++17',str(f),'-o',str(binary)],check=True)
    allrows=subprocess.check_output([str(binary)],text=True)
badsets=[]
for line in allrows.splitlines():
    x=tuple(map(int,line.split()))
    if L(x)<=32 or x>x[::-1]:continue
    a=list(itertools.accumulate(x,initial=0))
    ranks=[[v-u for u,v in zip(a,a[r:])] for r in range(1,9)]
    if not all(set(ranks[r]).isdisjoint(ranks[r+2]) for r in range(6)):continue
    allspans=sum(ranks,[])
    fails=set()
    for tail,vs in [('lo',sorted(allspans)),('hi',sorted(49-v for v in allspans))]:
        for n,total in enumerate(itertools.accumulate(vs),1):
            if total<n*(n+1)//2:fails.add((tail,n))
    badsets.append(fails)
    print('radius2 L>32 reverse rep',x,'L',L(x),'failed_prefixes',sorted(fails))
print('single row counts certifying L<=32', sorted(set.intersection(*badsets)))
for x in [(5,4,8,2,1,15,6,7),(5,4,8,2,1,15,7,6)]:
    a=list(itertools.accumulate(x,initial=0))
    shorts=sorted(v-u for u,v in itertools.combinations(a,2))[:16]
    assert shorts==list(range(1,16))+[15]
    print('exception first sixteen',x,shorts,'sum',sum(shorts))
