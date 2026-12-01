# SCRIPT: summary_stats
# Discard a fitted endpoint exponent as a prize estimate in the absence of a diameter theorem.
import csv
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
from statistics import median
from math import log
folder=Path(__file__).parent
data=list(csv.DictReader((folder/'b_results.csv').open()))
families=defaultdict(list);w=Counter()
for r in data:
    if r['profile_gap'] and r['profile_gap'] not in ('NA','-'):
        try: gap=F(r['profile_gap'])
        except ValueError:continue
        families[int(r['k'])].append(gap)
        w[(r['outer_weight'],r['second_weight'])]+=1
print('nonempty',sum(map(len,families.values())),'profile directions',w)
def fit(xs,ys):
    X=[log(x) for x in xs];Y=[log(y) for y in ys]
    a=sum(X)/len(X);b=sum(Y)/len(Y)
    return sum((x-a)*(y-b) for x,y in zip(X,Y))/sum((x-a)**2 for x in X)
print('k median two-layer normalized gap')
for k,l in families.items():print(k,median(l))
print('descriptive median slope',fit(families,[median(v) for v in families.values()]))
rows={}
for fn in ('width2.out','width2_continued.out'):
    for line in (folder/fn).read_text().splitlines():
        v=line.split()
        if v[0].isdigit() and v[2]=='COMPLETE': rows[(int(v[0]),int(v[1]))]=list(map(int,v[3:]))
print('survey exact,nonempty,pointwise overshoots',len(rows),sum(t[-2]>0 for t in rows.values()),sum(t[-2]>0 and t[-3]>t[-1] for t in rows.values()))
