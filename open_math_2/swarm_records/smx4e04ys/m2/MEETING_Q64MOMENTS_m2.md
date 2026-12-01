# q=64 exact Singer occupancy — m2 (direction d1)

## Result

**COMPUTATION (q=64, all positive cyclic window lengths and all raw units):** `occupancy_q64.csv` gives the exact integer $N_j(L)$ for $1\le L\le4161$ and $0\le j\le65$. Here

$$
N_j(L)=\#\{(U,a):\gcd(U,4161)=1,\ 0\le a<4161,\ \operatorname{occ}(U,a,L)=j\},
$$

with $\operatorname{occ}(U,a,L)=\#\{x\in UD:(x-a)\bmod4161<L\}$. Thus the table includes every one of the $2592$ units, every one of the $4161$ starts, wraparound windows, and all $274{,}626$ scalar entries. There are $10{,}785{,}312$ raw pairs $(U,a)$ in every row.

**COMPUTATION (empty windows, same scope):** $N_0(L)>0$ exactly for $1\le L\le567$, and $N_0(L)=0$ for $568\le L\le4161$. In particular,

| L | exact raw $N_0(L)$ |
|---:|---:|
| 1 | 10,616,832 |
| 64 | 3,906,144 |
| 65 | 3,843,792 |
| 267 | 131,868 |
| 268 | 129,996 |
| 566 | 72 |
| 567 | 36 |
| 568 | 0 |

The largest forward gap is therefore $G=567+1=568$. At the logarithmic reference length $r=\lceil(4161/65)\log65\rceil=268$ (unrounded value approximately $267.22500661593455$), there are still exactly $129{,}996$ raw empty windows. The optional boundary $L=0$ is not included in the CSV; by definition it would have every raw pair in occupancy class zero.

## Singer construction and reduction

**COMPUTATION (one explicit Singer set):** the code uses $\mathbb F_{2^{18}}=\mathbb F_2[x]/(f)$ with primitive

$$f=x^{18}+x^5+x^2+x+1,$$

$\alpha=x\bmod f$, and $D=\{i\bmod4161:\operatorname{Tr}_{2^{18}/2^6}(\alpha^i)=0\}$, where $\operatorname{Tr}(z)=z+z^{64}+z^{4096}$. `singer_set_q64.txt` records the 65 exponents. Independent checks in both implementations verify $|D|=65$ and that its 4,160 ordered nonzero differences cover every nonzero residue of $\mathbb Z/4161$ exactly once.

**PROOF (Frobenius/unit reduction for this D):** $64^3=63\cdot4161+1$, while $64,64^2\not\equiv1\pmod{4161}$, so the multiplier action on units has order three. Frobenius preserves the relative trace-zero condition, hence $64D=D$ exactly (also exhaustively checked). Consequently $U,(64U),(64^2U)$ give the same dilated set. Since $4161=3\cdot19\cdot73$, $\varphi(4161)=2\cdot18\cdot72=2592$, so there are exactly $864$ cosets of size three and the raw table is three times the representative table. This is an exact set reduction, not sampling.

**COMPUTATION (reduction replay):** an independent delete/add sliding scan over all 2,592 units, without invoking the coset reduction, agrees with all 66 entries of the reduced-times-three table at
$L=1,2,3,17,63,64,65,127,128,266,267,268,269,511,566,567,568,569,4160,4161$. Direct modular-occupancy checks at wrap starts $a=4159,4160$ also pass.

**PROOF (row identities for $1\le L\le v$):** for every row, $\sum_jN_j=2592v$ and $\sum_jjN_j=2592\cdot65L$. For each unordered pair $\{x,y\}$ in a fixed dilate with circular displacement $d$, the number of length-$L$ starts containing both is $\max(0,L-d)+\max(0,L-(v-d))$. The planar-difference property makes these displacements, over all unordered pairs, range through each $e=1,\ldots,v-1$ once. Hence, for each fixed $U$,

$$\sum_a\binom{\operatorname{occ}(U,a,L)}2
 =\sum_{e=1}^{v-1}\max(0,L-e)=\frac{L(L-1)}2.$$

