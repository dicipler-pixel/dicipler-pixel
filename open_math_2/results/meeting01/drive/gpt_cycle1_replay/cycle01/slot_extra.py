# SCRIPT: slot_extra
# Kill nine-mark transfer to other orders if the marked-slot upper support exceeds the exact Sidon maximum.
from pathlib import Path
import subprocess,sys
from collections import Counter
from itertools import combinations
from slot_bridge import solve
p=Path(__file__).parent
for k,D in ((10,64),(10,65),(11,74)):
    raw=subprocess.check_output([sys.executable,str(p/'width2.py'),str(k),str(D),'emit'],text=True)
    assert 'COMPLETE' in raw and 'UNKNOWN' not in raw
    atoms=[]
    for l in raw.splitlines():
        if l.startswith('atom '):
            a=tuple(map(int,l.split()[1:]))
            atoms.append((a,Counter(y-x for x,y in combinations(a,2)),a[1]+a[2]+2*D-a[-2]-a[-3]))
    print('true census:',raw.splitlines()[-1],flush=True)
    for c in (0,1): solve(k,D,2,c,atoms)
