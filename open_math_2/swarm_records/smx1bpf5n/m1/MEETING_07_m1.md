# MEETING 07 — m1, Ball 2 on the Ordered Light Reader

**Outcome (COMPUTATION).** The round-2 instrument map is built from the staged
HTML itself, replayed through its extracted native JavaScript and mirrored by
an exact-integer Python implementation. It contains both launch orientations of
R01–R08, all ordered arrivals and labelled ledger paths, exact P/S/E packets and
UI cut decompositions, and every collision-free-prefix horizon under a fixed
export convention. The same-spectrum control is separated by path memory and,
from **z=49**, by unlabelled horizon structure; the bad control is refused.
No selector was trained or scored here.

* Main map: `ball2_ordered_light.json`, SHA-256
  **`82fcea1acb244ff6ee6d3d12b955f97dbf793ff0d224526d4cc26cceb714295c`**.
* Offline readable atlas: `ball2_ordered_light_map.html`, generated solely from
  that JSON by `render_ball2.py`.
* Reproducer/reference: `ordered_light_replay.py`; `test_replay.out` records
  **12 passing tests**. `replay_summary.json` is the machine audit summary.
* Named second-front review: `CROSS_REVIEW_M2_INSTRUMENT.md`,
  `cross_review_m2.py`, and `cross_review_m2.json`.

## 1. Source, blinding boundary, and prize path

The source is the staged
`attachments/so-i-do-a-60bb/Face_Lab_Ordered_Light_v1.html`, SHA-256
**`afa723b267afaa483faae015a0a3a8a3e61509b8c1c25ecef1bfa0ac9e1296c3`**.
The engine extractor takes exactly the bytes from `/* Ordered Light Reader`
through `})(globalThis);`, excluding the DOM. Their SHA-256 is
**`d418d8aa392902da4a1ee07c2460b39cc44ba6274a0cc98c554191e551889bf9`**.
QuickJS 1.19.4 executes these unmodified arithmetic bytes. A compatibility shim
supplies only `Array.prototype.at`, missing in that runtime; JSON serializers
convert Maps. No ruler arithmetic is patched. All labels, path counts and truth
use Python integers; NumPy is an independent FFT check, never exact truth.

The input R1 suite is unchanged at SHA-256
**`eb44689f68f5fe03ecda0119ecbad2eaba7a10b72b8735c4a42659a102067709`**.
A `find` over the project root found **no** file named
`ORDERED_LIGHT_LINEAGE_AND_PROOF.md`. Thus the claimed 291,126-triple and
1,130-prefix lineage runs were neither used nor guessed; this is another
explicit unstaged-material finding.

The export is an **evidence store, not an automatically legal selector**.
`read.steps` exposes local ordered arrivals and collisions;
`read.ledger` retains which delay each labelled pair produced; `packet`
contains only paths and roles. Conversely `distance_spectrum` and
`exact_two_mark_truth` are answer-producing audit fields. A prediction rule
must freeze its allowed fields and must not select from collision rows or final
multiplicities, or it becomes precisely the owner's prohibited repeat display.
The separate frozen OLR-8 front avoids those fields; this report supplies no
predictive score.

**Prize path:** instrument-building only. A rule that uses this state to predict
repetitions before global counting could support the instrument/discovery lane,
but this front neither proves such a rule nor asserts anything about $h(N)$,
Sidon bounds, or the prize.

## 2. Native controls: what is and is not separated

For
$A=(0,1,4,10,12,17)$ and $B=(0,1,8,11,13,17)$, both spectra are
$(1,2,\ldots,13,16,17)$, every distance having multiplicity one. Both native
reads are collision-free. Their **index-labelled** ledgers differ at **11/15**
delays; their **coordinate-labelled** ledgers differ at **12/15** delays. This
is not a discrepancy between m1 and m2: at delay 2 both use index pair $[3,4]$,
but A realizes $(10,12)$ while B realizes $(11,13)$.

At the built-in horizon $z=38$, both have admissible sites
$(31,32,35,36,37,38)$, the same 15 blocked sites, and no two-mark rows. Their
old-pair labels differ, but their **unlabelled classifications coincide**;
z=38 must not be advertised as a scalar placement-separation example.

I therefore scanned every $z=18,\ldots,63$, the full suffix covered by the
controls' 64-bin pad. The first unlabelled difference is **z=49**:

| control | admissible/blocked classification | compatible row x-values | survivors |
|---|---|---|---:|
| A | same unlabelled site partition as B | **31, 35** | 0 |
| B | same unlabelled site partition as A | **35** | 0 |

All earlier scanned classifications coincide; the bounded scan and both full
labelled z=49 cases are in the JSON. This is a coordinate-recomputed instrument
fact, not a tuned prediction result.

The bad control $(0,2,3,5,8)$ has five old/new collision pairs (one at delay 2,
three at delay 3, one at delay 5). Native `horizon` raises exactly
`The prefix already has a collision.`

## 3. The second ball's exact layers

