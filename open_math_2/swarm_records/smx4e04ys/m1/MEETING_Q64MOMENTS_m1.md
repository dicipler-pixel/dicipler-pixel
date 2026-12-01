# q=64 moment experiment — two-point alternative (m1)

## Outcome

**For the prescribed two-point, zero-free alternative, the first separating moment is order 3.** The first two ordinary moments—and therefore the first two factorial moments—agree identically. In exhaustive exact scans, the third **and** fourth factorial moments differ at every nontrivial tested length $L<v$, for both q=5 and q=64. At the full window $L=v$, both laws degenerate to the point mass $k$ and no moment separates them.

| Claim | Grade | Exact scope |
|---|---|---|
| Construction of the two-point law and agreement of the first two ordinary/factorial moments | **PROOF** | Every $q$, $k=q+1$, $v=q^2+q+1$, and integer $kL>v$, $L\le v$ |
| Third/fourth moments and all reported occupancy counts | **COMPUTATION** | Exhaustive full unit/start samples at q=5 ($6\le L\le31$) and q=64 ($65\le L\le4161$), exact integers and `Fraction`; independently replayed by m7 |
| First separation is order 3 | **COMPUTATION + PROOF of the moment conversion** | Every $L<v$ in those two exhaustive ranges, including q=5 log threshold $L=10$ and q=64 log threshold $L=268$ |
| Three moments alone force an empty window | **OPEN** | Not decided by comparison with this single alternative; see the limitation below |
| Whether some separating/certificate order grows with q | **OPEN in this lane** | q=5 and q=64 alone give no scaling inference; the scaling lane has the additional finite-q data |

There is no $h(N)$ claim in this report.

## 1. Exact reconstruction of the alternative

For a window of length $L$, let $N=|UD\cap[a,a+L-1]|$ on the uniform sample of all units $U$ and starts $a$, and write

$$
\mu=\mathbf EN=\frac{kL}{v},\qquad s=\mathbf EN^2=\frac{L(L+q)}v,
\qquad F_r=\mathbf E[(N)_r].
$$

**PROOF (algebra).** For $kL>v$, m1's previous two-point law is

$$
\Pr(X=H)=p,\qquad \Pr(X=1)=1-p,
$$

where

$$
\boxed{H=\frac{s-\mu}{\mu-1}=\frac{L(L-1)}{kL-v}},\qquad
\boxed{p=\frac{\mu-1}{H-1}}.
$$

Direct substitution gives $\mathbf EX=\mu$ and $\mathbf EX^2=s$, while $\Pr(X=0)=0$. Also $H\ge\mu$ and $0<p\le1$ on the stated range, with $p=1$ only at $L=v$.

Since $(x)_2=x^2-x$, the first two factorial moments agree too:

$$
F_1^{\rm alt}=\mu,\qquad F_2^{\rm alt}=s-\mu=\frac{L(L-1)}v=F_2^{\rm Singer}.
$$

For every $r\ge2$, $\mathbf E[(X)_r]=p(H)_r$, hence the needed exact formulas are

$$
\boxed{F_3^{\rm alt}=F_2(H-2)},\qquad
\boxed{F_4^{\rm alt}=F_2(H-2)(H-3)=F_3^{\rm alt}(H-3)}.
$$

The ordinary third/fourth moments in the CSV use the exact Stirling conversions

$$
M_3=F_3+3F_2+F_1,\qquad M_4=F_4+6F_3+7F_2+F_1.
$$

**Integrality caveat (PROOF + COMPUTATION).** This is an abstract real-valued moment law unless $H\in\mathbf Z$. Integral $H$ occurs only at $L=6,31$ for q=5 and $L=65,73,513,4161$ for q=64 in the scanned ranges. In particular, q=5, $L=6$ has $H=6,p=1/31$, and q=64, $L=65$ has $H=65,p=1/4161$: these are genuinely integer-valued zero-free laws. The q=64 log-scale law below is real-valued, not an occupancy histogram.

At q=64's numerical threshold $r=268=\lceil(v/k)\ln k\rceil$, the explicit parameters are

$$
H=\frac{71556}{13259},\quad p=\frac{175801081}{242573817},\quad
1-p=\frac{66772736}{242573817}.
$$

For $L$ below the $\mu>1$ range (namely $L\le5$ at q=5 and $L\le64$ at q=64), this law is not defined; there $\mu<1$ already forces an empty window by the first moment.

## 2. Exact third/fourth comparisons

The following are exact values from `singer_two_point_comparison.csv`. “S” is Singer and “A” is the alternative.

| q, L | $F_3^S$ | $F_3^A$ | $F_4^S$ | $F_4^A$ |
|---|---:|---:|---:|---:|
| 5, 6 | $72/155$ | $120/31$ | $0$ | $360/31$ |
| 5, 10 (log threshold) | $456/155$ | $2880/899$ | $216/155$ | $8640/26071$ |
| 64, 65 | $15785/16644$ | $87360/1387$ | $10525/12483$ | $5416320/1387$ |
| 64, 268 (log threshold) | $1726477/24966$ | $1074246376/18390233$ | $3355046/12483$ | $34138475582904/243836099347$ |
| 64, 567 | $3656437/5548$ | $4555915686/7557763$ | $68697158/12483$ | $169206708578040/41182250587$ |
| 64, 568 | $8270545/12483$ | $1449466704/2391407$ | $23060170/4161$ | $324360209554416/78340101913$ |

The corresponding ordinary moments include:

