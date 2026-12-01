# SCRIPT: Codex_parity_flux_v1
# Kill a uniform fixed-band parity gain if a globally consistent coloring has gain o(k^(3/2)).
from collections import defaultdict
from fractions import Fraction
from math import isqrt
import contextlib
import io
import MEETING_01_Codex_v1 as controls

original = controls.measure
data = []
def record(name, family, a):
    row = original(name, family, a)
    k, D, t = row[2:5]
    ds = [a[j]-a[i] for i in range(k) for j in range(i+1,min(k,i+t+1))]
    m = len(ds)
    o = sum(d%2 for d in ds)
    b = 2*o-m
    gain = Fraction(b*(b-1),t*(t+1))
    assert controls.T(m)+b*(b-1)//2 == o**2+(m-o)*(m-o+1)
    assert controls.T(m)+b*(b-1)//2 <= sum(ds) <= controls.T(t)*D
    data.append((name,family,k,D,t,m,o,b,gain))
    return row

controls.measure = record
with contextlib.redirect_stdout(io.StringIO()):
    controls.main()
print('name family k D t edges odd odd_minus_even parity_gain_over_uncolored')
for row in data:
    print(*row)
families = defaultdict(list)
for row in data:
    families[row[1]].append(row)
for family, rows in families.items():
    print('summary',family,len(rows),'max_gain',max(row[-1] for row in rows))
print('perfect k=5 odd counts',sorted({i*(5-i) for i in range(6)}))
print('perfect k=4 distances', sorted(y-x for i,x in enumerate((0,1,4,6)) for y in (0,1,4,6)[i+1:]))
