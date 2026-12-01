# MEETING 01 — ATLAS — m1 — Four Methods ledger

28 November 2026. **Outcome:** m16's corrected Four Methods decomposition gives a precise support-level explanation of the fourteen-mark $U$ failure, but it does **not** predict Rule-R survival or margins. The negative Rule-R statement follows from fresh exhaustive integer rescoring of all 941,206 configurations in three certified cells, not from the few displayed near-minimizers. No $h(N)$ or prize claim is made.

This uses the owner's *Sidon Four Methods* notebook and m16's correction as prior work. No novelty is claimed for the ledger. Rule-R integer prices and complete-price scans are the previous programme's work; their input certificates are copied unchanged into `inputs/`. All collision decompositions and all scores reported below were recomputed here with Python integers.

## 1. Corrected identities and their interval specialization — PROOF

For a finite set $A$ in a cyclic group, count unordered sum representations $(x,y)$ with $x\le y$, doubles included. Let $m_s$ be the representation count and define

$$S=\sum_s\binom{m_s}{2}.$$

Classify a colliding pair of distinct representations by its support:

* $H$: two doubles, $2x=2y$ with $x\ne y$ (possible only as antipodes at even modulus);
* $T$: a double and an edge, $x+z=2y$ on three distinct marks;
* $P$: two disjoint edges with equal sum on four distinct marks.

These cases are exhaustive and disjoint: two distinct edges sharing a mark cannot have equal sums. Hence

$$\boxed{S=H+T+P.}$$

This is m16's correction of the owner's odd-cycle unsigned-distance identity. As an even-modulus control, the supplied 316 near-seed has $(S,H,T,P)=(1,1,0,0)$. By contrast, on an ordinary integer interval $2x=2y$ implies $x=y$, so **$H=0$ even when the diameter is even**. The diameter $126$ below is not a cyclic modulus.

For an interval let $E$ count unordered pairs of distinct positive spans having equal length. A shared-endpoint collision is one centred progression and contributes one to $E$. A four-mark equal-sum partition

$$a<b<c<d,\qquad a+d=b+c$$

contributes exactly two, namely $b-a=d-c$ and $c-a=d-b$. Thus

$$\boxed{S=T+P,\qquad E=T+2P=S+P.}$$

In particular $S=0$ exactly when all positive differences are distinct, i.e. exactly on ordinary Sidon rulers. This is a faithful support classifier, not a new diameter inequality.

**Exhaustive checks:** `four_methods_replay.py` verifies the modular identity on all 2,046 subsets at moduli $1,\dots,10$, including antipodes, and the interval identities plus a second direct $T/P$ enumerator and the Sidon equivalence on all 8,191 anchored subsets of diameters $1,\dots,13$.

## 2. Why $U=0$ misses the fourteen-mark interior obstruction

At

$$A=(0,1,3,22,29,37,65,76,81,85,95,108,120,126),$$

the fresh replay confirms $U=0$, $(N_{27},N_{63})=(1,1)$, seven doubled lengths, and all seven collisions at rank separation two. The Four Methods decomposition is

$$\boxed{(H,T,P,S,E)=(0,1,3,4,7).}$$

Its complete support table is:

| Type | Supporting marks | Equal-sum relation | Resulting doubled lengths |
|---|---|---|---|
| $T$ | $22,65,108$ | $22+108=2\cdot65$ | $43$ |
| $P$ | $1,29,37,65$ | $1+65=29+37=66$ | $28,36$ |
| $P$ | $3,22,76,95$ | $3+95=22+76=98$ | $19,73$ |
| $P$ | $37,76,81,120$ | $37+120=76+81=157$ | $39,44$ |

Thus three four-mark parallelograms supply six of the seven collisions in linked pairs; the centred triple supplies the seventh. All their supports are interior to the endpoint test. This explains *structurally* why the two endpoint sum-free conditions can hold while $S=4$ and $E=7$ remain nonzero. The even-$v$ correction is not an extra defect here: $H=0$ on the interval.

**Scope.** The sum row $S=0$ excludes this atom, but imposing it on every atom is merely the full Sidon support condition, so this is not a new relaxation or diameter improvement. The useful instrument is the support decomposition $(T,P)$, not the claim that another scalar collision row magically strengthens the hierarchy.

## 3. Thirteen-mark control: diameter recovery is not support recovery

The script reads the prior independent $U=0$ reflection-class atoms copied into `inputs/` and recomputes every span and sum:

| $D$ | classes | $(T,P,S,E)$ | Consequence of the two caps $N_{27},N_{63}\le1$ |
|---:|---:|---|---|
| 104 | 2 | both $(0,2,2,4)$ | none survive |
| 105 | 1 | $(1,3,4,7)$ | none survives |
| 106 | 13 | table in `four_methods_replay.out` | nine survive; exactly one is Sidon |

At $D=106$ the unique cap survivor with $S=0$ is the genuine ruler $(0,2,5,25,37,43,59,70,85,89,98,99,106)$; the other eight cap survivors have positive $S$. The complete $T/P$ table is retained because the summary $(S,E)$ alone loses support information. This independently confirms that the successful $D\ge106$ certificate does not assert rigidity at $D=106$.

## 4. Rule-R margins: exact full-cell test — COMPUTATION

For each archived integer price vector, the script evaluates

$$\sum_d u_d(N_d-1)+\sum_{i,a,d}w_{i,a,d}\mathbf 1\{x_i=a\}(N_d-1)$$

