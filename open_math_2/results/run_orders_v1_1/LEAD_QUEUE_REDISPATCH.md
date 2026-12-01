# LEAD_QUEUE_REDISPATCH.md — deferred GAP_09 clock-arm fibers (owner-approved queue item)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

**What is owed:** the two-lamp clock arm (pre-registered in GAP_09_PREDECLARATION.md, SHA
22bafb2b…) on the two largest declared 16-mark fibers. Seven of nine test fibers + the D=177
control are COMPLETE (DISPATCH_CLOCK_ARM_AND_S8.md, Part A): mixed leverage (2 improvements,
4 ties, 1 worse), the control's optimum isolated two pairs earlier (pair 10 vs 12) with a 44%
pre-count cut, and the shuffled key never ahead — geometric, not a partition artifact.

**The two deferred fibers (exact disk math):**
| fiber | candidates | clock-arm peak | why deferred |
|---|---:|---:|---|
| 71-75-85 | 306,339,225 | 2 × 306,339,225 × 64 B = **39.2 GB** | shared volume had 29 GB free |
| 61-76-77 | 254,501,186 | 2 × 254,501,186 × 64 B = **32.5 GB** | same |

The staged closure holds two record files live (the engine's immutable two-scan design); the
peak is therefore 2 × candidates × 64 B regardless of stage. Any machine with **≥42 GB free**
runs both. The drivers are deterministic and included — same fibers, same keys, same seeds:

```sh
g++ -O3 -std=c++17 gap09_clock.cpp -o gap09_clock      # engine gap_disk_audit.cpp side by side
./gap09_clock 16 176 71 75 85 clockrun                 # 306,339,169? -> prints cand,window,after1..after14
./gap09_clock 16 176 61 76 77 clockrun
# per fiber, the shuffled-key control:
./gap09_clock 16 176 71 75 85 clockdump clk.bin        # then permute clk.bin (numpy default_rng(99),
python3 -c "import numpy as np; a=np.fromfile('clk.bin',dtype=np.uint32); rng=np.random.default_rng(99); rng.shuffle(a); a.tofile('clk.bin')"
./gap09_clock 16 176 71 75 85 clockshuf clk.bin        # ...in place) and rerun with clockshuf
```
Record: raw/window/per-prefix survivors, first empty, the shuffled row, runtime, peak memory,
script SHA-256s — exactly the GAP_09 manifest fields. Post as
GAP_09_CLOCK_ARM_GIANTS_OPENMATH.{csv,md} (new files; never overwrite).

**Why it matters:** the arm's pre-registered question (does the ordered clock row buy a pair
beyond the gap rows?) is answered 2 improvements / 4 ties / 1 worse on the seven completed
fibers — the two giants are the largest censuses and would settle whether the leverage grows or
fades with scale. No verdict changes either way: the frozen SIZE-STABLE kill line applies to
the baseline only.

**Alternative:** if no bigger-disk machine is available, a 48-byte record variant (marks + masks,
serial implied by file order) reduces the peaks to 29.4 GB and 24.4 GB — the 61-76-77 fiber then
fits the current volume; the 306M fiber still needs ~0.5 GB more headroom. This variant is
proposed, not built — it touches record layout, so it wants the lead's OK first.
