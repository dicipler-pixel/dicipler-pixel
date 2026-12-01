# m12 exact constraint, census, and certification handoff

## Outcome and scope

This direction did **not** find a new cyclic ruler and did **not** prove modulus-wide nonexistence for any target. Its completed outputs are:

1. Two exact CP representations and a compact SAT representation, all regression-tested on objects known to satisfy them.
2. Exact fixed-coordinate Hamming-shell exclusions at 311 and 316.
3. Complete deletion/unit/cut censuses for several newly generated finite-field families.
4. Independent Python and Lean 4 certification of the **314 target closed by m2 and m6**.
5. A lossless normalization and parity reduction for the even-target SAT searches.

All timeout results below are `UNKNOWN`, never negative evidence. All completed negative statements are restricted to their explicitly listed finite domains.

## 1. Coverage map

| Source/instrument | What m12 did | Remaining gap |
|---|---|---|
| `Open_Math_Swarm_Brief.md` | Read in full before computation. | None for the brief. |
| Buratti–Stinson, arXiv:2007.01908v2, Sections 1–3 | Read definitions, existence context, leave/parity Lemma 3.5 and Theorem 3.6 in the primary HTML. | Later OOC/design sections were not needed for the encodings. |
| OEIS A004136 | Checked the published 255/273/307 extremal examples and proved the 273/307 examples are affine-equivalent to the Singer seeds already in use (`orbit_compare.py`). | This rejects duplicate orbit construction, not other Singer orbits in general. |
| Controls 312/319 | Independently rechecked 240 directed residues and 136 sums in every new checker, then used affine presentations to regression-test CP/SAT. | No new optima claimed. |
| Atlas and remaining notebooks | Not comprehensively surveyed by m12; this run concentrated on exact computation and certification. | Other directions' handoffs must supply that coverage. |

Primary-source links used: https://arxiv.org/abs/2007.01908 and https://oeis.org/A004136 .

## 2. Claim ledger

### 2.1 Exact representations (PROOF)

**Sorted-mark model.** Let $0=x_0<\cdots<x_{15}<v$. For each unordered pair $i<j$, put $d_{ij}=x_j-x_i$. Its two directed residues are $d_{ij}$ and $v-d_{ij}$. Thus the 240 directed residues are distinct iff the 240 entries $d_{ij},v-d_{ij}$ are all different. This is implemented in `cp_oriented.py`, without modular constraints.

**Gap/arc model.** Let $g_0,\ldots,g_{15}>0$ sum to $v$. Every directed difference is the sum of a proper nonempty cyclic block of gaps, and every such block gives a directed difference. There are $16\cdot15=240$ proper blocks. Hence one all-different constraint on all their sums is exact (`cp_gaps.py`). The gaps are pairwise distinct, so rotation puts the unique minimum at $g_0$; reflection permits $g_1<g_{15}$.

**Why 136 sums need no extra CP constraint.** A collision between two distinct unordered sums, doubles included, rearranges to a collision of directed differences. Conversely a directed difference collision rearranges to a sum collision; if the two sum multisets were equal, the original directed pairs would agree. For even $v$, the double-double case $2a=2(a+v/2)$ is the antipodal case, already excluded by two copies of the residue $v/2$. Thus the exact directed models also enforce the brief's 136-sum convention, as independently checked on outputs.

**Lossless $0,1$ normalization (PROOF).** A 16-mark ruler has 240 directed residues and leaves $v-241$ nonzero residues unused. At every requested target,

| $v$ | $\varphi(v)$ | $v-241$ |
|---:|---:|---:|
| 308 | 120 | 67 |
| 309 | 204 | 68 |
| 310 | 120 | 69 |
| 311 | 310 | 70 |
| 314 | 156 | 73 |
| 315 | 144 | 74 |
| 316 | 156 | 75 |

So some directed difference $d=b-a$ is a unit. The affine map $x\mapsto(x-a)d^{-1}$ sends $a,b$ to $0,1$ and preserves Sidonicity. SAT and oriented CP may therefore include both marks 0 and 1 without loss. This is not an assumption that every adjacent gap equals 1.

### 2.2 Even-modulus parity reduction (PROOF, with primary source)

Buratti–Stinson Lemma 3.5 and Theorem 3.6 apply at $k=16$. Writing $v=240+2\ell$ and enumerating the theorem's integer $i$, each of $v=308,310,312,314,316$ has admissible discriminants $D\in\{0,4,16,36,64\}$. Consequently the number $a$ of even marks lies in $\{4,5,6,7,8,9,10,11,12\}$. The explicit $(i,D)$ rows are:

| $v$ | $\ell$ | $(i,D)$ |
|---:|---:|---|
| 308 | 34 | (13,0),(14,4),(17,16),(22,36),(29,64) |
| 310 | 35 | (13,0),(14,4),(17,16),(22,36),(29,64) |
| 312 | 36 | (14,0),(15,4),(18,16),(23,36),(30,64) |
| 314 | 37 | (14,0),(15,4),(18,16),(23,36),(30,64) |
| 316 | 38 | (15,0),(16,4),(19,16),(24,36),(31,64) |

