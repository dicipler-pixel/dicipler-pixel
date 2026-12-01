# SCRIPT: b_merge137.py
from pathlib import Path
from itertools import combinations
P=Path(__file__).parent
found=[];nodes=0
for f in range(1,26):
 path=P/'b_stubs137'/str(f);s=path.with_suffix('.status').read_text().split();assert s[0]=='COMPLETE'
 nodes+=int(s[3].split('=')[1]);rows=path.with_suffix('.txt').read_text().splitlines()
 assert len(rows)==int(s[4].split('=')[1])
 for line in rows:
  A=tuple(map(int,line.split()));assert len(A)==14 and A[0]==0 and A[-1]==137 and A[1]==f and f<137-A[-2] and len({y-x for x,y in combinations(A,2) if y>x})==91
  found.append(A)
assert len(set(found))==len(found)==188
p=P/'b_census/14_137'
p.with_suffix('.txt').write_text(''.join(' '.join(map(str,a))+'\n' for a in sorted(found)))
p.with_suffix('.status').write_text(f'COMPLETE k=14 D=137 visited={nodes} recorded=188\n')
print(nodes,len(found))
