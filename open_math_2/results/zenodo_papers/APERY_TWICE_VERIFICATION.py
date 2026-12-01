#!/usr/bin/env python3
"""Exact verification of the "Apéry twice" identities, Beasley, Zenodo 10.5281/zenodo.24403983,
"Count Me as One, with the Dirac Anchor Recovered", v4, 20 Nov 2026, cards K22/K23.

Every check is exact (integers, Fractions, sympy radicals/symbolics). No floats decide anything.
Exit status 0 iff every identity holds. Written by the coordinator (Open Math), 30 Nov 2026,
independently of the paper's Lean development: the paper's K23 is cited as Lean
Ladder.catalan_contains_apery / antipalindromic_rest / saddle_unit / apery_middle / pell_34.
"""
from fractions import Fraction
from math import comb
from sympy import symbols, expand, simplify, sqrt, minimal_polynomial

ok = []
def check(name, cond, detail=""):
    ok.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (("   " + detail) if detail else ""))

lam, a = symbols("lam a")

# --- P1. The Catalan transport's palindromic cubic carries the Apéry quadratic as its non-unit factor.
c = lam**3 - 35*lam**2 + 35*lam - 1
check("P1  lam^3-35lam^2+35lam-1 == (lam-1)(lam^2-34lam+1)",
      expand((lam-1)*(lam**2-34*lam+1) - c) == 0)

# --- P2. General palindromic law: every lam^3-a lam^2+a lam-1 has the unit rest mode forced.
g = lam**3 - a*lam**2 + a*lam - 1
check("P2  lam^3-a lam^2+a lam-1 == (lam-1)(lam^2-(a-1)lam+1)",
      expand((lam-1)*(lam**2-(a-1)*lam+1) - g) == 0)

# --- P3. Apéry's middle coefficient factors with 34 and 17.
n = symbols("n")
mid = 34*n**3 + 51*n**2 + 27*n + 5
check("P3  34n^3+51n^2+27n+5 == (2n+1)(17n^2+17n+5)",
      expand((2*n+1)*(17*n**2+17*n+5) - mid) == 0)

# --- P4. The saddle quadratic's root: t^2+2t-1=0 => t(t+2)=1, t^4(t+2)^4=1, t^4+(t+2)^4=34.
t = sqrt(2) - 1
check("P4  t^2+2t-1=0 for t=sqrt2-1", simplify(t**2 + 2*t - 1) == 0)
check("P5  t(t+2) = 1", simplify(t*(t+2)) == 1)
check("P6  t^4 (t+2)^4 = 1", simplify(t**4*(t+2)**4) == 1)
check("P7  t^4 + (t+2)^4 = 34", simplify(t**4 + (t+2)**4) == 34)

# --- P8. Apéry's limit quadratic and the ladder: 17+12 sqrt2 = (1+sqrt2)^4 is a root of lam^2-34lam+1.
root = 17 + 12*sqrt(2)
check("P8  17+12sqrt2 == (1+sqrt2)^4", simplify((1+sqrt(2))**4 - root) == 0)
check("P9  minimal polynomial of 17+12sqrt2 is lam^2-34lam+1",
      expand(minimal_polynomial(root, lam) - (lam**2 - 34*lam + 1)) == 0)
check("P10 minimal polynomial of (1+sqrt2)^2 is lam^2-6lam+1",
      expand(minimal_polynomial((1+sqrt(2))**2, lam) - (lam**2 - 6*lam + 1)) == 0)

# --- P11. The trace ladder t_{n+1}=T t_n - t_{n-1} for T=1,2,3,6.
def ladder(T, m=6):
    s = [2, T]
    for _ in range(m-2):
        s.append(T*s[-1] - s[-2])
    return s
check("P11 T=1 ladder is 2,1,-1,-2,-1,1 (period 6)", ladder(1) == [2, 1, -1, -2, -1, 1])
check("P12 T=3 ladder is 2,3,7,18,47,123 (figure-eight)", ladder(3) == [2, 3, 7, 18, 47, 123])
check("P13 T=6 ladder is 2,6,34,198,1154,6726", ladder(6) == [2, 6, 34, 198, 1154, 6726])

# --- P14. THE SQUARING LAW: trace(x^2) = T^2-2, so lam^2-T lam+1 squares to lam^2-(T^2-2)lam+1.
#          Verified exactly by carrying x = (T + sqrt(T^2-4))/2 through x^2 for the ladder T's.
for T in (1, 3, 6):
    x = (T + sqrt(T**2 - 4))/2
    check(f"P14 squaring law T={T}: trace(x^2) == T^2-2",
          simplify(x**2 + 1/x**2 - (T**2 - 2)) == 0,
          f"T^2-2 = {T*T-2}")
check("P15 T=6 squares to T=34 (Apéry's ladder parameter)", 6**2 - 2 == 34)
check("P16 T=3 squares to T=7 (figure-eight's third rung)", 3**2 - 2 == 7)
check("P17 34 is also rung t_2 of the T=6 ladder: t_2(T) = T^2-2", ladder(6)[2] == 34)

# --- P18. Apéry's sequence u_n = sum_k C(n,k)^2 C(n+k,k)^2 obeys his three-term recurrence exactly.
u = [sum(comb(i, k)**2 * comb(i+k, k)**2 for k in range(i+1)) for i in range(9)]
check("P18 Apéry u_0..u_4 = 1,5,73,1445,33001", u[:5] == [1, 5, 73, 1445, 33001], str(u[:5]))
check("P19 Apéry recurrence holds exactly for n=1..7",
      all(Fraction((m+1)**3)*u[m+1] == (34*m**3 + 51*m**2 + 27*m + 5)*u[m] - Fraction(m**3)*u[m-1]
          for m in range(1, 8)))

print()
print(f"{sum(ok)}/{len(ok)} exact identities hold." if all(ok) else f"{ok.count(False)} FAILURES.")
raise SystemExit(0 if all(ok) else 1)
