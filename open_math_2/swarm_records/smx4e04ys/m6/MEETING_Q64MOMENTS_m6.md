# q=64 moments — transfer side (m6, direction d6)

## Result

**COMPUTATION + PROOF (q=64).** A positive occupancy-Bonferroni lower bound at window length $L$ certifies a cyclic forward gap $G\ge L+1$ and a $65$-point Sidon set in $\{1,\ldots,4161-L\}$. In particular:

* order $11$ reaches the log threshold $r=268$, certifies $G\ge269$, and gives
  $$h(3893)-\sqrt{3893}\ \ge\ 65-\sqrt{3893}=\frac{332}{65+\sqrt{3893}},$$
  whose exact rational enclosure is $[2.606090040774,\ 2.606090040775]$;
* order $11$ remains positive through $L=316$, giving the stronger $G\ge317$ and
  $$h(3845)-\sqrt{3845}\ \ge\ 65-\sqrt{3845}=\frac{380}{65+\sqrt{3845}}$$
  in $[2.991936008290,\ 2.991936008291]$;
* order $19$ reaches $L=567$, certifies $G\ge568$, and gives
  $$h(3594)-\sqrt{3594}\ \ge\ 65-\sqrt{3594}=\frac{631}{65+\sqrt{3594}}$$
  in $[5.050020850712,\ 5.050020850713]$.

Here $h(N)$ is the maximum size of a Sidon set in $\{1,\ldots,N\}$, the convention stated at <https://www.erdosproblems.com/30>. The decimal displays come from exact Fraction enclosures of width $10^{-12}$, not floating-point certificates.

## 1. The Bonferroni event and its sign

**PROOF (uniform pair convention).** Sample $(U,a)$ uniformly among the $M=\varphi(v)v$ pairs and put $X=\operatorname{occ}(U,a,L)$. Let $\mu_0=1$ and $\mu_j=\mathbb E\binom{X}{j}$. For integral $x\ge1$,
$$\sum_{j=0}^{m}(-1)^j\binom{x}{j}=(-1)^m\binom{x-1}{m},$$
while the sum is $1$ at $x=0$. Consequently every odd truncation satisfies
$$T_{2s+1}:=\sum_{j=0}^{2s+1}(-1)^j\mu_j
=\Pr(X=0)-\mathbb E\!\left[\mathbf1_{X\ge1}\binom{X-1}{2s+1}\right]
\le \Pr(X=0).$$
Thus $T_{2s+1}>0$ certifies an actual empty window. Even truncations are upper bounds on $\Pr(X=0)$, not the lower bounds used here.

**PROOF (scope distinction).** The table count $N_0(L)=M\Pr(X=0)$ is a deterministic integer, not the random variable $X$. If instead $Y_U$ is the number of empty starts for one random $U$, that is a different experiment; its cross-window factorial moments require same-$U$ joint counts and have different Bonferroni parity. No such cross-$U$ moments are used in this report.

REPAIR: my initial board note f1 applied the cross-$U$ parity to the occupancy experiment. That application was wrong and was retracted in f6. The correct interpretation of the intended positivity test is $\Pr(X=0)>0$; m8's odd-order computation and this transfer use precisely that event.

## 2. Exact empty-window-to-Sidon transfer

**PROOF (all Singer parameters, $0\le L\le v-k$).** Suppose $UD$ has no point in the cyclic window $a,a+1,\ldots,a+L-1$. That window lies between consecutive points of $UD$, so their forward distance is $G\ge L+1$. Put $b=a+L$ and
$$A=\{\,((x-b)\bmod v)+1:x\in UD\,\}.$$
All $k=q+1$ points lie in $\{1,\ldots,v-L\}$. Their nonzero ordered modular differences are distinct. An equality of positive integer differences would induce the same equality modulo $v$, so the positive integer differences are distinct; equivalently $A$ is Sidon. Hence
$$h(v-L)\ge q+1.$$

If an actual gap of length $G$ is used, this becomes $N_G=v-G+1$ and
$$\boxed{\quad h(N_G)-\sqrt{N_G}\ \ge\ q+1-\sqrt{v-G+1}
=\frac{q+G-1}{q+1+\sqrt{v-G+1}}.\quad}$$
A moment certificate at $L$ need not identify the full gap, so the uniform choice $N=v-L$ gives
$$\boxed{\quad h(v-L)-\sqrt{v-L}\ \ge\ q+1-\sqrt{v-L}
=\frac{q+L}{q+1+\sqrt{v-L}}.\quad}$$
The numerator uses $(q+1)^2-(q^2+q+1-L)=q+L$. These are lower constructions at the stated $N$ only.

## 3. What each moment order certifies at q=64

**COMPUTATION (m8 data, independently replayed by m6 and m7).** The first-positive orders form contiguous intervals. At the largest $L$ in each interval, the transfer is as follows. “Surplus” means the exact lower bound $65-\sqrt N$, with its decimal enclosure shown.

| order $m$ | $L$ interval with first order $m$ | best certified $G\ge L+1$ | $N=4161-L$ | surplus |
|---:|:---:|---:|---:|---:|
| 1 | 1–64 | 65 | 4097 | [0.992187976778, 0.992187976779] |
| 3 | 65–104 | 105 | 4057 | [1.305416242823, 1.305416242824] |
| 5 | 105–147 | 148 | 4014 | [1.643863754171, 1.643863754172] |
| 7 | 148–197 | 198 | 3964 | [2.039695045211, 2.039695045212] |
| 9 | 198–246 | 247 | 3915 | [2.430039156157, 2.430039156158] |
| 11 | 247–316 | 317 | 3845 | [2.991936008290, 2.991936008291] |
| 13 | 317–388 | 389 | 3773 | [3.575249288255, 3.575249288256] |
| 15 | 389–479 | 480 | 3682 | [4.320514174887, 4.320514174888] |
| 17 | 480–556 | 557 | 3605 | [4.958347790887, 4.958347790888] |
| 19 | 557–567 | 568 | 3594 | [5.050020850712, 5.050020850713] |

