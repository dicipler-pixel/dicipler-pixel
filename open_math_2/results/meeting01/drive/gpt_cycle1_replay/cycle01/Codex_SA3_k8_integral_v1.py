# SCRIPT: Codex_SA3_k8_integral_v1
# Integral feasibility is an upper bound for every local SA level; integral nonexistence alone says nothing on fractional SA.
from itertools import accumulate,combinations
def find(k,D):
    used=[set() for _ in range(k)]
    def grow(a):
        n=len(a)
        if n==k:return a
        for x in range(D if n==k-1 else a[-1]+1,D-(k-n-1)+1):
            add=[x-y for y in reversed(a)]
            if any(add[r-1] in used[h] for r in range(1,n+1) for h in range(max(1,r-1),min(k-1,r+1)+1)):continue
            for r,d in enumerate(add,1):used[r].add(d)
            ans=grow(a+[x])
            if ans:return ans
            for r,d in enumerate(add,1):used[r].remove(d)
    return grow([0])
if __name__=='__main__':
 for D in range(22,38):
    marks=find(8,D)
    print(D,marks,flush=True)
    if marks:break
