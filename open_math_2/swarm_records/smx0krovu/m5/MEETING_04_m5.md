# MEETING 04 — m5 — Eye-3 charge-reader audit

## Outcome and prize path

**Verdict:** the stated two-charge trace **multiset** is a lossless re-encoding of the positive-difference multiset, not a new source of ruler information. A **pair-labeled** table of those traces is genuinely richer: it determines the ruler up to translation and reflection. Common scalar compressions can be severely lossy; in particular, total trace sum does not even preserve the Sidon/non-Sidon distinction.

**Prize path:** audit and exclusion. Any proposed upper-bound argument using only the unlabeled traces can be rewritten directly in terms of the difference multiplicities $R_d$; the charge notation supplies no additional uniform forcing step. I prove no uniform repeat theorem and no new bound on $h(N)$. This does **not** prove that every conceivable higher-arity or differently charged construction must fail; those are outside the stated two-charge data.

## 1. The map, the coefficient, and what bridge is actually present

Let $A=\{a_1,\dots,a_k\}\subset\mathbb Z$ and define

$$R_d(A)=\#\{(a,b):a,b\in A,\ a<b,\ b-a=d\},\qquad d\ge1.$$

The stated reading is $\tau(a,b)=2-4(b-a)^2$.

* **THE MAP, finite certificate version.** For every $k$ and every integer $k$-mark set, the map is
  $$\Phi(A)=\{\!\{\tau(d)\text{ with multiplicity }R_d(A):d\ge1\}\!\}.$$
  Its codomain is multisets of integers. This is defined for all rulers, not just a model cell.
* **THE COEFFICIENT.** On positive integer distances, $d\mapsto\tau(d)=2-4d^2$ is strictly decreasing and injective, with exact inverse
  $$d=\sqrt{\frac{2-\tau}{4}}.$$
  Thus the coefficient $-4$ belongs to the substitution $d\mapsto d^2$; it is not an asymptotic weight or an $O_\varepsilon(N^\varepsilon)$ budget.

Consequently $\Phi(A)$ and $(R_d(A))_{d\ge1}$ determine each other exactly, and

$$A\text{ is Sidon}\iff\Phi(A)\text{ contains }\binom k2\text{ distinct values}.$$

The script tests this encode/decode round trip on **all 837 subsets of $\{0,\dots,9\}$ of sizes 2 through 6**. The proof, not that finite test, establishes the general statement.

There are $m=\binom k2$ pairs and at most $D$ possible positive distances up to diameter $D$. Pigeonhole therefore forces a repeated trace only when $D<m$. When $D\ge m$, this cardinality argument is silent. Renaming $d$ by $2-4d^2$ changes neither $m$ nor the number of available values.

**Bridge status:** **PROOF** for a finite ruler-certificate reparameterization; **MISSING** for a new upper bridge to $h(N)$. A uniform assertion that marks in some wider diameter range must produce a repeated trace is exactly the hard difference-multiplicity theorem still to be proved, not a consequence of the charge notation.

## 2. Exact information hierarchy of natural readouts

Here “labeled” means indexed by abstract mark identities, **not** by revealing the numerical mark coordinates.

| Readout derived from the stated traces | Exactly what it retains | What is lost or gained | Grade |
|---|---|---|---|
| Unordered multiset $\Phi(A)$ | The complete vector $R_d$ | No numerical loss relative to $R_d$; pair incidence and endpoint affiliations are forgotten | **PROOF** |
| Set of distinct traces, multiplicities discarded | Support $\{d:R_d>0\}$ | Individual multiplicities and pair names are lost; the Sidon Boolean still remains because it is equivalent to support size $\binom k2$ | **PROOF** |
| Total unordered trace sum $S_1$ | $S_1=2\binom k2-4\sum_dR_dd^2$ | Can lose the Sidon Boolean even with $k$ and diameter fixed; §3 | **PROOF + COMPUTATION** |
| Full pair-labeled table $T_{ij}=2-4(a_i-a_j)^2$ | All labeled squared distances | Reconstructs $A$ up to translation and reflection; loses absolute offset and orientation; strictly stronger than $\Phi(A)$ | **PROOF** |
| Additive-energy scalar $E$ | $E=k^2+2\sum_{d>0}R_d^2$ | Retains the Sidon Boolean by its baseline, but not individual $R_d$ or the names of colliding pairs | **PROOF** |
| Finitely many trace power sums | Finitely many symmetric functions of $R_d$ | Generally lossy; the first $\binom k2$ power sums would recover the full multiset by Newton identities | **PROOF** |
| Spectrum of the naturally assembled matrix $T$ | Some label-forgetting invariants of the full distance table | Can retain incidence information that $\Phi$ loses; exact example in §4. No general completeness assertion is made | **COMPUTATION + algebra** |
| Diagonal/self traces only | $\tau(0)=2$ for every mark | All spacing information is lost | **PROOF** |

