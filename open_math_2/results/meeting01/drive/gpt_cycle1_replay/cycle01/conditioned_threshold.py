# SCRIPT: conditioned_threshold
# Reject the increasing mod-three family as an asymptotic obstruction with pointwise tests if required diameters exceed k² at leading order.
from itertools import accumulate
def check(k,b):
    a=[0,*accumulate((3*(i//2)+1+i%2+3*b) for i in range(k-1))]
    D=a[-1]
    ds=sorted(a[j]-a[i] for j in range(k) for i in range(j))
    for seq in (iter(ds),(D+1-x for x in reversed(ds))):
        total=0
        for n,x in enumerate(seq,1):
            total+=x
            if total<n*(n+1)//2:return False
    return True
print('k minimal_b D D_over_k2')
for k in [9,17,33,65,129,257,513,1025]:
    lo=-1;hi=k
    while hi-lo>1:
        mid=(hi+lo)//2
        if check(k,mid):hi=mid
        else:lo=mid
    D=sum(3*(i//2)+1+i%2+3*hi for i in range(k-1))
    print(k,hi,D,D/k**2,flush=True)
from math import exp
print('analytic liminf coefficient',.75+1.5/(exp(1.5)-1))
