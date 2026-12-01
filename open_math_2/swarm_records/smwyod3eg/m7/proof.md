# m7 — certified frontier for delta(v) = B(v) - C(v)

All numbers below are produced by the scripts in this directory; the exact commands and
output lines are quoted. Labels: **[proof]**, **[computation]**, **[dead end]**.

## 1. Reformulation of the target (the block lemma)  **[proof]**

$B(v)=\max\{k: k(k-1)\le v-1\}$ (integer arithmetic, no floating point), and for every
$v\ge 3$ there is a unique $q\ge1$ with $q^2+q+1\le v\le q^2+3q+2$; on that block $B(v)=q+1$.

*Proof.* $k(k-1)\le v-1 \iff k\le \tfrac12+\sqrt{v-\tfrac34}$, so $B$ is the stated maximum.
For $v$ in the block, $q^2+q+1\le v\le q^2+3q+2$ gives
$q^2+q+\tfrac14 \le v-\tfrac34 \le q^2+3q+\tfrac54 < (q+\tfrac32)^2$ and
$v-\tfrac34 \ge (q+\tfrac12)^2$, hence $\sqrt{v-3/4}\in[q+\tfrac12, q+\tfrac32)$ and $B=q+1$;
the blocks $[q^2+q+1,\,q^2+3q+2]$ are consecutive, so they partition $v\ge3$.
Consequently

> delta(v) ≤ 2 for **all** v  ⟺  for every q ≥ 1 and every v ∈ [q²+q+1, q²+3q+2],
> Z_v carries a Sidon set of size q−1.

**[computation]** verified exhaustively for $3\le v\le 10^6$:
`python3 lemmas.py` → "checked v=3..1000000: partition+B=q+1 holds = True; #v checked 999998".

## 2. Certified range: delta(v) ≤ 2 for every 157 ≤ v ≤ 273 (and 145 values of v in [157,381])

Witnesses (explicit sets) are in `certified_witnesses.txt`, one line per v:
`v B k : e1 ... ek` with $k\ge B-2$, every element in $[0,v)$, all $k(k-1)$ nonzero
differences pairwise distinct. The file is re-checked from scratch, independently of the
search code, by `certify.py`:

```
$ python3 certify.py
witnesses verified: 145, v range 157..381, recheck failures=0
max delta upper bound: 2   #(delta<=0): 3   #(delta<=1): 19   #(delta<=2): 145
CONTIGUOUS CERTIFIED RANGE starting at 157: [157, 273]  (117 values)
```

So **[computation]**: $\delta(v)\le2$ for all $157\le v\le 273$ (this extends the settled
$v\le156$ to $v\le273$), and for 145 of the 225 values in $[157,381]$; no counterexample
to $\delta\le2$ was found anywhere. The remaining gaps are $v\in\{274..289,292,295,308..\}$.

### How the witnesses were found (search, no completeness claim)
`search2/sweep2/sweep3` = conflict-directed tabu search on the exact cost
$\mathrm{cost}(S)=\sum_{d\ge1}\max(0,c_d-1)=k(k-1)-\#\{\text{distinct differences}\}$,
cost 0 ⟺ Sidon; moves replace one element, plus an LNS phase that deletes every element
involved in a collision and re-inserts them by backtracking DFS requiring zero added cost.
`sweep*.c` carry the solution of $v$ over as the initial state of $v+1$ (warm start) and
re-seed at planar moduli from `planar.txt`. Used commands, e.g.:
```
./sweep3 157 400 0.003 0.02 0.5 101 empty.txt planar.txt > port_101.txt
./sweep3 244 244 0.001 0.001 150 11 empty.txt planar.txt   # -> "244 16 14 14 : ..."
grep -h "" fill244_*.txt | grep -v FAIL        # 3 independent 14-element witnesses for v=244
```
Search is **not** claimed to be exhaustive; a FAIL line only means the heuristic failed.
Because of that, every line that survives into `certified_witnesses.txt` was re-verified;
corrupt outputs of an earlier buggy build were rejected this way (e.g. `s2_274_300.txt`
contains three sets that fail the check — they are excluded).

## 3. Verified algebraic family **[computation]** (reproduction of a settled family)
`python3 singer3.py 2 3 4 5 7 8 9 11 13 16 17 19 23 25 27 29 31 32` builds the Singer
planar difference set $D=\{i \bmod q^2{+}q{+}1:\ \mathrm{Tr}_{GF(q^3)/GF(q)}(\theta^i)=0\}$
for every prime power $q\le32$ and verifies $|D|=q+1=B(q^2{+}q{+}1)$ and perfectness
(all $q(q+1)$ differences distinct) — i.e. $\delta=0$ at those v. This is the known family
(one of the three settled ones), reproduced here as a consistency check and used as a seed
for the sweep.

