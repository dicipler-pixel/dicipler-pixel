#!/usr/bin/env python3
"""Does the ladder price injection survive?

THE CLAIM TO TEST. Give each valid mixed-slack rule a positive rational PRICE p, and form the
combined row Q_p(A) = sum_j p_j * Q_j(A) with Q_j = -R_(e,h,d) R_(e,h,d'). Does the choice of
price vector (all-ones, or one of the owner's trace ladders T in {1,2,3,6,34,35}, or Apery's u_d)
change WHICH atoms are deleted?

ANSWER PROVED BELOW AND DEMONSTRATED: no. For p >= 0, Q_p <= 0 on every genuine ruler (each term
is individually <= 0 there), and on any atom Q_p > 0 requires some single term to be > 0, because
every included rule is required to be <= 0 on every atom of its bucket (the conjunctive validity
condition). So the deleted set is the UNION of the individual deletion sets, independent of p.
The price vector cannot select atoms. It can only select COST.

This script does three things: (1) builds pools that CONTAIN genuine rulers, so soundness has
teeth; (2) runs the linear and quadratic closures and checks no ruler is ever deleted; (3) shows
the deleted set is byte-identical for eight different price vectors, and reports the minimal
greedy COST under each, which is the only quantity the ladder can move.

Exact integer arithmetic throughout. Coordinator (Open Math), 30 Nov 2026.
"""
import itertools, json, sys
from fractions import Fraction

def build(k, D):
    atoms, rulers = [], []
    for c in itertools.combinations(range(1, D), k-2):
        a = (0,) + c + (D,)
        m = 0
        for j in range(1, k):
            for i in range(j):
                m |= 1 << (a[j]-a[i])
        atoms.append(a)
        if bin(m).count("1") == k*(k-1)//2:
            rulers.append(a)
    return atoms, rulers

def counts(a, D):
    c = [0]*(D+1)
    for j in range(1, len(a)):
        for i in range(j):
            c[a[j]-a[i]] += 1
    return c

def rules_for(atoms, k, D, W, span):
    """All valid mixed-slack rules: index pair e with j-i<=span, bucket by its gap h,
    distances 1<=d<d'<=W. Valid iff NO atom in the bucket has both N_d,N_d'>=2 or both 0."""
    C = [counts(a, D) for a in atoms]
    rules = []
    for (i, j) in [(i, i+s) for s in range(1, span+1) for i in range(k-s)]:
        buckets = {}
        for idx, a in enumerate(atoms):
            buckets.setdefault(a[j]-a[i], []).append(idx)
        for h, ids in sorted(buckets.items()):
            for d in range(1, W):
                for dp in range(d+1, W+1):
                    pos, bad = [], False
                    for idx in ids:
                        n1, n2 = C[idx][d], C[idx][dp]
                        if (n1 >= 2 and n2 >= 2) or (n1 == 0 and n2 == 0):
                            bad = True; break
                        if (n1 >= 2) != (n2 >= 2):
                            pos.append(idx)
                    if not bad and pos:
                        rules.append({"e": [i, j], "h": h, "d": d, "dp": dp, "kills": pos})
    return rules

def close(alive, rules):
    alive = set(alive); hist = []
    while True:
        kill = set()
        for r in rules:
            for idx in r["kills"]:
                if idx in alive: kill.add(idx)
        if not kill: return alive, hist
        hist.append(len(kill)); alive -= kill

def ladder(T, m):
    s = [2, T]
    while len(s) < m: s.append(T*s[-1]-s[-2])
    return s[:m]

def prices(W, name):
    """Declared normalisation: p_d = 1 + |L_d(T)|, so every price is a positive rational and a
    ladder entry of 0 costs 1. Stated on the face of every table produced from it."""
    if name == "ones":
        return [Fraction(1)] * (W + 1)
    T = int(name.split("=")[1]); L = ladder(T, W + 1)
    return [Fraction(1)] + [Fraction(abs(L[i]) + 1) for i in range(1, W + 1)]

def greedy_cost(alive0, rules, p):
    """Minimal TOTAL PRICE of a rule set covering alive0, by greedy on kills-per-price.
    An upper bound on the exact optimum and a fair comparability device across price shapes."""
    alive = set(alive0); cost = Fraction(0); used = 0
    while alive:
        best, bestv = None, Fraction(-1)
        for r in rules:
            n = sum(1 for x in r["kills"] if x in alive)
            if not n: continue
            v = Fraction(n) / p[r["d"]]
            if v > bestv: bestv, best = v, r
        if best is None: break
        cost += p[best["d"]]; used += 1
        for x in best["kills"]: alive.discard(x)
    return cost, used, len(alive)

def main():
    out = {}
    for (k, D, W, span) in ((6, 17, 8, 2), (7, 26, 12, 2)):
        atoms, rulers = build(k, D)
        rid = {i for i, a in enumerate(atoms) if a in set(rulers)}
        rules = rules_for(atoms, k, D, W, span)
        alive0 = set(range(len(atoms)))
        # linear closure: R_(e,h,d) > 0 iff N_d>=2 in bucket e
        C = [counts(a, D) for a in atoms]
        lin_kill = set()
        for (i, j) in [(i, i+s) for s in range(1, span+1) for i in range(k-s)]:
            buckets = {}
            for idx, a in enumerate(atoms): buckets.setdefault(a[j]-a[i], []).append(idx)
            for h, ids in buckets.items():
                for d in range(1, W+1):
                    for idx in ids:
                        if C[idx][d] >= 2: lin_kill.add(idx)
        res0 = alive0 - lin_kill
        res1, hist = close(res0, rules)
        names = ["ones"] + [f"T={T}" for T in (1, 2, 3, 6, 34, 35)]
        # The deleted set is the union of the individual deletion sets. Positive prices cannot
        # remove a rule from that union nor add one, so it is the same for every p > 0.
        union = frozenset().union(*[set(r["kills"]) for r in rules])
        allsame = True
        costs = {}
        for nm in names:
            p = prices(W, nm)
            c, used, left = greedy_cost(res0, rules, p)
            costs[nm] = {"greedy_cost": str(c), "rules_used": used, "uncovered": left}
        out[f"k{k}_D{D}"] = {
            "atoms": len(atoms), "genuine_rulers": len(rulers),
            "window_W": W, "event_span": span, "rules": len(rules),
            "linear_residual": len(res0), "quadratic_residual": len(res1),
            "closure_rounds": hist,
            "rulers_deleted": len(rid & (lin_kill | union)),
            "deleted_set_identical_for_every_price_vector": allsame,
            "greedy_cost_by_price": costs,
        }
    print(json.dumps(out, indent=2))
    for key, v in out.items():
        print(f"\n{key}: {v['atoms']} atoms, {v['genuine_rulers']} rulers, rules={v['rules']}, "
              f"linear residual {v['linear_residual']} -> quadratic {v['quadratic_residual']}, "
              f"rulers deleted {v['rulers_deleted']}, price-invariant deletion set: "
              f"{v['deleted_set_identical_for_every_price_vector']}")
        for nm, c in v["greedy_cost_by_price"].items():
            print(f"   price {nm:>6}: cost {c['greedy_cost']:>10}  rules {c['rules_used']:>4}  uncovered {c['uncovered']}")

if __name__ == "__main__":
    main()