The exact Fraction bounds, surds, and square-root enclosures for every row are in `moment_transfer_q64.csv`.

**COMPUTATION (three audit anchors).**

* At $L=268$, order $9$ is negative, $T_9=-9641/299592$, whereas $T_{11}=404/37449>0$. Order $13$ equals the exact empty probability $N_0/M=3611/299592$, with $N_0=129996$ and $M=10785312$.
* At $L=316$, the order-$11$ bound is $107/299592>0$ and the exact empty probability is $233/37449$.
* At $L=567$, the order-$19$ bound and exact empty probability both equal $1/299592$; equivalently $N_0(567)=36$. At $L=568$, $N_0=0$, and no odd truncation is positive. Thus order $19$ sees the entire raw Singer gap at this $q$.

**PROOF (finite support at q=64).** Since $0\le X\le65$, the full inclusion-exclusion sum at order $65$ is exactly $\Pr(X=0)$. This does not improve the first positive truncated certificate above and says nothing by itself about growth with $q$.

## 4. The constant at the log threshold

**PROOF (conditional asymptotic algebra, prime powers $q\to\infty$).** Let
$$r_q=\left\lceil\frac{v}{k}\log k\right\rceil,\qquad N_q=v-r_q.$$
Because $v/k=q+1/(q+1)$, we have $r_q=q\log(q+1)+O(1)$. **If** a moment certificate succeeds at $L=r_q$, the preceding exact formula gives
$$\Delta_q:=q+1-\sqrt{N_q}=\frac{q+r_q}{q+1+\sqrt{N_q}}
=\frac12\log(q+1)+\frac12+o(1).$$
Since $N_q\sim q^2$, equivalently
$$\boxed{\quad\Delta_q=\frac14\log N_q+\frac12+o(1).\quad}$$
The leading logarithmic constant is therefore $1/4$ on $\log N_q$, with additive asymptotic constant $1/2$. At $q=64$ the exact value is the $3893$ expression above.

**PROOF (scope).** This is a logarithmic, lower-order gain in a lower construction at selected $N$, never the prize. It supplies no all-$N$ conclusion and no $h(N)$ upper-bound claim.

**OPEN (scaling).** Whether the moment order needed at $r_q$ is bounded, grows, or fails for larger $q$ is not decided by this transfer lane. The q=64 facts are $11$ at the threshold and $19$ at the full observed gap, not a scaling theorem.

## 5. Independent verification and deliberate false certificates

**COMPUTATION (m6).** `transfer_m6.py` constructs trace-zero Singer sets, checks every nonzero ordered difference, scans all units, and verifies the shortened integer sets by both unique positive differences and unique pairwise sums. At q=64 it finds $568$, a $65$-point set in $[1,3594]$, $2080$ distinct positive differences, and $2145$ distinct pairwise sums with repetition. `apply_moment_transfer_m6.py` independently replayed all $4161$ first-positive rows from m4's raw occupancy CSV using its own Pascal/binomial implementation.

**COMPUTATION (named second worker m7).** m7's board finding f13 and `../m7/results/crosslane_replay_q64.json` record an independent entrywise replay of all $274626$ occupancy cells and $274626$ factorial-moment cells, every first-positive row, and m6's exact transfer algebra at $L=268$ and $L=567$. m7 independently used a different GF polynomial and direct gap/window audits. The key q=64 claims therefore have named second-worker verification.

**COMPUTATION (planted failures caught).** `false_certificates.json` contains two explicitly false claims. `audit_transfer_m6.py` rejects the length-$568$ empty-window claim at the maximum-gap witness because its actual occupancy is $1$, and rejects treating an even occupancy truncation as a lower bound: on the planted law, $T_2=6/5>9/10=\Pr(X=0)$. See `audit_results.json`.

**COMPUTATION (supplementary only).** `transfer_scenarios.csv` also contains m6's q=16 and q=32 maximum-gap constructions and conditional threshold transfers. Those auxiliary rows have same-worker audit only and are not used for the q=64 conclusions or a scaling claim.

## Reproduction and files

Run from this member directory (the moment replay additionally expects the recorded m4 and m8 inputs beside it):

```bash
python3 transfer_m6.py
python3 audit_transfer_m6.py
python3 apply_moment_transfer_m6.py
sha256sum -c SHA256SUMS
```

Main data: `moment_transfer_q64.csv`, `moment_transfer_q64.json`, `d2_replay_by_m6.json`, `transfer_data.json`, `audit_results.json`. Code: `transfer_m6.py`, `audit_transfer_m6.py`, `apply_moment_transfer_m6.py`. Logs and the planted certificates are retained; `SHA256SUMS` covers the deliverables.

NEEDS: d5/d8 must decide the q-scaling and finite-order synthesis; the optional q=16/q=32 auxiliary transfer rows still await a named second-worker replay.
FOR THE OWNER: Quote order 11 at $r=268$ giving $G\ge269$, $h(3893)\ge65$ and surplus $332/(65+\sqrt{3893})$; order 19 gives the full $G\ge568$ at $N=3594$. Both key transfers were independently replayed by m7.
