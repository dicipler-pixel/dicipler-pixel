# SCRIPT: Codex_SA3_support_v1
# An empty projection proves SA3 infeasible; a nonempty projection alone says UNKNOWN.
from itertools import combinations, product
import sys
def reduce(k,D,full=False):
    n=k-1; vals=range(D-k+2); fixed={0:0,n:D}
    def legal(a):
        pts=dict(fixed);pts.update({i:i+x for i,x in a})
        spans={}
        for i,j in combinations(sorted(pts),2):
            d=pts[j]-pts[i]
            if d<j-i:return False
            r=j-i
            bucket=spans.setdefault(d,[])
            if any(abs(r-s)<=1 for s in bucket):return False
            bucket.append(r)
        return True
    pairs=list(combinations(range(1,n),2));triples=list(combinations(range(1,n),3))
    P={ij:{v for v in product(vals,repeat=2) if legal(zip(ij,v))} for ij in pairs}
    # Nonconsecutive positional bound used in legal() follows from adjacent
    # order clauses algebraically at level3 for any pair: conditional on one
    # mark and a threshold indicator at a third one, summing monotonicity
    # across intermediate marks requires justification; use adjacent ONLY
    # if that argument is not established. In code strong order is instead
    # derived explicitly in the note via stochastic dominance conditional on
    # anchor: 3rd moments forbid adjacent inversions on each conditioned pair.
    T={ijk:{v for v in product(vals,repeat=3) if legal(zip(ijk,v))} for ijk in triples}
    sizes=[]
    while True:
        before=sum(map(len,P.values()))+sum(map(len,T.values()))
        for ijk in triples:
            rs=tuple(combinations(range(3),2))
            pp=[P[ijk[a],ijk[b]] for a,b in rs]
            T[ijk]={v for v in T[ijk] if all((v[a],v[b]) in p for p,(a,b) in zip(pp,rs))}
            if not T[ijk]: return False,sizes+[0]
            for p,(a,b) in zip(pp,rs):
                p.intersection_update((v[a],v[b]) for v in T[ijk])
        now=sum(map(len,P.values()))+sum(map(len,T.values()))
        sizes.append(now)
        if now==before:return (P,T) if full else (True,sizes)
if __name__=='__main__':
    k=int(sys.argv[1])
    for d in range(int(sys.argv[2]),int(sys.argv[3])+1):
        ok,sizes=reduce(k,d)
        print(k,d,'UNKNOWN' if ok else 'EXCLUDED',sizes,flush=True)
