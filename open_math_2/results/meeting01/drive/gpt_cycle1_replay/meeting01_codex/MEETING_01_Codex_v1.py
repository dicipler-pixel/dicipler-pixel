# SCRIPT: MEETING_01_Codex_v1
# Kill before test: a certificate gain O(k) cannot supply a k^(3/2) correction.
# Use exact, unweighted selections of endpoint pairs and the distinct-slot lower bound.
# Keep fixed congestion and optimized congestion as separate comparisons.
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from math import isqrt,ceil,log
from random import Random
import sys
if not __debug__: raise RuntimeError("Assertions required")
def T(x): return x*(x+1)//2
def M(k,t): return t*k-T(t)
def blocks(k,p):
    a,b=divmod(k,p)
    return p*T(a-1)+a*b
def intervals(k,C):
    return min((p-1)*C+blocks(k,p) for p in range(1,k+1))
def greedy(k,C):
    active=[]; completed=0
    for i in range(k):
        completed+=active.count(i)
        active=sorted([x for x in active if x>i]+list(range(i+1,k)))[:C]
    return completed
@lru_cache(None)
def certify(k):
    # Unweighted labelled optimum; envelope is affine between integer breakpoints.
    Cs={1,k*k//4}|{blocks(k,p)-blocks(k,p+1) for p in range(1,k)}
    lab,Cstar=max((F(T(intervals(k,c)),c),c) for c in Cs if 0<c<=k*k//4)
    base=max([F(T(M(k,r)),T(r)) for r in range(1,k//2+1)]+[F(T(T(k-1)),k*k//4)])
    if k<=20:
        allc=list(range(1,k*k//4+1))
        assert all(greedy(k,c)==intervals(k,c) for c in allc)
        assert lab==max(F(T(greedy(k,c)),c) for c in allc)
    return base,lab,Cstar
def check(a):
    k=len(a); d=[y-x for x,y in combinations(a,2)]
    assert tuple(sorted(set(a)))==a and a[0]==0
    assert len(set(d))==T(k-1)
    assert len({x+y for x,y in combinations_with_replacement(a,2)})==T(k)
def measure(name,family,a):
    check(a); k=len(a); D=a[-1]; t=min(k//2,isqrt(k))
    S=sum(a[j]-a[i] for i in range(k) for j in range(i+1,min(k,i+t+1)))
    P=S-T(M(k,t)); C=T(t); E=C*D-S
    E2=sum((t-m+1)*(a[m-1]+D-a[-m]) for m in range(2,t+1))
    delta=P+E-(C*D-T(M(k,t)))
    assert delta==0 and min(P,E)>=0 and E==E2
    b,l,cs=certify(k)
    fixed=F(T(intervals(k,C))-T(M(k,t)),C)
    assert fixed==0 and 0<=b<=l<=D
    return name,family,k,D,t,P,E,delta,fixed,b,l,l-b,ceil(l)-ceil(b),cs
def rows(path):
    for line in Path(path).read_text().splitlines():
        if not line or line.startswith('#'):continue
        name,k,d,s=line.split()
        a=tuple(map(int,s.split(',')))
        assert (len(a),a[-1])==(int(k),int(d))
        yield name,a
def fit(data,col):
    points=[(log(row[2]),log(row[col])) for row in data if row[col]>0]
    if len(set(x for x,y in points))<2:return 'NA'
    x0=sum(x for x,y in points)/len(points);y0=sum(y for x,y in points)/len(points)
    return f'{sum((x-x0)*(y-y0) for x,y in points)/sum((x-x0)**2 for x,y in points):.5f}'
def main():
    out=[]
    for name,a in rows('RULERS_01.txt'):out.append(measure(name,name.split('_')[0],a))
    for name,a in rows('Codex_supplement_v1.txt'):
        out.append(measure(name,'golomb' if name.startswith('optimal') else 'extended_'+name.split('_')[0],a))
    groups=defaultdict(list)
    for D in range(15,41):
        for mid in combinations(range(1,D),4):
            a=(0,*mid,D);d=tuple(sorted(y-x for x,y in combinations(a,2)))
            if len(set(d))==15 and a<=tuple(D-x for x in a[::-1]):groups[d].append(a)
    contrasts=0
    for idx,g in enumerate(v for v in groups.values() if len(v)>1):
        pair=[measure(f'homometric_{idx}_{i}','homometric',a) for i,a in enumerate(g)]
        assert len(pair)==2
        contrasts+=pair[0][5]!=pair[1][5];out.extend(pair)
    rng=Random(30)
    for k0 in (8,16,32,64):
        p=next(p for p in range(k0,2*k0) if all(p%i for i in range(2,isqrt(p)+1)))
        a=tuple(2*p*i+i*i%p for i in range(p))
        out.append(measure(f'ET_{p}','ET',a))
        marks={0};ds=set()
        while len(marks)<k0:
            x=rng.randrange(1,4*k0**3)
            fresh={abs(x-y) for y in marks}
            if x not in marks and len(fresh)==len(marks) and ds.isdisjoint(fresh):
                marks.add(x);ds.update(fresh)
        out.append(measure(f'greedy_{k0}','greedy',tuple(sorted(marks))))
    print('name family k D t P E scalar_gap fixed_load_gain rank_opt label_opt real_gain integer_gain label_load')
    for row in out: print(*row)
    print('SUMMARY paired_P_separations_at_fixed_t',contrasts)
    print('SUMMARY total_rows',len(out))
    for fam in dict.fromkeys(row[1] for row in out):
        rr=[row for row in out if row[1]==fam]
        print('FIT',fam,'rows',len(rr),'positive',sum(row[11]>0 for row in rr),
              'best_real',fit(rr,11),'fixed_load',fit(rr,8),'max_real',max(row[11] for row in rr))
    print('CONTROL k10 exact rank labelled capacity',*certify(10))
if __name__=='__main__':main()
