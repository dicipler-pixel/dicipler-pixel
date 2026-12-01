#!/usr/bin/env python3
"""Independent A3 replay: compare every exported intermediate against fresh input reads."""
import argparse, csv, hashlib, json, re
from collections import defaultdict
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
HOLD = ROOT / 'results/run_orders_v1_1/SINGER_BOSE_HOLDOUT'
INPUTS = {
 'holdout': HOLD / 'holdout_rulers.json',
 'ledger': HOLD / 'try4_crowding_ledger.csv',
 'eye2': HOLD / 'eye2_readings.json',
 's8': ROOT / '.ultramath/smx1u3jh7/m1/S8_pairs.csv',
 'face_lab': ROOT / 'results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html',
}

def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('atlas', type=Path, help='rendered A3 directory')
 a=ap.parse_args(); out=a.atlas.resolve()
 failures=[]; checks=0
 def check(ok,msg):
  nonlocal checks
  checks+=1
  if not ok: failures.append(msg)
 prov=json.loads((out/'A3_provenance.json').read_text())
 for row in prov['inputs']:
  p=ROOT/row['path']
  check(p.is_file(),'missing '+row['path'])
  if p.is_file(): check(digest(p)==row['sha256'],'SHA mismatch '+row['path'])
 for name in ['A3_singer_ruler_atlas.png','A3_bose_ruler_atlas.png','A3_optima_ruler_atlas.png','A3_claim_b_first_repeat.png','A3_ruler_atlas_contact.png']:
  with Image.open(out/name) as im: check(im.size==(1080,1350),f'{name} size {im.size}')
 values=list(csv.DictReader((out/'A3_plotted_values.csv').open()))
 by=defaultdict(list)
 for r in values: by[(r['plate'],r['family'],int(r['mark_index']))].append(r)
 check(len(values)==900,f'value rows {len(values)}')
 check(len({(r['plate'],r['family'],r['mark_index']) for r in values})==900,'duplicate mark keys')
 holdout=json.loads(INPUTS['holdout'].read_text())
 eye=json.loads(INPUTS['eye2'].read_text())
 ledger=list(csv.DictReader(INPUTS['ledger'].open()))
 for family in ['singer','bose']:
  count=0
  for cut in holdout[family]:
   rad=eye[f"{family}-q{cut['q']}"]['rad']
   source={(r['family'],int(r['radius']),int(r['mark'])):r for r in ledger}
   for j,mark in enumerate(cut['marks']):
    got=by[('A3_'+family,cut['family'],j)][0]
    src=source[(cut['family'],rad,mark)]
    expect={'q':cut['q'],'k':cut['k'],'D':cut['D'],'radius':rad,'mark':mark,
            'L':int(src['L']),'Rt':int(src['Rt']),'imbalance':int(src['imbalance']),'count':int(src['count'])}
    for key,val in expect.items(): check(int(got[key])==val,f"{family} q{cut['q']} mark{mark} {key}: {got[key]} != {val}")
    count+=1
  print('fresh holdout ledger comparison',family,count,'marks')
 s8=list(csv.DictReader(INPUTS['s8'].open()))
 primary={}
 for r in s8:
  if r['radius_name']=='PRIMARY' and r['family'].startswith('team-opt-k'):
   primary[(r['family'],int(r['mark_index']))]=r
 for k in range(8,17):
  fam=f'team-opt-k{k}'
  for j in range(k):
   got=by[('A3_optima',fam,j)][0]; src=primary[(fam,j)]
   expect={'k':k,'D':int(src['D']),'radius':int(src['rad']),'mark':int(src['mark']),
           'L':int(src['l']),'Rt':int(src['rt']),'imbalance':int(src['imbalance']),'count':int(src['crowding_count'])}
   for key,val in expect.items(): check(int(got[key])==val,f'{fam} mark{j} {key}')
 print('fresh S8 PRIMARY comparison 108 marks')
 html=INPUTS['face_lab'].read_text()
 m=re.search(r'const memoryA=\[([0-9,]+)\],memoryB=\[([0-9,]+)\]',html)
 arrays=[[int(x) for x in g.split(',')] for g in m.groups()]
 alltags=[]; first=[]
 for label,marks in zip(['A','B'],arrays):
  seen=defaultdict(list); fc=None
  for j,x in enumerate(marks):
   got=by[('A3_claim_b','memory-'+label,j)][0]
   check(int(got['mark'])==x,f'Claim {label} mark {j}')
   check(int(got['new_returns'])==j,f'Claim {label} arrivals {j}')
   collisions=[]
   for i in range(j):
    d=x-marks[i]
    for old in seen[d]: collisions.append((old,[marks[i],x],d))
    seen[d].append([marks[i],x])
   if collisions and fc is None:
    events=[{'delay':d,'previous_pair':old,'new_pair':new} for old,new,d in collisions]
    fc={'coordinate':x,'step':j,'collisions':events}
  first.append(fc)
  expected=';'.join(str(e['delay']) for e in fc['collisions'])
  got_delay=by[('A3_claim_b','memory-'+label,4)][0]['repeated_delay']
  check(got_delay==expected,f"Claim {label} delays {got_delay} != {expected}")
  alltags.append(sorted((j-i,marks[j]-marks[i]) for j in range(9) for i in range(j)))
 check(alltags[0]==alltags[1],'Claim B tag mismatch')
 check([f['coordinate'] for f in first]==[8,9],f'Claim B first {first}')
 check([[e['delay'] for e in f['collisions']] for f in first]==[[7,1],[7,2]],'first-step collision incompleteness')
 plate=next(r for r in prov['plates'] if r['plate']=='claim_b')
 check(plate['first_repeat']==[dict(label=lab,**fc) for lab,fc in zip(['A','B'],first)],'Claim provenance collision pairs')
 print('fresh Claim B replay 18 marks; collisions',first)
 print(json.dumps({'result':'PASS' if not failures else 'FAIL','primitive_comparisons':checks,
                   'plotted_mark_rows':len(values),'failures':failures},indent=2))
 if failures: raise SystemExit(1)

if __name__=='__main__': main()