| q, L | $M_3^S$ | $M_3^A$ | $M_4^S$ | $M_4^A$ |
|---|---:|---:|---:|---:|
| 5, 6 | $702/155$ | $246/31$ | $1662/155$ | $1326/31$ |
| 5, 10 | $2106/155$ | $12450/899$ | $6402/155$ | $1090050/26071$ |
| 64, 65 | $27535/5548$ | $278785/4161$ | $19115/1314$ | $5951595/1387$ |
| 64, 268 | $3119005/24966$ | $6299993920/55170699$ | $10089413/12483$ | $449917025232896/731508298041$ |

At q=64, $L=268$,

$$
F_3^S-F_3^A=\frac{3554923775}{331024194}\ne0,
$$

whereas $F_1,F_2$ agree. Thus order 3, not order 4, is the first separation at the log threshold.

**COMPUTATION, exhaustive ranges:**

- q=5: $F_3^S-F_3^A<0$ for $6\le L\le10$, $>0$ for $11\le L\le30$, and $=0$ only at $L=31$.
- q=64: $F_3^S-F_3^A<0$ for $65\le L\le128$, $>0$ for $129\le L\le4160$, and $=0$ only at $L=4161$.
- At every $L<v$ in both ranges, $F_4$ also differs. At $L=v$, $H=k,p=1$ and $N=X=k$ identically, so all factorial and ordinary moments agree.

These sign intervals are statements about these exact finite scans, not an asymptotic formula.

## 3. Window and gap checks

**COMPUTATION.** There are $W=30\cdot31=930$ samples per q=5 row and $W=2592\cdot4161=10,785,312$ per q=64 row. The scan constructs Singer trace-zero sets from primitive polynomials, checks every nonzero ordered difference exactly once, checks $pD=D$, and checks the exact universal first two moments on every row.

Independent direct bit-mask windows—without sliding updates—replay all 26 q=5 rows and full q=64 populations at $L=65,268,567,568$. The wrap sample and gap endpoints agree literally. In particular,

$$
N_0(13)=12,\ N_0(14)=0\quad(q=5),\qquad
N_0(267)=131868,\ N_0(268)=129996,
$$
$$
N_0(567)=36,\ N_0(568)=0\quad(q=64).
$$

Thus the respective longest empty windows are 13 and 567, corresponding to forward gaps 14 and 568. Appending the forward endpoint to the witness window gives occupancy 1, which catches the off-by-one error directly.

### Named independent-worker replay

The swarm's replay requirement is met:

- **m7**, using its own `replay_alternative.py` and a fresh q=5 finite-field construction/direct scan, replayed all 26 q=5 rows and all 4,097 q=64 rows, the law, and the third/fourth factorial and ordinary comparisons. Artifact: `../m7/results/alternative_replay.json`; all comparisons match.
- For q=64 raw inputs, **m2** and **m4** independently generated complete occupancy tables. `crossworker_replay.py` finds exact agreement in both tables at all 4,097 rows for $W,N_0,\sum N,\sum N^2,\sum(N)_2,\sum(N)_3,\sum(N)_4$ (8,194 row comparisons, 57,358 values).
- **m5** independently reconstructed and matched $H,p,F_3,F_4,M_3,M_4$, both deltas, and separation order at q=64 lengths $128,192,256,267,268,269,567$.

## 4. Deliberate false certificate and limitation

`false_certificate_attempt.json` deliberately claims that the two third factorial moments agree at q=64, $L=268$, and hence that no separation occurs before order 4. The executed `Fraction` equality check rejects it with the nonzero delta above. This is a real check against the independently replayed scan, not a decorative assertion.

**Failed inference, withdrawn:** “The prescribed alternative separates at order 3, therefore the first three Singer moments force an empty window.” Separation from one distribution does not establish infeasibility of every zero-free integer-valued distribution with those moments.

REPAIR: For each fixed $q,L,r$, test the exact finite-support feasibility system
$$
z_n\ge0\ (1\le n\le k),\qquad \sum_{n=1}^kz_n=1,\qquad
\sum_{n=1}^k(n)_jz_n=F_j\quad(0\le j\le r).
$$
Its infeasibility is precisely what “moments through order $r$ force an empty window” means; a positive polynomial dual gives a certificate. Bonferroni is one particular dual choice. This decisive zero-free moment LP/dual test is **OPEN**, not settled by the present comparison.

## 5. Files and reproduction

- `singer_scan_q5_raw.csv`, `singer_scan_q64_raw.csv`: exact integer aggregate scans, including empty-window counts.
- `singer_two_point_comparison.csv`: all 4,123 rows with both laws' factorial and ordinary moments through order 4, deltas, and first separation.
- `comparison_summary.json`: sign intervals, special examples, log-scale counts, and replay status.
- `moment_scan.cpp`, `analyze_two_point.py`: construction, exhaustive scan, and exact comparisons.
- `independent_checks.py`, `independent_checks.json`: direct-window and endpoint replays.
- `crossworker_replay.py`, `crossworker_replay.json`: named-worker artifact comparisons.
- `singer_sets.json`, run logs, `false_certificate_attempt.json`, and `SHA256SUMS`.

From this directory:

```bash
mkdir -p .scratch
g++ -O3 -std=c++17 moment_scan.cpp -o .scratch/moment_scan
./.scratch/moment_scan > singer_scan_run.log 2>&1
python3 analyze_two_point.py
python3 independent_checks.py
python3 crossworker_replay.py  # reads the other members' published replay tables
sha256sum -c SHA256SUMS
```

The full q=64 scan takes about 107 seconds in the supplied environment; all arithmetic in the comparison is exact.

NEEDS: The exact zero-free finite-support moment LP/dual at the log-scale lengths, to decide universal moment certification rather than separation from this one alternative; no further replay is outstanding for the present tables.
FOR THE OWNER: Accept “order 3 separates the two-point law at every nontrivial q=5/q=64 length,” independently replayed by m7, but do not upgrade it to “third moments force a gap” or to a scaling claim.
