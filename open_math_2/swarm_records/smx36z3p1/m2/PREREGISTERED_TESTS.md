# m2 preregistered tests — frozen before execution

No result below is a prize or asymptotic claim.

## T1 — pairwise multiplicative-miss closure (B148)

**Object.** For each of the eight existing rank-pair events $(i,j)$, gap key $h$, and unordered distance pair $1\le d\le e\le75$, define
$$Q_{(i,j),h,\{d,e\}}(A)=\mathbf1_{A_j-A_i=h}(N_d(A)N_e(A)-1).$$
Use nonnegative prices on these rows. A live atom with a strictly positive score in a row nonnegative on its whole current bucket is deleted. Start with the saved 15,116-atom residue of the 358-step pooled certificate, then saturate all 2,850 distance pairs per event. The positive control is the 15-mark diameter-151 Sidon ruler in the report.

**Why valid before running.** On a Sidon ruler $N_d,N_e\in\{0,1\}$, so every row is nonpositive. Also $N_dN_e-1=(N_d-1)+(N_e-1)+(N_d-1)(N_e-1)$; for nonnegative integers, the last product is nonnegative. Hence this is an actual strengthened certificate family, not a re-encoding.

**KILL CONDITION.** The idea is dead for the pooled finite purpose if exhaustive saturation deletes **zero** atoms from the 15,116-atom residue. A violation $N_dN_e-1>0$ on the positive Sidon control kills the implementation immediately and invalidates the run. Deleting one or more residue atoms only passes this finite first test; it does **not** escape the local/asymptotic fence.

## T2 — ordered-cycle closure against the S9 allocation (B159)

**Object.** For each ordered mark pair $i<j$ and distance $\delta$, let $z_{ij,\delta}\in\{0,1\}$ with $\sum_\delta z_{ij,\delta}=1$. Keep the old channel quotas and add, for every $i<j<k$,
$$\sum_\delta\delta z_{ij,\delta}+\sum_\delta\delta z_{jk,\delta}-\sum_\delta\delta z_{ik,\delta}=0.$$
These are the triangle generators of the path-loop closure law. They are linear exact-integer constraints in the pair-resolved S9 assignment, not per-mark relabeling.

**Smallest exact test.** Take five marks, one label class, $H-1=10$, and the S9 allocation that puts one majority--majority pair at every $\delta=1,\dots,10$. Add the triangle equations and normalize endpoints to $0$ and $D$. Enumerate all 5-subsets of $[0,10]$ containing $0,10$ and test whether any realizes all ten differences exactly once (a perfect 5-mark Golomb ruler).

**KILL CONDITION.** If such a ruler exists, this instance does not kill the S9 adversary and the proposed smallest crack is closed; find a larger instance before making any claim. If none exists, the test proves only that cycle closure kills this smallest exact allocation. It does not prove an asymptotic gain. Independently check that the same allocation satisfies the old unconstrained-per-pair uniqueness/quota bookkeeping, so the new constraint is doing the work.

## T3 — single-return repair of discarded separate-fiber rows (B105) — frozen before execution

Take every distinct accepted band row $r=\sum_{d\in B}R_d$ in the packaged separate-fiber dyadic reverse certificates. Evaluate it on the same event/key bucket in the saved 15,116-atom pooled linear residue. Retain only **defect rows** with at least one negative pooled score (so pooling really discarded a return). For each defect row, test all $2{,}850$ one-return corrections
$$r+Q_{d,e},\qquad Q_{d,e}=-R_dR_e,\quad 1\le d\le e\le75.$$
Both $r$ and $Q_{d,e}$ are nonpositive on every genuine Sidon ruler, so their sum is sound. Accept exactly when the combined score is nonnegative on the complete live bucket and positive on at least one atom. No fiber label occurs in the combined row.

**KILL CONDITION.** If no defect row among all packaged separate-fiber reverse traces admits a single-return correction that deletes a residual atom, this **single-return B105 family** is dead on the pooled residue. This does not kill multi-return LPs or m5's unseeded mixed-slack family. Any positive score on a genuine Sidon control invalidates the implementation immediately.

## T4 — B110/B114 higher-contact response on a frozen certificate — frozen before execution

Reuse the exact prices and bucket order of the 14 checkpointed square-miss rows, without a solver and without changing any weight. At response order $r\in\{3,4,5,6\}$, replace every feature $N_d^2-1$ by
$$Q_d^{(r)}=N_d^r-1.$$
Every row remains universally nonpositive on genuine Sidon rulers. For integer $N\ge0$, $N^{r+1}-1\ge N^r-1$, so each original row remains nonnegative on its original complete bucket and each successive exponent deletes a superset within that schedule.

**KILL CONDITION.** If all four response orders produce exactly the square-order total of 3,936 deletions (no additional atom at any order), higher contact is dead **for these 14 frozen price vectors**. A Sidon control score above zero kills the implementation. Any strict increase passes only this finite higher-contact test and does not overcome the local/asymptotic fence.