This gives no nonexistence result. It gives a valid SAT restriction.

Moreover $a\le8$ is lossless in the $0,1$-normalized search. If $v$ is even and $d=a-b$ is the unit used above, reversing the ordered pair gives the alternate normalization through $-d$. Since $d$ is odd, $a,b$ have opposite parities, and the two translations complement the number of even marks between $a$ and $16-a$. The set $\{4,\ldots,12\}$ is symmetric, so an exhaustive search need only split into $a=4,5,6,7,8$.

### 2.3 CP/SAT computations (COMPUTATION; finite status)

`validate_models.py` fixes affine presentations of both controls in both CP models and obtains positive solutions. The normalized 312 set has even-mark count 6, compatible with the parity theorem.

For the fixed 311 seed

```
A311 = [0,1,28,31,44,46,52,102,107,116,127,139,149,156,175,273]
```

which independently has 238/240 directed residues and 135/136 sums, `cp_near.py` returned `INFEASIBLE` at replacement radii 1, 2 and 3. Radius 3 finished in 161.23 s, 211650 branches, 33102 conflicts. Scope: only coordinate sets retaining at least 13 marks of `A311`.

For the fixed 316 seed

```
A316 = [0,24,39,49,61,69,80,101,107,124,158,167,171,172,174,200]
```

which has 239/240 directed residues, 135/136 sums, and the sole antipodal defect $\{0,158\}$, `INFEASIBLE` was returned at radii 1,2,3,4. Radius 4 finished in 255.85 s, 333006 branches, 62736 conflicts. Scope: only sets retaining at least 12 marks of `A316`. Radius 5 timed out at 300 s and is `UNKNOWN`. An independent complete negative therefore ends at radius 4 in this handoff.

Unrestricted gap, oriented, and SAT runs also timed out. In particular a 180 s gap run at 308, a 300 s near-hint oriented run at 316, global SAT runs, and all five 60 s parity cases at 316 are `UNKNOWN`. A 60 s unrestricted run at the satisfiable 312 control also failed to reconstruct a ruler, motivating the decision not to extend identical global runs.

The SAT model uses $y_a$ for marks and $e_{ab}\leftrightarrow y_a\wedge y_b$ for pairs. Sequential at-most-one constraints cover every circular distance except $v/2$; antipodal pair variables are fixed false. Totalizer cardinality fixes 16 marks. Fixed-control 312/319 formulas return SAT and independently yield 240/240 and 136/136. No timed-out formula is claimed unsatisfiable.

### 2.4 Complete finite-field/lift censuses (COMPUTATION with complete declared domains)

For a normalized subset of a modular Golomb ruler, ordinary positive integer differences are distinct. If its span is below target $v$, collision modulo $v$ occurs precisely when two positive differences sum to $v$. The C++ checker nevertheless directly inserts every residue $p$ and $v-p$ into a seen array. Shapes with span $\ge316$ are skipped before scoring because they lie outside every target's declared lift domain.

| Family | Complete declared transformation domain | Hits | Best directed counts $(308,309,310,311,314,315,316)$ |
|---|---|---:|---|
| Eight Ruzsa 16-mark seeds at 272, all 128 units and 16 cuts for each | $8\cdot128\cdot16=16,384$ per target | 0 | 231,234,235,234,235,234,235 |
| Bose19 $(360,19)$, all 969 three-deletions, 96 units, 19 cuts | $1,767,456$ | 0 | 230,230,232,230,233,232,233 |
| Singer19 $(381,20)$, all 4,845 four-deletions, 252 units, 20 cuts | $24,418,800$ | 0 | 232,232,230,234,232,234,231 |
| Bose23 $(528,23)$, all 245,157 seven-deletions, 160 units, 23 cuts | **$902,177,760$** | 0 | 224,228,226,226,224,228,226 |

The bold total corrects an initial typed report; the machine JSON/log and independent arithmetic agree on 902,177,760. These are restricted-domain exclusions, not target nonexistence. Best-directed counts do not include shapes outside the strict span-below-$v$ transport domain. Detailed eligible counts and exact best witnesses are in each `transport_*.json`.

The base seeds were independently generated in `field_seeds.py` and passed full directed/sum audits. Their primitive relations and marks are retained in `field_seeds19.json` and `bose23.json`. An early reading showed larger-base small-span lifts becoming worse, so a much larger Singer23 census was killed before execution; this is a resource/mechanism decision, not a proof about that uncensused family.

### 2.5 Target 314 positive (COMPUTATION + kernel-checked PROOF objects)

The m6 presentation

```
A = [0,3,41,87,136,143,163,173,197,206,208,266,270,288,289,302]
```

and m2 presentation

```
B = [0,58,62,80,81,94,106,109,147,193,242,249,269,279,303,312]
```

