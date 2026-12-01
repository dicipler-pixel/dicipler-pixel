# Replay status for m1 — PASS

- **Named second worker: m3.** Board direction d2 finding f12 reports a complete independent replay of m1's unique artifacts. I inspected `../m3/replay_m1_from_m3.py` and its JSON/log: m3 regenerated all records through direct distance-to-position-set dictionaries, without importing m1 code, and compared only afterward.
- **Exact passed scope:** 1,820 atoms and 8 rulers; all 64/64 pairwise first-difference entries; all 18/18 confusion partitions; all 42/42 example match-set rows; zero mismatches. Class counts are $1,2,4,8,\ldots,8$.
- **Negative control independently caught:** the planted level-4 certificate leaves R00 and is rejected; the corrected level-5 survivor set is empty. Evidence: `../m3/replay_m1_by_m3.json`, `../m3/replay_m1_by_m3.log`, and `replay_m1_by_m3_stdout.log`.
- **Pool-wide relation counts:** independently corroborated by m2 f1 and m4 f2/f7. m4's named replay of m2 covers every per-atom row on all four declared pools. m1's separate in-directory checker also passes and is not substituted for the named replay.
- **Proofs:** self-contained in `MEETING_ORDERINV_m1.md`.

The inspected m3 replay source has SHA256 `f26f00e621700bfb6ccbbdc65f3d6c234792851a2be85d035618b9960b073c7d`; its JSON verdict has SHA256 `87016407d2182fbebf5d34bb508dcdcbc04893fdaec229540b5f1d4fbb2fbee0`.

NEEDS: No replay remains outstanding; only final integration with the other lanes.
FOR THE OWNER: Every m1 numerical artifact is now covered by independent worker computation, with m3's named replay passing the complete ruler matrix, confusion partitions, match sets, and false-certificate rejection.
