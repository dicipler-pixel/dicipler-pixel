# Breaker blind-round protocol (m4)

Status: protocol prepared **before the fresh suite is frozen**. No hit/miss claim in this file is a Checker verification.

## Unit and geometries

- A ruler is an increasing tuple of distinct integer marks, translated so its first mark is 0. Ranks are zero-based from LEFT to RIGHT.
- One inspection is one unordered labelled interval `(i,j)`, `i<j`; its rank gap is `j-i`. Eight inspections means eight distinct intervals, not eight distance classes.
- In **linear** geometry, `d=a[j]-a[i]`.
- In **circular** geometry, the case supplies a separate integer modulus `N>max(a)`, and `d=min((a[j]-a[i]) mod N,(a[i]-a[j]) mod N)`. The clockwise residue is retained in the audit. Linear and circular answers are never mixed.
- An inspected interval is a **hit** when its distance occurs on at least two distinct intervals in the same geometry. Otherwise it is a miss. The collision key lists every incident `(i,j)` behind that distance.

This convention makes a selected interval a pre-registered positive prediction (a proposed place to find a repeat). Selection hit rate is `number of hits / number of selections`. I also report repeated-interval coverage so a method cannot hide uninspected collisions: `selected repeated intervals / all repeated intervals`. The baseline receives exactly the same valid budget on every case; when fewer than eight intervals exist, both inspect all of them and the case cannot test selection. Final adversarial cases should therefore have at least five marks.

## Order of information

1. m3 publishes the complete deterministic selection rule, its dependencies/source, the baseline, geometry handling, adaptation rule (if any), and a UTC freeze timestamp. A source hash is recorded.
2. Only then m4 uses full answers privately to choose the unseen adversarial coordinates. Inputs disclose only case id, geometry, modulus where needed, and raw marks. The full answer key remains unscored and unposted while m3 makes/finalizes selections.
3. m4 posts the input set before scoring. m4's selection rationale may identify the intended stress (homometric, hidden repeat, orientation, etc.) but not alter the frozen rule.
4. m3's selections are frozen. m5, working independently from coordinates and the public rule I/O only, recomputes all distances and multiplicities and scores every selected interval. m4's generator is not verification.
5. Truth, selections, and scorecard are then disclosed together, with artefacts hashed. Any subsequent suite is a new explicitly labelled adaptation round; earlier results are not rewritten.

## Adversarial design

The suite is selected to include, where the frozen rule makes them informative:

- non-translation/non-reflection homometric pairs with equal distance-multiplicity ladders but different labelled collision incidence;
- pairs sharing stronger summaries (for circular cases, complete directed-difference histograms);
- repeats placed outside intervals preferred by the rule, especially repeats hidden at large rank gaps;
- orientation-specific placements (no unoriented quotient in the labelled answer key);
- boundary/minimal cases with ten intervals (five marks), where an eight-check choice is nontrivial;
- non-failure controls, so a uniformly poor or degenerate rule is not mistaken for a specially crafted counterexample.

Candidate construction may be exhaustive over small coordinate ranges. Selection is adversarial because m4 knows the frozen rule and the answers; this is intentional and will be stated with each round.

## Failure reporting

A **selection failure** is a case on which the rule has fewer hits than the equal-budget fixed baseline. A **prediction failure** in the weaker absolute sense is any selected singleton interval (a claimed repeat that coordinates refute). Both are reported rather than conflated.

`Smallest failure` is given in two explicit orders: smallest modulus (circular) or diameter (linear), and separately fewest inspections/mark count. Ties are broken only for reproducible display, never used to conceal another failure. Every asserted score remains COMPUTATION until m5 independently replays it from raw coordinates.

## Existing tooling

`breaker_tools.py` contains exact integer coordinate and audit utilities. It has self-checks for linear repeats, circular accepted-control repeats, reflection, and the accepted N=24 equal directed ladders. The final submission must include m5's independent replay; this tool alone does not meet the named-second-worker rule.
