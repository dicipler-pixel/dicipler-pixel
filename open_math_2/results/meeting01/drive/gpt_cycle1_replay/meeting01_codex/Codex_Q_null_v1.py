# SCRIPT: Codex_Q_null_v1
# Kill condition (before run): reject growth alone as location evidence if the
# width-D matrix on every sorted ruler supplies excess of order k^4.
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import importlib.util
spec=importlib.util.spec_from_file_location("meeting","MEETING_01_Codex_v1.py")
meeting=importlib.util.module_from_spec(spec);spec.loader.exec_module(meeting)
def exact(a,w):
    k=len(a);out=[0]*k;inc=[0]*k;G=0
    for i,j in combinations(range(k),2):
        if a[j]-a[i]<w:
            out[i]|=1<<j;inc[j]|=1<<i;G+=j-i
    norm=sum(((out[i]&out[j]).bit_count()-(inc[i]&inc[j]).bit_count())**2
             for i in range(k) for j in range(k))
    return F(norm)-F(12*G*G,k*(k*k-1))
def null(k):
    return F((k-3)*(k-2)*(k**4+4*k**3-13*k**2-16*k+12),6*k*(k+1))
def peak(a):
    k=len(a);out=[[] for _ in a];inc=[[] for _ in a];H=[[0]*k for _ in a]
    W=k*(k*k-1);G=Q=best=0;arg=1;D=a[-1]
    for d,i,j in sorted((a[j]-a[i],i,j) for i,j in combinations(range(k),2)):
        if d==D:break
        Q+=2*(H[i][i]-H[j][j])+2;H[i][i]+=1;H[j][j]-=1
        for u in inc[j]:
            Q+=4*H[i][u]+2;H[i][u]+=1;H[u][i]+=1
        for v in out[i]:
            Q+=-4*H[j][v]+2;H[j][v]-=1;H[v][j]-=1
        inc[j].append(i);out[i].append(j);G+=j-i
        score=Q*W-12*G*G
        if score>best:best,arg=score,d+1
    assert F(Q*W-12*G*G,W)==null(k)
    assert F(best,W)==exact(a,arg)
    return F(best,W),arg
def batch():
    A=list(meeting.rows('RULERS_01.txt'))+list(meeting.rows('Codex_supplement_v1.txt'))
    # Same homometric, ET and greedy control construction as prior meeting script.
    import contextlib,io
    orig=meeting.measure; more=[]
    def collect(n,f,a):
        if f in ('ET','homometric','greedy'): more.append((n,a))
        return orig(n,f,a)
    meeting.measure=collect
    with contextlib.redirect_stdout(io.StringIO()):meeting.main()
    return A+more
counts=defaultdict(int); print("name k D strict_null strict_peak width_of_first_peak peak_minus_null")
for name,a in batch():
    k=len(a);D=a[-1];meeting.check(a)
    assert exact(a,D)==null(k) and exact(a,D+1)==F(k*(k-2)*(k*k-1),6)
    if k<=64:
        value,w=peak(a)
        if k<=10: assert value==max(exact(a,h) for h in range(1,D+1)) if D<=600 else value==max(exact(a,h) for h in {1,D}|{min(D,a[j]-a[i]+1) for i,j in combinations(range(k),2)})
        print(name,k,D,null(k),value,w,value-null(k))
        counts['peaks']+=1;counts['strictly_above_null']+=value>null(k)
    else:print(name,k,D,null(k),"NA NA NA")
    counts['endpoint_checked']+=1
print(dict(counts))
