"""n=2: can any star (free hub size, any leg count) beat 5/3?"""
import numpy as np, random, math
from rank_scheme import rank
from fractions import Fraction as F
K = 16
rk = np.array([rank(m,2) for m in range(K)], dtype=np.int16)
X = np.arange(K); Rp = rk[X[:,None]^X[None,:]]
Np = {1:72, 2:48}
def Svec(lab):
    a=np.asarray(lab); hub=a==0
    w=np.zeros((K,K)); w[np.ix_(hub,~hub)]=1.0; w[np.ix_(~hub,hub)]=1.0
    w[(a[:,None]>0)&(a[None,:]>0)&(a[:,None]!=a[None,:])]=4.0
    return {k:int(round(0.5*float(((Rp==k)*w).sum()))) for k in (1,2)}
def r2(S): return F(S[2],48)/F(S[1],72)
def anneal(m, iters, seed, T0=0.8):
    rng=random.Random(seed); lab=[rng.randrange(m+1) for _ in range(K)]
    S=Svec(lab); best=(float(r2(S)), list(lab), dict(S))
    for it in range(iters):
        T=T0*(1-it/iters)+1e-6
        x=rng.randrange(K); c=lab[x]; c2=rng.randrange(m+1)
        if c2==c: continue
        old=lab[x]; lab[x]=c2; Sn=Svec(lab)
        if Sn[1]<=0: lab[x]=old; continue
        a,b=float(r2(Sn)),float(r2(S))
        if a>=b or rng.random()<math.exp((a-b)/max(T,1e-9)):
            S=Sn
            if a>best[0]: best=(a,list(lab),dict(Sn))
        else: lab[x]=old
    return best
best_all=None
for m in (1,2,3,4,5,6):
    for seed in range(6):
        b=anneal(m, 30000, seed)
        if best_all is None or b[0]>best_all[0]: best_all=b
print("n=2 star anneal, best r2 =", best_all[0], " = ", F(best_all[0]).limit_denominator(1000))
print("   S =", best_all[2], " 5/3 =", 5/3)
print("   cluster sizes:", sorted(np.bincount(np.array(best_all[1]))[1:], reverse=True))
