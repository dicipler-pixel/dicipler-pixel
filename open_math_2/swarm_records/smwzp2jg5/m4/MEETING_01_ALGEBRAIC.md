# MEETING 01, ROUND 1 — algebraic Ruzsa-ruler component

**Status: COMPUTATION, with an elementary counterexample to the stated floor. No asymptotic theorem, diameter claim, $h(N)$ claim, or prize claim is made.**

## Fixed decision rule

Before fitting, the meeting fixed this rule: if $X$ grows more slowly than $k^{3/2}$ on every ruler family, record the exponents and close the door; one clean exponent at least $3/2$, either for $\max_wX$ or at a natural width scaling, keeps it open. This component evaluates only the prescribed algebraic census. Its fit cannot rule out other constructions or primes beyond the census.

## 1. Mandatory control and a defect in the reading (COMPUTATION)

For binary $B_{ij}=1_{i<j,\ a_j-a_i<w}$, the audit's width-$5$ values reproduce exactly:

| marks | $Q(5)$ | $S(5)=\sum_{i<j}(j-i)\max(5-d,0)$ |
|---|---:|---:|
| $(0,1,4,10,12,17)$ | 14 | 11 |
| $(0,1,8,11,13,17)$ | 4 | 10 |

But on the second ruler,

$$\frac{12S(5)^2}{k(k^2-1)}=\frac{12\cdot10^2}{6\cdot35}=\frac{40}{7}>4=Q(5),$$

so $X(5)=4-40/7=-12/7$. The four active edges have lengths $1,3,2,4$, giving weights $4,2,3,1$. Thus the claimed universal floor is false when binary $B$ is used in $Q$ and the distance weights are substituted into $B_{ij}^2$ in the floor. The Cauchy–Schwarz derivation applies with the *binary* sum $\sum(j-i)B_{ij}^2=\sum(j-i)B_{ij}$, not with the distance-weighted sum used in the meeting reading. The full six-mark census and its $31/31$ separation check are assigned to another track; this track independently reproduces the requested $14$ versus $4$ control.

All computations below retain the meeting's signed $X$ unchanged. In particular, negative values are not clipped and absolute values are not silently logged.

The commutator diagnostic is prior work of the owner: **Beasley, connection-energy paper v15, Zenodo 23787997**, as relayed by the supplied second-pass audit. It is not claimed as a novelty here.

## 2. Exact census reconstructed (COMPUTATION)

The attached audit's own code fixes the otherwise ambiguous phrase “three unit multipliers.” For each listed $(p,g)$, let $v=p(p-1)$ and use the CRT representatives

$$a_i\equiv i\pmod{p-1},\qquad a_i\equiv g^i\pmod p,\qquad 0\le i<p-1.$$

Equivalently, with $x_i=g^i\bmod p$, the code computes $a_i=i+(p-1)((i-x_i)\bmod p)$. The three multipliers are

$$u\in\{1,\ v-1,\ \min\{t\ge2:\gcd(t,v)=1\}\}.$$

For every $u$ and every marked cut $b\in\{a_i\}$, the ruler is

$$A_{u,b}=\{\,(u(x-b)\bmod v):x\in\{a_i\}\,\},$$

sorted into increasing order. Repeated or equivalent rulers are retained, matching the audit definition. There are $3(p-1)$ rulers for each $p$.

| $p$ | $g$ | $k=p-1$ | $v$ | multipliers (sorted) | instances | diameter range |
|---:|---:|---:|---:|:---|---:|:---|
| 7 | 3 | 6 | 42 | 1, 5, 41 | 18 | 20–41 |
| 11 | 2 | 10 | 110 | 1, 3, 109 | 30 | 78–109 |
| 13 | 2 | 12 | 156 | 1, 5, 155 | 36 | 112–155 |
| 17 | 3 | 16 | 272 | 1, 3, 271 | 48 | 210–271 |
| 19 | 2 | 18 | 342 | 1, 5, 341 | 54 | 265–341 |
| 23 | 5 | 22 | 506 | 1, 3, 505 | 66 | 392–505 |
| 31 | 3 | 30 | 930 | 1, 7, 929 | 90 | 768–929 |
| 43 | 3 | 42 | 1806 | 1, 5, 1805 | 126 | 1667–1805 |
| **total** | | | | | **468** | |

