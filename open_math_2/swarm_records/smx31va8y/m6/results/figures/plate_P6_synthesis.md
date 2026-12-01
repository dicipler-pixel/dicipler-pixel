# P6 — Measured growth, a proved half cap, and two exact boundaries

Credit: gap-conditioned rows, moving cut, Face Lab, One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

## Caption

**What is true.** Panel A plots every raw census value through $N=85$: no smoothing or fitted growth law. Panel B overlays the exact deletion landscape with the proved bound $R(N)\leq\lfloor h(N)/2\rfloor$; in the accepted finite table every cell is at the cap or one below it. Panel C plots every Singer and Bose maximum-deletion extremum. Its $0.4q$ and $0.6q$ lines are **measured scale guides, not proved lower bounds**; the half cap in Panel B is the proved upper statement. Panel D draws the exact S9 hypothesis region $\binom r2\geq H-1$ and $rad\leq H-1$, with $H=32$ read from the certificate. The 10 constructed finite adversaries are post-hoc; the 38 points outside the region are **not counterexamples**. Panel E compares archived and replayed C1 counts directly: the V5o observation lies outside the predeclared $\pm3$ gate, so the main run stopped. Panel F plots the exhaustive small-cell data together with the proved positivity through $M=2N-2$ and sharp zero from $M=2N-1$.

**Open on the figure's face.** The exact $T(N)/\sqrt N$ curve, sliding-curve replay, global-versus-per-ruler gap, and a position–label–separation coupling remain open. No uniform $h(N)$ claim and no prize claim is made.

## Grades and scope

- **COMPUTATION:** all census, deletion-extrema, S9 finite-replay, C1 and small-cell points. Their scopes are exactly the archived finite tables. The census source explicitly leaves named independent global replay of its new $R(N)$ values after $N=26$ pending; this plate does not erase that reservation.
- **PROOF:** the half-retention cap, the S9 adversary under its stated sufficient conditions, and the $R(N,M)$ positivity/zero boundaries.
- **POST-HOC:** S9's finite adversarial allocation, identified as such on Panel D.
- **OPEN:** asymptotic growth and the four items named above. The guide lines in Panel C are not bounds and do not close them.

The PNG embeds `SourceManifest` and `PlotData` text metadata. `plate_P6_synthesis.data.json` contains the same exact values, keyed by panel and source file, for independent auditing.

## Inputs and SHA-256

- `.ultramath/smx0te1lv/m1/MEETING_05_m1.md` — SHA-256 `a92db4c79e1a238741822eee23a97542f6721c21efa1a39bf5857cbf8eecc523` (prefix `a92db4c79e1a`)
- `.ultramath/smx0te1lv/m1/R_table_7_85.tsv` — SHA-256 `745757849458946903112a0896d49c5ba5ea138bf2bc3b51497484c14bdc2a45` (prefix `745757849458`)
- `.ultramath/smx0te1lv/m3/results/bose_extrema.csv` — SHA-256 `88c27471a35ccc0850338023710abe1994eff37fec3d0ec430ae92e13d934aa3` (prefix `88c27471a35c`)
- `.ultramath/smx0te1lv/m4/singer_extrema.csv` — SHA-256 `931b305bb59bff5a47f59c31aa5f9b112e395decc36fb6222c24287928b0bee5` (prefix `931b305bb59b`)
- `.ultramath/smx123kk2/m5/MEETING_06_m5.md` — SHA-256 `b98ea822441cda984294238d9622e65d9439b9bcde4b5bb91bfee097bb4cad6f` (prefix `b98ea822441c`)
- `.ultramath/smx123kk2/m5/results/accepted_half_full.csv` — SHA-256 `3dc5180806c73ca840ca3136040cfe1e42ec9b36139ca2699ecfc49384e5b29a` (prefix `3dc5180806c7`)
- `.ultramath/smx123kk2/m5/results/small_exact.csv` — SHA-256 `12c0f8eafc112afeb1d22ab414974ea986fe6a5a99f9e2567f06c3fb9b47dbc2` (prefix `12c0f8eafc11`)
- `.ultramath/smx1zmf8u/m1/S9_certificate.json` — SHA-256 `b55113f99b2ad69e210280e851c6d803edc91991905aa2f7457e613f6851774c` (prefix `b55113f99b2a`)
- `.ultramath/smx1zmf8u/m1/S9_replay.json` — SHA-256 `2789688baf70c85e2d82959675aa44d77f3c86ddede486080aec7b930b11a1d6` (prefix `2789688baf70`)
- `results/BOARD.md` — SHA-256 `9d79ddefc10e72412afc09e4cbbb36380dffbf5344a05fcedc8c0371c95395da` (prefix `9d79ddefc10e`)
- `results/run_orders_v1_1/BREATHING_BALLS_02_log.txt` — SHA-256 `4564f24c302f0e42d14ea1eb7b26a0da10170e1895662fb2c80cb5075a65c562` (prefix `4564f24c302f`)
- `results/run_orders_v1_1/POSITION_LABEL_SEPARATION_SCOPING.md` — SHA-256 `22ae8fa9bb199d65cb25c1f6a7041b58c8f5176e6ebb197590316226959115c2` (prefix `22ae8fa9bb19`)
- `results/run_orders_v1_1/staged/OPEN_MATH_ORDERS_v2.md` — SHA-256 `06fefaf69d5d2cfc2591fec3bdfb8f08fad71984ebaff0e5fe9faba6607e9611` (prefix `06fefaf69d5d`)

## Reproduction

Run `python3 plate_P6_synthesis.py --output-dir /new/empty/directory`. The script locates the project root, reads every input above, prints each absolute path with its SHA-256, and exclusively creates the PNG, caption, and raw-data sidecar. It refuses to overwrite any existing plate file. PNG dimensions: 1600×1000 at 200 dpi.

NEEDS: independent hall-monitor checks of all other plate families before acceptance; an owner ruling on the stopped C1 portability gate before Order 5 main runs.

FOR THE OWNER: the standing picture separates measured $\sqrt N$-scale deletion data from what is actually proved, and shows exactly where S9 ends and where the next coupling must act.