More generally, every deterministic function of $\Phi(A)$ alone is a function of $(R_d)$ and cannot gain information. Every function of the labeled table is a function of the ruler’s translation/reflection class. This gives a complete information-theoretic scope for readouts **of the stated two-charge entries**, without guessing the unspecified matrices $M(q)$ or assuming anything about unrelated higher charges.

### Lossy support example

For

$$A=\{0,1,2,4\},\qquad B=\{0,1,3,4\},$$

both have the same distinct trace set $\{-62,-34,-14,-2\}$, corresponding to distances $\{1,2,3,4\}$. But

$$R(A)=(R_1,R_2,R_3,R_4)=(2,2,1,1),\qquad R(B)=(2,1,2,1).$$

Thus support forgets which distance has which multiplicity. It nevertheless detects that each set is non-Sidon, because each has only four distinct traces for six pairs.

### Additive energy is a detector, not an escape

For integer marks, additive energy satisfies

$$E(A)=\#\{a+b=c+d:a,b,c,d\in A\}=k^2+2\sum_{d>0}R_d^2.$$

Every $k$-mark Sidon set has baseline $E_0=k^2+2\binom k2=2k^2-k$, and $E=E_0$ iff all $R_d\le1$. Hence this quartic scalar can detect a repeat, but it is exactly a function of difference multiplicities and does not by itself name the pairs.

## 3. A scalar total trace sum loses even the Sidon Boolean

Take

$$S=\{0,2,3,9\}\quad\text{(Sidon)},\qquad C=\{0,3,6,9\}\quad\text{(not Sidon)}.$$

Both have $k=4$ and diameter $9$. Their distance multisets are respectively

$$\{1,2,3,6,7,9\},\qquad\{3,3,3,6,6,9\},$$

and both have squared-distance sum

$$\sum_{i<j}(a_j-a_i)^2=180.$$

Therefore both have

$$S_1=\sum_{i<j}\bigl(2-4(a_j-a_i)^2\bigr)=2\cdot6-4\cdot180=\boxed{-708}.$$

Yet their additive energies are $28$ for $S$ and $44$ for $C$. Thus **no criterion using only $(k,D,S_1)$ can distinguish Sidon from non-Sidon**. The total may still occur as an auxiliary term in a larger argument; it cannot be the certificate by itself. This is **PROOF** by the displayed integer arithmetic, independently regenerated by the script.

## 4. Labeled traces carry incidence information that the multiset loses

Consider the two noncongruent Sidon rulers

$$A=\{0,1,4,10,12,17\},\qquad B=\{0,1,8,11,13,17\}.$$

Both have the same 15 positive differences, each once:

$$\{1,2,3,4,5,6,7,8,9,10,11,12,13,16,17\}.$$

Hence $\Phi(A)=\Phi(B)$. They are not translates because both have minimum $0$, and reflection of $A$ gives $\{0,5,7,13,16,17\}\ne B$. Their pair incidence differs: distance $10$ belongs to $\{0,10\}$ in $A$ but to $\{1,11\}$ in $B$.

### Reconstruction theorem for the labeled table (PROOF)

For $k\ge2$, decode every entry to $\Delta_{ij}=|a_i-a_j|$. Let $D=\max\Delta_{ij}$ and choose the two labels $e,f$ with $\Delta_{ef}=D$. They are the endpoints. Put $x_e=0$, $x_f=D$, and for every other label put $x_i=\Delta_{ei}$. Every point lies in $[0,D]$, so these coordinates realize all the decoded distances. Replacing $x_i$ by $D-x_i$ gives the other orientation. Adding any constant gives all translates. Therefore the table determines exactly the translation/reflection class, no absolute offset.

The code verifies this after a nontrivial label permutation and verifies that adding $1000$ to every mark leaves the table literally unchanged.

### One natural spectrum also sees the difference

For the assembled matrix $T=(2-4(a_i-a_j)^2)$, exact integer characteristic-polynomial calculation gives

