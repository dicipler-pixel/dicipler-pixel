# SCRIPT: fit_witness
# Reject sub-3/2 deficit gain from the adjacent relaxation if exact witness deficits have positive asymptotic k^(3/2) coefficient.
from fractions import Fraction as F
from math import ceil,log
from pathlib import Path
def witness(k):
    def bound(r):
        s=r*k-r*(r+1)//2
        R=r*(r+1)*(3*k-2*r-1)//6
        return F(s*(s+1),2*R)
    g0=ceil(max(F(3*(k+1),8),max(bound(r) for r in range(1,k))))
    m=(k-1)//2
    b=max(0,ceil((g0-F(3*m,2))/3))
    G=F(3*m,2)+3*b
    return g0,G,int(2*m*G)
def fit(rows):
    x=[log(k) for k,d in rows];y=[log(d) for k,d in rows]
    a=sum(x)/len(x);b=sum(y)/len(y)
    return sum((i-a)*(j-b) for i,j in zip(x,y))/sum((i-a)**2 for i in x)
rows=[]
print('k threshold mean diameter deficit')
for l in range(5,17):
    k=2**l+1
    g,G,D=witness(k)
    print(k,g,G,D,k*k-D)
    rows.append((k,k*k-D))
print('descriptive log slope all',fit(rows),'last six',fit(rows[-6:]))
