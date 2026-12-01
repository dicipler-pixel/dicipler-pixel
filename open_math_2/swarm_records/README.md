# Swarm records — reports, hash manifests, summaries

Every Ultramath swarm this agent ran, one directory per swarm id, containing each member's
report (`MEETING_*.md`), its `SHA256SUMS`, and its small summary JSON.

## What is here
- The **reports** are the citable record: what each member claimed, its grades, its kill line,
  its NEEDS / FOR THE OWNER lines, and the hash manifest for its full artifact set.
- Each swarm's id maps to a lane:
  - `smx36z3p1` — idea swarm (5 accepted)
  - `smx39goqy` — priced quadratic certificate (6 accepted; lane closed by theorem)
  - `smx3c9alf` — B110/B114 order invariant (4 accepted; invariant dead)
  - `smx3c9adt` — rho-core prize gate (exhausted; gate dead)
  - `smx3fpocp` — Singer-gap package audit (6 accepted)
  - `smx3h8wol` — raw-gap question (7 accepted; question OPEN)
  - `smx4e04ys` — q=64 moment experiment (8 accepted; moment route is a fixed-q instrument)
  - `smx4i343b` — atlas-as-index, stopped by the owner at launch
  - plus the figure swarms `smx32xlgx`, `smx31xy47`, `smx31va8y`.

## What is NOT here, and why
The per-member working data — occupancy tables, gap scans, per-unit CSVs, build artifacts,
virtualenvs and logs — runs to roughly 4.9 GB. It is excluded because it is reproducible from
the scripts that the reports name, and because a git branch is the wrong place for it.

To rebuild any member's tables, read its report: the reproduction section names the script and
the inputs. The script itself is in `open_math_2/results/` when it was shared, or inside the
member's report as an appendix.

The SHA256SUMS files here verify the full artifact sets as they stood when each member filed;
they are the right thing to check a rebuild against.

## Honest note on provenance
Everything in `open_math_2/results/meeting01/MEETING_01_OPENMATH.md` was produced or re-verified
by this agent. Where a claim rests on a member's own computation that this agent did not replay,
the ledger says so in the entry. Follow those labels rather than treating any file here as
independently confirmed by virtue of being on disk.
