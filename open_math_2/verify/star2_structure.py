from rank_scheme import *
import numpy as np, itertools
M, rk, R = rank_table(2)
rows = lambda m: (m & 3, (m >> 2) & 3)     # (row1, row2) as 2-bit ints
hub = [m for m in range(16) if rows(m)[0] == 0 or rows(m)[1] == 0]
print("hub (row1=0 or row2=0):", len(hub), sorted(hub))
C = [m for m in range(16) if m not in hub]
print("complement (both rows nonzero):", len(C), " ranks:", [rank(m,2) for m in C])
best = None
for part in triples_partitions(range(9)):
    S1 = S2 = 0
    for x, y in itertools.combinations(range(16), 2):
        k = R[x, y]
        if k == 0: continue
        cx = 0 if x in hub else next(i for i, t in enumerate(part) if C.index(x) in t) + 1
        cy = 0 if y in hub else next(i for i, t in enumerate(part) if C.index(y) in t) + 1
        w = 1 if (cx == 0) != (cy == 0) else (4 if cx != cy else 0)
        if k == 1: S1 += w
        else: S2 += w
    if best is None or S2/S1 > best[0]:
        best = (S2/S1, S1, S2, part)
print("best over 280 Latin-square-ish legs: S1,S2 =", best[1], best[2], " ratio", best[0])
for t in best[3]:
    print("   leg:", [(tuple(bits(C[i],2)[0]), tuple(bits(C[i],2)[1]), f"rank{rank(C[i],2)}") for i in t])