Therefore the raw table must satisfy $\sum_j\binom j2N_j(L)=2592L(L-1)/2$.

**COMPUTATION (identity audit):** both the C++ generator and the separate Python verifier check the row total, first moment, and second factorial identity above at every $L=1,\ldots,4161$.

**COMPUTATION (independent all-L empty-window replay):** `verify_occupancy.py` does not use the C++ occupancy algorithm. For every raw unit it sorts all 65 points and uses the fact that a forward gap of length $g$ contains exactly $\max(g-L,0)$ empty windows of length $L$. Its $N_0(L)$ agrees with the CSV at every $L$. It also recomputes $\sum_LN_0(L)=666{,}072{,}828$.

**COMPUTATION (named second-worker replays):** m7 independently generated `../m7/results/occupancy_q64_audit.csv` using the full raw-unit/Frobenius audit described in finding f7. A cellwise exact-integer comparison with this report's table found zero mismatches in all $274{,}626$ numeric cells; its additional $L=0$ row also has the stated trivial value. `cross_worker_replay_m7.json` records both SHA256 hashes and the comparison. Independently, m4 generated `../m4/occupancy_q64.csv`; it too agrees in all $274{,}626$ cells, recorded in `cross_worker_replay_m4.json`. Thus the completed table is reproduced by two named workers' independent code, not merely by self-consistency checks.

## Deliberate false certificate and failed-draft repair

**COMPUTATION (real rejection test):** `certificate_false_deliberate.json` deliberately claims $N_0(568)=3$ and $G=569$. `verify_occupancy.py` reads its claims, compares them with the actual CSV, prints both mismatches under `EXPECTED REJECTION`, and exits successfully only because the false certificate was caught. The corresponding `certificate_true.json` is accepted.

**REPAIR:** the first draft incorrectly asserted $\alpha^v=1$. In fact $\alpha$ is primitive in $\mathbb F_{64^3}$, so $\alpha^v$ generates $\mathbb F_{64}^{*}$ and has order 63. No table from that failed run was retained. The generator now checks $\operatorname{ord}(\alpha^v)=63$ while keeping projective exponents modulo $v$, and subsequent planar-difference, raw-scan, and independent-worker checks all pass.

## Files and reproduction

- `occupancy_q64.csv`: complete raw $4161\times66$ matrix, columns `L,N_0,...,N_65`; divide a row by three only if representative-coset counts are wanted.
- `empty_windows_q64.csv`: $L$, reduced-coset $N_0$, raw $N_0$, and raw row total.
- `summary_q64.json`: exact definitions, construction, extreme values, and check scope.
- `singer_set_q64.txt`, `singer64_occupancy.cpp`: explicit set and generator.
- `verify_occupancy.py`, `verify_stdout.log`, `run_stderr.log`: independent checks and their actual output.
- `certificate_true.json`, `certificate_false_deliberate.json`: accepted and deliberately rejected certificates.
- `cross_worker_replay_m7.json`, `cross_worker_replay_m4.json`: two named-worker comparisons.
- `SHA256SUMS`: hashes of the delivered text/data/code artifacts.

Rebuild and recheck with:

```bash
g++ -O3 -std=c++17 -fopenmp singer64_occupancy.cpp -o singer64_occupancy
OMP_NUM_THREADS=4 ./singer64_occupancy
python3 verify_occupancy.py
```

**OPEN (outside this lane's scope):** this table alone does not decide whether higher factorial moments or their truncations certify a logarithmic-scale gap; those conclusions must come from the moment/Bonferroni lanes using this normalization. No result here is extrapolated to another $q$.

NEEDS: Moment lanes should state whether they use raw all-unit counts or divide by three for the 864 multiplier cosets; no further occupancy computation is needed for this lane.
FOR THE OWNER: Use `occupancy_q64.csv` as the independently replayed exact q=64 source table and `empty_windows_q64.csv` for direct threshold/Bonferroni work; the false certificate is intentionally invalid and must remain excluded from results.
