#!/usr/bin/env python3
"""Exhaustive check that the two priced-certificate pools contain NO Sidon atom.

A k-mark set A with 0 and D in it is a Golomb ruler iff all C(k,2) pairwise differences are
distinct. Enumerating every k-subset of {0..D} containing 0 and D is therefore a COMPLETE decision
for "does a k-mark Golomb ruler of length D exist". No table (A003022) is trusted here.

Calibration: (k,D)=(6,17) must return exactly 8 Sidon rulers (the count the project measured
earlier), otherwise the checker is wrong and the pool claim is void.

Coordinator (Open Math), 30 Nov 2026."""
import itertools, sys, time

def enumerate_pool(k, D):
    n = sidon = 0
    for c in itertools.combinations(range(1, D), k - 2):
        a = (0,) + c + (D,)
        m = 0
        for j in range(1, k):
            for i in range(j):
                m |= 1 << (a[j] - a[i])
        n += 1
        if bin(m).count("1") == k * (k - 1) // 2:
            sidon += 1
    return n, sidon

def main():
    ok = True
    t0 = time.time()
    n, s = enumerate_pool(6, 17)
    good = (n == 1820 and s == 8)
    ok &= good
    print(f"{'PASS' if good else 'FAIL'} calibration (k=6,D=17): atoms={n} sidon={s} (expect 1820 / 8)")
    for tag, k, D, expect in (("Pool A", 7, 24, 33649), ("Pool B", 8, 33, 906192)):
        n, s = enumerate_pool(k, D)
        good = (n == expect and s == 0)
        ok &= good
        print(f"{'PASS' if good else 'FAIL'} {tag} (k={k},D={D}): atoms={n} (expect {expect}) "
              f"sidon={s} -> {'no ' + str(k) + '-mark Golomb ruler of length ' + str(D) if s == 0 else 'RULER EXISTS'}")
    print(f"elapsed {time.time()-t0:.1f}s")
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
