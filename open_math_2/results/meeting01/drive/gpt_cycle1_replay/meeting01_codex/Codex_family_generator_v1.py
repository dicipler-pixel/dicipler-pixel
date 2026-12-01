# SCRIPT: m01families.py
"""Exact prime-field Singer, Bose--Chowla and Ruzsa interval controls, p<=251.

Construction provenance: Martin & O'Bryant, JCTA 113 (2006) 591--607,
https://doi.org/10.1016/j.jcta.2005.04.011 . Singer uses the x^2 coefficient
zero plane in F_p[x]/(irreducible cubic), as in singer19.py. Bose uses
the x coefficient one affine line in a quadratic extension. Ruzsa uses CRT
coordinates (i mod p-1, g^i mod p). The degree-2/3 irreducibility check is
absence of a root mod p. Invertible multipliers are all tested, along with
every cut via maximum cyclic gap. Ties are deterministic. Optimality is for
one affine orbit per family/prime. A row records name k D comma-separated marks.
Requires numpy. Kill on wrong algebraic dimension/period, collision or cut.
Writes atomically only after validation. Run with Python 3, no -O.
"""
import argparse
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path
import numpy as np

def primes(n):
    return [p for p in range(2,n+1) if all(p%i for i in range(2,isqrt(p)+1))]

def extension(p,degree):
    n=p**2-1 if degree==2 else p*p+p+1
    # A primitive quadratic root must have primitive norm. A projective
    # cubic generator must have noncube norm when 3 divides p-1.
    norms={z for z in range(1,p) if len({pow(z,i,p) for i in range(p-1)})==p-1} if degree==2 else {z for z in range(1,p) if (p-1)%3 or pow((-z)%p,(p-1)//3,p)!=1}
    for co in product(sorted(norms),*(range(p) for _ in range(degree-1))):
        if any((pow(x,degree,p)+sum(v*pow(x,i,p) for i,v in enumerate(co)))%p==0 for x in range(p)):
            continue
        marks=[]
        if degree==2:
            h,b=co
            x,y=1,0
            for j in range(n):
                if y==1: marks.append(j)
                x,y=-h*y%p,(x-b*y)%p
                if (x,y)==(1,0):break
            if j+1!=n:continue
            assert (x,y)==(1,0) and len(marks)==p
        else:
            h,b,c=co
            x,y,z=1,0,0
            for j in range(n):
                if z==0: marks.append(j)
                x,y,z=-h*z%p,(x-b*z)%p,(y-c*z)%p
                if y==z==0: break
            if j+1!=n:continue
            assert x!=0 and y==z==0 and len(marks)==p+1
        return n,marks
    raise RuntimeError("no irreducible full-period polynomial")

def ruzsa(p):
    n=p*(p-1)
    for g in range(1,p):
        powers=[pow(g,i,p) for i in range(p-1)]
        if len(set(powers))==p-1:break
    else:raise RuntimeError("no primitive root")
    return n,[i+(p-1)*((i-z)%p) for i,z in enumerate(powers)]

def bestcut(n,A):
    k=len(A)
    assert len(set(A))==k and all(0<=x<n for x in A)
    assert len({(x-y)%n for x in A for y in A if x!=y})==k*(k-1)
    units=np.array([u for u in range(1,n) if gcd(n,u)==1],dtype=np.int64)
    a=np.array(A,dtype=np.int64); best_gap=0
    for pos in range(0,len(units),512):
        rows=np.sort((units[pos:pos+512,None]*a)%n,axis=1)
        gaps=np.diff(rows,axis=1,append=rows[:,:1]+n)
        r,j=np.unravel_index(gaps.argmax(),gaps.shape)
        if gaps[r,j]>best_gap:
            best_gap=int(gaps[r,j])
            row=rows[r]
            marks=sorted(int(x) for x in (row-row[(j+1)%k])%n)
    assert len(marks)==k and marks[0]==0 and marks[-1]==n-best_gap
    assert len({y-x for x,y in combinations(marks,2)})==k*(k-1)//2
    assert len({x+y for x,y in combinations_with_replacement(marks,2)})==k*(k+1)//2
    return marks

def main():
    if not __debug__:raise RuntimeError("assertions must be enabled")
    parser=argparse.ArgumentParser()
    parser.add_argument("--max-prime",type=int,default=251)
    parser.add_argument("--output",default="/tmp/m01families.txt")
    args=parser.parse_args()
    lines=[]
    for p in primes(args.max_prime):
        for family,n,A,expected in [("Singer",*extension(p,3),p+1),("Bose",*extension(p,2),p),("Ruzsa",*ruzsa(p),p-1)]:
            a=bestcut(n,A)
            assert len(a)==expected
            lines.append(f"{family}_p{p} {expected} {a[-1]} "+",".join(map(str,a)))
    path=Path(args.output);tmp=path.with_suffix(".partial")
    tmp.write_text("\n".join(lines)+"\n")
    tmp.replace(path)
if __name__=="__main__":main()