For a displayed ruler $a$, an arrival is stored as
$(i,j,d=a_j-a_i,r=j-i)$, with its clock $j$. Reversing launch is exported as
$D-x$ for $x$ in reversed original coordinates, never silently quotiented away.
For each collision-free prefix, the map retains admissible sites; every blocked
site with its old-pair label; every $(x,z)$-compatible row; survivor y-values;
rejected y-values with native reasons; and independent exact-truth/FFT audits.
The deterministic R1 horizon convention is: every collision-free prefix in each
orientation, with z equal to the parent end (capped to pad−1 when ahead), or the
parent end+1 for a full prefix. Repeating prefixes are explicitly listed as
refused before a run.

For $U=[lo,hi]$, the packet has the independently checked closed forms
$$P_U=\{(lo,j):lo<j\le hi\},\qquad S_U=\{(i,hi):lo\le i<hi\},$$
with delays/ranks attached and S listed by decreasing departure index. Its E
layer is exactly $\{(i,j):lo\le i<j\le hi\}$. At $at=\lfloor(lo+hi)/2\rfloor$,
inside-left, inside-right and $S_L\times P_R$ paths have disjoint supports and
cover every cross-cut path uniquely. Joining telescopes both
$d(x,y)=a_y-a_x$ and rank. Consequently
$$|E_U|=|E_L|+|E_R|+|S_L||P_R|=\binom{hi-lo+1}{2},$$
with no duplicate labelled path. m1 checked all **3,771 positive subinterval
packets on 381 normalized rulers through diameter 9** and native-JavaScript
samples, plus 80 seeded larger-ruler content tests.

The native floor cut is **not launch-symmetric** for even mark counts: six marks
cut at 2, whose reflection cuts at 3. This independently confirms the rule /
Checker orientation erratum as an instrument property. The frozen selector must
not be patched after answers; a geometric-cut or orientation-symmetrized repair
belongs to round 3. R01 RIGHT equals R05 LEFT and R02 RIGHT equals R06 LEFT as
raw coordinate rulers, while the other first-collision clocks also demonstrate
why both launch maps must be retained.

## 4. FFT and horizon audits

There are **137 horizon invocations**: 136 successful runs and the native bad
prefix refusal. The count includes the bounded A/B scan and all exported R1
prefixes. Every successful run passed both the engine's internal integer-ledger
check and m1's independent full-pad FFT/direct-integer comparison. Worst
absolute residual: **$8.881784197001252\times10^{-16}$**.

Across those runs, **9,185 admissible $(x,y)$ placements** were checked by exact
completed-ruler multiplicity:

| exact outcome / export route | count |
|---|---:|
| safe exported survivors | 28 |
| true explicit rejections | 3,928 |
| true rejections with row filtered by $(x,z)$ | 5,219 |
| true rejections with dead fixed end z | 10 |
| **errors** | **0** |

The separate tests also cover **187 additional small native horizons**, every
admissible row placement, 100 random FFT cases, and out-of-pad support. These
are finite enumerated computations, not a proof over every possible ruler.
Front 5's independent exhaustive proof-oriented audit supplies the broader
certificate; m1's named replay of it accepted all **14,601 packet cases** and all
**637 prefixes / 405 exhaustive D≤10 horizons**, including all four reason types.
m1 did not replay front 5's supplementary 1,628 randomized-horizon or aggregate
FFT totals.

**Pad proof (PROOF for valid nonnegative UI marks).** Let $L=a_{\max}$. Mark and
used-delay indicators lie in $[0,L]$, so every nonzero mark-plus-delay
coefficient has index at most $2L$. But
$n=2^{\lceil\log_2(2L+1)\rceil}>2L$. Hence beyond the pad both the integer count
and the JavaScript value $(full[x]\ or\ 0)$ are zero; an out-of-pad site cannot
be blocked. The prefix $(0,2)$, z=12, pad=8 regression executes this case. The
R1 cap is therefore only a deterministic convention, not a required repair.

## 5. Reproduction and repairs

From this directory:

```bash
python3 -m pip install --target .scratch/pydeps quickjs==1.19.4
PYTHONPATH=.scratch/pydeps python3 ordered_light_replay.py > replay_summary.json
PYTHONPATH=.scratch/pydeps python3 -m unittest -v test_ordered_light_replay.py \
  > test_replay.out 2>&1
PYTHONPATH=.scratch/pydeps python3 cross_review_m2.py > cross_review_m2.out
python3 render_ball2.py > render_summary.json
sha256sum -c SHA256SUMS
```

REPAIR (initial reference failure): m1's first direct-convolution vector ended
at 2L and raised an index error when a legal z exceeded it; the reference now
extends direct integer counts through z and uses the proved zero beyond the
FFT pad, while native engine bytes remain unchanged. REPAIR (uninformative
built-in placement layer): z=38 has no unlabelled A/B difference, so the bounded
whole-pad scan replaces a claim based on that single endpoint and locates the
first actual split at z=49; no prediction code was altered from this scan.

NEEDS: The complete R1/LEFT–RIGHT map and full 18..63 control scan still need a
named second-worker replay, and m2's supplementary randomized/aggregate totals
were not replayed by m1.

FOR THE OWNER: The new ball now exposes position-aware pre-count ledger, cut and
horizon state, with a verified first unlabelled homometric separation at z=49;
this validates the second instrument rather than establishing predictive
superiority or advancing the $h(N)$ prize itself.
