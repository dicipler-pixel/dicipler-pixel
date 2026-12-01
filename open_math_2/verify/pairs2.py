"""Pair-of-cuts check, corrected eigenvalues.

kernel A: c = +9 (rank1), -1 (rank2)   -> bound r2 <= 3/2
kernel B: c = +6 (rank1), -1 (rank3)   -> bound r3 <= 7/4
"""
import numpy as np, random
from rank_scheme import rank
K = 512
rk = np.array([rank(m, 3) for m in range(K)], dtype=np.int16)
X = np.arange(K); Rp = rk[X[:, None] ^ X[None, :]]
CH = np.load("chars.npy").astype(np.int64)
Np = {1: 12544, 2: 75264, 3: 43008}

# eigenvalues of the rank-k adjacency at a character W, per rank of W
lam = {}
for k in (1, 2, 3):
    Ak = (Rp == k).astype(np.int64)
    lam[k] = {r: int((Ak[0] * CH[np.where(rk == r)[0][0]]).sum()) for r in (0, 1, 2, 3)}
print("eigenvalue tables (by rank of character):", lam)
for k in lam: 
    s = sum(lam[k][r] * int((rk == r).sum()) for r in (0,1,2,3))
    print(f"   rank-{k} graph: sum lam*mult = {s} (must be 0)")

C = {}
C[1] = 9 * (Rp == 1) - (Rp == 2)
C[2] = 6 * (Rp == 1) - (Rp == 3)
C = {j: C[j].astype(np.int64) for j in C}
rowsum = {j: int(C[j][0].sum()) for j in C}

def q_direct(j, u):
    u = np.asarray(u, dtype=np.int64)
    return rowsum[j] * int(u.sum()) - int(u @ C[j] @ u)

def q_closed(j, u):
    uh = CH @ np.asarray(u, dtype=np.int64)
    s2 = int((uh[rk == 2] ** 2).sum()); s3 = int((uh[rk == 3] ** 2).sum())
    return (128 * s2 + (224 if j == 1 else 160) * s3) // 512

rng = random.Random(11)
tests = [np.array([(m >> c) & 1 for m in range(K)]) for c in range(9)]
tests += [np.array([rng.randrange(2) for _ in range(K)]) for _ in range(300)]
bad = [(j, q_direct(j, u), q_closed(j, u)) for u in tests for j in (1, 2) if q_direct(j, u) != q_closed(j, u)]
print("\n[1] closed form vs direct on 309 subsets:", "AGREE" if not bad else f"DISAGREE {bad[:3]}")
print("    q at the nine coordinate cuts, A:", {q_closed(1, t) for t in tests[:9]},
      " B:", {q_closed(2, t) for t in tests[:9]})

# ---- exhaustive over all 512 linear cuts
cut = {f: np.array([bin(f & m).count('1') & 1 for m in range(K)]) for f in range(512)}
qv = {j: {f: q_closed(j, cut[f]) for f in range(512)} for j in (1, 2)}
print("\n[2] exhaustive pair check over all linear cuts (512*513/2 = 131328 pairs)")
for j in (1, 2):
    vals = [(qv[j][f] + qv[j][g] - qv[j][f ^ g]) // 2 for f in range(512) for g in range(512) if f <= g]
    print(f"    kernel {j}: min Q(e,f) = {min(vals)}, violations = {sum(1 for v in vals if v < 0)}, max = {max(vals)}")
print("    (symmetric difference of two linear cuts is the cut of f xor g, so this is exact, not sampled)")

print("\n[3] subadditivity q(S^T) <= q(S) + q(T), 4000 random general pairs")
viol = 0; worst = 0
for _ in range(4000):
    u = np.array([rng.randrange(2) for _ in range(K)]); v = np.array([rng.randrange(2) for _ in range(K)])
    w = np.abs(u - v)
    for j in (1, 2):
        d = q_closed(j, w) - q_closed(j, u) - q_closed(j, v)
        if d > 0: viol += 1; worst = max(worst, d)
print("    violations:", viol, " worst excess:", worst)

print("\n[4] direct two-cut sum (no identity), 400 random pairs")
iu = np.triu_indices(K, 1); ii, jj = iu[0], iu[1]
neg = 0; mn = 10**9
for _ in range(400):
    u = np.array([rng.randrange(2) for _ in range(K)]); v = np.array([rng.randrange(2) for _ in range(K)])
    m = (u[ii] != u[jj]).astype(np.int64) * (v[ii] != v[jj]).astype(np.int64)
    for j in (1, 2):
        val = int((C[j][ii, jj] * m).sum()); mn = min(mn, val)
        if val < 0: neg += 1
print("    negatives:", neg, " min:", mn)

print("\n[5] equality: q_A = 0 exactly when uhat vanishes on characters of rank >= 2")
for u in tests[:5]:
    uh = CH @ u
    print("   ", "zero" if q_closed(1, u) == 0 else f"q={q_closed(1,u)}",
          "| rank>=2 mass:", int((uh[rk >= 2] ** 2).sum()))
