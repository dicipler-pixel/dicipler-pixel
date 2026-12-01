# SCRIPT: jitter_certificate
# Kill the pseudo-solution if a local collision, inconsistent injection count, or insufficient conditional subset envelope is found.
from itertools import combinations,permutations,accumulate
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
def flat(k):
    def lower(r):
        s=r*k-r*(r+1)//2
        R=r*(r+1)*(3*k-2*r-1)//6
        return F(s*(s+1),2*R)
    return ceil(max(F(3*(k+1),8),max(lower(r) for r in range(1,k))))
def falling(q,n):
    return prod(range(q-n+1,q+1))
def verify(k,r):
    # Reserve the first mark (0) and take 2r+6 additional Golomb colors.
    q=2*r+6
    # Exact prefix of a 13-mark Golomb ruler supplies all three tested color sets.
    J=(0,2,5,25,37,43,59,70,85,89,98,99,106)[:q+1]
    assert len({a-b for a in J for b in J if a!=b})==q*(q+1)
    B=J[-1];g0=flat(k);G=max(2*B+1,g0+B);n=k-1;D=n*G
    for t in range(q):
        assert F(q-t,falling(q,t+1))==F(1,falling(q,t))
    for h in range(1,n):
        assert h*G-B>=h*g0
        assert (n-h)*G-B>=(n-h)*g0
    assert D>=n*g0
    # The rank-one slot corresponding to a specified nonzero ordered interior
    # color difference is claimed with this expectation just by interior gaps.
    slot=F(k-3,q*(q-1))
    if k>=257:assert slot>1
    print(r,k,q,B,g0,G,D,k*k-D,slot)
if __name__=='__main__':
    print('r k positive_colors max_jitter G0 step D deficit slot_lower')
    for r in (1,2,3):
        for k in (257,1025,4097,16385,65537):verify(k,r)
