# SCRIPT: Codex_flux_seven_v1
# Kill before run: discard the sample-level separator if any ruler violates
# the endpoint cap, or any distinct-assignment subset inequality fails.
from fractions import Fraction as F
from itertools import combinations
k=7
D=26
means=sorted(F(D*(j-i),k-1) for i,j in combinations(range(k),2))
for m in range(1,len(means)+1):
    tri=m*(m+1)//2
    assert sum(means[:m])>=tri and sum(means[-m:])<=m*(D+1)-tri
rulers=[]
for interior in combinations(range(1,D),k-2):
    a=(0,*interior,D)
    if len({y-x for x,y in combinations(a,2)})==k*(k-1)//2:
        rulers.append((a,a[1]+D-a[-2]))
cap=max(t for _,t in rulers)
bad=2*D-3
p=(2*means[0]-cap)/(bad-cap)
print('bounded mean prefix tests',2*len(means),'pass')
for a,t in rulers: print(*a,'end sum',t)
print('rulers',len(rulers),'end cap',cap,'bad cap',bad,'mean',2*means[0],'failure probability at least',p)
assert (len(rulers),cap,p)==(14,5,F(1,12))
