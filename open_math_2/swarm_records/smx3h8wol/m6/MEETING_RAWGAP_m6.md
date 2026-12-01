# MEETING_RAWGAP_m6 — hostile audit of the raw-gap transfer

## Outcome and claim grades

**Verdict.** The cut construction, its endpoints, the formula $N=v-G+1$, and the conditional square-root algebra all survive the audit. The stated Singer values $A_v$ for $q=4,5,7,11,13,17,19,23$ were independently reproduced. The proposed asymptotic $\Omega((v/k)\log k)$ growth remains **OPEN**; these finite rows do not prove it, and this lane found neither a bounded-gap family nor a proof that none exists.

* **PROOF:** every gap (not only a maximal one) of every unit dilate of every $(v,k,1)$ cyclic difference set cuts to a **strong** integer Sidon set in $\{1,\dots,N\}$, where $N=v-G+1$ and $G$ is the forward endpoint distance. The conditional asymptotic excess formula and the subgroup/progression observations below are proved for the stated scopes.
* **REPLAYED COMPUTATION:** the coordinator's tabulated $A_v$ values now have an independent m6 implementation and replay. m4 independently matched m6's normalized-ratio correction and independently replayed all 25,284 cuts and all eight false-certificate rejections. m6 also replayed all 86 published m2 planar witnesses through $q=11$.
* **REPLAY SCOPE:** m4's cut replay independently certifies each supplied $D$, every unit, every gap, and the Sidon checks; it does not independently reconstruct the finite fields. The separate coordinator/m6 constructions cover the Singer-set generation. Larger-$q$ m2 DFS exhaustiveness remains outside this replay.
* **OPEN:** whether $A_v\ge c(v/k)\ln k$ for an infinite prime-power family with absolute $c>0$, and whether some other planar difference-set family keeps the maximum normalized gap bounded.

This is strictly a **lower-construction** issue. A successful logarithmic raw-gap bound would improve the lower bound only along its constructed sequence of lengths; it would not settle Erdős's complementary upper-bound problem.

## 1. Exact cut, including both endpoints

Let $E=UD\subset\mathbb Z/v\mathbb Z$, where $U$ is a unit. Multiplication by $U$ preserves the property that each nonzero residue has exactly one ordered difference representation. Let $a,b$ be consecutive points of $E$ in cyclic order and define the forward distance
$$G=(b-a)\pmod v.$$
There are exactly $G-1$ **empty** residues strictly between $a$ and $b$. Rotate at the point immediately after the empty run:
$$S_0=\{(x-b)\bmod v:x\in E\}.$$
Then every point lies in the cyclic interval from $b$ to $a+v$, so
$$S_0\subseteq\{0,1,\dots,v-G\},\qquad \min S_0=0,\qquad \max S_0=v-G.$$
The first endpoint is $b$, rotated to $0$; the second is $a$, lifted to $v-G$. Neither is discarded. Hence $S=1+S_0$ has $k$ marks in $\{1,\dots,N\}$ with
$$\boxed{N=v-G+1}.$$
If one instead calls the number $\ell=G-1$ of empty residues the gap, the same formula reads $N=v-\ell$. Mixing those two conventions causes the apparent off-by-one errors.

### Sidon proof, including doubled marks

Suppose four marks in $S_0$ satisfy $a+b=c+d$ in $\mathbb Z$. Reduce modulo $v$. If $a=c$, then $b=d$. Otherwise $a-c\not\equiv0\pmod v$, and
$$a-c\equiv d-b\pmod v$$
is a nonzero ordered difference. The ordered pairs $(a,c)$ and $(d,b)$ represent the same nonzero residue, so $\lambda=1$ gives $a\equiv d$ and $c\equiv b\pmod v$. Since marks have unique representatives in $[0,v-1]$, these are integer equalities. Thus the two unordered sum pairs coincide. No separate exception is needed when a pair is $(a,a)$. Therefore $S$ is a strong Sidon set (all sums $a+b$, $a\le b$, are distinct), and
$$\boxed{h(N)\ge k}.$$
In particular, no claim $h(N)=k$ is being made.

### Monotonicity and nonmaximal gaps

The proof uses only that $a,b$ are consecutive, so **every** cyclic gap works. If $G_2>G_1$, then $N_2=v-G_2+1<N_1=v-G_1+1$; the same $k$-mark set is contained in the shorter interval. Inclusion also gives $h(N_1)\ge h(N_2)\ge k$. Since $k-\sqrt N$ decreases with $N$, the maximum gap gives the strongest bound for that fixed dilate, and $A_v$ gives the strongest bound among the unit dilates of that $D$. No optimality over other difference sets is asserted.

## 2. Independent Singer reconstruction and direct cuts

`audit_rawgap.py` constructs, for each prime $p$, an irreducible cubic over $\mathbb F_p$ whose root has full multiplicative order $p^3-1$, then computes
$$D=\{i\bmod v:\operatorname{Tr}_{\mathbb F_{p^3}/\mathbb F_p}(\alpha^i)=0\}.$$
It checks the complete ordered-difference list, enumerates every unit modulo $v$, and independently sorts every dilate. At $q=4$ it finds a $(21,5,1)$ set by exhaustive combination search. This is a separate implementation from the coordinator's quoted construction.

