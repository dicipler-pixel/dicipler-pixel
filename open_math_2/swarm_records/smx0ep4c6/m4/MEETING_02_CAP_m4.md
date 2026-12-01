# MEETING_02_CAP_m4 — nested-window capacity: propagation, not a new supplier

**Direction:** Front 3, multi-window capacity on one seed.  
**Scope:** exact integer computations on both orientations of the complete 66,457-ruler six-mark census and all 61 `RULERS_01` rulers. No mixtures, diameter bound, $h(N)$ bound, or priority claim is made.

## 1. Result

For nested right windows there is a valid joint propagation row,
$$
\boxed{\quad C_R(A,w)\le C_R(A,v)+S(A,w)-S(A,v)\qquad(0<v<w).\quad}
$$
Here $C_R$ is true simultaneous right-extension capacity and $S$ is the late-echo silent-site count. The strict gain over the single-window silent bound is **exactly** the earlier one-window slack:
$$
S(A,w)-\bigl[C_R(A,v)+S(A,w)-S(A,v)\bigr]
   =S(A,v)-C_R(A,v).
$$
The raw short-hole version is
$$
\boxed{\quad C_R(A,w)\le C_R(A,v)+H(A,w)-H(A,v),\quad}
$$
with gain $H(A,v)-C_R(A,v)$ over the raw bound $C_R(A,w)\le H(A,w)$.

Thus interpretation (B) has a real but limited effect: it **transports** an independently established capacity deficit to later windows. Nested windows neither create that deficit nor accumulate several copies of it. If only $C_R(v)\le S(v)$ (respectively $H(v)$) is known, substitution gives back $C_R(w)\le S(w)$ (respectively $H(w)$), with no gain.

## 2. Definitions and proof on every Sidon atom

Let $A\subset\mathbb Z$ be Sidon, $\min A=0$, $\max A=D$, and write
$\Delta(A)=\{b-a:a,b\in A,\ a<b\}$. For integer $w\ge1$, put
$$
H(A,w)=\bigl|[1,w]\setminus\Delta(A)\bigr|,
\qquad Y^+=(D-A)\setminus\{0\},
$$
$$
\mathcal J(A,w)=\{j\in[1,w]:j\notin\Delta(A),\
               (j+Y^+)\cap\Delta(A)=\varnothing\},
\qquad S(A,w)=|\mathcal J(A,w)|.
$$
The established late-echo identity says that $\mathcal J(A,w)$ is precisely the set of offsets $j$ for which $A\cup\{D+j\}$ is Sidon. Define $C_R(A,w)$ to be the largest size of $B\subset(D,D+w]$ with $A\cup B$ Sidon. Because every member of a simultaneous extension is individually legal,
$C_R(A,w)\le S(A,w)\le H(A,w)$.

**Proof of the propagation rows.** Let $B$ be a largest legal extension in $(D,D+w]$, and split it as $B=B_v\sqcup B^v$, where the elements of $B_v$ have offset at most $v$ and those of $B^v$ have offset greater than $v$. The prefix $B_v$ is itself a legal extension in $(D,D+v]$, so $|B_v|\le C_R(A,v)$. Every member of $B^v$ is individually silent, hence
$$
|B^v|\le |\mathcal J(A,w)\setminus\mathcal J(A,v)|=S(A,w)-S(A,v).
$$
This proves the $S$-row. Alternatively, the distances from $D$ to the members of $B^v$ are distinct holes in $(v,w]$, giving $|B^v|\le H(A,w)-H(A,v)$. This proves the $H$-row. Since silent offsets are a subset of holes, the $S$-row is at least as tight pointwise. $\square$

No pair-only independence assumption is used: the proof and the search accommodate arbitrary higher-arity collisions.

### 2.1 What several windows actually optimize

Set $\delta_S(v)=S(A,v)-C_R(A,v)\ge0$. Taking the best split gives
$$
M_*(A,w):=\min\bigl\{S(A,w),\
 \min_{0<v<w}[C_R(A,v)+S(A,w)-S(A,v)]\bigr\}
 =S(A,w)-\max_{0<v<w}\delta_S(v),
$$
where the empty maximum is $0$. A chain through another window $u$ only telescopes:
$$
[C_R(v)+S(u)-S(v)]+[S(w)-S(u)]=C_R(v)+S(w)-S(v).
$$
Consequently three or more nested windows cannot sum several $\delta_S(v)$'s: the best chain selects their maximum. The same statements hold with $(H,S)$ replaced by $(H,H)$.

This also records the precise information needed for a strict joint bound: an independent upper estimate $U(v)<S(v)$ with $C_R(v)\le U(v)$. Then $C_R(w)\le U(v)+S(w)-S(v)<S(w)$. Exact $C_R(v)$ is used in the finite tests below; this is additional smaller-window information and is not presented as an asymptotic oracle.

## 3. Exact computation and verification

* Enumerating $0=a_0<\cdots<a_5=D$, $15\le D\le40$, lexicographically up to reflection gives 329,108 candidates and exactly 66,457 Sidon rulers. Both orientations were evaluated: 132,914 oriented atoms. At $k=6$, every pair $1\le v<w\le14=\lfloor6^{3/2}\rfloor$ was tested.
* `frame` in `multiwindow_capacity.py` enumerates **every** feasible right extension by DFS, maintaining the full set of used differences. A subset ending at offset $j$ updates capacities for all $w\ge j$, yielding the entire exact capacity profile. Every silent singleton and every reported maximum witness was independently checked with unordered sums, doubles included.
* All 61 packet rulers were tested at every $1\le v<w\le\lfloor k^{3/2}\rfloor$ (exact `isqrt(k**3)`), with optimized bounds also tabulated at $k,2k,\lfloor k^{3/2}\rfloor$.
* A separate row-by-row comparison with m1's independently written C++ oracle agreed on every $(H,S,C_R)$ in all **398,742** oriented ruler-width records at $w=6,12,14$; see `crosscheck_m1_rows.out`.

