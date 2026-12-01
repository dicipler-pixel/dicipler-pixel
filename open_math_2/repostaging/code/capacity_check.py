# SCRIPT: capacity_check
#!/usr/bin/env python3
"""Exact, exhaustive checks of the seed/ruler double count on short intervals.

A Sidon set has all positive differences distinct; this is equivalent to all
unordered pair sums, doubles included, being distinct.  We independently check
that equivalence on every ruler enumerated. Extension counts are computed by
backtracking from each seed, not inferred from the double-counting identity.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb


def additions(a, x):
    return [abs(x-y) for y in a]


def legal(a, differences, x):
    new = additions(a, x)
    return len(new) == len(set(new)) and differences.isdisjoint(new)


def sum_sidon(a):
    sums = [x+y for x, y in combinations_with_replacement(a, 2)]
    return len(sums) == len(set(sums))


def all_rulers(n):
    by_size = defaultdict(list)

    def visit(a, differences, start):
        by_size[len(a)].append(a)
        for x in range(start, n):
            if legal(a, differences, x):
                new = additions(a, x)
                visit(a+(x,), differences.union(new), x+1)

    visit((), set(), 0)
    for rulers in by_size.values():
        assert all(sum_sidon(a) for a in rulers)
    return by_size


def extension_counts(a, n):
    """Return c[j], j=0..n-|a|, by exhaustive independent backtracking."""
    differences = {abs(x-y) for x, y in combinations(a, 2)}
    assert len(differences) == comb(len(a), 2)
    candidates = [x for x in range(n) if x not in a and legal(a, differences, x)]
    counts = Counter({0: 1})

    def visit(current, current_differences, start):
        for i in range(start, len(candidates)):
            x = candidates[i]
            if legal(current, current_differences, x):
                new = additions(current, x)
                visit(current+(x,), current_differences.union(new), i+1)
                counts[len(current)+1-len(a)] += 1

    visit(a, differences, 0)
    result = [counts[j] for j in range(n-len(a)+1)]
    assert result[0] == 1
    return result


def check(n, verbose=False):
    by_size = all_rulers(n)
    h = max(by_size)
    data = {}
    rows = []
    for s in range(h+1):
        capacities = []
        for a in by_size[s]:
            c = extension_counts(a, n)
            data[a] = c
            capacities.append(max(j for j, value in enumerate(c) if value))
        rows.append((s, len(by_size[s]), min(capacities), max(capacities)))
        assert max(capacities) == h-s, (n, s, max(capacities), h-s)

    # Both the sum identity and its support form, for every possible s and k.
    for s in range(h+1):
        for k in range(s+1, h+1):
            total = sum(data[a][k-s] for a in by_size[s])
            expected = comb(k, s)*len(by_size[k])
            assert total == expected, (n, s, k, total, expected)
            support = sum(data[a][k-s] > 0 for a in by_size[s])
            assert support == sum((max(j for j, v in enumerate(data[a]) if v) >= k-s)
                                  for a in by_size[s])
            assert (support >= comb(k, s)) == (len(by_size[k]) > 0)

    for a, c in data.items():
        assert all(c[k-len(a)] == 0 for k in range(h+1, n+1) if k >= len(a))

    if verbose:
        print(f"N={n}: h={h}; ruler counts by size:",
              [len(by_size[s]) for s in range(h+1)])
        print("  s  #seeds  min_capacity  max_capacity (=h-s)")
        for row in rows:
            print("  %d  %6d  %12d  %d" % row)
        k = h
        print(f"  support at k=h={k}: s, #extendable seeds, binom(k,s), #rulers")
        for s in range(k):
            support = sum(data[a][k-s] > 0 for a in by_size[s])
            print(f"    {s}: {support}, {comb(k,s)}, {len(by_size[k])}")
    return h


if __name__ == "__main__":
    for n in range(1, 17):
        check(n, verbose=n in (12, 16))
    print("PASS: exhaustive N=1..16; all c_j double counts, capacity maxima, and support tests.")
