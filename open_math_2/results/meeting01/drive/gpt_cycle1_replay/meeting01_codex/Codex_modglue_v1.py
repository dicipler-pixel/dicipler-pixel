# SCRIPT: Codex_modglue_v1
# Reject a feasible example on any failed classwise lower or upper subset inequality.
from random import Random
from collections import Counter
def witness(k,m,G,seed):
 R=Random(seed);D=(k-1)*G
 z=[0]+[R.randrange(m) for i in range(k-2)]+[D%m]
 H=[Counter() for _ in range(m)]
 for j in range(1,k):
  for i in range(j):H[(z[j]-z[i])%m][j-i]+=1
 for c,h in enumerate(H):
  low=c or m; hi=D-(D-c)%m
  for rev in [False,True]:
   q=s=0
   for t in sorted(h,reverse=rev):
    q+=h[t];s+=h[t]*t*G
    if (s>hi*q-m*q*(q-1)//2 if rev else s<low*q+m*q*(q-1)//2):return False
 return True
if __name__=='__main__':
 for k in (32,64,128):
  for m in (2,3,5,6):
   for G in range(k-2*int(k**.5),k+4):
    s=next((s for s in range(40) if witness(k,m,G,s)),None)
    if s is not None:
     print(k,m,G,s,flush=True);break
