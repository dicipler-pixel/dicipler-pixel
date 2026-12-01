# SCRIPT: CHECK-512MATRIX-01
# Extension of CHECK-16MATRIX-01 to mu = 3, same conventions: matrix as integer 0..511
# (bit 3*i+j = entry (i,j)), rank by GF(2) elimination on row bitmasks, exact Fractions.
# What each check does:
#  A  counts and pair counts of the 512 3x3 matrices over F2;
#  B  the three rank-graph spectra as exact character sums (the table the record quotes);
#  C  the two 3x3 star ratios: hub = rank != 1 with legs by column space, and the row-layer star;
#  D  the closed form 9*S1 - S2 = (128*sum_{rank 2}|uhat|^2 + 224*sum_{rank 3}|uhat|^2)/512;
#  E  THE KILL TEST: explicit weighted trees, including the adversarial pair
#     (S = the rank-2 set, T = {0}), summed directly over all pairs of edges.
# KILL (written before the run): any of
#  (a) rank counts other than 1, 49, 294, 168; pair counts other than 12544, 75264, 43008;
#  (b) a spectrum other than 49,17,1,-7 / 294,6,14,-10 / 168,-24,8,-8;
#  (c) a closed-form mismatch on any tested subset;
#  (d) ANY tree with Q(d) < 0 for either kernel  ->  the bound 3/2, 7/4 over trees is withdrawn.
from fractions import Fraction as F
from itertools import combinations
import random

