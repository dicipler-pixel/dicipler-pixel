# SCRIPT: ten_eleven_search.py
# LEAD_v4 Open Math item: search k=10,11 for the endpoint-weighted functional that
# maximizes [mean-feasible L] − [max genuine L], generalizing the k=9 separation (4 at D=48).
from itertools import combinations

def enumerate_sidon(k, D):
    rulers=[]
    def bt_final(marks, used):
        x=D; new=[x-m for m in marks]
        if any(d in used for d in new): return
        allm=marks+[x]
        ds=[y-z for y,z in combinations(allm,2)]
        if len(set(ds))==len(ds)==k*(k-1)//2: rulers.append(tuple(allm))
    def bt2(marks, used):
        need=k-len(marks)
        if need==1: bt_final(marks, used); return
        lo=marks[-1]+1; hi=D-need+1
        for x in range(lo, hi+1):
            new=[x-m for m in marks]
            if any(d in used for d in new): continue
            bt2(marks+[x], used|set(new))
    bt2([0], set())
    return rulers

def Lval(ruler, c):
    g=[ruler[i+1]-ruler[i] for i in range(len(ruler)-1)]
    return sum(ci*gi for ci,gi in zip(c,g))

import sys, time
for k, Ds in [(10, [55,56]), (11, [72])]:
    pass
    opt = {10:55, 11:72}[k]
    for D in Ds:
        if D>opt+2: print(f"k={k} D={D}: skipped (past separation window)"); continue
        t0=time.time()
        rs=enumerate_sidon(k, D)
        dt=time.time()-t0
        print(f"k={k} D={D}: {len(rs)} rulers ({dt:.1f}s)")
        # weight patterns: (end weight a, next-in weight b) with a,b in 0..4; plus uniform
        best=None
        for a in range(0,5):
            for b in range(0,5):
                if a==0 and b==0: continue
                c=[0]*(k-1); c[0]=a; c[-1]=a
                if k>=4: c[1]=b; c[-2]=b
                S=sum(c)
                if S==0: continue
                mx=max(Lval(r,c) for r in rs)
                meanfeas = (D/(k-1))*S   # equal-gap mean-feasible value
                sep=meanfeas-mx
                if best is None or sep>best[0]: best=(sep,a,b,mx,meanfeas)
        print(f"   best endpoint-functional: sep={best[0]:.2f} (c_end={best[1]}, c_next={best[2]}), genuine max={best[3]}, mean-feasible={best[4]:.2f}")
        # uniform
        c=[1]*(k-1); mx=max(Lval(r,c) for r in rs); mf=D/(k-1)*(k-1)
        print(f"   uniform: genuine max={mx}, mean-feasible={mf:.1f}, sep={mf-mx:.2f}")
        if dt>60: print("   (slow — stopping this k)"); break
