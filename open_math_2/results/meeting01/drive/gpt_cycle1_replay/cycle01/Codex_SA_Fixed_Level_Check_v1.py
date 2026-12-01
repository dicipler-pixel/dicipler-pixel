# SCRIPT: Codex_SA_Fixed_Level_Check_v1
# Reject the construction on any exact marginal inconsistency, repeated
# directed jitter difference, unsafe rank boundary or infeasible flat-tail prefix.
from fractions import Fraction as F
from math import prod,ceil
from itertools import permutations

def T(n):return n*(n+1)//2
def g0(k):
    def tr(r):
        count=r*k-T(r)
        rank_total=r*(r+1)*(3*k-2*r-1)//6
        return F(T(count),rank_total)
    g=ceil(max(F(3*(k+1),8),max(map(tr,range(1,k)))))
    for r in range(1,k):
        m=r*k-T(r); R=r*(r+1)*(3*k-2*r-1)//6
        assert g*R>=T(m)
        n=T(r)
        assert n+g*(r*(r+1)*(r-1)//3)>=T(n)
    return g

def verify(k,level):
    M=level+3;A=[(1<<j)-1 for j in range(1,M+1)]
    J=max(A); G0=g0(k);G=max(G0+J,2*J+1)
    assert len({y-x for x in [0]+A for y in [0]+A if x!=y})==(M+1)*M
    for s in range(M):
        p=F(1,prod(range(M-s+1,M+1)))
        pnext=F(1,prod(range(M-s,M+1)))
        assert (M-s)*pnext==p
    # Six joint sites suffice even at level three: two fixed plus four unfixed interior jitters.
    # Here we also explicitly inspect both anchor orientations in all local words.
    for sample in permutations(A,4):
        colors=(0,*sample,0)
        seen={}
        for i in range(len(colors)):
            for j in range(i+1,len(colors)):
                pair=(colors[i],colors[j])
                # same signed error on two ordered edges is forbidden except
                # when they are the same indexed edge. Independent of ranks.
                error=colors[j]-colors[i]
                assert error not in seen,(sample,seen[error],(i,j))
                seen[error]=(i,j)
    assert G-2*J>=1 and G-J>=G0
    n=k-1;D=n*G
    for h in range(1,n):
        assert h*G-J>=h*G0
        assert (n-h)*G-J+1>=(n-h)*G0+1
    target=G+(A[1]-A[0])
    # Internal ordered pair producing smallest positive internal jitter
    # difference is unique, and this difference is absent from the alphabet itself.
    assert A[1]-A[0] not in A
    overload=F(k-3,M*(M-1))
    assert overload>1
    print(k,level,M,J,G0,G,D,k*k-D,target,overload)
print('k level colors max_jitter flat_threshold spacing D k²−D overused_length expected_uses')
for l in [1,2,3]:
    for k in [256,4096,16384,65536]:verify(k,l)
