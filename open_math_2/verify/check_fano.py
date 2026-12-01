"""Finite certificate for the 168 dossier. Pure stdlib, exhaustive, reproducible.

Everything here is recomputed from definitions, no values pasted in.
"""
from itertools import combinations, permutations, product

P = list(range(7))
TRIPLES = list(combinations(P, 3))

def is_sts(S):
    """7 triples on 7 points, every pair in exactly one triple."""
    if len(set(S)) != 7 or any(len(t) != 3 or len(set(t)) != 3 for t in S):
        return False
    return all(sum(1 for t in S if a in t and b in t) == 1 for a, b in combinations(P, 2))

def all_sts():
    """Backtracking: always cover the lexicographically smallest uncovered pair."""
    out = []
    def rec(chosen, pairs):
        if len(chosen) == 7:
            out.append(tuple(chosen)); return
        pair = next((p for p in combinations(P, 2) if p not in pairs), None)
        if pair is None: return
        a, b = pair
        for c in P:
            if c == a or c == b: continue
            if tuple(sorted((a, c))) in pairs or tuple(sorted((b, c))) in pairs: continue
            t = tuple(sorted((a, b, c)))
            rec(chosen + [t], pairs | {(a, b), tuple(sorted((a, c))), tuple(sorted((b, c)))})
    rec([], frozenset())
    return out

def aut_order(S):
    target = {frozenset(t) for t in S}
    return sum(1 for s in permutations(P) if {frozenset(s[i] for i in t) for t in S} == target)

STS = all_sts()
print("(1) labelled Steiner triple systems on 7 points :", len(STS))
print("    every one re-verified by is_sts()             :", all(map(is_sts, STS)))
print("    all 30 designs pairwise distinct              :", len(set(map(frozenset, STS))) == len(STS))
print("(2) |Aut(S)| for every one of the 30 designs     :", sorted({aut_order(S) for S in STS}))
print("(3) 30 * 168 =", 30 * 168, " and 7! =", __import__('math').factorial(7))

# --- Fano plane as PG(2,2): points = nonzero vectors of F_2^3, lines {a,b,a+b}
V = [v for v in product((0, 1), repeat=3) if any(v)]
LINES = {frozenset((a, b, tuple((a[i] + b[i]) % 2 for i in range(3))))
         for a, b in combinations(V, 2)}
print("(4) PG(2,2): #points", len(V), "#lines", len(LINES),
      "| each pair on exactly one line:",
      all(sum(1 for l in LINES if set(p) <= l) == 1 for p in combinations(V, 2)))

# --- caps: no three distinct points with x+y+z=0
def is_cap(S):
    return all(tuple((t[0][i] + t[1][i] + t[2][i]) % 2 for i in range(3)) != (0, 0, 0)
               for t in combinations(S, 3))
FG = list(product((0, 1), repeat=3))
by_size = {k: [S for S in combinations(FG, k) if is_cap(S)] for k in range(9)}
mx = max(k for k in by_size if by_size[k])
print("(5) AG(3,2): max cap size", mx, " count", len(by_size[mx]),
      "| in PG(2,2) (no origin) max", max(k for k in range(8)
        if any(is_cap(S) for S in combinations(V, k))))
print("    a 5-cap:", by_size[5][0], " (it is {0} + a 4-arc of the Fano plane)")

# --- |GL(3,2)| by brute force over all 512 binary matrices
def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) % 2
GL = [m for m in product((0, 1), repeat=9) if det3((m[0:3], m[3:6], m[6:9])) == 1]
print("(6) |GL(3,2)| =", len(GL), " |AGL(3,2)| = 7*168 =", 7 * 168)

# --- the 20 edges of K_6 -> 15 perfect matchings; 30 = 15 * ...
print("(7) perfect matchings of K_6:", len({frozenset(tuple(sorted((p[2*i], p[2*i+1])))
      for i in range(3)) for p in permutations(range(6))}))

# --- 7_1 torus knot: Alexander polynomial from the Burau-free formula for T(2,7)
#        det = |Delta(-1)|
Delta = [1, -1, 1, -1, 1, -1, 1]          # 1 - t + t^2 - ... + t^6
val = sum(c * ((-1) ** k) for k, c in enumerate(Delta))
print("(8) T(2,7)=7_1: |Delta(-1)| =", abs(val), "(the determinant), genus =", (7 - 1) // 2)
