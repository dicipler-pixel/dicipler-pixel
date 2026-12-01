# SCRIPT: b_package.py
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,csv
P=Path(__file__).parent
docs=[json.loads((P/'b_full_6_17.json').read_text())]+[json.loads(p.read_text()) for p in sorted((P/'b_segments').glob('*.json'))]
with (P/'b_full_summary.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['k','D','full_gap_l1_normalization','optimal_gap_weights','number_of_rays'])
 for d in sorted(docs,key=lambda x:(x['k'],x['D'])):w.writerow([d['k'],d['D'],d['gap'],' '.join(d['weights_normalized']),d['rays']])
files=['Codex_Cycle_B_Endpoint_v1.md','b_results.csv','b_full_summary.csv','b_census.cpp','b_stubs.cpp','b_import.py','b_merge137.py','b_gap.py','b_full_anchor.py','b_segment.py','b_verify.py','b_package.py','b_full_6_17.json']
with ZipFile(P/'Codex_Cycle_B_Replay_v1.zip','w',compression=ZIP_DEFLATED) as z:
 for name in files:z.write(P/name,name)
 for dat in ['b_sources','b_census','b_extra','b_stubs137','b_segments','b_cert']:
  for path in sorted((P/dat).glob('*')):
   if path.is_file() and not path.name.endswith('.tmp'):z.write(path,path.relative_to(P))
print('full optima',len(docs),'bundled files',len(z.namelist()))
