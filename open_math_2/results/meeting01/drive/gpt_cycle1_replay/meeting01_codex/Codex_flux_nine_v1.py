# SCRIPT: Codex_flux_nine_v1
# Reject the proposed separator upon a single exact ruler exceeding 32.
from collections import Counter
from fractions import Fraction
from itertools import combinations

def census(k,D):
    hist=Counter()
    def extend(a,used):
        if len(a)==k-1:
            g=[y-x for x,y in zip(a,a[1:]+(D,))]
            hist[2*(g[0]+g[-1])+g[1]+g[-2]]+=1
            return
        for x in range(a[-1]+1,D-(k-2-len(a))):
            new=[x-y for y in a]+[D-x]
            s=set(new)
            if len(s)==len(new) and not s & used:
                extend(a+(x,),used|s)
    extend((0,),{D})
    return hist
def feasible(g):
    x=sorted(g*(j-i) for i,j in combinations(range(9),2))
    D=8*g
    return all(sum(x[:m])>=m*(m+1)//2 and sum(x[-m:])<=m*(D+1)-m*(m+1)//2 for m in range(1,len(x)+1))
hist=census(9,48)
print('exact charge histogram',sorted(hist.items()))
print('oriented rulers',sum(hist.values()),'cap',max(hist),'target',36,'bound',Fraction(36-max(hist),275-max(hist)))
print('first feasible integer spacing',next(g for g in range(1,9) if feasible(g)))
assert sum(hist.values())==80 and max(hist)==32 and feasible(6) and not feasible(5)
