# SCRIPT: Codex_flux_anchor_v1
# Kill before run: a genuine Sidon distribution with equal mean gaps rejects
# equal mean spacing as a diagnostic of failed sample-level gluing.
from itertools import combinations
from fractions import Fraction
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import MEETING_01_Codex_v1 as controls

def check_circle(points, period):
    n = len(points)
    residues = {(x-y) % period for x in points for y in points if x != y}
    assert len(residues) == n*(n-1) and 0 not in residues
    totals = [0]*n
    for pivot in points:
        ruler = tuple(sorted((a-pivot) % period for a in points)) + (period,)
        controls.check(ruler)
        gaps = [b-a for a,b in zip(ruler,ruler[1:])]
        totals = [a+b for a,b in zip(totals,gaps)]
    assert totals == [period]*n
    return Fraction(period,n)

def state(r,w):
    edges = {(i,j) for i,j in combinations(range(len(r)),2) if r[j]-r[i]<w}
    k = len(r)
    q = 0
    for i in range(k):
        for j in range(k):
            outgoing=sum((i,h) in edges and (j,h) in edges for h in range(k))
            incoming=sum((h,i) in edges and (h,j) in edges for h in range(k))
            q += (outgoing-incoming)**2
    t = sum(j-i for i,j in edges)
    return edges,Fraction(q)-Fraction(12*t*t,k*(k*k-1))

def main():
    old = controls.measure
    entries = []
    def collect(name,family,ruler):
        entries.append((name,ruler))
        return old(name,family,ruler)
    controls.measure = collect
    try:
        with redirect_stdout(StringIO()):
            controls.main()
    finally:
        controls.measure = old
    # A linear Sidon ruler embeds into a cyclic group of size 2D+1.
    print('control  original_marks  period  equal_mean_gap')
    for name,r in entries:
        p=2*r[-1]+1
        print(name,len(r),p,check_circle(r,p))
    print('total controls',len(entries))
    points=(0,1,3,7,15,31,36,54,63)
    print('dense example',len(points)+1,73,check_circle(points,73))
    a=(0,1,4,10,12,17)
    b=(0,1,4,10,15,17)
    controls.check(a);controls.check(b)
    assert state(a,8)==state(b,8)
    print('matched width 8',state(a,8)[1])
    print('width 9',state(a,9)[1],state(b,9)[1])
if __name__=='__main__':
    main()
