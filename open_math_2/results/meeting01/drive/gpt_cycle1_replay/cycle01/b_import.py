# SCRIPT: b_import.py
"""Check public catalogue counts versus exact rows, separating external-count completeness."""
from pathlib import Path
import re,html,itertools,collections
P=Path(__file__).parent; raw=(P/'b_sources/nearopt.html').read_text(encoding='latin1')
table={}
for row in re.findall(r'<tr[^>]*>(.*?)</tr>',raw,re.S|re.I):
 cols=[html.unescape(re.sub('<[^>]*>','',s)).strip() for s in re.findall(r'<td[^>]*>(.*?)</td>',row,re.S|re.I)]
 if len(cols)<13 or not cols[0].isdigit() or not cols[1].isdigit():continue
 k,D=map(int,cols[:2])
 if 6<=k<=14:
  for i,x in enumerate(cols[2:13]):table[k,D+i]=int(x)
assert len(table)==99
for (k,D),expected in table.items():
 base=P/'b_census'/f'{k}_{D}';status=base.with_suffix('.status').read_text().split()
 path=base.with_suffix('.txt')
 A={tuple(map(int,l.split())) for l in path.read_text().splitlines()}
 file=P/'b_sources'/f'nearopt{k}.html'
 if file.exists():
  txt=html.unescape(file.read_text(encoding='latin1'));extra={tuple(map(int,x.split(','))) for x in re.findall(r'\{([\s\d,]+)\}',txt) if x.strip()}
  extra={a for a in extra if len(a)==k and a[-1]==D}
  if extra:
   assert all(tuple(D-z for z in reversed(a)) in extra for a in extra)
   A.update(a for a in extra if a[1]<D-a[-2])
 if (P/'b_extra'/f'{k}_{D}.txt').exists():A.update(tuple(map(int,s.split())) for s in (P/'b_extra'/f'{k}_{D}.txt').read_text().splitlines())
 for a in A:assert len(a)==k and a[0]==0 and a[-1]==D and all(a[i]<a[i+1] for i in range(k-1)) and a[1]<D-a[-2] and len({y-x for x,y in itertools.combinations(a,2)})==k*(k-1)//2
 assert len(A)<=expected,(k,D,len(A),expected)
 if status[0]=='COMPLETE':assert len(A)==int(status[4].split('=')[1])==expected
 elif len(A)==expected:
  if status[0]!='CATALOG':
   (P/'b_sources'/f'initial_{k}_{D}.status').write_text(' '.join(status)+'\n')
  path.write_text(''.join(' '.join(map(str,a))+'\n' for a in sorted(A)))
  base.with_suffix('.status').write_text(f'CATALOG k={k} D={D} {status[3]} recorded={len(A)}\n')
