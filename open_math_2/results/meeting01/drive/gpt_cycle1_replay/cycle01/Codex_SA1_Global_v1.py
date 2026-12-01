# SCRIPT: Codex_SA1_Global_v1
# Reject an optimum unless every smaller integer diameter has an exact dual
# certificate or an explicitly justified global counting exclusion.
from Codex_Actual_SA_v1 import Levels, main
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction

class SparseLevelOne(Levels):
    def setup(self):
        assert self.r==1 and self.globals
        for i in self.ins:
            row={0:-1}
            for a in self.dom:row[self.idx[((i,a),)]]=1
            self.eq.append(tuple(row.items()))

    def nogoods(self,z,exact):
        k,D=self.k,self.D
        insset=set(self.ins);edges=list(combinations(range(k),2))
        support={i:tuple(a for a in self.dom if z[self.idx[((i,a),)]]>(0 if exact else 1e-9)) for i in self.ins}
        def test(f):
            ids=[self.idx[((i,a),)] for i,a in f]
            if sum(z[idx] for idx in ids)<=len(f)-1+(0 if exact else 1e-8):return 0
            if exact:raise AssertionError(f)
            row={j:1 for j in ids};row[0]=1-len(ids);before=len(self.ub);self.add_ub(row);return len(self.ub)-before
        visit=0
        for i,j in zip(self.ins,self.ins[1:]):
            for a,b in product(support[i],support[j]):
                if a>b:visit+=test(((i,a),(j,b)))
        for (i,j),(u,v) in combinations(edges,2):
            if abs((j-i)-(v-u))>1:continue
            scope=tuple(sorted(set((i,j,u,v))&insset))
            for vals in product(*(support[t] for t in scope)):
                pos={0:0,k-1:D,**{a:a+b for a,b in zip(scope,vals)}}
                if pos[j]-pos[i]==pos[v]-pos[u]:visit+=test(tuple(zip(scope,vals)))
        return visit

    def separate_global(self,z):return super().separate_global(z)+self.nogoods(z,False)
    def check_global(self,p):
        super().check_global(p);self.nogoods(p,True)

if __name__=='__main__':
    import Codex_Actual_SA_v1 as driver
    driver.Levels=SparseLevelOne
    main()
