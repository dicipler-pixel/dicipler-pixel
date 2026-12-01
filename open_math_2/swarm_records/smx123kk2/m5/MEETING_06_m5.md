# MEETING 06 — m5: exact deletion envelope and the half-retention theorem

## Result, scope, and prize path

Let $h(N)$ be the maximum number of marks in an ordinary integer Golomb ruler in $[0,N-1]$, and let $M\ge N$. Write $\beta_M(A)$ for the largest fully valid retained subset of a ruler $A$, so $\rho_M(A)=|A|-\beta_M(A)$.

**Main new result (PROOF).**
$$\boxed{\beta_M(A)\ge \left\lceil |A|/2\right\rceil,\qquad
R(N,M)\le \left\lfloor h(N)/2\right\rfloor\quad(M\ge N).}$$
The construction is a split at half the ruler's own diameter, not a probabilistic estimate. The bound is uniform throughout the modulus window and is attained at several accepted exact cells. In the full accepted $R(N)$ table for $7\le N\le85$, every one of the 79 values is either $\lfloor h/2\rfloor$ or exactly one below it: **26 are tight and 53 have slack one** (COMPUTATION on the accepted prior table, not a new ruler census).

**Prize path.** This is a uniform upper bound on the deletion term whose $O_\varepsilon(N^\varepsilon)$ behavior is equivalent to the prize route. It does **not** supply that sublinear bound: its scale is linear in $h(N)$. Conversely, observed saturation in finitely many cells is not an asymptotic lower bound or a blocking theorem. Thus this report does not decide whether $\min_M(C+R)/\sqrt N\to1$ or remains bounded away from $1$.

A second exact reduction identifies what a stronger lower-gap argument would have to quantify. Define
$$S(N,M)=\max\{|B|:B\subseteq[0,N-1],\ B\text{ is fully valid modulo }M\}.$$
Then (PROOF)
$$\boxed{\max\{0,h(N)-S(N,M),b_{h(N)}(M)\}\le R(N,M)
\le \left\lfloor h(N)/2\right\rfloor,}$$
where $b_k(M)$ is the explicit wrap-counting bound in Section 4. In particular,
$$\boxed{C(M)+R(N,M)\ge h(N)+C(M)-S(N,M)\ge h(N).}$$
When a maximum cyclic-Sidon set has a sufficiently short arc, $S=C$ and the cardinality part of the gap is exactly zero; only the labelled incidence problem remains. No upper bound on $T(N)$ follows from that observation.

## 1. Half-retention: complete proof

Normalize $\min A=0$ and put $D=\max A$. Then $D\le N-1<M$. Split $A$ at $\lfloor D/2\rfloor$:
$$A_0=A\cap[0,\lfloor D/2\rfloor],\qquad
A_1=A\cap[\lfloor D/2\rfloor+1,D].$$
Both diameters are at most $\lfloor D/2\rfloor$, and
$$2\lfloor D/2\rfloor\le D<M.$$
Choose the larger part. It has at least $\lceil |A|/2\rceil$ marks.

Any retained part inherits distinct positive integer distances from the Golomb ruler $A$. Its residues are distinct modulo $M$. Within one part, two positive distances $d,e$ cannot collide in opposite directions, since $d+e\le2\lfloor D/2\rfloor<M$. A single pair cannot be self-inverse either, since $2d<M$. Equal positive directed differences would already repeat an integer distance. Therefore the larger part is fully valid modulo $M$.

Consequently $\rho_M(A)\le |A|-\lceil |A|/2\rceil=\lfloor |A|/2\rfloor$. Since $|A|\le h(N)$, taking the maximum over rulers proves the boxed global cap. This improves the earlier general upper bound $R\le h-\frac34\sqrt h+1$ for $h\ge3$, and also improves the triple-based $R\le h-3$ in its stated range $h\ge5$ (the separate sharper $h=4$ bound is not superseded).

