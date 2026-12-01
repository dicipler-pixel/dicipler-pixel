# The doubled class at 319 cannot be split by changing 1--3 marks

## 1. Conventions and the actual defect

For a 16-element set $A\subset\mathbb Z_{319}$, use the directed-difference
predicate

$$r_A(d)=\#\{(a,b)\in A^2\setminus\Delta:a-b=d\},\qquad
 \text{Sidon}(A)\iff r_A(d)\le1\quad(d\ne0).$$

For the supplied $S$, exact enumeration gives

$$r_S(54)=r_S(265)=2,$$

with

$$54=(0-265)=(54-0),\qquad
265=(0-54)=(265-0).$$

There are 236 further nonzero residues of multiplicity 1 and 80 of
multiplicity 0. Thus there really are 240 directed pairs and 238 occupied
nonzero classes. The phrase "one doubled class" refers to the **undirected
circular distance** 54: it occurs for $\{0,54\}$ and $\{0,265\}$. Its two
orientations account for the two doubled directed residues.

As a consistency check, the additive energy is

$$E(S)=\sum_{d\in\mathbb Z_{319}}r_S(d)^2
=16^2+2\cdot2^2+236=500,$$

whereas a 16-mark cyclic Sidon set would have
$E=16^2+240=496$.

## 2. Complete proof for every 1-, 2- and 3-mark change

This is a finite completeness argument, not a heuristic search.

Suppose $T$ is obtained from $S$ by changing exactly $r$ marks, where
$1\le r\le3$, and $|T|=16$. Put

$$R=S\setminus T,\qquad K=S\cap T=S\setminus R,\qquad A=T\setminus S.$$

Then $T=K\cup A$, and because the two sets both have 16 elements,

$$|R|=|A|=r,\qquad A\cap S=\varnothing.$$

If $T$ is Sidon, every subset of $T$ is Sidon. Consequently:

1. the untouched core $K$ is Sidon;
2. for **every** $a\in A$, the set $K\cup\{a\}$ is Sidon.

So, for each Sidon core $K$, define the exact extension set

$$\mathcal E(K)=\{a\in\mathbb Z_{319}\setminus S:K\cup\{a\}\text{ is Sidon}\}.$$

A necessary condition for an exact-$r$ repair is
$|\mathcal E(K)|\ge r$. This is stronger than merely testing one proposed
replacement at a time.

The certificate exhausts all $\binom{16}{r}$ choices of $R$ for
$r=1,2,3$, rejects every non-Sidon core, and computes $\mathcal E(K)$ by a
full directed-difference test for every one of the 319 residues. The complete
results are:

| changed marks $r$ | all cores | Sidon cores | number of cores by $|\mathcal E(K)|$ | maximum $|\mathcal E(K)|$ |
|---:|---:|---:|:---|---:|
| 1 | 16 | 3 | $0:3$ | 0 |
| 2 | 120 | 42 | $0:41,\ 1:1$ | 1 |
| 3 | 560 | 274 | $0:215,\ 1:56,\ 2:3$ | 2 |

(The notation $0:215$ means 215 cores have no valid outside-$S$
extension.) In every row the maximum is strictly less than $r$. Therefore
none of these cores can accept the required $r$ genuinely new marks, and

$$\boxed{\text{no }T\subset\mathbb Z_{319}\text{ with }|T|=16,
\ |S\cap T|\ge13,\text{ is directed-difference Sidon}.}$$

This covers exact 1-, 2-, and 3-mark changes together. Reinserting a removed
original value is not omitted: such a description is just a smaller exact
change and has its original value outside the final $A$.

The few largest extension lists provide a useful spot check:

* $r=2$: only $R=\{54,149\}$ has a candidate, namely $40$;
* $r=3$: the only cores with two candidates are
  $R=\{54,149,193\}$, candidates $\{40,184\}$;
  $R=\{14,54,317\}$, candidates $\{145,191\}$; and
  $R=\{54,149,240\}$, candidates $\{40,217\}$.

Even these have fewer than the required three candidates. All other lists
are recorded in `cpp_certificate.txt` (319 lines, one per Sidon core).

### Independent checks run

* `repair_certificate.py` uses exact Python integer arithmetic and incremental
  old-difference/star-difference tests.
* `verify_repair.cpp` independently recomputes the whole directed-difference
  multiset for every tested set. Its 319 certificate lines are byte-for-byte
  identical to the Python lines (`certificate.diff` is empty). Both report
  candidate totals $0,1,62$ and pass.
* `RepairCertificate.lean` exhausts all 65,536 index masks and proves
  `core_certificate_1`, `core_certificate_2`, and
  `core_certificate_3` by `native_decide`, with no `sorry`. Lean 4 accepted
  the file and independently printed core/colliding-core counts
  `[(3,13),(42,78),(274,286)]`.
