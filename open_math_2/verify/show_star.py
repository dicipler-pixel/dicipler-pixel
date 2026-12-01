from rank_scheme import *
best, R, rk = star_search2()
def M(m): return [[bits(m,2)[i][j] for j in range(2)] for i in range(2)]
seen=set()
for mx,H,legs,S1,S2 in best:
    print("hub matrices:")
    print("  " + "  ".join(f"{'|'.join(''.join(map(str,row)) for row in M(m))}" for m in sorted(H)))
    print("  ranks:", [rank(m,2) for m in sorted(H)])
