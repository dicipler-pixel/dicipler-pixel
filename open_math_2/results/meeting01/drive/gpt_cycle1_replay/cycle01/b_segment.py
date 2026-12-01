# SCRIPT: b_segment.py
"""Full-gap normalized solution when reflection gives exactly two honest vertices."""
from b_gap import *
def run_segment(status):
 if 'recorded=1\n' not in status.read_text() or status.read_text().startswith('UNKNOWN'):return
 A=tuple(map(int,status.with_suffix('.txt').read_text().split()));k=len(A);D=A[-1];n=k-1
 h=tuple(y-x for x,y in zip(A,A[1:]));delta=[h[i]-h[-i-1] for i in range(n)]
 rays=set()
 for i in range(n):
  u=[0]*n;u[i]=1;rays.update((tuple(u),tuple(-v for v in u)))
  for j in range(i):
   a,b=delta[j],-delta[i];m=math.gcd(a,b)
   if not a or not b:continue
   u=[0]*n;u[i]=a//m;u[j]=b//m;rays.update((tuple(u),tuple(-v for v in u)))
 M=Mean(k,D);out=[];best=-1
 # Reflection symmetry reduces the number of independent LP certificates needed.
 for w in sorted(rays):
  if w>w[::-1]:continue
  val,c=M.support(w,False);hr=max(sum(a*b for a,b in zip(w,row)) for row in (h,h[::-1]))
  norm=sum(map(abs,w));gap=(val-hr)/norm
  out.append({'w':w,'s':str(val),'h':hr,'certificate':c})
  if gap>best:best=gap;winner=w
 data={'k':k,'D':D,'gap':str(best),'weights_normalized':[str(F(z,sum(map(abs,winner)))) for z in winner],'rays':len(rays),'supports':out}
 dst=root/'b_segments';dst.mkdir(exist_ok=True);(dst/(status.stem+'.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
if __name__=='__main__':
 for p in sorted((root/'b_census').glob('*.status')):run_segment(p)
