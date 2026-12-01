# SCRIPT: Codex_double_lift_v1
# Reject the dense rank-window counterexample if any modular input is non-Sidon,
# if any unexpected collision occurs, or if its prescribed rank separation is wrong.
from pathlib import Path
from collections import defaultdict
import itertools,math,re
base=Path(__file__).resolve().parent.parent
largest=None;total=0
print('source K modulus j short_distance rank_separation D K^2-D')
for filename in ('RULERS_01.txt','Codex_supplement_v1.txt'):
    for line in (base/filename).read_text().splitlines():
        if not line or line.startswith('#'):continue
        name,ks,ds,data=line.split()
        if not name.lower().startswith(('singer','bose','ruzsa')):continue
        p=int(re.findall(r'\d+',name)[-1])
        if name.lower().startswith('singer'): v=p*p+p+1
        elif name.lower().startswith('bose'):v=p*p-1
        else:v=p*(p-1)
        marks=list(map(int,data.split(',')));k=len(marks)
        assert (k,marks[-1])==(int(ks),int(ds))
        assert len({(x-y)%v for x in marks for y in marks if x!=y})==k*(k-1)
        for j in sorted(set([1, min(k-1,math.isqrt(k)+2),k-1])):
            t,index=min(((marks[(i+j)%k]-marks[i])%v,i) for i in range(k))
            row=sorted((x-marks[index])%v for x in marks)
            assert row[0]==0 and row[j]==t and t*k<=j*v
            points=row+[v,v+t]
            spans=defaultdict(list)
            for i,l in itertools.combinations(range(k+2),2):spans[points[l]-points[i]].append(l-i)
            dup={d:rs for d,rs in spans.items() if len(rs)>1}
            assert set(dup)=={t,v}
            assert all(len(rs)==2 and abs(rs[1]-rs[0])==j-1 for rs in dup.values())
            total+=1
            if j==min(k-1,math.isqrt(k)+2):print(name,k+2,v,j,t,j-1,v+t,(k+2)**2-(v+t))
print('planted_configurations',total)
