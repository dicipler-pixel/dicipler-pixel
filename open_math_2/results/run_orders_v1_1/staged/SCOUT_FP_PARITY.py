# SCRIPT: SCOUT_FP_PARITY (01-05 combined)
# Erdos 30 scouting, 28 Nov 2026. Prime ladder: positivity + mod-p reciprocal parity.
# Test: R(z) = z^L [k + sum_{d in S}(z^d + z^-d)]. A real ruler F gives R = F(z) z^L F(1/z), so mod any prime p
# every self-reciprocal irreducible factor of R appears with even multiplicity. Necessary, not sufficient.
# Positive control: optimal rulers pass at every prime. Lists of size k(k-1)/2 using max distance L = optimum-1 cannot be rulers.
import itertools, numpy as np
from sympy.polys.galoistools import gf_factor
from sympy.polys.domains import ZZ

def coeffs(k,S,L):
    c=[0]*(2*L+1); c[L]=k
    for d in S: c[L+d]+=1; c[L-d]+=1
    return c[::-1]
def selfrec(f,p):
    r=f[::-1]
    if r[0]%p==0: return False
    inv=pow(r[0],p-2,p); r=[(x*inv)%p for x in r]
    return r==[x%p for x in f]
def parity_ok(c,p):
    lc,facs=gf_factor([x%p for x in c],p,ZZ)
    return all(not(e%2 and selfrec(f,p)) for f,e in facs)

def run(k,L,primes=(2,3,5,7,11,13,17,19,23),coarse=801,fine=40001,block=20000):
    miss=L-k*(k-1)//2
    th=np.linspace(0,np.pi,coarse); C=np.cos(np.outer(np.arange(L+1),th)).astype(np.float32)
    full=(k+2*C[1:].sum(0)).astype(np.float32)
    keep=[]; n=0; it=itertools.combinations(range(1,L),miss)
    while True:
        blk=np.array(list(itertools.islice(it,block)),dtype=np.int16)
        if len(blk)==0: break
        n+=len(blk); v=full[None,:]-2*C[blk].sum(1); keep.extend(blk[v.min(1)>-1e-4].tolist())
    thf=np.linspace(0,np.pi,fine); Cf=np.cos(np.outer(np.arange(L+1),thf)); fullf=k+2*Cf[1:].sum(0)
    keep=[M for M in keep if (fullf-2*Cf[list(M)].sum(0)).min()>-1e-9]
    killed={}; alive=[]
    for M in keep:
        S=set(range(1,L+1))-set(M); c=coeffs(k,S,L); dead=None
        for p in primes:
            if not parity_ok(c,p): dead=p; break
        killed[dead]=killed.get(dead,0)+1
        if dead is None: alive.append(M)
    return n,len(keep),killed,alive

if __name__=='__main__':
    for A in [(0,1,4,10,12,17),(0,1,4,10,18,23,25),(0,1,4,9,15,22,32,34),(0,1,5,12,25,27,35,41,44)]:
        S={y-x for x,y in itertools.combinations(A,2)}
        assert all(parity_ok(coeffs(len(A),S,A[-1]),p) for p in (2,3,5,7,11,13)), 'control failed'
    print('positive controls pass')
    for k,L in [(6,16),(7,24),(8,33),(9,43)]:   # k=9 takes about 7 minutes
        print(k,L,run(k,L))
# Recorded output (28 Nov 2026):
# 6 16: 15 lists, 0 positive
# 7 24: 1771 lists, 41 positive, killed {2:30, 3:10, 7:1}, alive []
# 8 33: 201376 lists, 565 positive, killed {2:494, 3:64, 5:4, 7:3}, alive []
# 9 43: 26978328 lists, 4588 positive, killed {2:4081, 3:415, 5:63, 7:23, 11:5, 23:1}, alive []
#   the p=23 list (missing 21,27,28,31,34,39,40): R is irreducible over the integers (degree 86).
