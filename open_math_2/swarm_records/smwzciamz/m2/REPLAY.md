# Replay commands (run from `.ultramath/smwzciamz/m2/`)

```bash
g++ -O3 -std=c++17 template_mrv.cpp -o template_mrv
g++ -O3 -std=c++17 template_mrv_exact.cpp -o template_mrv_exact
python3 derive314.py
python3 verify.py
```

Expected central output is 314: `240/240 directed`, `136/136 sums`; the formula-derived list is exactly the witness in `solutions.txt`. The interval line is diameter 205 and `h(206)>=16`.

Reproduce the positive template search (stops on first solution):

```bash
./template_mrv 314 4
```

Reproduce one complete negative domain (each line below may take minutes on loaded CPUs):

```bash
./template_mrv 308 6
./template_mrv 311 6
./template_mrv_exact 315 6 ruzsa
./template_mrv_exact 316 6 bose255
./template_mrv_exact 315 6 w317
```

All other rows use the same commands with v in `{308,309,310,311,315,316}`. The source-288 control is `./template_mrv 288 2`; exact-family controls are `./template_mrv_exact 272 2 ruzsa` and `./template_mrv_exact 255 2 bose255`.

Check the independent 314 certification (in m12's directory):

```bash
cd ../m12
python3 certify314.py
lean -o Witness314.olean Witness314.lean
```

Check file integrity here with `sha256sum -c mechanism314.sha256` and the broader new-file manifest `handoff.sha256`.