* Direction d1's broader retained-base enumerator and CP-SAT model also found
  no completion. Direction d8 independently reproduced the same core and
  extension histograms. My shorter table agrees with both audits.

Reproduction commands:

```bash
python3 repair_certificate.py
g++ -O3 -std=c++17 -Wall -Wextra -pedantic verify_repair.cpp -o verify_repair
./verify_repair > cpp_certificate.txt 2> cpp_summary.txt
diff -u cpp_certificate.txt py_certificate.txt
lean RepairCertificate.lean
```

The scope is exact: this proves rigidity **within Hamming distance 3 of the
supplied set**. It does not prove that an arbitrary 16-mark Sidon subset of
$\mathbb Z_{319}$ cannot exist.

## 3. What the Face Lab sees in the genuinely cyclic model

Sort $S$ cyclically as

$$0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317.$$

The **16** cyclic gaps are

$$g=(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7,2),
\qquad \sum_i g_i=319.$$

Thus the fixed-sum tangent space has dimension 15, not 14: on a circle there
are 16 gaps, not 15. Let $P=I-\frac1{16}J$ project onto $1^\perp$.

For an arc $I$, let $w_I$ be its gap-indicator vector. Its length is
$w_I\cdot g$. Each unordered mark pair has two arcs; its circular distance is
the minimum of those two sums. Consequently, collision walls are locally
hyperplanes $w\cdot g=0$ after differences of appropriate signed arc vectors,
and their fixed-sum distance is

$$\frac{|w\cdot g|}{\|Pw\|}.$$

Globally the `min` makes the geometry piecewise linear; a single linear
interval-ruler polytope must not be applied without these wrap branches.

The active wall is

$$g_0+g_1=g_{13}+g_{14}+g_{15}=54,$$

namely $14+40=45+7+2$. It has distance zero and is precisely the doubled
undirected class.

There is no continuous trapping theorem. Write

$$w=e_0+e_1-e_{13}-e_{14}-e_{15},$$

and let components of $v=16Pw$ be $17,17$ at positions $0,1$, $-15,-15,-15$
at positions $13,14,15$, and $1$ elsewhere. Then

$$\sum_i v_i=0,\qquad w\cdot v=79,\qquad \|v\|^2=1264.$$

For $\delta g=(\varepsilon/16)v$ and sufficiently small $\varepsilon>0$,
all gaps remain positive, the total remains 319, and

$$w\cdot(g+\delta g)=\frac{79}{16}\varepsilon>0.$$

All finitely many other walls start at positive distance, so sufficiently
small motions cannot hit them either. Reversing $\varepsilon$ gives the other
side. Hence a real direction off every collision wall exists. This does not
assert that the distance to every inactive wall strictly increases: that
stronger "all walls" test is not the local escape criterion, since an inactive
wall can be approached without being hit. The continuous escape changes all
16 real gaps and does not contradict the exact discrete 1--3-mark rigidity
proved above.

## 4. What Eye 3 sees

The translation-/reflection-compatible cyclic version must use circular
distance. For unordered marks put

$$d(a,b)=\min((a-b)\bmod319,(b-a)\bmod319),\qquad
 t(a,b)=2-4d(a,b)^2.$$

Since $1\le d\le159$ and $2-4d^2$ is strictly injective there, a 16-mark set
is cyclic Sidon iff its 120 two-mark traces are distinct.

For $S$, Eye 3 therefore sees exactly one repeated trace:

$$t(0,54)=t(0,265)=2-4\cdot54^2=\boxed{-11662}.$$

There are 119 distinct trace values among 120 unordered pairs. A true Sidon
set would have 120. Using raw representative differences instead is not a
valid cyclic reader: it would assign $-11662$ to $\{0,54\}$ but
$2-4\cdot265^2=-280898$ to $\{0,265\}$, missing the wrap collision and
breaking translation invariance.

Finally, no two-charge assignment that remains a translation-invariant
function of directed difference can "separate" these collisions. If its trace
is $f(a-b)$, then both directed pairs $(0,265)$ and $(54,0)$ necessarily have
value $f(54)$; similarly their reverses both have value $f(265)$. Making the
two traces different requires context-dependent or non-translation-invariant
charges, which destroys the stated equivalence between repeated traces and
Sidon collisions. Eye 3 is a faithful detector here, not a device that can
distinguish two pairs having exactly the same intrinsic difference.

## 5. Other moduli

No positive 319 repair exists to transport under the requested 1--3-mark
operation, so Step 4 is not triggered. This report makes no claim about the
existence or nonexistence of unrestricted 16-mark witnesses at
308--316 or 319.