This reproduces the audit's 468-instance count exactly. Every ruler has $k(k-1)/2$ distinct positive differences, checked by enumerating every pair; the per-ruler passes are in `algebraic_verification.log`.

## 3. Measurement and aggregation convention (COMPUTATION)

For $w=1,\dots,D+1$, direct integer bit sets are used for the independent audit:

$$C_{ij}=\operatorname{popcount}(out_i\&out_j)-\operatorname{popcount}(in_i\&in_j),\qquad Q=\sum_{i,j}C_{ij}^2.$$

With $S(w)=\sum_{i<j}(j-i)\max(w-(a_j-a_i),0)$ and $\Delta_k=k(k^2-1)$, the code stores integer pairs $(Q,S)$ at every width. This encodes the full exact rational profile by

$$X(w)=\frac{\Delta_kQ(w)-12S(w)^2}{\Delta_k}.$$

It is not an omitted or floating-point profile. `algebraic_profiles.jsonl.gz` has one JSON object on each line; `profile_q_s[w-1]=[Q(w),S(w)]`, and `marks`, `k`, `D`, and all provenance fields are stored in that object.

To give the construction its best chance at each order, the primary fit uses the **best-per-$k$ envelope**: at each $k$, maximize $\max_wX$ over all $3k$ cuts/multipliers. For each fixed natural width, independently maximize $X(w)$ over those same rulers. `argmax_w` is the first maximizer. At $D/2$ for odd $D$, the integer-width convention is $w=\lfloor D/2\rfloor$.

## 4. Raw best-envelope table (COMPUTATION)

“Maximum $X$” is the exact $\max_r\max_wX_r(w)$. “Natural $X$” is the exact best value at $w_k=\lfloor k^{3/2}\rfloor$; the maximizing ruler may differ from the maximum-profile ruler. The complete 468-ruler table, including all requested widths and exact fractions, is in `algebraic_summary.csv` and `algebraic_summary.json`.

| $k$ | $n$ | best $D$ | best $w$ | maximum $X$ (exact) | decimal | $\max X/k^{3/2}$ | $w_k$ | natural $X$ (exact) | decimal |
|---:|---:|---:|---:|:---|---:|---:|---:|:---|---:|
| 6 | 18 | 37 | 4 | $46/5$ | 9.200000 | 0.625981 | 14 | $-888/7$ | −126.857143 |
| 10 | 30 | 92 | 7 | $5032/165$ | 30.496970 | 0.964399 | 31 | $-165098/165$ | −1000.593939 |
| 12 | 36 | 154 | 9 | $4637/143$ | 32.426573 | 0.780062 | 41 | $-376588/143$ | −2633.482517 |
| 16 | 48 | 267 | 12 | $2547/68$ | 37.455882 | 0.585248 | 64 | $-4520641/340$ | −13296.002941 |
| 18 | 54 | 340 | 14 | $42808/969$ | 44.177503 | 0.578485 | 76 | $-7660934/323$ | −23718.061920 |
| 22 | 66 | 505 | 18 | $132100/1771$ | 74.590627 | 0.722853 | 103 | $-106631928/1771$ | −60210.010164 |
| 30 | 90 | 915 | 20 | $223288/4495$ | 49.674750 | 0.302311 | 164 | $-259782756/899$ | −288968.582870 |
| 42 | 126 | 1798 | 26 | $918286/12341$ | 74.409367 | 0.273372 | 272 | $-10515506226/12341$ | −852078.942225 |

The maximizing ruler IDs are preserved in `algebraic_envelope.json`; for example, the $k=42$ maximum is `p43_g3_u5_cut22_b1072`, and its natural-width winner is `p43_g3_u1_cut9_b849`. All marks and diameters are in the summary files.

The other two requested probes give no competing positive signal. The table takes the best ruler at each probe (at its own $\lfloor D/2\rfloor$ in the last column).

| $k$ | $\lfloor w_k/2\rfloor$ | best $X(\lfloor w_k/2\rfloor)$ | best $X(\lfloor D/2\rfloor)$ |
|---:|---:|:---|:---|
| 6 | 7 | $-12/7$ | $-3602/35$ |
| 10 | 15 | $-56/3$ | $-2411768/165$ |
| 12 | 20 | $-12230/143$ | $-7900798/143$ |
| 16 | 32 | $-42921/85$ | $-31628771/85$ |
| 18 | 38 | $-867230/969$ | $-346946784/323$ |
| 22 | 51 | $-2869378/1771$ | $-7131591244/1771$ |
| 30 | 82 | $-6098234/899$ | $-168378908542/4495$ |
| 42 | 136 | $-321199558/12341$ | $-767353653922/1763$ |

