"""Exact checks + a clean annealer, starting from the row-layer star."""
import numpy as np, random, math
from rank_scheme import rank
from fractions import Fraction as F

N, K = 3, 512
rk = np.array([rank(m, N) for m in range(K)], dtype=np.int16)
X = np.arange(K)
Rp = rk[X[:, None] ^ X[None, :]]
Np = {k: (K * int((rk == k).sum())) // 2 for k in (1, 2, 3)}
rows = lambda m: [(m >> (3*i)) & 7 for i in range(3)]

def Svec(lab):
    a = np.asarray(lab, dtype=np.int16)
    hub = a == 0
    w = np.zeros((K, K))
    w[np.ix_(hub, ~hub)] = 1.0; w[np.ix_(~hub, hub)] = 1.0
    w[(a[:, None] > 0) & (a[None, :] > 0) & (a[:, None] != a[None, :])] = 4.0
    return {k: int(round(0.5 * float(((Rp == k) * w).sum()))) for k in (1, 2, 3)}

lab_row = np.array([0 if rows(m)[0] == 0 else rows(m)[0] for m in range(K)])
S = Svec(lab_row)
print("row-layer star: S =", S, " pairs N =", Np)
r2 = F(S[2], Np[2]) / F(S[1], Np[1]); r3 = F(S[3], Np[3]) / F(S[1], Np[1])
print("exact r2 =", r2, "= ", float(r2), "   exact r3 =", r3, "=", float(r3))

# ---------- clean annealer (delta verified against Svec) ----------
wcache = {}
def W(c1, c2):
    if (c1, c2) not in wcache:
        wcache[(c1, c2)] = 0.0 if c1 == c2 else (1.0 if (c1 == 0) != (c2 == 0) else 4.0)
    return wcache[(c1, c2)]

def anneal(lab0, m, obj, iters=40000, seed=1, T0=0.3):
    rng = random.Random(seed)
    lab = np.array(lab0)
    S = Svec(lab); S = {k: S[k] for k in (1, 2, 3)}
    def sc(S):
        return {"r2": F(int(S[2]), Np[2]) / F(int(S[1]), Np[1]),
                "r3": F(int(S[3]), Np[3]) / F(int(S[1]), Np[1]),
                "sum": F(int(S[2]), Np[2]) / F(int(S[1]), Np[1]) + F(int(S[3]), Np[3]) / F(int(S[1]), Np[1])}[obj]
    best = (float(sc(S)), lab.copy(), dict(S))
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-6
        x = rng.randrange(K); c = lab[x]; c2 = rng.randrange(m + 1)
        if c2 == c: continue
        ys = np.arange(K); ys = ys[ys != x]
        d = np.array([W(c2, lab[y]) - W(c, lab[y]) for y in ys])
        kod = rk[x ^ ys]
        Snew = {k: S[k] + float(d[kod == k].sum()) for k in (1, 2, 3)}
        if Snew[1] <= 0: continue
        a, b = float(sc(Snew)), float(sc(S))
        if a >= b or rng.random() < math.exp((a - b) / max(T, 1e-9)):
            lab[x] = c2; S = Snew
            if a > best[0]: best = (a, lab.copy(), dict(Snew))
    return best

for m in (7, 3, 2):
    for obj in ("r2", "r3"):
        b = anneal(lab_row, m, obj, iters=25000, seed=7)
        S2 = Svec(b[1])
        print(f"anneal m={m} {obj}: {b[0]:.6f}  S(rechecked)={S2}  hub={int((b[1]==0).sum())}")
