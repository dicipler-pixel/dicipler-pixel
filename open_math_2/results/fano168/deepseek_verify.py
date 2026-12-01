import itertools, math
n=7; pts=list(range(n))
tri=[tuple(sorted(t)) for t in itertools.combinations(pts,3)]
pairs=[tuple(sorted(p)) for p in itertools.combinations(pts,2)]
tp={t:[(t[i],t[j]) for i in range(3) for j in range(i+1,3)] for t in tri}
res=[]
def rec(cov,ch):
    if len(ch)==7:
        if len(cov)==21: res.append(tuple(ch))
        return
    tgt=next((p for p in pairs if p not in cov), None)
    if tgt is None: return
    for t in tri:
        if tgt[0] in t and tgt[1] in t:
            ps=tp[t]
            if all(q not in cov for q in ps): rec(cov|set(ps), ch+[t])
rec(set(),[])
print("count =", len(res))
auts=[]
for S in res:
    Ss=set(S); c=0
    for perm in itertools.permutations(pts):
        if set(tuple(sorted((perm[a],perm[b],perm[c2]))) for (a,b,c2) in S)==Ss: c+=1
    auts.append(c)
print("aut multiset =", sorted(set(auts)), "all 168:", all(a==168 for a in auts))
print("30*168 =", 30*168, " 7! =", math.factorial(7))
def inv(perm):
    c=0
    for S in res:
        if set(tuple(sorted((perm[a],perm[b],perm[c2]))) for (a,b,c2) in S)==set(S): c+=1
    return c
cyc=(1,2,3,4,5,6,0)          # 0->1->2->...->6->0
trans=(1,0,2,3,4,5,6)        # transposition (0 1)
three=(1,2,0,3,4,5,6)        # 3-cycle (0 1 2)
print("fixed by 7-cycle =", inv(cyc), " => |X| mod 7 =", inv(cyc)%7 if True else None, "; 30 mod 7 =", 30%7)
print("fixed by transposition =", inv(trans))
print("fixed by 3-cycle =", inv(three))
print("fixed by identity =", inv(tuple(range(7))))
print("STS containing triple (0,1,2) =", sum(1 for S in res if (0,1,2) in S))
print("5 * that =", 5*sum(1 for S in res if (0,1,2) in S))
