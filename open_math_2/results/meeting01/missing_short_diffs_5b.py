# SCRIPT: missing_short_diffs_5b.py
# LEAD item 5b: count short differences missing below w = floor(k^1.5) on RULERS_01 rulers.
# Late-echo theory: capacity in (D, D+w] <= silent count <= missing-below-w count.
# Kill condition (lead): if the count is O(k^eps)-small, the late-echo bound bites;
# if it grows like a power of k, record the exponent and close this route.
from itertools import combinations
import json, math, re
def k32(k): return int(round(k**1.5))
rows=[]
for line in open('RULERS_01.txt'):
    m=re.match(r'(\S+)\s+(\d+)\s+(\d+)\s+(.*)', line.strip())
    if not m: continue
    name,k,D=m.group(1),int(m.group(2)),int(m.group(3))
    A=[int(x) for x in m.group(4).split(',')]
    assert len(A)==k and A[-1]-A[0]==D
    dset={y-x for x,y in combinations(A,2)}
    w=k32(k)
    missing=sum(1 for d in range(1,w+1) if d not in dset)
    rows.append((name,k,D,w,missing))
def fit(pts):
    n=len(pts); sx=sum(math.log(k) for k,_ in pts); sy=sum(math.log(c) for _,c in pts)
    sxx=sum(math.log(k)**2 for k,_ in pts); sxy=sum(math.log(k)*math.log(c) for k,c in pts)
    b=(n*sxy-sx*sy)/(n*sxx-sx*sx); a=math.exp((sy-b*sx)/n)
    return a,b
gol=[(k,c) for n,k,D,w,c in rows if n.startswith('golomb_optimal') and c>0]
alg=[(k,c) for n,k,D,w,c in rows if ('cut_' in n) and c>0]
print(f"{'name':22s} {'k':>4s} {'w=k^1.5':>8s} {'missing':>8s}")
for n,k,D,w,c in rows: print(f"{n:22s} {k:4d} {w:8d} {c:8d}")
a,b=fit(gol); print(f"\ngolomb_optimal fit: missing ~= {a:.3f}*k^{b:.3f}   (k=4..16, {len(gol)} pts)")
a2,b2=fit(alg); print(f"algebraic cuts fit: missing ~= {a2:.3f}*k^{b2:.3f}   (k=6..62, {len(alg)} pts)")
cyc=[(n,k,w,c) for n,k,D,w,c in rows if n.startswith('cyclic')]
print("cyclic cuts:", cyc)
json.dump([{'name':n,'k':k,'D':D,'w':w,'missing':c} for n,k,D,w,c in rows], open('missing_5b.json','w'), indent=1)
print("saved missing_5b.json")
