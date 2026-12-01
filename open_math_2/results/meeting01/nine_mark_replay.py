# SCRIPT: nine_mark_replay.py
# LEAD_v4 Open Math item: independent replay of the 9-mark separation at (k,D)=(9,48),
# then search k=10,11 for the analogous endpoint-weighted functional.
# Kill condition (lead): the separation stays O(1), or gives a diameter gain of o(k).
from itertools import combinations

def enumerate_sidon_rulers(k, D):
    """All rulers with marks[0]=0, marks[-1]=D, k marks, distinct differences."""
    rulers=[]
    used_diff=set()
    def bt(start_len, marks, used):
        # marks: list so far; start_len: next mark > marks[-1]
        need=k-len(marks)
        if need==1:
            # last mark forced to D
            x=D
            deltas=[x-m for m in marks]+[x-marks[-1]]
            newd=[x-marks[-1]]+[x-m for m in marks]
            if all((x-m) not in used for m in marks) and (x-marks[-1]) not in used:
                # full check
                allm=marks+[x]
                ds=[y-z for y,z in combinations(allm,2)]
                if len(set(ds))==len(ds)==k*(k-1)//2:
                    rulers.append(tuple(allm))
            return
        rem_span=D-start_len
        # prune: remaining marks need rem_span >= need-1 minimum spacing... plus distinct diffs
        for x in range(start_len+1, D-(need-2)):
            new=[x-marks[-1]]+[x-m for m in marks]
            if any(d in used for d in new): continue
            if x-marks[-1]<=0: continue
            bt(x, marks+[x], used|set(new))
    # prune: enumerate increasing interior marks with incremental difference check
    def bt2(marks, used):
        need=k-len(marks)
        if need==1:
            bt_final(marks, used); return
        lo=marks[-1]+1
        hi=D-need+1  # leave room for increasing marks + D
        for x in range(lo, hi+1):
            new=[x-m for m in marks]
            if any(d in used for d in new): continue
            bt2(marks+[x], used|set(new))
    def bt_final(marks, used):
        x=D
        new=[x-m for m in marks]
        if any(d in used for d in new): return
        allm=marks+[x]
        ds=[y-z for y,z in combinations(allm,2)]
        if len(set(ds))==len(ds)==k*(k-1)//2:
            rulers.append(tuple(allm))
    bt2([0], set())
    return rulers

def L_func(ruler):
    g=[ruler[i+1]-ruler[i] for i in range(len(ruler)-1)]
    return 2*(g[0]+g[-1])+g[1]+g[-2]

# k=9, D=48
r9=enumerate_sidon_rulers(9,48)
Ls=sorted(L_func(r) for r in r9)
print(f"k=9, D=48: {len(r9)} oriented Sidon rulers found")
print(f"L = 2(g1+g8)+g2+g7: min={Ls[0]}, max={Ls[-1]}")
print(f"lead's claim: 80 rulers, L in [14, 32]  -> match: {len(r9)==80 and Ls[-1]==32 and Ls[0]==14}")
# mean-feasible: equal gaps 6 -> L=36
print(f"equal-means L=36 > genuine max {Ls[-1]}: separation = {36-Ls[-1]}")