def rank(m, mu):
    rows = [(m >> (i*mu)) & ((1 << mu) - 1) for i in range(mu)]; r = 0
    for c in range(mu):
        p = next((k for k in range(r, mu) if rows[k] >> c & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for k in range(mu):
            if k != r and rows[k] >> c & 1: rows[k] ^= rows[r]
        r += 1
    return r

mu = 3; N = 1 << (mu*mu)
rk = [rank(m, mu) for m in range(N)]
R1 = [m for m in range(N) if rk[m] == 1]
R2 = [m for m in range(N) if rk[m] == 2]
R3 = [m for m in range(N) if rk[m] == 3]
# A
print('A rank counts', len([m for m in range(N) if rk[m]==0]), len(R1), len(R2), len(R3),
      '| pairs', N*len(R1)//2, N*len(R2)//2, N*len(R3)//2)
# B  spectra: eigenvalue of the rank-k graph at character W is sum_{rank X = k} (-1)^{<W,X>}
def par(a, b): return bin(a & b).count('1') & 1
spec = {}
for k in (1, 2, 3):
    tab = {}
    for W in range(N):
        v = sum(1 if not par(W, X) else -1 for X in (R1, R2, R3)[k-1])
        tab.setdefault(rk[W], set()).add(v)
    spec[k] = tab
    print('B rank-%d graph, eigenvalue by rank of character:' % k,
          {r: sorted(tab[r]) for r in (0,1,2,3)})
# C  stars
def ratio(place, rk):
    s1 = s2 = c1 = c2 = 0
    for a, b in combinations(range(N), 2):
        d = distance(place, a, b)
        if rk[a ^ b] == 1: s1 += d*d; c1 += 1
        elif rk[a ^ b] == 2: s2 += d*d; c2 += 1
    return F(s2, c2) / F(s1, c1) if s1 else F(0)
def distance(place, a, b):
    pa, pb = place.get(a, 0), place.get(b, 0)
    return 0 if pa == pb else (1 if 0 in (pa, pb) else 2)
cols = lambda m: (m & 1) | (((m >> 3) & 1) << 1) | (((m >> 6) & 1) << 2)
def nzcol(m):
    return cols(m) or (m >> 1) & 1 | ((((m >> 4) & 1)) << 1) | (((m >> 7) & 1) << 2)
def nzcol2(m):
    c = 0
    for j in range(3):
        bit = (m >> (3*0+j)) & 1 | ((m >> (3*1+j)) & 1) << 1 | ((m >> (3*2+j)) & 1) << 2
        if bit: return bit
    return 0
place_col = {m: nzcol2(m) for m in R1}
print('C star, legs by column space of the rank-1 matrix:', ratio(place_col, rk))
rows_ = lambda m: [(m >> (3*i)) & 7 for i in range(3)]
place_row = {}
for m in range(N):
    r0 = rows_(m)[0]
    place_row[m] = r0 if r0 else 0
print('C row-layer star (hub row1 = 0, legs = row values):',
      ratio({m: (rows_(m)[0] if rows_(m)[0] else 0) for m in range(N)}, rk))
# D  closed form
CH = [[1 if not par(W, X) else -1 for X in range(N)] for W in range(N)]
def q_direct(j, u):
    Cj = (9 if j == 1 else 6)
    bad = 2 if j == 1 else 3
    tot = 0
    for a, b in combinations(range(N), 2):
        if not (u[a] and u[b]) and (u[a] or u[b]):
            k = rk[a ^ b]
            if k == 1: tot += Cj
            elif k == bad: tot -= 1
    return tot
def q_closed(j, u):
    uh = [sum(CH[W][X]*u[X] for X in range(N)) for W in range(N)]
    s2 = sum(uh[W]**2 for W in range(N) if rk[W] == 2)
    s3 = sum(uh[W]**2 for W in range(N) if rk[W] == 3)
    return (128*s2 + (224 if j == 1 else 160)*s3) // 512
rng = random.Random(1)
tests = [[(m >> c) & 1 for m in range(N)] for c in range(9)]
tests += [[rng.randrange(2) for _ in range(N)] for _ in range(60)]
mismatch = [(j, sum(tests[0])) for j in (1,2) if False]
bad = 0
for u in tests:
    for j in (1, 2):
        if q_direct(j, u) != q_closed(j, u): bad += 1
print('D closed form vs direct on', len(tests), 'subsets x 2 kernels: mismatches', bad)
print('D q at the nine coordinate cuts, kernel A:', sorted({q_closed(1, u) for u in tests[:9]}))

# E  THE KILL TEST
def build_tree(shape, K=512):
    """shape: list of (parent, child, weight) over nodes 0..(n-1); leaves are 0..K-1"""
    adj = {}
    for p, c, w in shape:
        adj.setdefault(p, []).append((c, w)); adj.setdefault(c, []).append((p, w))
    D = [[0]*K for _ in range(K)]
    for s in range(K):
        dist = {s: 0}; st = [s]
        while st:
            x = st.pop()
            for y, w in adj.get(x, []):
                if y not in dist:
                    dist[y] = dist[x] + w; st.append(y)
        for t in range(K): D[s][t] = dist[t]
    return D

def tree_Q(D, j):
    Cj, bad = (9, 2) if j == 1 else (6, 3)
    tot = 0
    for a, b in combinations(range(N), 2):
        k = rk[a ^ b]
        c = Cj if k == 1 else (-1 if k == bad else 0)
        if c: tot += c * D[a][b]**2
    return tot

S2set = set(R2); rest = [x for x in range(N) if rk[x] != 2 and x != 0]
shape = []
shape += [(0, 512, 1)]                      # leaf {0}
for x in rest: shape += [(x, 512, 1)]       # 217 rest leaves
shape += [(513, 512, 1)]                    # edge e1 up to the S-subtree
for x in S2set: shape += [(x, 513, 1)]      # 294 rank-2 leaves
D = build_tree(shape)
print('\nE1 adversarial tree (S = rank-2 set, T = {0}), unit weights:'
      '  Q(A) =', tree_Q(D, 1), ' Q(B) =', tree_Q(D, 2))

# scan weights: Q is quadratic in (a,b,c,d)
best = {}
for a in (1,2,3):
    for b in (1,2,3):
        for c in (1,2,3):
            for d in (0,1,2,3,4,6,8):
                sh = [(0,512,d)] + [(x,512,a) for x in rest] + [(513,512,b)] + [(x,513,c) for x in S2set]
                Dz = build_tree(sh)
                for j in (1,2):
                    v = tree_Q(Dz, j)
                    if j not in best or v < best[j][0]: best[j] = (v, (a,b,c,d))
print('E2 min over 189 weightings:  A', best[1], ' B', best[2])

# other adversarial shapes: S = rank-1 set with {0};   S = rank-3 set with {0}
for name, Sset in (("rank-1", set(R1)), ("rank-3", set(R3)), ("all nonzero", set(range(1,N)))):
    rest2 = [x for x in range(N) if x not in Sset and x != 0]
    sh = [(0,512,1)] + [(x,512,1) for x in rest2] + [(513,512,1)] + [(x,513,1) for x in Sset]
    Dz = build_tree(sh)
    print('E3 S =', name, ': Q(A) =', tree_Q(Dz,1), ' Q(B) =', tree_Q(Dz,2))

# random spanning trees on all 512 points, random integer weights
rng2 = random.Random(7); worst = {1: 10**18, 2: 10**18}
for trial in range(12):
    sh = [(i, rng2.randrange(i), rng2.randrange(1, 4)) for i in range(1, N)]
    Dz = build_tree(sh)
    for j in (1,2):
        v = tree_Q(Dz, j)
        if v < worst[j]: worst[j] = v
print('E4 worst over 12 random spanning trees (all 512 points):  A', worst[1], ' B', worst[2])
print('\nKILL VERDICT:', 'no tree found with Q < 0 -- bound stands as far as this run shows'
      if min(best[1][0], best[2][0], worst[1], worst[2]) >= 0 else 'Q < 0 FOUND -- bound withdrawn')
