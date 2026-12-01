# SCRIPT: Codex_SA_Sqrt_Depth_v1
# Reject a parameter row if any exact block-end reserve or partial-block chord
# fails to dominate an arbitrary jitter in [0,J].
from math import isqrt,ceil
from fractions import Fraction as F
from itertools import combinations

def T(x):return x*(x+1)//2
def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def check(k,l):
 M=l+3;p=next(z for z in range(M+1,2*M+3) if prime(z))
 A=[2*p*j+(j*j)%p for j in range(M+1)];J=A[-1]
 assert len({b-a for a,b in combinations(A,2)})==T(M)
 assert 8*J<=k
 blocks=[(h,h*k-T(h),T(h)*(3*k-2*h-1)//3) for h in range(1,k)]
 G0=ceil(max([F(3*(k+1),8)]+[F(T(m),R) for h,m,R in blocks]))
 G=G0+4;D=(k-1)*G
 assert G>2*J and 8*(G-J)>=3*(k+1)
 prev=0;small=0
 for h,m,R in blocks:
    reserve=G*R-T(m)-J*T(h)
    assert reserve>=0
    n=k-h
    if n<4*J:
        assert 2*min(prev,reserve)>=J*n
        small+=1
    prev=reserve
 diff=A[2]-A[1]
 assert diff not in A
 expected=F(k-3,M*(M-1))
 assert expected>1
 print(k,l,M,p,J,G0,G,D,k*k-D,small,G+diff,expected)
print('k SA_level alphabet prime J G0 G D deficit blocks_requiring_reserve violated_length expected_uses')
for k in [1024,4096,16384,65536,262144]:
    l=max(1,isqrt(k//32)-4)
    check(k,l)
