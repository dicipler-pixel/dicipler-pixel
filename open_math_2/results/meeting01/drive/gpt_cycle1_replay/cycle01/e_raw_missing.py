# SCRIPT: CODEX_CYCLE_E_RAW_MISSING
# Exact threshold for cap <= #{d in 1..w-1 missing from this seed}.
from itertools import combinations
from math import isqrt
from pathlib import Path
from collections import Counter
import json
root=Path(__file__).resolve().parent
for line in (root/'e_capacity.jsonl').read_text().splitlines():
 r=json.loads(line); A=r['seed']; cap=r['cap']; N=r['N'];s=len(A)
 dist={b-a for a,b in combinations(A,2)}
 H=[d for d in range(1,N) if d not in dist]
 assert cap<=len(H) # independently: one anchor-to-addition distance per legal site in a completion
 least=1 if cap==0 else 1+H[cap-1]
 def count(w): return sum(d<w for d in H)
 w=isqrt(N); last=None; packing=0
 for x in r['candidates']:
  if min(abs(x-y) for y in A)>=w and (last is None or x-last>=w):
   packing+=1;last=x
 assert cap<=count(w)+packing
 cover=1+max((min(abs(x-y) for y in A) for x in r['candidates']),default=0)
 assert cap<=count(cover)
 assert count(least)>=cap and (least==1 or count(least-1)<cap)
 print(json.dumps({'name':r['name'],'view':r['view'],'cap':cap,'N':N,'seed_size':s,'least_w':least,'sufficient_cover_w':cover,'far_packing_sqrt_N':packing,
     'w_sqrt_N':isqrt(N),'missing_sqrt_N':count(isqrt(N)),'w_sqrt_seed':isqrt(s),'missing_sqrt_seed':count(isqrt(s))},separators=(',',':')))
