"""Replays the original GAP-08 seeded sample selection and global gap rows.
No shuffled controls are run by this driver."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import random, subprocess, sys
here=Path(__file__).resolve().parent
exe=here/'gap_disk_v2'
rnd=random.Random(2026)
def is_sidon(x):
 d=[b-a for j,b in enumerate(x) for a in x[:j]]
 return len(d)==len(set(d))
draws=[]
for tried in range(1,201):
 m=rnd.randint(60,90); a=m-rnd.randint(1,30); b=m+rnd.randint(1,30)
 if is_sidon((0,a,m,b,150)): draws.append((tried,(a,m,b)))
def run(z):
 i,t=z
 p=subprocess.run([str(exe),'15','150',*map(str,t),'sample'],cwd=here,check=True,capture_output=True,text=True)
 return i,t,list(map(int,p.stdout.strip().split(',')))
n=over=0
with ThreadPoolExecutor(max_workers=2) as pool:
 for base in range(0,len(draws),2):
  for i,t,r in pool.map(run,draws[base:base+2]):
   if len(r)==1:
    print(i,t,'skip',r[0],flush=True);continue
   n+=1
   first=next((j for j,v in enumerate(r[1:]) if v==0),None)
   over+=first is None or first>6
   print(i,t,','.join(map(str,r)),'first_empty',first,flush=True)
   if n==8:break
  if n==8:break
print('eligible',n,'above_six',over,'of',n,'kill_line',('MET' if over>=5 else 'NOT_MET') if n==8 else 'UNDECIDED',flush=True)
