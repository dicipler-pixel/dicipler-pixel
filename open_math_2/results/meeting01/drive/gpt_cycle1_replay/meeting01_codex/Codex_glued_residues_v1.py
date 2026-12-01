# SCRIPT: Codex_glued_residues_v1
# Kill the formula if any exhaustive mean differs from the predicted (q-1)m/(2c).
from fractions import Fraction
from itertools import product
from collections import Counter

for k in range(4,8):
    for q in range(2,5):
        for t in range(1,k//2+1):
            edges=[(i,j) for j in range(k) for i in range(max(0,j-t),j)]
            m=len(edges)
            c=t*(t+1)//2
            gain=0
            for others in product(range(q),repeat=k-1):
                a=(0,*others)
                counts=Counter((a[j]-a[i])%q or q for i,j in edges)
                cost=sum(s*n+q*n*(n-1)//2 for s,n in counts.items())
                extra=cost-m*(m+1)//2
                assert extra>=0
                gain+=extra
            actual=Fraction(gain,c*q**(k-1))
            assert actual==Fraction((q-1)*m,2*c)
            print(k,q,t,len(edges),q**(k-1),actual)