| $q$ | $v$ | $A_v$ | $N=v-A_v+1$ | certified lower bound on excess | $A_v/((v/k)\ln k)$, decimal approximation |
|---:|---:|---:|---:|---|---:|
| 4 | 21 | 10 | 12 | $5-\sqrt{12}\approx1.535898384862$ | 1.479368891808 |
| 5 | 31 | 14 | 18 | $6-\sqrt{18}\approx1.757359312881$ | 1.512299762268 |
| 7 | 57 | 22 | 36 | $8-\sqrt{36}=2$ | 1.484879106412 |
| 11 | 133 | 48 | 86 | $12-\sqrt{86}\approx2.726381504504$ | 1.742853023488 |
| 13 | 183 | 56 | 128 | $14-\sqrt{128}\approx2.686291501015$ | 1.623364887677 |
| 17 | 307 | 91 | 217 | $18-\sqrt{217}\approx3.269080137344$ | 1.845958005719 |
| 19 | 381 | 98 | 284 | $20-\sqrt{284}\approx3.147700453648$ | 1.717228539010 |
| 23 | 553 | 128 | 426 | $24-\sqrt{426}\approx3.360232559450$ | 1.747973446517 |

Thus, for example, the best row in this table certifies $h(426)\ge24$ and hence the displayed exact lower bound $24-\sqrt{426}$. All eight excess bounds lie in the stated census interval $[0.51,3.52]$. This inclusion was checked without floating point: with $L=51/100$ and $B=88/25$, the code verifies $N\le(k-L)^2$ and $N\ge(k-B)^2$ using exact `Fraction` comparisons. The strongest computed entry, approximately $3.36023$, is below $3.52$.

For every gap of every unit dilate—not just the maximizing gaps—the script formed the rotated cut and independently checked both (i) all strong sum pairs and (ii) all positive pair differences. It checked **25,284 cuts**, with no collision. m4 subsequently repeated the full enumeration with separately written integer code: all 1,332 aggregated unit dilates and all 25,284 cuts passed, and all eight planted false certificates were rejected. The general proof in Section 1 independently covers the mathematical assertion.

### False certificate and repairs

`deliberate_false_certificates.json` includes a deliberate $q=5$ witness claiming $G=15$ and $N=17$ while supplying the actual $G=14$ cut. `validate_certificate` recomputes the unit dilate and catches three errors: maximum gap $15\ne14$, the claimed interval is one integer too short, and the endpoint-derived $N$ is $18$, not $17$. Valid certificates produce no errors.

REPAIR: The prompt's claim that $A_v/((v/k)\ln k)$ stays between $1.6$ and $1.9$ across $q=5,\dots,23$ is false: the observed minimum is at $q=7$, approximately $1.484879106412$, and the maximum is at $q=17$, approximately $1.845958005719$. Use the exact ratios in the CSV/JSON and refit; this correction does not disprove logarithmic scaling.

REPAIR: Early development runs used carrying integer addition in $\mathbb F_{p^3}$ and tested $\alpha^v=1$ instead of full primitive order. Those runs were discarded. The final code uses coefficientwise field addition and checks $\alpha^{(p^3-1)/r}\ne1$ for every prime $r\mid p^3-1$; the complete final run passes.

## 3. Conditional square-root algebra

Fix an absolute $c>0$, and suppose that along an infinite prime-power sequence $q\to\infty$ there is a gap $G_q$ satisfying
$$G_q\ge C_q:=c\frac{v_q}{k_q}\ln k_q,\qquad v_q=q^2+q+1,\quad k_q=q+1.$$
Take $N_q=v_q-G_q+1$. By the cut theorem and monotonicity of the square root,
$$h(N_q)-\sqrt{N_q}\ge k_q-\sqrt{v_q-C_q+1}.$$
Now
$$C_q=c\left(q+\frac1{q+1}\right)\ln(q+1)=cq\ln q+O(1),$$
so
$$v_q-C_q+1=q^2+q-cq\ln q+O(1)$$
and, by the binomial expansion,
$$\sqrt{v_q-C_q+1}=q+\frac12-\frac c2\ln q+o(1).$$
Consequently
$$\boxed{h(N_q)-\sqrt{N_q}\ge\frac12+\frac c2\ln q+o(1)}.$$
Every cut satisfies $k_q\le N_q$, while the displayed upper bound on $N_q$ gives $N_q\le q^2+O(q\log q)$. Consequently $\ln N_q\asymp\ln q$, so the excess is $\Omega(\log N_q)$ along the infinite sequence $N_q$. The logarithm is natural; changing its base changes $c$. If one additionally assumes $G_q=cq\ln q+O(1)$, rather than merely a lower bound, then the stronger relation $\ln N_q=2\ln q+O(1)$ also holds, but it is not needed here.

This is the advertised lower-order improvement of the lower construction. **Scope warning:** it does not, without an additional argument about the gaps between eligible lengths, give the same $\Omega(\log N)$ assertion for every integer $N$. A nonmaximal or smaller gap only makes $N_q$ larger and weakens the numerical excess.