The same proof gives a usable deletion witness: discard the smaller half. No hitting-set solver is required for the upper bound itself.

**Named independent replay (m1/d4/f10).** m1 independently re-derived this argument and used separate code to test both halves on 75 staged Singer cuts and the four $N=14,24$ separation rulers. All 79 pairs of halves were fully valid by raw directed differences, and every larger half had at least $\lceil k/2\rceil$ marks. This confirms the construction and global-cap proof. Their review expressly does not replay the accepted $R=\lfloor h/2\rfloor$ control equalities.

## 2. Sharp zero boundary and explicit interior witnesses (PROOF)

For $N\ge4$,
$$\boxed{R(N,M)\ge1\quad(N\le M\le2N-2),\qquad R(N,M)=0\quad(M\ge2N-1).}$$
The lower bound has unusually simple uniform witnesses:

* **Even $M$:** take $A=\{0,M/2\}$. Since $M\le2N-2$, this lies in $[0,N-1]$. Its two directed differences are both $M/2$, a self-collision; deleting either mark leaves a fully valid singleton.
* **Odd $M=2d+1$:** necessarily $d\ge2$ and $M\le2N-3$. Take
  $$A=\{0,d,d+1\}.$$
  Its distances are $1,d,d+1$, all distinct, and $d+(d+1)=M$ is a wrap collision. Deleting $0$ leaves distance $1$, so this ruler's local $\rho_M(A)$ is exactly one.

For $M\ge2N-1$, all positive distances are at most $N-1$, so any two sum to at most $2N-2<M$, and twice any distance is also $<M$. No opposite-direction or self collision is possible; the original Golomb property gives full validity.

At the last two nontrivial moduli the value is exactly one, independently matching Front 1's endpoint theorem:

* $M=2N-2$ permits only the self distance $N-1$; deleting $N-1$, if it occurs, suffices.
* $M=2N-3$ permits only the complementary pair $\{N-2,N-1\}$; deleting $N-1$ destroys the length-$(N-1)$ segment and hence that collision.

So the shorthand “$R=0$ beyond $2N-4$” is false for the full ruler domain $A\subseteq[0,N-1]$: the sharp first zero is $2N-1$. Restricting to diameter at most $N-2$ changes that endpoint convention. The interior lower bound one is of course compatible with $R=O_\varepsilon(N^\varepsilon)$ and does not obstruct the prize by itself.

## 3. The short-arc quantity $S(N,M)$

Since $M\ge N$, a fully valid $B\subseteq[0,N-1]$ is also an ordinary Golomb ruler: a repeated positive integer distance would repeat a directed modular difference. Hence
$$S(N,M)\le\min\{h(N),C(M)\}.$$
If $A^*$ has $h(N)$ marks, every valid subset of $A^*$ has size at most $S$, so $R(N,M)\ge\rho_M(A^*)\ge h(N)-S(N,M)$, as claimed.

There is also an exact arc-averaging bound (PROOF):
$$\left\lceil \frac{C(M)N}{M}\right\rceil\le S(N,M).$$
Take a maximum cyclic-Sidon set $D\subseteq\mathbb Z_M$. Its total incidence over the $M$ arcs of $N$ consecutive residues is $C(M)N$. Some arc therefore contains at least $\lceil C(M)N/M\rceil$ marks. Rotate that arc to $[0,N-1]$; every subset remains cyclic Sidon.

In particular, write $M=N+\delta$. If
$$\delta\le \left\lceil M/C(M)\right\rceil-1,$$
then $C(M)\delta/M<1$, the displayed lower bound is $C(M)$, and
$$\boxed{S(N,M)=C(M).}$$
Equivalently, some maximum cyclic set fits in width $N$ after translation. The largest-gap proof of the same criterion is direct: $C(M)$ circular gaps sum to $M$, so the largest has size at least $\lceil M/C(M)\rceil$; cutting it leaves diameter at most $M-\lceil M/C(M)\rceil\le N-1$.

