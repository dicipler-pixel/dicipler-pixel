# R1 independent Checker scorecard — DIG-8 v1

**Outcome: on this adversarial unseen linear suite, DIG-8 loses to the fixed
baseline.** DIG-8 has 19 hits in 64 inspections (19/64); the fixed baseline has
30/64 = 15/32. Repeated-labelled-interval coverage is 19/32 versus 30/32 = 15/16.

## Frozen inputs and independence

* Rule: DIG-8 v1, frozen 2026-11-29T03:20:08Z, source SHA-256
  `85d53294474e0c5782fbb4424884029f9756b43f4042c1e55e1afc8f514788e8`.
* R1 coordinates: frozen 2026-11-29T03:23:05Z, raw-file SHA-256
  `eb44689f68f5fe03ecda0119ecbad2eaba7a10b72b8735c4a42659a102067709`.
  The m3 and m4 coordinate snapshots are byte-identical.
* Blind predictions: frozen 2026-11-29T03:23:32Z, raw-file SHA-256
  `08afa42ef269f119fa730b0e347d9fd335e2d9b807f42a885876d6a4f0f1b264`.
* The Checker did not import or execute the selector or read a Breaker answer
  key. `checker.py` recomputes every distance and global multiplicity from the
  raw integer marks. It also independently regenerates the baseline and rejects
  a supplied `fixed` list unless it exactly matches increasing `(j-i,i,j)`.
* `unseen_linear_r1_scorecard.json` contains every inspection, exact distance,
  multiplicity, all realizing labelled intervals, collision mates, rank gaps,
  and reflection labels. `unseen_linear_r1_truth_audit.json` enumerates all
  collisions, including unselected ones.

## Aggregate result (COMPUTATION)

| method | checks | hits | misses | exact hit rate | repeated intervals selected / total | repeated-interval coverage | rulers with any hit |
|---|---:|---:|---:|---:|---:|---:|---:|
| DIG-8 rule | 64 | 19 | 45 | 19/64 | 19/32 | 19/32 | 6/8 |
| fixed baseline | 64 | 30 | 34 | 15/32 | 30/32 | 15/16 | 8/8 |
| rule − fixed | 0 | −11 | +11 | −11/64 | −11/32 | −11/32 | −2/8 |

There are eight inspections per ruler. Every ruler here has exactly four
labelled intervals whose distance is repeated. Thus per-ruler repeated-interval
coverage equals hits/4. Across rulers, DIG-8 has **1 win, 6 losses, 1 tie**.

## Per-ruler hits and coverage

| id | marks | marks n | diameter D | DIG-8 hits | fixed hits | DIG-8 coverage | fixed coverage | comparison |
|---|---|---:|---:|---:|---:|---:|---:|---|
| R01 | (0,2,3,10,11,15) | 6 | 15 | 0/8 | 4/8 | 0/4 | 4/4 | loss |
| R02 | (0,1,3,7,9) | 5 | 9 | 3/8 | 4/8 | 3/4 | 4/4 | loss |
| R03 | (0,1,2,6,10,13) | 6 | 13 | 4/8 | 4/8 | 4/4 | 4/4 | tie |
| R04 | (0,1,3,8,10,14) | 6 | 14 | 3/8 | 4/8 | 3/4 | 4/4 | loss |
| R05 | (0,4,5,12,13,15) | 6 | 15 | 0/8 | 4/8 | 0/4 | 4/4 | loss |
| R06 | (0,2,6,8,9) | 5 | 9 | 3/8 | 4/8 | 3/4 | 4/4 | loss |
| R07 | (0,1,4,5,11,13) | 6 | 13 | 2/8 | 4/8 | 1/2 | 4/4 | loss |
| R08 | (0,3,5,7,13,14) | 6 | 14 | 4/8 | 2/8 | 4/4 | 2/4 | **win** |

## Every inspection

Notation `[i,j]:d/m/H` means labelled zero-based ranks `(i,j)`, exact linear
length `d`, global integer multiplicity `m`, and **H** for a repeat prediction
hit (`m>=2`) or **M** for a miss (`m=1`). The order is the frozen inspection
order, not a post-hoc reordering. Full collision mates are in the JSON.