both pass m12's independent row-by-row Python checker: 240/240 nonzero directed residues, 136/136 sums including doubles, 120 distinct circular chords and no antipodal pair. The exact identification is `sort(B + 208 mod 314) = A`; the reverse direction initially tested was wrong and was corrected before posting certification.

`Witness314.lean` directly certifies both coordinate lists separately. Each theorem asserts list length 16, directed-list length 240, `Nodup`, zero absent, sum-list length 136 and `Nodup`. The successful command is

```
lean -o Witness314.olean Witness314.lean
```

`#print axioms` reports exactly `[propext, Quot.sound]` for both `Cyclic314.witness314` and `Cyclic314.witness314M2`: no `sorryAx`, no `native_decide`, and no `Classical.choice`. See `Witness314.log`.

This closes the **314 finite target** for the team; it is not a discovery by m12 and is not a proof that 314 is the exact maximum modulus or that other targets exist.

## 3. Replay packet

Main code and outputs are in this directory and in `m12_replay.zip`:

- exact models: `cp_cyclic.py`, `cp_oriented.py`, `cp_gaps.py`, `cp_near.py`, `sat_circular.py`, `parity_partition.py`;
- control tests: `validate_models.py`, `model_validation.log`, `sat312_fixed.json`, `sat319_fixed.json`;
- shell evidence: `near311r3_long.json`, `near316r4.json`, `near316r5.json` (`UNKNOWN`), and corresponding logs;
- field construction/census: `field_seeds.py`, `field_seeds19.json`, `field_transport.cpp`, `ruzsa_census.py`, `ruzsa_census.json`, `transport_bose19.txt.json`, `transport_singer19.txt.json`, `transport_bose23.txt.json`, their logs and `transport_hashes.txt`;
- 314 certification: `certify314.py`, `certificate314_m12.json`, `certificate314_m12.log`, `certificate314_m12.directed.txt`, `Witness314.lean`, `Witness314.log`;
- final manifest: `SHA256SUMS`.

Rebuilding the field searches:

```
python3 field_seeds.py
# bose23.txt is generated by the retained invocation recorded in shell history/report JSON.
g++ -O3 -std=c++17 -pthread field_transport.cpp -o field_transport
./field_transport bose19.txt 4
./field_transport singer19.txt 4
./field_transport bose23.txt 4
```

`bose23.txt` itself is included so its JSON generation step is not a replay dependency. `field_transport` performs no probabilistic or off-by-one early-exit pruning. The only pre-score skip is the proved domain exclusion `span >= 316`.

## 4. Research inheritance

- A correct exact model is not enough: unrestricted CP/SAT failed even to reconstruct a known satisfiable control quickly. Preserve control benchmarks before interpreting long runs as evidence of absence.
- Hamming-constrained CP is much more effective than unrestricted CP, but timeout growth at radius 5 makes it inferior for larger shells. Use specialized increasing-complement DFS for larger repairs, with a separately audited remaining-position count.
- The direct finite-field unit/cut orbit misses per-mark rounded templates. Independently, the team's 314 witness came from a rounded Bose–Chowla 288 template and was absent from the direct-lift hits. **Per-position carries, not just cut slack, are a real construction mechanism.**
- Larger finite-field moduli were not automatically richer in the useful regime: within strict small spans their best target counts deteriorated. Do not scale up source $q$ merely because more deletion masks become available.
- OEIS's explicit 273/307 examples are not new orbits relative to the team's Singer seeds; check canonical affine representatives before another census.
- The parity theorem provides exact global restrictions but did not make the SAT case finish. Splitting the search is not an exclusion unless every case terminates `UNSAT`.

## 5. Final assessment / four expedition questions

1. **What changed for the prize problem?** Nothing m12 did changes the asymptotic Erdős interval estimate. Finite cyclic certificates are lower-bound construction examples, not interval smoothing arguments. The certified 314 ruler may be unwrapped to an interval Sidon set, but one finite example cannot affect the $O_\varepsilon(N^\varepsilon)$ question.
2. **Which finite targets closed?** The team closed **314**, independently found by m2 and m6, and m12 supplied independent Python and kernel-checked Lean certificates. This direction closed none of the other six targets globally.
3. **What did an instrument reveal that direct counting missed?** Exact arc/gap bookkeeping and unit/cut census scope expose *where witnesses cannot lie*; the 314 success simultaneously exposes their limitation. Direct unit/cut transport omitted the per-mark rounding carries required by the rounded-template witness. The even parity count supplies a second, global restriction invisible in a local collision count.
4. **Smallest decisive test ahead?** Replay the corrected rounded-template searches with the off-by-one pruning fix and a positive control, then split the next target by its exact residue/parity cases. In the SAT line, the smallest well-posed next computation is to complete—not time out—the five cases $a=4,5,6,7,8$ at one even target. Any reported global negative requires all five `UNSAT`; anything less remains open.