Thus $C=S$ throughout this short-arc regime, and the general deletion lower bound reduces to $C+R\ge h$. When $C-S\ge1$, it instead proves $C+R\ge h+1$. This exactly separates the cardinality contribution to the gap from the harder position-dependent contribution. It does not show $C+R=h$ or $h+1$; it is only a lower bound.

## 4. An independent wrap-counting lower bound

For completeness, the other term $b_k(M)$ is
$$b_k(M)=\left\lceil
\frac{\left(\binom{k}{2}-\lceil M/2\rceil+1\right)_+}{k-1}
\right\rceil\qquad(k\ge2),\qquad b_0=b_1=0.$$

To prove it, let $A$ have $k$ marks, diameter $D<M$, and $K=\binom{k}{2}$ distinct distances. Let $W_M(A)$ count raw unordered complementary distance pairs, including a self-pair $d=M/2$ once.

For $D<M\le2D+1$, there are $M-D-1$ low distances with complementary partner above $D$ (none if $M=D+1$). The remaining nonself complement orbits number $D-\lfloor M/2\rfloor$. At most one distance can be selected from each nonself orbit without creating a wrap pair, while selecting a self-orbit creates one immediately. Hence a collision-free distance selection has size at most
$$(M-D-1)+(D-\lfloor M/2\rfloor)=\lceil M/2\rceil-1,$$
and therefore
$$W_M(A)\ge K-\lceil M/2\rceil+1.$$
For $M>2D+1$ the right side is nonpositive because $K\le D$. A fixed mark is incident to at most $k-1$ distance segments, and each segment belongs to at most one wrap pair at a fixed $M$. Thus any deletion cover has $\rho(k-1)\ge W_M(A)$, proving $\rho_M(A)\ge b_k(M)$. Choosing an $h(N)$-mark ruler gives $R(N,M)\ge b_{h(N)}(M)$.

This bound is cheap and universal, but deliberately not advertised as strong: the labelled transversal can be much larger than this raw count.

## 5. What the exact and accepted data say

### 5.1 Independent raw-subset audit (COMPUTATION, exact finite scope)

`extremal_audit.py` uses only raw integer subsets and raw directed modular differences, not the hitting-set code being tested. It exhausts every subset for $M\le19$ and every ruler/modulus cell for $2\le N\le10$:

* 1,048,572 modular-validity mask checks;
* 4,954 local Golomb-ruler/modulus deletion checks;
* 9,216 arbitrary distance-set tests of the $W$ bound with $D\le9$;
* 42 explicit pair/triple positivity cells;
* 29 checked short-arc equality cells;
* 14 exact small cells attaining the half cap.

For each mask, dynamic programming computes the maximum valid retained submask directly. It then checks the deletion envelope, the explicit half-split witness, the short-arc bounds, and the zero boundary. Every assertion passed. Small-$N$ values are controls only; Front 1 owns the exact tradeoff curve.

### 5.2 Accepted endpoint table (COMPUTATION on prior exact values)

Using the accepted $R(N)$ table and the certified optimal-ruler length inputs through 12 marks, all $7\le N\le85$ satisfy
$$R(N)\in\left\{\left\lfloor h(N)/2\right\rfloor,
\left\lfloor h(N)/2\right\rfloor-1\right\}.$$
The 26 tight values occur at
$$N=12..17,\quad19,\quad26..34,\quad49..55,\quad78,\quad82,\quad84.$$
The other 53 cells have slack exactly one. In particular the accepted $R=5$, $h=11$ cells $N=78,82,84$ saturate the new cap, as do the earlier cells $N=12,19,26,49$.

This near-cap pattern is not turned into a conjecture here. At the accepted $q=53$ Singer example, the ruler has $k=54$, cap $27$, and $\rho=21$; the slack is six, already showing that “slack at most one” does not transfer to the full family data.