| id | method | inspections in frozen order |
|---|---|---|
| R01 | rule | [4,5]:4/1/M; [3,5]:5/1/M; [0,3]:10/1/M; [0,2]:3/1/M; [0,1]:2/1/M; [2,5]:12/1/M; [0,4]:11/1/M; [1,4]:9/1/M |
| R01 | fixed | [0,1]:2/1/M; [1,2]:1/2/H; [2,3]:7/1/M; [3,4]:1/2/H; [4,5]:4/1/M; [0,2]:3/1/M; [1,3]:8/2/H; [2,4]:8/2/H |
| R02 | rule | [3,4]:2/2/H; [1,2]:2/2/H; [0,2]:3/1/M; [0,1]:1/1/M; [0,3]:7/1/M; [2,3]:4/1/M; [1,4]:8/1/M; [2,4]:6/2/H |
| R02 | fixed | [0,1]:1/1/M; [1,2]:2/2/H; [2,3]:4/1/M; [3,4]:2/2/H; [0,2]:3/1/M; [1,3]:6/2/H; [2,4]:6/2/H; [0,3]:7/1/M |
| R03 | rule | [4,5]:3/1/M; [3,4]:4/2/H; [2,3]:4/2/H; [0,2]:2/1/M; [1,3]:5/1/M; [3,5]:7/1/M; [0,1]:1/2/H; [1,2]:1/2/H |
| R03 | fixed | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:4/2/H; [3,4]:4/2/H; [4,5]:3/1/M; [0,2]:2/1/M; [1,3]:5/1/M; [2,4]:8/1/M |
| R04 | rule | [4,5]:4/1/M; [0,2]:3/1/M; [1,2]:2/2/H; [3,4]:2/2/H; [3,5]:6/1/M; [2,3]:5/1/M; [1,4]:9/1/M; [1,3]:7/2/H |
| R04 | fixed | [0,1]:1/1/M; [1,2]:2/2/H; [2,3]:5/1/M; [3,4]:2/2/H; [4,5]:4/1/M; [0,2]:3/1/M; [1,3]:7/2/H; [2,4]:7/2/H |
| R05 | rule | [0,1]:4/1/M; [0,2]:5/1/M; [2,5]:10/1/M; [3,5]:3/1/M; [4,5]:2/1/M; [0,3]:12/1/M; [1,5]:11/1/M; [1,4]:9/1/M |
| R05 | fixed | [0,1]:4/1/M; [1,2]:1/2/H; [2,3]:7/1/M; [3,4]:1/2/H; [4,5]:2/1/M; [0,2]:5/1/M; [1,3]:8/2/H; [2,4]:8/2/H |
| R06 | rule | [0,1]:2/2/H; [2,3]:2/2/H; [2,4]:3/1/M; [3,4]:1/1/M; [1,4]:7/1/M; [1,2]:4/1/M; [0,3]:8/1/M; [0,2]:6/2/H |
| R06 | fixed | [0,1]:2/2/H; [1,2]:4/1/M; [2,3]:2/2/H; [3,4]:1/1/M; [0,2]:6/2/H; [1,3]:6/2/H; [2,4]:3/1/M; [0,3]:8/1/M |
| R07 | rule | [1,2]:3/1/M; [0,2]:4/2/H; [1,3]:4/2/H; [4,5]:2/1/M; [0,3]:5/1/M; [2,4]:7/1/M; [3,4]:6/1/M; [3,5]:8/1/M |
| R07 | fixed | [0,1]:1/2/H; [1,2]:3/1/M; [2,3]:1/2/H; [3,4]:6/1/M; [4,5]:2/1/M; [0,2]:4/2/H; [1,3]:4/2/H; [2,4]:7/1/M |
| R08 | rule | [0,1]:3/1/M; [0,2]:5/1/M; [3,5]:7/2/H; [1,3]:4/1/M; [1,2]:2/2/H; [2,3]:2/2/H; [3,4]:6/1/M; [0,3]:7/2/H |
| R08 | fixed | [0,1]:3/1/M; [1,2]:2/2/H; [2,3]:2/2/H; [3,4]:6/1/M; [4,5]:1/1/M; [0,2]:5/1/M; [1,3]:4/1/M; [2,4]:8/1/M |

## Smallest failure (with explicit scope and ties)

**Comparative selection failure, smallest diameter and mark count in R1:** R02
and R06 tie at **D = 9, five marks, eight inspections**. Each gives DIG-8 3 hits
against the baseline's 4. For R02, the third inspection `[0,2]` has singleton
length 3; for R06, the third inspection `[2,4]` has singleton length 3. These
are tied smallest individual prediction failures under `(mark count, diameter,
inspection number)` too. The reproducible JSON display chooses R02 by id, but
that tie-break does not eliminate R06.

**Most severe failures in R1:** R01 and R05, both D = 15, give the rule no hits
(0/8, coverage 0/4) while the baseline gives 4/8 and full coverage. R08 is the
sole rule win.

These are minima **in the supplied eight-ruler adversarial suite only**. No
exhaustive search establishes a global smallest ruler, fewest possible checks,
or smallest deletion coefficient. The Breaker selected the suite adversarially
after the rule freeze, so these numbers test adversarial robustness; they are
not an unbiased estimate of performance on a random ruler population.

## Reproduction

```bash
python3 -m unittest -v test_checker.py test_gap_checker.py
python3 checker.py score unseen_linear_r1.json unseen_linear_r1_predictions.json --budget 8 > unseen_linear_r1_scorecard.json
python3 checker.py audit unseen_linear_r1.json > unseen_linear_r1_truth_audit.json
```

The 15 unit tests pass, including exact hand cases, reflection, invalid-input
checks, and 410 randomized exact comparisons against independent brute-force
references (250 interval + 160 gap-class cases). The primary score was rerun
from the local snapshots and matched byte-for-byte before coverage fields were
added; all hit/miss values were unchanged after that extension.

NEEDS: m4/coordinator comparison with its independently held answer key; any
claim beyond this adversarial R1 needs new frozen suites, and any global minimum
needs an exhaustive candidate search. A circular experiment needs a separately
frozen selector and must not be pooled with this linear score.

FOR THE OWNER: the prediction step was genuinely run on unseen coordinates and
scored independently, not merely displayed after counting. On R1 it did **not**
beat the equal-budget fixed list: 19/64 versus 30/64, with full labelled misses
preserved. Ball 2's labelled incidence remains informative, but DIG-8's
moment scoring has no demonstrated discovery advantage here and supplies no
h(N) or prize-path claim.