All proposed rows were checked pointwise on these Sidon atoms before any aggregation. There were no mixture tests because no mixture inequality is proposed.

## 4. Measurements

### 4.1 Every two-window pair

| population | pairs tested | $H$-row strict vs raw $H(w)$ | maximum gain | $S$-row strict vs silent $S(w)$ | maximum gain | violations |
|---|---:|---:|---:|---:|---:|---:|
| census, both orientations | 12,095,174 | 9,217,368 | 9 | 2,606,970 | 7 | 0 |
| RULERS_01 | 1,456,137 | 690,158 | 21 | 3,656 | 2 | 0 |

The strictness criterion in §2 explains these counts: they are incidences of pre-existing earlier slack, not newly generated multi-window slack.

### 4.2 Optimized best-earlier-window bound, census

The sums are over all 132,914 oriented atoms. $M_*$ is the silent optimized row above.

| $w$ | $\sum H$ | $\sum S$ | $\sum C_R$ | $\sum M_*$ | strict $M_*<S$ | exact $M_*=C_R$ | $\sum(M_*-C_R)$ | max residual |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 367,474 | 139,381 | 98,542 | 113,715 | 23,433 | 117,741 | 15,173 | 1 |
| 12 | 785,788 | 348,837 | 173,231 | 202,172 | 88,646 | 103,973 | 28,941 | 1 |
| 14 | 937,644 | 435,800 | 197,614 | 230,523 | 103,154 | 100,005 | 32,909 | 1 |

At $w=14$, for example, $M_*$ removes 205,277 of the 238,186 units of silent-bound slack. It is exact on 100,005 atoms and one too high on each of the other 32,909.

A strong exact example is $A=(0,1,4,21,37,39)$ at $w=14$: $(H,S,C_R)=(10,9,2)$. The best split is $v=13$, where $(S,C_R)=(9,2)$, so $M_*=2+(9-9)=2$, seven below the singleton bound and exactly optimal.

### 4.3 Natural packet widths

Each row below aggregates all 61 packet rulers at the named role; widths coincide for some rulers but are counted in each requested role.

| role | $\sum H$ | $\sum S$ | $\sum C_R$ | $\sum M_*$ | strict $M_*<S$ | exact $M_*=C_R$ | residual |
|---|---:|---:|---:|---:|---:|---:|---:|
| $w=k$ | 20 | 0 | 0 | 0 | 0 | 61/61 | 0 |
| $w=2k$ | 85 | 2 | 1 | 2 | 0 | 60/61 | 1 total |
| $w=\lfloor k^{3/2}\rfloor$ | 299 | 13 | 9 | 10 | 2 | 60/61 | 1 total |

The only natural-floor strict improvements over $S$ are:
* `ruzsa_cut_p37`, $w=216$: $(H,S,C_R)=(13,2,1)$; best $v=194$ gives $M_*=1$;
* `ruzsa_cut_p59`, $w=441$: $(H,S,C_R)=(22,3,1)$; best $v=428$ gives $M_*=1$, gain 2.

The residual case is `golomb_optimal_k4`, $A=(0,1,4,6)$, $w=8$: offsets 7 and 8 are separately silent but incompatible together, so $S=2$ and $C_R=1$. No earlier window contains that conflict, and $M_*=2$. This is a concrete failure of nested propagation to detect a newly arriving cross-window obstruction.

All Singer packet rows have zero optimized gain. At natural width, `singer_cut_q7` has $H=S=C_R=M_*=1$; for every listed Singer cut with $q\ge11$, all four values are zero.

## 5. Conclusion for the multi-supplier lead

**Use:** the two-window rows are valid on every Sidon seed, and any independently proved short-window capacity deficit propagates unchanged to every larger nested window. This can simplify a certificate once a strict smaller-window row exists.

**Limit:** nested multi-window capacity is not itself an additional supplier. The gain is one earlier slack, optimized by a maximum; no sum of slacks survives telescoping. At the tested Singers there is no earlier slack to transport, and the k=4 example shows that later mutual conflicts can remain invisible. A useful continuation must therefore come from a different row that proves a uniform earlier deficit or prices cross-window compatibility, not from adding more nested windows alone.

## 6. Artifacts and replay

From `.ultramath/smx0ep4c6/m4/`:

```bash
python3 multiwindow_capacity.py       # every pair; summary + raw strict rows
python3 optimized_windows.py          # optimized bounds and total cross-checks
python3 packet_natural.py             # k, 2k, floor(k^(3/2)) packet table
python3 optimized_by_diameter.py      # w=14 table by census diameter
python3 crosscheck_m1_rows.py         # independent C++ row-by-row comparison
```

Key data are in `multiwindow_summary.json`, `optimized_summary.json`, `packet_natural.json`, `optimized_by_D.csv`, and the corresponding `.out` logs. All four census/pair replay checks and the row-by-row cross-check exited 0.
