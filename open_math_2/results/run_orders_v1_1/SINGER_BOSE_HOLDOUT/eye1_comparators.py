#!/usr/bin/env python3
"""Eye-1 random comparators, computed for real and STORED with their rulers.
Fills the gap m4's plate disclosed: eye1_readings.json has no comparator values because the
randomized-DFS generator failed at k>=20 on an earlier attempt. This run stores every generated
ruler so the comparison is reproducible.
Definition (frozen, same as eye1_readings): near-collision = two mark pairs with |dL|=1;
readings = equal-span fraction and mean |span difference|."""
import json, random, statistics, time, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(HERE,'holdout_rulers.json')))
def eye1(A):
    n=len(A); by_len={}
    for i in range(n):
        for j in range(i+1,n): by_len.setdefault(A[j]-A[i],[]).append(j-i)
    nc=0; same=0; sd=[]
    for L in sorted(by_len):
        for sA in by_len[L]:
            for sB in by_len.get(L+1,[]):
                nc+=1; sd.append(abs(sA-sB))
                if sA==sB: same+=1
    return nc,(same/nc if nc else None),(sum(sd)/len(sd) if sd else None)
def dfs_golomb(k,D,rng,cap=8_000_000):
    """0 and D pinned; interior placed by randomized backtracking; returns sorted ruler or None."""
    A=[0,D]; used={D}; steps=[0]
    def rec(c):
        if c==k-2: return True
        steps[0]+=1
        if steps[0]>cap: raise TimeoutError
        cands=[x for x in range(1,D) if all(abs(x-a) not in used for a in A)]
        rng.shuffle(cands)
        for x in cands[:60]:
            ds=[abs(x-a) for a in A]
            new=[v for v in ds if v not in used]
            if len(new)!=len(ds) or len(set(new))!=len(new): continue
            used.update(new); A.append(x)
            if rec(c+1): return True
            A.pop()
            for v in new: used.discard(v)
        return False
    try: return sorted(A) if rec(0) else None
    except TimeoutError: return None
out={}
t0=time.time()
for fam in ('singer','bose'):
    for r in d[fam]:
        key=f"{fam}-q{r['q']}"; k=r['k']; D=r['D']
        rng=random.Random(20261130 + k)
        got=[]
        for attempt in range(10):
            R=dfs_golomb(k,D,rng)
            if R is None: continue
            nc,f,m=eye1(R)
            if f is not None: got.append(dict(ruler=R, equal_frac=f, mean_span_diff=m))
            if len(got)>=4: break
        if got:
            out[key]=dict(n=len(got), equal_frac=statistics.mean(g['equal_frac'] for g in got),
                          mean_span_diff=statistics.mean(g['mean_span_diff'] for g in got),
                          rulers=got)
            print(f"{key} k={k}: comparator n={len(got)} equal_frac={out[key]['equal_frac']:.3f} mean|dspan|={out[key]['mean_span_diff']:.2f} [{time.time()-t0:.0f}s]",flush=True)
        else:
            out[key]=dict(n=0, equal_frac=None, mean_span_diff=None, rulers=[])
            print(f"{key} k={k}: comparator FAILED (no ruler found) [{time.time()-t0:.0f}s]",flush=True)
        json.dump(out,open(os.path.join(HERE,'eye1_comparators.json'),'w'))
print("done",sum(1 for v in out.values() if v['n']>0),"of",len(out),"rulers with real comparators")