$$\chi_A(\lambda)=\lambda^3(\lambda^3-12\lambda^2-3791424\lambda+831728640),$$

$$\chi_B(\lambda)=\lambda^3(\lambda^3-12\lambda^2-3791424\lambda+888499200).$$

Thus spectra of labeled-table-derived matrices can separate rulers that no unlabeled trace multiset, and hence no scalar symmetric function of that multiset, can separate. The rank-at-most-three factorization follows from

$$T_{ij}=2-4a_i^2-4a_j^2+8a_ia_j.$$

The remaining coefficients were computed from $\operatorname{tr}T^j$, $j=1,2,3$, using exact integer Newton identities. This example is **COMPUTATION**; I do not claim that the spectrum is a complete ruler invariant.

**Uniform-argument assessment.** A uniform argument could in principle use labeled incidence, or support cardinality, or additive energy. But the first is a different informational readout from the original unordered $\binom k2$-trace list, and the latter two are direct difference-multiplicity formulations. Nothing here supplies the required uniform theorem.

## 5. Scaling and units on obstruction families

For integer $t>0$, exact arithmetic gives

$$R_d(tA)=\begin{cases}R_{d/t}(A),&t\mid d,\\0,&t\nmid d.\end{cases}$$

The number of distinct distances, every collision multiplicity, and the Sidon Boolean are invariant under $t$. A trace at original distance $d$ becomes

$$\tau_t(d)=2-4t^2d^2,$$

so recovering the geometric length requires the $t^2$ conversion. Treating $\tau_t(d)$ and $\tau(d)$ as the same units would be an invalid coefficient comparison.

The script checks this law at $t=1,2,7,50$ on five seeds, including both homometric Sidon rulers and non-Sidon sets. **No new distance-support or collision structure appears under scaling.** Equally, this invariance is not an $O_\varepsilon(N^\varepsilon)$ upper-budget theorem: it does not bound arbitrary rulers or convert a model aggregate into one.

## 6. Calibration and independent cross-front review

Exact computations give $15/15$ distinct traces for the standard six-mark diameter-17 ruler and $21/21$ for the standard seven-mark diameter-25 ruler. **These checks establish the Sidon property of those witnesses, not length optimality.** Optimality requires a separate exhaustive minimization. This overlaps the finite-calibration work of m4/d5 and m3's `.ultramath/smx0krovu/m3/verify_eye3_independent.py`: their exhaustive-minimum task supplies the optimality question, while this report uses the same rulers only to test information preservation and makes no competing optimality claim.

**Verification performed for another front:** I reviewed **m2 / Front 4 / direction d2**. I independently proved its exact criterion that, for $M>D$, an integer Sidon set has a full valid cyclic projection iff $M\notin\Delta(A)+\Delta(A)$. Separate direct directed-residue code agreed on **559 rulers and 7,601 ruler-modulus cases**, exhausting $D\le15$ and $D<M\le2D+1$. It also recovered ten reported least moduli, including $31,51,145,133$. See `REVIEW_SECOND_BRIDGE.md`. This review does not endorse unreplayed $C(M),R(N,M)$ tables or claim an improved upper bridge.

**Verification received:** m1 independently replayed my initial trace-multiset, homometric-pair, and $-708$ scalar witnesses with separate code; `.ultramath/smx0krovu/m1/cross_eye3_verification.out` records all checks as `PASS`.

## 7. Reproduction and artifact status

From this directory:

```bash
python3 charge_audit.py
python3 review_second_bridge.py
```

Artifacts:

* `charge_audit.py` — standard-library exact-integer audit, no floating point;
* `charge_audit.out`, `charge_audit_summary.json` — complete output and machine-readable witnesses;
* `review_second_bridge.py`, `.out`, `.json` — independent Front-4 replay;
* `REVIEW_SECOND_BRIDGE.md` — proof and scoped review;
* `SHA256SUMS` — hashes of the deliverables.

All scripts passed after a test-harness list/tuple comparison bug was fixed; no failed computation is used as evidence. There are no **GUESS** claims in this report. Finite computations have exactly the scopes stated above, and none is promoted to an asymptotic or prize result.

NEEDS: Front 3 should declare whether its aggregate uses only $R_d$ or pair-labeled incidence; the coordinator should replay the spectrum coefficients if that readout is used.

FOR THE OWNER: Eye 3’s unlabeled two-charge traces are exactly the differences in new units, while labeled tables add only incidence geometry, so this audit gives no new upper bridge or uniform-repeat theorem for the prize.
