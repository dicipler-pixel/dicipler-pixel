"""Build the original NumPy shuffle schedules and replay them with disk records."""
import argparse, csv, re, subprocess, tempfile
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('k',type=int,choices=[14,15])
p.add_argument('--part',choices=['all','control','sample'],default='all')
args=p.parse_args()
def calc(k,d,t,rng):
 with tempfile.TemporaryDirectory(dir=here) as work:
  keys=Path(work)/'keys.bin'
  cmd=[str(here/'gap_disk_v2'),str(k),str(d),*map(str,t)]
  n=int(subprocess.check_output(cmd+['dump',str(keys)],text=True))
  if not n:return 0,0
  a=np.memmap(keys,mode='r+',dtype=np.uint8,shape=(n,4))
  for j in range(4):
   g=a[:,j].astype(np.int64)
   rng.shuffle(g)
   a[:,j]=g
  a.flush()
  del a
  got,surv=map(int,subprocess.check_output(cmd+['shuffle',str(keys)],text=True).split(','))
  assert got==n
  return n,surv
if args.k==14:
 rng=np.random.default_rng(99)
 with open(here/'original/CAPACITY_GAP_07_shuffled_k14.csv') as f:
  for row in csv.DictReader(f):
   t=tuple(map(int,row['fiber'].split('-')))
   got=calc(14,126,t,rng)
   assert got==(int(row['candidates']),int(row['survivors_window_plus_4_shuffled_gap_partitions'])),(t,got)
   print(t,*got,'MATCH',flush=True)
else:
 if args.part!='sample':print('positive control',*calc(15,151,(62,76,100),np.random.default_rng(99)),flush=True)
 if args.part=='control':raise SystemExit(0)
 for l in (here/'gap08_exact_sample.log').read_text().splitlines():
  if 'first_empty' not in l:continue
  t=tuple(map(int,re.search(r'\((\d+), (\d+), (\d+)\)',l).groups()))
  print(t,*calc(15,150,t,np.random.default_rng(99)),flush=True)
