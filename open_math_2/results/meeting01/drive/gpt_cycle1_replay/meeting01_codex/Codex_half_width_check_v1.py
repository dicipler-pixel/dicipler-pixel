# SCRIPT: Codex_half_width_check_v1
# Kill a density interpretation if a sparse Sidon family exceeds the dense limit.
from itertools import combinations
from fractions import Fraction as F
from math import comb
def test(a):
 k=len(a);D=a[-1];w=D//2
 rows=[0]*k;cols=[0]*k;t=m=0
 for i,j in combinations(range(k),2):
  if a[j]-a[i]<w:
   rows[i]|=1<<j; cols[j]|=1<<i; t+=j-i; m+=1
 q=sum(((rows[i]&rows[j]).bit_count()-(cols[i]&cols[j]).bit_count())**2 for i in range(k) for j in range(k))
 exc=F(q)-F(12*t*t,k*(k*k-1)); C=max(sum((rows[i] >> (z+1)).bit_count() for i in range(z+1)) for z in range(k-1))
 T=lambda n:n*(n+1)//2
 long=comb(k,2)-m; bound=max(2*m+2,2*long-3,F(T(m),C) if C else 0)
 return m,exc,bound
if __name__=='__main__':
 import random
 rng=random.Random(30)
 for k in [6,10,16,32]:
  # 2^i-1 distinct differences by v2. Pick outlier so it is the ONLY outlier.
  cluster=[2**i-1 for i in range(k-1)];D=4*cluster[-1]+2
  a=cluster+[D];vals=test(a);ap=test([D*i//(k-1) for i in range(k)])
  spread=[test([0,*sorted(rng.sample(range(1,D),k-2)),D])[1] for j in range(256)]
  print(k,D,vals,ap,max(spread),sum(z<vals[1] for z in spread))
