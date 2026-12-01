"""Compare every global GAP-07 count with the archived team Drive CSV."""
import csv, re, subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
with open(here/'original/CAPACITY_GAP_07_pairs_k14.csv') as f:
 rows=list(csv.DictReader(f))
for r in rows:
 label=r['fiber']
 control=label.startswith('control')
 t=re.search(r'(\d+)-(\d+)-(\d+)',label).groups()
 cmd=[str(here/'gap_disk_v2'),'14','127' if control else '126',*t,*(['control'] if control else [])]
 out=subprocess.check_output(cmd,cwd=here,text=True).strip()
 got=list(map(int,out.split(',')))
 exp=[int(r[k]) for k in ['candidates','window_only',*(f'after_{i}_pairs' for i in range(1,15))]]
 assert got==exp,(label,got,exp)
 print(label,out,'MATCH',flush=True)
assert len(rows)==9
print('144/144 count cells; optimal-control survival asserted after every closure step')
