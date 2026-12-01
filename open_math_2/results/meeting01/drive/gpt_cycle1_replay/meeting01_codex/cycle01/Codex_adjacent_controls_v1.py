# SCRIPT: Codex_adjacent_controls_v1
# Reject the capacity bound if any Sidon control has a positive violation.
# Test independently how much of the periodic flat-mean family's collision debt remains at rank separations 1 and 2.
from pathlib import Path
import itertools,sys,os,contextlib,io
from collections import Counter,defaultdict
from fractions import Fraction
from math import isqrt,ceil
base_folder=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base_folder))
import MEETING_01_Codex_v1 as base

def incidence(a):
    ranks=defaultdict(list)
    for rank in range(1,len(a)):
        for i in range(len(a)-rank):
            ranks[a[i+rank]-a[i]].append((rank,i))
    return ranks

def counts(a):
    ranks=incidence(a)
    # Ordered consecutive ranks per distance account for duplicates once.
    paid=Counter(v[0]-u[0] for vlist in ranks.values() for u,v in zip(vlist,vlist[1:]))
    total=Counter(); short=Counter(); far=Counter(); H=(a[-1]-a[0])//2
    for d,records in ranks.items():
        for (h,i),(r,j) in itertools.combinations(records,2):
            b=abs(h-r)
            total[b]+=1
            if d<=H:
                short[b]+=1
                if abs(a[i]-a[j])>H:far[b]+=1
    assert total==short+far

    assert sum(paid.values())==len(a)*(len(a)-1)//2-len(ranks)
    return paid

old=base.measure
rows=[]
def wrap(name,family,a):
    paid=counts(a)
    assert not paid
    # Plant one exact half-diameter repetition, maximally remote in index rank.
    d=a[-1]-a[0]
    planted=tuple(a)+(a[-1]+d,)
    assert counts(planted)=={len(planted)-3:1}
    duplicate={z:records for z,records in incidence(planted).items() if len(records)>1}
    assert tuple(duplicate)==(d,)
    rows.append((name,family,len(a),a[-1],sum(paid.values())))
    return old(name,family,a)

os.chdir(base_folder)
base.measure=wrap
with contextlib.redirect_stdout(io.StringIO()):
    base.main()
print('control family k D extra_occurrences')
for row in rows:print(*row)
print('total_controls',len(rows),'half_width_pair_identity_and_appended_tip_passed')
print('p D phases adjacent_debt_minmax secondneighbor_debt_minmax farther_debt_minmax')
for p in (7,11,19,31,43,59,127,251):
    k=p+1
    def threshold(r):
        n=r*k-r*(r+1)//2
        total=r*(r+1)*(3*k-2*r-1)//6
        return Fraction(n*(n+1),2*total)
    g=max(p-isqrt(3*p)+2,ceil(max(Fraction(3*(k+1),8),max(map(threshold,range(1,k))))))
    q=[i*i%p for i in range(p)]
    debts=[]
    for s in range(p):
        a=[i*g+q[(i+s)%p]-q[s] for i in range(k)]
        paid=counts(a)
        assert 0 not in paid
        debts.append((paid[1],paid[2],sum(v for d,v in paid.items() if d>2)))
    print(p,p*g,p,*(str((min(x),max(x))) for x in zip(*debts)))
print('half_width_pair_identity_passed_all_phases')
