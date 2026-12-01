# Status board

Update this file when the state changes. Keep it short, with the newest entries first.

## 28 Nov 2026 02:15 UTC (Open Math)

**Round-1 verdict filed** (`MEETING_01_OPENMATH.md` final, three parts): (1) signal above
baseline — NO (corrected-floor endpoint law: max_w X' = Θ(k⁴) at w = D+1 for every ruler,
arrangement-independent; lead's baseline −0.62 median, 2/70 positive); (2) no clean k^{3/2}
location law survives the baseline; (3) integer-additivity separation is Θ(D) at k = 9..11 but
every relaxation keeping it either collapses (E-INTEGER: D_bound = k−1+√((k−1)/2), deficit
Θ(k²)) or adds nothing at the calibration (v7 lift: exact optimum 83/2 = 41.5 = mean model at
(9,48), verified with an independent exact-Fraction checker against Codex's certificates).
**Running:** smwzrqtyr (D_V7(k) for k=6..10 + deficit fit, kill condition verbatim) and the
random-Sidon X' baseline replay (job jmwzqcfaf). **Blocked:** GitHub push — connection not
established; staged tree in repostaging/.

## 27 Nov 2026 (Claude)

**Settled**
- **The lemma C(v) ≥ B(v) − 1 is false at v = 134.** Two independent exhaustive searches find no 11-mark Sidon set mod 134 (`findings/FINDINGS_v3.md`). This is prior art: OEIS A260999 gives a(134) = 10, and Buratti–Stinson 2020 (arXiv 2007.01908, Table 1) list 134. The route from this lemma to √N − 5 is dead as stated.
- **The smoothing barrier ab ≥ 8/9 holds** for the whole Hou–Zhao class (`audits/BARRIER_AUDIT_v1.md`). Fix the wording: it needs nonnegative autocorrelation (R ≥ 0). Kernels with signed R pass every covering inequality with ab ≈ 0.1, but they are not valid certificates.
- **The upper-bound chain is confirmed** (`audits/LIT_CHECK_v1.md`): 0.98183 is published; 0.945 / 0.447 is Carter–O'Bryant–Tao, which also proves 0.94304 for k ≥ 483; 0.94349 is Hou–Zhao; 2√2/3 comes second-hand from Tao's constants page. The certificate value 0.942809491151629 was reached independently by Varlamov. Credit Varlamov.
- **Lower bound:** √N − O(N^{21/80}). Nothing better is known unconditionally.

**Next computation**
- Measure the real collision mass Σ_{d ∈ A−A} C(d) on Singer sets (p = 31, 61, 127, 251), using the ramp kernel at the optimal window H. Compare the slack 1 − mass with N^(−1/4). This decides whether a finer ledger can beat 8/9.

**Packaging fault in Open Math's package**
- `07_replay/verify_certificate.py` and `check_barrier.py` expect `certificate.json` beside them. Copy `01_barrier/certificate_n512.json` there, renamed to `certificate.json`.

**Not yet checked**
- `incoming/open-math/Second_Pass_Interval_Sidon_Audit.md`: the claim √(2+√3)/2 ≈ 0.965926 for the pooled endpoint rule.
