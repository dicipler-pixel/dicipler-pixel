"""Exact rank scheme on n x n matrices over F2, and star metrics on them.

n=2 reproduces Jeromie Beasley's 16-matrix tree bound; n=3 is the lift.
"""
import itertools, numpy as np

def mats(n):
    dim = n*n
    return list(range(1 << dim))

def bits(m, n):
    return [[(m >> (i*n+j)) & 1 for j in range(n)] for i in range(n)]

def rank(m, n):
    a = bits(m, n); r = 0
    for c in range(n):
        p = next((i for i in range(r, n) if a[i][c]), None)
        if p is None: continue
        a[r], a[p] = a[p], a[r]
        for i in range(n):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
    return r

def rank_table(n):
    M = mats(n)
    rk = np.array([rank(m, n) for m in M], dtype=np.int8)
    R = np.zeros((len(M), len(M)), dtype=np.int8)
    for i, a in enumerate(M):
        for j, b in enumerate(M):
            R[i, j] = rank(a ^ b, n)
    return M, rk, R

def triples_partitions(items):
    """all partitions of a 9-list into 3 unordered triples (280 of them)"""
    items = list(items)
    out = []
    def rec(rem, acc):
        if not rem:
            out.append(tuple(acc)); return
        a = rem[0]
        for i in range(1, len(rem)):
            for j in range(i+1, len(rem)):
                t = (a, rem[i], rem[j])
                rest = [x for x in rem if x not in t]
                rec(rest, acc + [t])
    rec(items, [])
    return out

def star_search2():
    M, rk, R = rank_table(2)
    PT = triples_partitions(range(9))
    P = np.zeros((len(PT), 9, 9), dtype=np.int16)
    for p, part in enumerate(PT):
        for t in part:
            for a, b in itertools.combinations(t, 2):
                P[p, a, b] = P[p, b, a] = 1
    best = []; cnt = 0
    allpairs = [(x, y) for x in range(16) for y in range(x+1, 16)]
    for H in itertools.combinations(range(16), 7):
        hs = set(H); C = [x for x in range(16) if x not in hs]
        # A_k: hub-complement pairs ; Bfull_k: complement-complement pairs
        A = np.zeros(3); B = np.zeros(3)
        for x, y in allpairs:
            k = R[x, y]
            if k == 0: continue
            inH = (x in hs) + (y in hs)
            if inH == 1: A[k-1] += 1
            elif inH == 0: B[k-1] += 1
        R9 = R[np.ix_(C, C)]
        Same = np.einsum('pij,ij->p', P, R9)          # same-leg pairs, per partition (already /1: symmetric double count)
        Same1 = np.einsum('pij,ij->p', P, (R9 == 1).astype(np.int16)) / 2
        Same2 = np.einsum('pij,ij->p', P, (R9 == 2).astype(np.int16)) / 2
        S1 = A[0] + 4*(B[0] - Same1); S2 = A[1] + 4*(B[1] - Same2)
        ratio = np.where(S1 > 0, S2 / np.maximum(S1, 1e-12), 0)
        mx = ratio.max(); cnt += int((ratio == mx).sum())
        if not best or mx > best[0][0] - 1e-12:
            if not best or mx > best[0][0]:
                best = []
            idx = np.argmax(ratio)
            best.append((mx, tuple(H), PT[idx], S1[idx], S2[idx]))
        elif abs(mx - best[0][0]) < 1e-12:
            idx = np.argmax(ratio)
            best.append((mx, tuple(H), PT[idx], S1[idx], S2[idx]))
    return best, R, rk

if __name__ == "__main__":
    best, R, rk = star_search2()
    print("2x2: rank counts", np.bincount(rk))
    print("pairs by rank difference:", {k: int((R == k).sum() // 2) for k in range(3)})
    top = max(b[0] for b in best)
    winners = [b for b in best if b[0] == top]
    print("max S2/S1 over ALL stars (hub 7 + three legs of 3):", top)
    print("ratio bound rank-2 avg / rank-1 avg =", top * 72/48)
    for b in winners[:4]:
        print("  witness S1, S2 =", b[3], b[4], " Q = 10*S1 - 9*S2 =", 10*b[3] - 9*b[4])
        print("    hub:", sorted(b[1]), " legs:", b[2])
    print("number of maximising star metrics:", len(winners))
