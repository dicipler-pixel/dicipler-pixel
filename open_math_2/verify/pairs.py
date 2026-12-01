"""Pair-of-cuts check for the 3x3 bound.

kernel A: c = +9 on rank 1, -1 on rank 2   (bound r2 <= 3/2)
kernel B: c = +6 on rank 1, -1 on rank 3   (bound r3 <= 7/4)

Single cut S:  q(S) = sum_{x in S, y not in S} c(x-y)
Two cuts:      Q(e,f) = sum_{x,y} c(x-y) 1_e(x,y) 1_f(x,y)
Identity:      1_e 1_f = (1/2)(1_e + 1_f - 1_{e xor f})  =>  Q(e,f) = (q(e)+q(f)-q(e^f))/2
"""
import numpy as np, itertools, random
from rank_scheme import rank
K, N = 512, 3
rk = np.array([rank(m, N) for m in range(K)], dtype=np.int16)
X = np.arange(K)
Rp = rk[X[:, None] ^ X[None, :]]
CH = np.load("chars.npy").astype(np.int64)          # 512x512 character table (+-1)
Np = {1: 12544, 2: 75264, 3: 43008}

C = {1: np.zeros((K, K), dtype=np.int64), 2: np.zeros((K, K), dtype=np.int64)}
C[1][Rp == 1] = 9; C[1][Rp == 2] = -1
C[2][Rp == 1] = 6; C[2][Rp == 3] = -1
rowsum = {j: int(C[j][0].sum()) for j in C}
print("row sums (sum of c over all differences):", rowsum)

def q(j, u):
    """single-cut functional, directly"""
    u = np.asarray(u, dtype=np.int64)
    return rowsum[j] * int(u.sum()) - int(u @ C[j] @ u)

def q_closed(j, u):
    """closed form from the spectral decomposition"""
    uh = CH @ np.asarray(u, dtype=np.int64)
    s2 = int(np.sum(uh[rk == 2] ** 2)); s3 = int(np.sum(uh[rk == 3] ** 2))
    if j == 1:  return (152 * s2 + 200 * s3) // 512
    return (128 * s2 + 160 * s3) // 512

rng = random.Random(3)
print("\n[1] closed form vs direct, 200 random subsets + 9 coordinate cuts")
ok = True; worst = 0
tests = [np.array([(m >> c) & 1 for m in range(K)]) for c in range(9)]
tests += [np.array([rng.randrange(2) for _ in range(K)]) for _ in range(200)]
for u in tests:
    for j in (1, 2):
        a, b = q(j, u), q_closed(j, u)
        if a != b: ok = False; worst = max(worst, abs(a - b))
print("   all agree:", ok, " (mismatch" , worst, ")")
print("   coordinate cut q values: A:", {q(1, t) for t in tests[:9]}, " B:", {q(2, t) for t in tests[:9]})

print("\n[2] exhaustive pair check over ALL linear cuts (511 nonzero functionals)")
def lin_cut(f):
    """cut {X : <f,X> = 0}"""
    return ((Rp_msk := np.array([bin(f & m).count('1') & 1 for m in range(K)])) == 0).astype(np.int64)
cuts = {f: lin_cut(f) for f in range(1, 512)}
cuts[0] = np.zeros(K, dtype=np.int64)
qv = {j: {f: q_closed(j, cuts[f]) for f in cuts} for j in (1, 2)}
bad = []
for j in (1, 2):
    for f in cuts:
        for g in cuts:
            if f > g: continue
            h = f ^ g                      # symmetric difference of the cuts
            Qef = (qv[j][f] + qv[j][g] - qv[j][h]) // 2
            if Qef < 0: bad.append((j, f, g, Qef))
print("   pairs checked:", 512 * 513 // 2, " per kernel; violations:", len(bad))
print("   min pair value A:", min((qv[1][f] + qv[1][g] - qv[1][f ^ g]) // 2 for f in cuts for g in cuts if f <= g))
print("   min pair value B:", min((qv[2][f] + qv[2][g] - qv[2][f ^ g]) // 2 for f in cuts for g in cuts if f <= g))

print("\n[3] subadditivity q(S^T) <= q(S)+q(T) on general subsets")
viol = 0; worst = None
for _ in range(3000):
    u = np.array([rng.randrange(2) for _ in range(K)])
    v = np.array([rng.randrange(2) for _ in range(K)])
    w = np.abs(u - v)                       # symmetric difference indicator
    for j in (1, 2):
        lhs = q_closed(j, w); rhs = q_closed(j, u) + q_closed(j, v)
        if lhs > rhs:
            viol += 1
            if worst is None or lhs - rhs > worst[0]: worst = (lhs - rhs, j)
print("   violations in 3000 random pairs x 2 kernels:", viol, " worst excess:", worst)

print("\n[4] direct two-cut check on random pairs (no identity)")
pr = list(zip(*np.triu_indices(K, 1)))
pr = [(i, j) for i, j in pr]
bad2 = 0
for _ in range(300):
    u = np.array([rng.randrange(2) for _ in range(K)])
    v = np.array([rng.randrange(2) for _ in range(K)])
    sep_u = u[np.array([p[0] for p in pr[:1000]])] != u[np.array([p[1] for p in pr[:1000]])]
    for j in (1, 2):
        ii = np.array([p[0] for p in pr]); jj = np.array([p[1] for p in pr])
        me = (u[ii] != u[jj]).astype(np.int64) * (v[ii] != v[jj]).astype(np.int64)
        val = int((C[j][ii, jj] * me).sum())
        if val < 0: bad2 += 1
print("   negative two-cut values in 300 random pairs x 2 kernels:", bad2)