## 4. Small lemma **[proof]** + **[computation]**
If $S$ is Sidon in $\mathbb Z_m$ then $cS$ is Sidon in $\mathbb Z_{cm}$ for every $c\ge1$
(a difference $c(d_1-d_2)\equiv0 \pmod{cm}$ forces $d_1\equiv d_2 \pmod m$),
so $C(cm)\ge C(m)$. Verified for the Singer sets $m\in\{7,13,31,57,73,91,133\}$,
$c\in\{1,2,3,5\}$: "lifts verified: 28". It does not bound delta, since
$B(cm)\approx\sqrt c\,B(m)$.

## 5. Dead ends (do not repeat) **[dead end]**
1. **CRT product.** $S_1\times S_2\subset\mathbb Z_a\times\mathbb Z_b\cong\mathbb Z_{ab}$ is
   *never* Sidon when $|S_1|,|S_2|\ge2$: for $p_1\ne q_1$, $p_2\ne r_2$ the pairs
   $((p_1,p_2),(q_1,p_2))$ and $((p_1,r_2),(q_1,r_2))$ have the same difference. Example
   $Z_3\times Z_5$, $S_1=S_2=\{0,1\}$: "4 colliding difference pairs". So
   $\delta$ is not controlled multiplicatively by factor moduli.
2. **Parabola family** $S=\{x+a(x^2\bmod b):x<k\}\subset\mathbb Z_{ab}$ is Sidon only under
   $a\ge2k-2$ (needed to conclude $x-y=u-w$ from $x-y\equiv u-w \pmod a$), which forces
   $k\le\min(b,(a+2)/2)\le(\sqrt v+2)/2$ — a factor-2 loss, useless for $\delta\le2$.
   Without that condition it fails: $v=30,a=6,b=5,k=5$, $S=[0,7,10,26,27]$ not Sidon
   (largest Sidon $k$ for that $(a,b)$ is 4).
3. **λ-quadratic family** $\{\lambda x+x^2 \bmod v:x<k\}$. This is the Erdős–Turán shape,
   but it does not even work at $v=p^2$: for $p=5$, $\lambda=10$ the set is not Sidon
   ($11-0\equiv11\equiv0-14 \pmod{25}$; checked in `parabola.py` for $p=3,5,7,13,17$). Scanning all $\lambda\in[0,v)$ for
   all $v\in[157,260]$, *no* λ reaches $B(v)-2$; the best $k$ satisfies $B-k\ge2$ always and
   $\max(B-k)=7$: `./qscan 157 260` → "no λ reaches B-2 for any v: 0 of 104, max(B-k)=7".
4. **Singer-subset transfer.** For $v>M=q^2+q+1$, taking a $(q-1)$-subset of the Singer set
   of $Z_M$ and reducing mod v fails almost always: a perfect difference set has all
   residues present, so collisions mod v are bulk ($\approx k^4/(2M)$ pairs of differences
   separated by exactly v). `python3 subsetsearch.py 157 400` finds witnesses for only 14 of
   244 values of v.

## 6. Remaining gap
No proof of $\delta\le2$ for all v; no counterexample. Uncovered: all $v\ge 274$ except the
28 values in $[274,381]$ listed in `certified_witnesses.txt`; the first modulus not certified
here is **v = 274** ($B=17$: a 15-element Sidon set is needed). Heuristics found 14-element
Sidon sets in $Z_{274}$ (certified) and once reported 15, but that run came from a build whose
extended output was later found corruptible, so 15 is **not** claimed. No evidence against
$\delta\le2$ was found anywhere.

## Files
- `certified_witnesses.txt` — all verified witnesses (`v B k : elements`).
- `certify.py` — merges all raw outputs, keeps the best verified witness per v, re-verifies the file.
- `lemmas.py`, `lemmas.log` — the structural checks of §1,2,4,5 with their output.
- `singer3.py`, `planar.txt` — Singer construction and the perfect difference sets used as seeds.
- `search2.c`, `sweep2.c`, `sweep3.c`, `rep2.c`, `qscan.c`, `parabola.py`, `subsetsearch.py`, `pysrch.py` — search/scan code.
