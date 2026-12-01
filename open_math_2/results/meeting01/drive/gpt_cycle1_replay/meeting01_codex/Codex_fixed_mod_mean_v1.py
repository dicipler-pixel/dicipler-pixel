# SCRIPT: Codex_fixed_mod_mean_v1
# Kill a proposed finite-modulus escape if glued residue classes can realize the constant-gap means.
from random import Random
rng = Random(30)
def residue_cost(n, s, q):
    return (s or q)*n + q*n*(n-1)//2
def test_colors(q,k,colors,gm):
    Dmod=(k-1)*gm%q
    assert (colors[-1]-colors[0])%q==Dmod
    counts=[[0]*k for _ in range(q)]
    for j in range(k):
        for i in range(j):
            counts[(colors[j]-colors[i])%q][j-i]+=1
    G=1
    for s, byrank in enumerate(counts):
        n=R=0
        for rank in range(1,k):
            n+=byrank[rank];R+=rank*byrank[rank]
            if R:G=max(G,(residue_cost(n,s,q)+R-1)//R)
        n=R=0
        for rank in range(k-1,0,-1):
            n+=byrank[rank];R+=(k-1-rank)*byrank[rank]
            target=residue_cost(n,(Dmod+1-s)%q,q)-n
            if R:G=max(G,(target+R-1)//R)
            else:assert target<=0
    return G+(gm-G)%q

def direct(q,k,colors,G):
    D=(k-1)*G
    classes=[[] for _ in range(q)]
    for i in range(k):
        for j in range(i+1,k):
            classes[(colors[j]-colors[i])%q].append((j-i)*G)
    for s,means in enumerate(classes):
        assert len(means) <= len(range(s or q,D+1,q))
        for means1,s1 in [(means,s),([D+1-x for x in means],(D+1-s)%q)]:
            total=0
            for n,w in enumerate(sorted(means1),1):
                total+=w
                assert total>=residue_cost(n,s1,q)
    assert (colors[-1]-colors[0]-D)%q==0

for k in [16,32,64,128,256]:
    for q in [2,3,4,6]:
        best=None
        for trial in range(16):
            gm=trial%q
            colors=[0]+[rng.randrange(q) for _ in range(k-2)]+[(k-1)*gm%q]
            G=test_colors(q,k,colors,gm)
            if best is None or G<best[0]: best=(G,colors)
        G,colors=best
        direct(q,k,colors,G)
        D=(k-1)*G
        print(k,q,G,D,k*k-D,''.join(map(str,colors)))