## 5. Fits and uncertainty (COMPUTATION)

The fit is ordinary least squares on the eight printed points $(\log k,\log Y)$, not on 468 pseudo-independent cut replicates. For $\max_wX$:

| quantity | value |
|:---|:---|
| exponent $\widehat\beta$ | **0.960865** |
| residual standard error of $\widehat\beta$ | 0.191958 |
| 95% $t$ interval, 6 residual df | **[0.491161, 1.430569]** |
| intercept $\widehat c$ | 0.932700 |
| $R^2$ | 0.806801 |
| RMS log residual | 0.273003 |
| leave-one-$k$-out exponent range | **[0.626786, 1.093905]** |

The normalized sequence $\max X/k^{3/2}$ is nonmonotone (it rises at $k=10$ and again at $22$), but its overall fitted log slope is $0.960865-1.5=-0.539135$, with the same standard error. Its 95% interval is $[-1.008839,-0.069431]$. Thus the descriptive normalized trend is **falling overall, not rising**, despite the local increases.

At $w_k=\lfloor k^{3/2}\rfloor$, **all eight best-per-$k$ values of $X$ are negative**. A real log-log regression of $X$ is therefore undefined at every point, not merely statistically insignificant. As a clearly labelled diagnostic only, regressing the positive magnitude $-X$ gives exponent $4.719132$, standard error $0.129448$, 95% interval $[4.402385,5.035879]$, and $R^2=0.995506$. This describes the increasingly negative discrepancy; it is **not** an exponent for positive $X$ and is not a positive growth law.

The intervals are regression diagnostics, not confidence statements about an asymptotic Sidon-ruler population. Cut replicates are retained and envelope-selected, the census has only eight orders, and the residuals show substantial lack of a strict power law.

## 6. Algebraic-family verdict

- **Maximum over width:** no clean $k^{3/2}$ law. The point exponent is $0.9609$, its reported 95% regression interval ends below $1.5$, and every leave-one-out exponent is below $1.1$.
- **Natural width $w=\lfloor k^{3/2}\rfloor$:** no positive fit exists; even the best ruler at each order has $X<0$. The half-natural and half-diameter probes are also negative on the best-envelope table.
- **Normalized story:** fluctuating but falling overall for $\max_wX/k^{3/2}$; there is no sustained rising trend.

Hence this family supports the kill side of the fixed rule. It does **not** by itself fire the meeting-wide kill condition, which requires the other families too, and a finite fit is not an asymptotic impossibility proof.

## 7. Verification performed and artifacts

Commands run:

```bash
python3 ruzsa_measure.py
python3 verify_ruzsa.py --exhaustive
```

Results:

- 468/468 rulers passed from-scratch Sidon and diameter checks.
- All 468 exact maxima were checked against every entry of the full profiles.
- The independent direct-bit-set audit passed **373,824/373,824 ruler-width entries** (90.67 seconds), not just sampled widths.
- The width-$5$ reproduction and the $40/7>4$ counterexample passed assertions.
- Regression slopes were independently checked with NumPy; generation and maximization themselves use exact integers/fractions.

Files:

- `ruzsa_measure.py` — construction, exact profiles, verification log, envelope, and fits (first line names the script).
- `verify_ruzsa.py` — independent direct-bit-set exhaustive checker.
- `algebraic_profiles.jsonl.gz` — every exact full width profile and all construction metadata.
- `algebraic_summary.csv`, `algebraic_summary.json` — all 468 rulers, marks, provenance, maxima, and requested width values.
- `algebraic_envelope.json`, `algebraic_fits.json` — raw fit points and fit diagnostics.
- `algebraic_verification.log` — a pass line for every ruler.
- `algebraic_artifact_audit.log`, `algebraic_exhaustive_audit.out` — exhaustive direct recomputation passes.
- `algebraic_run.out` — printed raw envelope and fits.
- `mandatory_control_m4.json` — the mandatory $14$ versus $4$ reproduction and floor violation in machine-readable form.
- `SHA256SUMS` — final artifact hashes.