in integer arithmetic on every anchored ordered configuration. It verifies the complete configuration count and certified minimum before computing $(T,P,S,E)$.

The 24 atoms displayed beside the archived scans initially look promising: no two with different displayed scores share $(T,P,E)$. Expanding to the full cells destroys that pattern.

| Cell; scale $Q$ | Configurations | Certified minimum; complete argmin count | Winner $(T,P,E)$ | Range of scores with that same signature | Signatures whose scores vary |
|---|---:|---:|---|---|---:|
| $(6,16)$; $1000$ | 1,365 | 34; 14 argmins | eight signatures | examples below | 21 / 24 |
| $(7,24)$; $10000$ | 33,649 | 34; 2 argmins | $(2,3,8)$ | 34 to 1,899 over 1,796 atoms | 54 / 64 |
| $(8,33)$; $10000$ | 906,192 | 2; 2 argmins | $(4,3,10)$ | 2 to 754 over 16,962 atoms | 119 / 125 |

Explicit counterexamples to a deterministic ledger rule are:

* $(7,24)$: $(0,2,7,11,16,20,24)$ and $(0,3,4,7,8,9,24)$ both have $(T,P,E)=(2,3,8)$, but scores 34 and 1,899 respectively.
* $(8,33)$: $(0,2,4,12,20,22,28,33)$ and $(0,3,4,8,10,12,13,33)$ both have $(T,P,E)=(4,3,10)$, but scores 2 and 754 respectively.
* $(6,16)$: $(0,3,6,12,15,16)$ and $(0,1,3,4,5,16)$ both have $(T,P,E)=(2,2,6)$, but scores 34 and 412 respectively.

The coarser $S=T+P$ envelope is nonmonotone and order-dependent. At $(8,33)$, the successive minima for $S=1,\dots,8$ are $5,4,4,3,3,4,2,6$; the winners therefore do not minimize collision count. At $(6,16)$, minimizers occur at several $S$ values, while $S=1$ has minimum 35.

**Scoped conclusion.** The corrected ledger explains collision *type and support*, but $(T,P,S,E)$ does not determine which configurations attain the conditioned-budget minimum. In particular, the pattern in the eight displayed near-minimizers was selection bias. Rule-R prices retain physical slot and mark-location information that these aggregates discard. No claim is made that ledger data can never augment a future joint row family; the tested standalone prediction is false on these complete cells.

## 5. The 399-atom $(9,51)$ item — UNRESOLVED, with one universal consequence

**PROOF, conditional only on every atom being non-Sidon:** every such atom has $S\ge1$ and $E\ge1$, so an all-non-Sidon law obeys $E[S]\ge1$ and $E[E]\ge1$. The ledger supplies no 399 count, no weights, and no explanation of the endpoint objective. Adding $E[S]\le0$ would simply force honest support.

The cited 399-atom coordinates and `audit2` replay are not present in the staged artifacts; the prior independent audit also recorded this packaging defect. Therefore no per-atom $T/P$ histogram or weighted ledger certificate for that law is asserted here.

A replication anomaly is retained separately in `nine51_lp*.py`, `nine_panel_lp*.out`, and `nine51_dual_scan.out`: a fresh **floating** LP on the literal full-one-mark/base-band-one reading, using all 8,302 oriented $D=51$ base atoms, reproduces the cap 43 and exactly 398 genuine reflection classes, yet returns maximum non-Sidon mass zero at $L=43$ (and zero in the two published comparison cells). This is **not an exact certificate and not a refutation** of the verified 399-law: the missing coordinates may use different semantics, and the anomaly needs coordinator review. It is excluded from every conclusion above. The smallest reliable next test is to run `four_methods_replay.py` on the actual 399 coordinates once staged, not to infer them from the prose.

## 6. Grade ledger and replay

| Item | Grade and scope |
|---|---|
| $S=H+T+P$; interval $S=T+P$, $E=T+2P$; Sidon equivalence | **PROOF**, general finite algebraic identities |
| 2,046 modular and 8,191 interval identity checks | **COMPUTATION**, exhaustive stated finite domains |
| Fourteen-mark $(T,P,S,E)=(1,3,4,7)$ and support blocks | **PROOF** from the displayed identities + exact finite computation |
| Thirteen-mark cap-survivor table | **COMPUTATION**, prior complete atom inputs freshly rescored |
| Rule-R non-prediction | **COMPUTATION**, exhaustive at $(6,16),(7,24),(8,33)$ only |
| 399-atom per-support analysis | **UNKNOWN**, source coordinates unavailable; float-LP anomaly not a verdict |
| Asymptotic exponent, $h(N)$, prize | **NO CLAIM** |

Run from this member directory:

```bash
python3 four_methods_replay.py > four_methods_replay.out
python3 rule_r_ledger_census.py 6 16 > rule_r_ledger_census_6_16.out
python3 rule_r_ledger_census.py 7 24 > rule_r_ledger_census_7_24.out
python3 rule_r_ledger_census.py 8 33 > rule_r_ledger_census_8_33.out
```

The final census took about 148 seconds here. Main raw artifacts are `four_methods_replay.{py,out,json}`, `rule_r_ledger_census.py`, and `rule_r_ledger_census_{6_16,7_24,8_33}.{out,json}`. Input provenance is preserved under `inputs/`.
