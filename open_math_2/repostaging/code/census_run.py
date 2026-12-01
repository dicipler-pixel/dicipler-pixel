# SCRIPT: census_run
from itertools import combinations
from collections import defaultdict, Counter
def signature(a):
 d=[y-x for x,y in combinations(a,2)]
 return tuple(sorted(d)) if len(set(d))==len(d) else ()
def triangle(a,u,w):
 return sum(x+u in a and x+w in a for x in a)
def census(a,lo,hi):
 def ok(t):return bool(signature(sorted((*a,*t))))
 v=tuple(x for x in range(lo,hi+1) if x not in a and ok((x,)))
 pairs=tuple(t for t in combinations(v,2) if ok(t))
 return v,pairs
def main():
 by=defaultdict(list); ns=0
 for D in range(15,41):
  for interior in combinations(range(1,D),4):
   a=(0,*interior,D)
   if a>tuple(D-x for x in reversed(a)):continue
   f=signature(a)
   if f:by[f].append(a);ns+=1
 families=[g for g in by.values() if len(g)>1]
 print('normalized',ns,'classes',len(by),'ambiguous families',len(families),'hist',dict(Counter(map(len,families))))
 for pad in (5,10,15,20,25):
  mode='symmetric'
  rows=[];tests=Counter()
  for g in families:
   for a,b in combinations(g,2):
    D=a[-1];lo,hi=-pad,D+pad
    va,pa=census(a,lo,hi);vb,pb=census(b,lo,hi)
    sig=lambda s:(triangle(s,1,5),triangle(s,-1,-5))
    # use an orientation-independent probe on reflection classes
    t=lambda s:tuple(sorted(sig(s)))
    eq1=len(va)==len(vb);eq2=len(pa)==len(pb);eq3=t(a)==t(b)
    tests['pairs']+=1;tests['same_c1']+=eq1;tests['different_c2_among_same_c1']+=eq1 and not eq2
    tests['same_probe_among_those']+=eq1 and not eq2 and eq3
    if eq1 and not eq2 and eq3:rows.append((D,a,b,len(va),len(pa),len(pb),t(a)))
  print(mode,pad,dict(tests),'first missed',min(rows) if rows else None)
 # Fit distance offsets on D<=30; freeze before scoring D>30.
 def response(a,u,w):
  return tuple(sorted((triangle(a,u,w),triangle(a,-u,-w))))
 train=[(g[0],g[1]) for g in families if g[0][-1]<=30]
 test=[(g[0],g[1]) for g in families if g[0][-1]>30]
 probes=[]
 left=train[:]
 while left:
  picks=[(sum(response(a,u,w)!=response(b,u,w) for a,b in left),-w,-u) for w in range(2,31) for u in range(1,w)]
  count,mw,mu=max(picks)
  if not count:break
  u,w=-mu,-mw;probes.append((u,w))
  left=[(a,b) for a,b in left if response(a,u,w)==response(b,u,w)]
 print('training',len(train),'probes',probes,'separated',len(train)-len(left))
 print('held out',len(test),'separated',sum(any(response(a,u,w)!=response(b,u,w) for u,w in probes) for a,b in test))
 a=(0,2,7,18,22,31);b=(0,2,15,20,24,31)
 print('hard witness',census(a,-10,41),census(b,-10,41))
 print('original',*[census(a,0,39) for a in [(0,1,5,7,15,18),(0,1,3,8,14,18)]])
def independent_checks():
 from itertools import combinations_with_replacement as sums
 from math import gcd
 def valid(a):
  return len({x+y for x,y in sums(a,2)})==len(a)*(len(a)+1)//2
 for a,voters in [((0,3),(1,7,8)),((0,2),(8,9,12,13))]:
  assert not valid(a+voters)
  assert all(valid(a+t) for t in combinations(voters,len(voters)-1))
 for a,lo,hi,expected in [
  ((0,1,5,7,15,18),0,39,()),((0,1,3,8,14,18),0,39,((30,39),)),
  ((0,2,7,18,22,31),-10,41,()),((0,2,15,20,24,31),-10,41,((-6,34),)),
  ((0,2,6,16,28,36),0,36,()),((0,2,10,14,30,36),0,36,((17,35),))]:
  unused=sorted(set(range(lo,hi+1))-set(a))
  assert tuple(t for t in combinations(unused,2) if valid(a+t))==expected==census(a,lo,hi)[1]
 for v,a,goal in [(312,[0,27,33,71,88,91,99,100,139,153,175,185,209,216,232,234],203),(319,[5,76,121,125,139,140,169,179,205,226,239,246,248,251,301,307],214)]:
  assert min(v-max((y-x)%v for x,y in zip(b,b[1:]+b[:1])) for u in range(1,v) if gcd(u,v)==1 for b in [sorted(u*x%v for x in a)])==goal
 print('Independent unordered-sum controls, sharp arity examples and both cyclic cut checks passed.')
if __name__=='__main__':
 main()
 independent_checks()

from itertools import combinations
from math import comb
def valid(a):
 return len({abs(x-y) for x,y in combinations(a,2)})==comb(len(a),2)
def benchmark(a):
 V=tuple(x for x in range(-10,42) if x not in a and valid(a+(x,)))
 E=[]
 for r in range(2,5):
  for t in combinations(V,r):
   if not valid(a+t) and not any(e.issubset(t) for e in E):E.append(frozenset(t))
 def alpha(edges):return max(r for r in range(len(V)+1) if any(all(not e.issubset(t) for e in edges) for t in combinations(V,r)))
 match={0:0}
 for e in E:
  bit=sum(1<<V.index(x) for x in e)
  for used,k in tuple(match.items()):
   if not used&bit:match[used|bit]=max(k+1,match.get(used|bit,0))
 return [sum(len(e)==r for e in E) for r in [2,3,4]],alpha([e for e in E if len(e)==2]),alpha(E),len(V)-max(match.values())
for a in [(0,2,7,18,22,31),(0,2,15,20,24,31)]:print('minimal obstructions by size, pair upper bound, exact, matching upper bound:',benchmark(a))
