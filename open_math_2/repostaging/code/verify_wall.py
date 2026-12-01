# SCRIPT: verify_wall
#!/usr/bin/env python3
"""Exact finite stress tests for the outside-wall theorem.

All sums are unordered (i <= j) and doubles are included.  Searches are
COMPLETE over the explicitly printed diameter/padding bounds; these finite
checks are not needed by, and do not replace, the general Lean proof.
"""
from fractions import Fraction
from itertools import combinations


def pair_sums(A):
    """Unordered sums a+b with a,b in A, doubles included."""
    return [a + b for i, a in enumerate(A) for b in A[i:]]


def sidon(A):
    s = pair_sums(A)
    return len(s) == len(set(s))


def wall(A, x, y):
    return [(a, b) for i, a in enumerate(A) for b in A[i:]
            if x + y == a + b]


def cross(A, x, y):
    return [(a, b) for a in A for b in A if x + a == y + b]


def double_left(A, x, y):
    return [a for a in A if 2 * x == y + a]


def double_right(A, x, y):
    return [a for a in A if 2 * y == x + a]


def affine(A, k, t):
    return sorted(k * a + t for a in A)


def outside_test(max_D=12, pad=3):
    seeds = placements = killed = survivors = 0
    for D in range(1, max_D + 1):
        for mid_mask in range(1 << (D - 1)):
            mid = [j for j in range(1, D) if (mid_mask >> (j - 1)) & 1]
            A = [0] + mid + [D]
            if not sidon(A):
                continue
            seeds += 1
            assert all(0 <= a <= D for a in A)
            assert max(a - b for a in A for b in A) == D
            for x in range(-pad, 0):
                Ax = sorted(A + [x])
                if not sidon(Ax):
                    continue
                for y in range(D + 1, D + pad + 1):
                    if not sidon(sorted(A + [y])):
                        continue
                    placements += 1
                    W = wall(A, x, y)
                    assert not cross(A, x, y)
                    assert not double_left(A, x, y)
                    assert not double_right(A, x, y)
                    legal = sidon(sorted(A + [x, y]))
                    assert legal == (not W), (A, x, y, W)
                    if W:
                        killed += 1
                    else:
                        survivors += 1
                    for a, b in W:
                        P, Q = a - x, y - b
                        assert P > 0 and Q > 0
                        assert a + b == x + y
                        assert P == Q
                        assert Fraction(P - Q, P + Q) == 0
                    for a in A:
                        for b in A:
                            assert (x + y == a + b) == (a - x == y - b)
                            P, Q = a - x, y - b
                            assert (Fraction(P - Q, P + Q) == 0) == (P == Q)
                    # Both Sidonicity and wall existence survive every tested
                    # affine map, including reflections.
                    for k in (-3, -2, -1, 1, 2, 3):
                        for t in (-2, 0, 5):
                            Ak = affine(A, k, t)
                            xk, yk = k * x + t, k * y + t
                            joint = affine(sorted(A + [x, y]), k, t)
                            assert sidon(joint) == legal
                            assert bool(wall(Ak, xk, yk)) == bool(W)
    print("COMPLETE outside search: D=1..%d, x=-%d..-1, y=D+1..D+%d" %
          (max_D, pad, pad))
    print("  Sidon seeds=%d; jointly individually-legal ordered outside placements=%d" %
          (seeds, placements))
    print("  wall-killed=%d; survivors=%d; wall criterion agrees with direct joint enumeration" %
          (killed, survivors))
    print("  affine maps checked per placement: 18 (k in -3..3 nonzero, t in {-2,0,5})")


def inside_test(max_D=9):
    tested = 0
    bad_by_type = {"wall": 0, "cross": 0, "double_left": 0, "double_right": 0}
    for D in range(2, max_D + 1):
        for mid_mask in range(1 << (D - 1)):
            mid = [j for j in range(1, D) if (mid_mask >> (j - 1)) & 1]
            A = [0] + mid + [D]
            if not sidon(A):
                continue
            for x, y in combinations(range(1, D), 2):
                if x in A or y in A:
                    continue
                if not sidon(sorted(A + [x])) or not sidon(sorted(A + [y])):
                    continue
                tested += 1
                W = wall(A, x, y)
                C = cross(A, x, y)
                L = double_left(A, x, y)
                R = double_right(A, x, y)
                assert sidon(sorted(A + [x, y])) == (not (W or C or L or R)), (A, x, y)
                if not sidon(sorted(A + [x, y])):
                    if W: bad_by_type["wall"] += 1
                    if C: bad_by_type["cross"] += 1
                    if L: bad_by_type["double_left"] += 1
                    if R: bad_by_type["double_right"] += 1
    print("COMPLETE inside classification: D=2..%d, 0<x<y<D" % max_D)
    print("  ordered-by-size, individually legal pairs=%d" % tested)
    print("  non-Sidon incidence by type (types may overlap): %s" % bad_by_type)


def certificate_examples():
    examples = [
        ("double_left", [0, 5], 1, 2, [0, 1, 5], [0, 2, 5]),
        ("double_right", [0, 5], 1, 3, [0, 1, 5], [0, 3, 5]),
        ("cross", [0, 1, 8], 5, 6, [0, 1, 5, 8], [0, 1, 6, 8]),
    ]
    for typ, A, x, y, Ax, Ay in examples:
        assert sidon(A) and sidon(Ax) and sidon(Ay)
        assert not wall(A, x, y)
        assert not sidon(sorted(A + [x, y]))
        if typ == "cross":
            assert cross(A, x, y) == [(1, 0)]
        elif typ == "double_left":
            assert double_left(A, x, y) == [0]
        else:
            assert double_right(A, x, y) == [5]
        print("  %s: A=%s, (x,y)=(%d,%d), A+A=%s, wall sum=%d absent" %
              (typ, A, x, y, sorted(set(pair_sums(A))), x + y))


if __name__ == "__main__":
    certificate_examples()
    outside_test()
    inside_test()
    print("All exact-integer finite stress tests passed.")
