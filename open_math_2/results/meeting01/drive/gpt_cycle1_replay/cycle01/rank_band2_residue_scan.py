# SCRIPT: rank_band2_residue_scan
from itertools import product
from collections import deque
from math import gcd
def good(R,m,b):
 L=len(R)
 if not L:return False
 summ=[0]
 for a in R*2:summ.append(a+summ[-1])
 levels=[]
 # qL+r shifts q sum(R); only compare within nearby boundaries
 for h in range(L+b):
  q,r=divmod(h,L)
  bits=sum(1<<x for x in {(summ[i+r]-summ[i]+q*summ[L])%m for i in range(L)})
  if any(u&bits for u in levels[-b:]):return False
  levels.append(bits)
 return True
for m in range(4,25):
 S=[(i,m-i) for i in range(1,(m+1)//2)]
 ans=[]
 for pick in product(*[(None,*p) for p in S]):
  r=tuple(sorted(x for x in pick if x))
  if len(r)<len(ans):continue
  if good(r,m,2):
   if len(r)>len(ans) or r<ans:ans=r
 print(m,len(ans),ans,flush=True)