## 4. Subgroup and arithmetic-progression attack

No easy structural mechanism forcing bounded gaps was found. The following apply to **every** $(v,k,1)$ cyclic difference set, not only Singer sets.

1. **No proper subgroup coset.** If $D\subseteq a+H$ for a proper subgroup $H<\mathbb Z/v\mathbb Z$, then every difference of elements of $D$ lies in $H$. A nonzero residue outside $H$ would have no representation, contradicting $\lambda=1$. Unit dilates have the same property.
2. **No nonzero translation period for $k\ge2$.** If $D+t=D$, then for every $d\in D$ the ordered pair $(d+t,d)$ represents $t$. This gives $k$ representations of the same nonzero residue, contradicting $\lambda=1$.
3. **No nontrivial modular three-term AP for $k\ge3$.** If $x,x+s,x+2s\in D$ with $s\ne0$, then $(x+s)-x=(x+2s)-(x+s)=s$ gives two ordered representations. Thus a full arithmetic progression cannot be responsible for small gaps.

REPAIR: These observations rule out only those proposed obstructions; they do not supply a positive $\log q$ lower bound and do not rule out an unrelated bounded-gap family. The next attack must use actual distribution information or produce such a family, rather than infer either outcome from nonperiodicity alone.

## 5. Named cross-worker replays and auxiliary correction

* **m6 cuts, replayed by m4.** The independent checker `../m4/replay_m6_cuts.py` did not import m6 code. It proved each supplied $D$ planar, enumerated all 1,332 units and all 25,284 gaps, checked both Sidon criteria and the exact endpoints, accepted all eight valid certificates, and rejected all eight false ones. Its JSON and log record the per-$q$ counts. Scope: supplied $D$, not a fresh finite-field construction.
* **m2 witnesses, replayed by m6.** Separate set-based code recomputed the planar property and all unit-gap extrema for every published witness at $q=2,3,4,5,7,8,9,11$: 86 sets, all matching the claimed $A$ values and maximizing/minimizing units. Independent combination enumeration at $q\le5$ exactly matched the complete normalized lists and counts $2,4,2,10$. This replay does **not** certify m2's DFS exhaustiveness at $q=7,8,9,11$, affine-orbit counts, or absence at $q=6,10$.
* **m4 multiplier reduction, replayed by m6.** For canonical $D$ with $q=p^e$, $\operatorname{Tr}(x^p)=\operatorname{Tr}(x)^p$ gives $pD=D$. Also $\operatorname{ord}_v(p)=3e$: certainly $p^{3e}=q^3\equiv1\pmod v$, while a smaller divisor $t\mid3e$ has $t\le3e/2$ and $0<p^t-1<v$, preventing $p^t\equiv1$. Thus $Up^jD=UD$, and one $U$ per coset of $\langle p\rangle$ suffices. Independent integer enumeration matched m4's coset counts $2,12,144,1440,19800$ at $q=4,16,64,256,1024$.
* **Unit-count correction.** At $q=1024$, $v=3\cdot7\cdot151\cdot331=1049601$, so
  $$\varphi(v)=2\cdot6\cdot150\cdot330=594000,$$
  not $297000$. The count $19800=594000/30$ is the number of Frobenius-coset representatives. m6 independently matched this reduction and directly checked $pD=D$ for its prime-$q$ trace sets at $q=5,\dots,23$; no direct GF(16)/GF(64) trace run is claimed.

## 6. Artifacts and reproducibility

* `audit_rawgap.py`, `rawgap_audit.csv`, `rawgap_audit.json`: exact gap/cut data and high-precision decimal labels.
* `valid_gap_certificates.json`, `deliberate_false_certificates.json`: accepted witnesses and deliberately rejected witnesses.
* `audit_run.log`: final complete run, including false-certificate diagnostics.
* `replay_m2_witnesses.py`, `.json`, `.log`: independent m2 witness replay with explicit exhaustiveness limits.
* `multiplier_coset_audit.py`, `.csv`, `.json`, `.log`: independent multiplier/coset and unit-count audit.
* `../m4/replay_m6_cuts.py`, `.csv`, `.json`, `.log`: m4's named second replay of the complete cut enumeration.
* `SHA256SUMS`: hashes of this directory's report, scripts, tables, certificates, and logs.

REPAIR: Preserve the distinction between generation and cut replays: coordinator/m6 independently generate the Singer sets, while m6/m4 independently audit the supplied sets and cuts. Do not describe m4's supplied-$D$ check as a second finite-field construction, or m6's witness check as a replay of m2's larger-$q$ exhaustive DFS.

NEEDS: The larger-q m2 DFS exhaustiveness remains unreplayed, and the asymptotic logarithmic raw-gap statement is OPEN; no further replay of the 25,284-cut computation is needed after m4's independent pass.
FOR THE OWNER: Keep the transfer with $N=v-G+1$ and the conditional excess formula, correct the normalized range and q=1024 unit count, and do not present the raw-gap logarithm as proved or the finite census as excluding a bounded-gap family.