### 5.3 Cross-answer to the exact sliding front

Against Front 1's stable file `r_nm_7_50.csv`, all **1,254** exact $(N,M)$ cells obey the cap with no violation; **123** attain it. This is an arithmetic consistency check on Front 1's table, not an independent replay of its exhaustive census.

## 6. Consequence for the tradeoff

For every fixed $M\ge N$,
$$C(M)+R(N,M)\le C(M)+\lfloor h(N)/2\rfloor.$$
At $M=N$ this is a simple $\frac32\sqrt N$-scale route if $h(N)\sim\sqrt N$; it is weaker than the already known no-wrap endpoint $C(2N-1)+0\sim\sqrt{2N}$. The main theorem therefore should not be represented as an improved leading endpoint constant.

Its real uses are different: it gives a deletion witness and sharp mid-window cap, explains the scale of many accepted endpoint measurements, and identifies where improved arguments must go. Closing the prize gap requires deleting $o(h(N))$, far beyond a linear half cap; blocking that route requires a lower-bound argument stronger than $h-S$ or the raw wrap count. The sharp positivity theorem rules out only a zero-deletion shortcut before $2N-1$.

I make no asymptotic claim that the bound gaps close or cannot close.

## 7. Named cross-review of Front 3

I independently reviewed **m1/d4**; see `CROSS_REVIEW_FRONT3_m1.md` and `results/review_front3_m1.json`. My code uses no m1 imports, collision hypergraph, or MILP. It recomputed exact $C$ values, natural deletion numbers by literal subset exhaustion, arbitrary-relabel targets, and all **16,836** unit-affine maps over 25 small records. There were zero mismatches. At $M=43$, exhausting 47,761 nodes at target seven independently certifies $C(43)=6$ before the six-mark witness.

The proof
$$\widetilde\rho_M(A)=\max(0,|A|-C(M)),\qquad
C(M)+\widetilde R(N,M)=\max(C(M),h(N))$$
is confirmed, and minimizing over a modulus set containing $N$ degenerates to $h(N)$. Position-conditioned deletion is already inside the original minimum; unit-affine maps preserve it. My review does not replay m1's $q=53$ HiGHS table and makes no claim about Dot's absent construction.

## 8. Reproduction and artifact map

Run from `.ultramath/smx123kk2/m5/`:

```bash
python3 extremal_audit.py > results/run.log
python3 half_control_table.py > results/half_control_table.out
python3 front1_half_cap_check.py > results/front1_half_cap_check.out
python3 review_front3_m1.py > results/review_front3_m1.out
sha256sum -c SHA256SUMS
```

The first command uses only the Python standard library and writes exhaustive raw-subset controls. The next two use the named stable accepted/current sibling inputs and record their hashes. The review script reads only m1's staged raw inputs/reference answers; it does not execute m1 code. `results/small_exact.csv`, `audit_summary.json`, `accepted_half_full.{csv,json}`, `front1_half_cap_check.json`, and `review_front3_m1.json` contain the machine-readable evidence. `CROSS_REVIEW_FRONT3_m1.md` is the separate named review report.

The new half-retention and $S$-reduction proofs are self-contained above. **m1/d4/f10 has supplied the named independent half-retention replay described in Section 1**; my reciprocal review of m1 does not substitute for that review. The accepted-table controls and the $S$ reduction remain within their explicitly stated scopes.

NEEDS: A second worker should independently replay the $S(N,M)$ controls and accepted-table arithmetic, and the tradeoff fronts should determine whether sharp estimates of $S(N,M)$ can strengthen the $h+C-S$ lower gap.
FOR THE OWNER: The independently confirmed diameter split proves $R(N,M)\le\lfloor h(N)/2\rfloor$ uniformly and explicit witnesses keep $R\ge1$ until $2N-2$, while many finite measurements saturate the half cap; this sharpens the tradeoff structure but does not prove that the asymptotic bound gaps close or cannot close.
