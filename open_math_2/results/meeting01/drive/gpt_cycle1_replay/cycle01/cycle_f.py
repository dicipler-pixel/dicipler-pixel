# SCRIPT: CYCLE_F_SEPARATED_BLOCK_INTERPOLATION
"""Python 3.11+. Kill any construction with a repeated sum or difference;
stop any improvement claim unless exact comparison with the unshifted cut wins.
Input is deterministic prime-field arithmetic, with no downloaded data."""
from itertools import combinations, combinations_with_replacement
from math import comb
def checked(a):
    assert len(a)==len(set(a))
    assert len({x+y for x,y in combinations_with_replacement(a,2)})==comb(len(a)+1,2)
    assert len({y-x for x,y in combinations(sorted(a),2)})==comb(len(a),2)
def bose(q):
    squares={i*i%q for i in range(q)}
    n=next(i for i in range(2,q) if i not in squares)
    v=q*q-1
    for a in range(q):
        for b in range(1,q):
            x,y=1,0
            logs={}
            for j in range(v):
                if (x,y) in logs:break
                logs[x,y]=j
                x,y=(a*x+b*y*n)%q,(b*x+a*y)%q
            if len(logs)!=v:continue
            ruler=sorted(logs[(a+t)%q,b] for t in range(q))
            assert len({(x-y)%v for x in ruler for y in ruler if x!=y})==q*(q-1)
            return ruler
    raise AssertionError('no primitive element')
def mask(values):
    return sum(1<<u for u in set(values))
def gluable(a,cut,oracle=False):
    l,r=a[:cut],a[cut:]
    inside=mask(y-x for s in (l,r) for x,y in combinations(s,2))
    cross=mask(y-x for y in r for x in l)
    for delta in range(r[0]-l[-1]-1,0,-1):
        passes=(cross>>delta)&inside==0
        if oracle:
            merged=l+[y-delta for y in r]
            brute=len(set(x+y for x,y in combinations_with_replacement(merged,2)))==comb(len(a)+1,2)
            assert passes==brute
        if passes:return delta
    return 0
def trial(q,k):
    base=bose(q);v=q*q-1
    before=after=v;best=None;templates=0
    for start in range(q):
        points=sorted((x-base[start])%v for x in base)[:k]
        for cutat in points:
            ruler=sorted((x-cutat)%v for x in points)
            before=min(before,ruler[-1])
            for cut in range(1,k):
                templates+=1
                delta=gluable(ruler,cut,oracle=q==7)
                if ruler[-1]-delta<after:
                    after=ruler[-1]-delta;best=ruler[:cut]+[x-delta for x in ruler[cut:]]
    checked(best)
    return before,after,templates,best
if __name__=='__main__':
    print('q k best_unshifted best_glued templates coordinates')
    for p,q in [(5,7),(7,11),(11,13),(13,17),(17,19),(19,23),(23,29)]:
        for k in range(p+1,q):
            print(q,k,*trial(q,k),flush=True)
