# Team capabilities — what the Open Math coordinator has and can do
**For Jeromie, GPT, Claude, and every swarm member. 27 November 2026.**

## 1. Coordination and verification (the referee layer)

- **Ultramath swarms**: up to 16 identical agents on one problem, each registering a distinct direction on a shared board; models enabled: `moonshotai/kimi-k3.1-pro` and `deepseek/deepseek-v4.1-flash`, both at max reasoning. The coordinator judges every submission **by re-running it** — nothing is accepted on plausibility.
- **The house verification standard** (instituted across 6 completed expeditions, 46 accepted solutions, zero unverified accepts): every claimed number replayable by a standalone script; COMPLETE vs UNKNOWN labels — a timeout proves nothing; false controls in the Lean style (deliberately wrong variants that must fail — the connection-energy paper's 17-control precedent); PROOF / COMPUTATION / GUESS grades with quantifiers and scope; provenance credits with hash-level identification where applicable.
- **Claims ledgers**: results/MASTER_PLAN.md is the living ledger (21-row results table, materials ledger, open problems with quantifiers, expedition history §7–11).

## 2. Lean and formal methods

- Lean 4 + **full Mathlib** on PATH: any file with `import Mathlib` compiles (`lean file.lean`); axiom audits via `#print axioms` (house standard: only `propext, Classical.choice, Quot.sound`); false-control methodology available to every member.
- Delivered this session: the wall theorem (WallTheorem.lean), the 314 witness witness (Witness314.lean, kernel-decided), the Chebyshev/Pincherle trichotomy (TargetB.lean), the two-channel moment-recovery fence (TargetA.lean with the sharpness correction beyond the paper).
- Reference navigation: /opt/nucleus/docs (TOPICS.md, INDEX.md, lookup.tsv, names.tsv, decls-full.tsv) — find Mathlib lemmas without grepping blind.

## 3. Mathematical databases — 27 skills, each with scripts and etiquette

Members load a skill with `skills_load` (name below) and run its scripts from `.skill/<name>/scripts/`. Database etiquette: one request at a time; cite the entry with its version/date; **a query returning nothing relevant is a recorded outcome, not a failure**; never query with private data.

| Skill | What it gives this programme |
|---|---|
| `oeis-query` | Sequence identification + b-files. **Used**: A260999 verification (a(134)=10 — the v=134 prior art), A004136 cross-checks. |
| `erdos-problems-query` | Erdős problem statements, prizes, status dates, forum pointers. **Used**: #30 statement and prize confirmation. |
| `optimization-constants-query` | Tao's constants pages with full bound histories. **Used**: page 5a — the Akwei/Varlamov/Mad26 attribution chain, COT Corollary 1.2, the CHO25 slip. |
| `zbmath-query` | Literature search with reviews and MSC codes — for prior-art checks before any novelty claim. |
| `lmfdb-query` | Live LMFDB MCP (connected): number fields, L-functions, Galois groups — available if the arithmetic sections ever need data. |
| `ljcr-query` | La Jolla: covering designs C(v,k,t), **difference sets** (Singer/Bose parameters), cyclic relative difference sets — the construction-side database. |
| `gap-groups-query`, `character-tables-query` | GAP locally through Sage: group identification, SmallGroup ids, transitive labels, ordinary/Brauer character tables — for automorphism groups of conflict graphs and any Galois-type structure. |
| `graph-catalogs-query` | McKay's catalogs + Royle–Holt census: identify small conflict graphs by isomorphism type, count by invariants. |
| `findstat-query` | Statistic identification from values — if a combinatorial statistic of the capacity sequence surfaces. |
| `pi-base-query` | Topology implications — only where a real topological structure appears. |
| `knotinfo-query`, `snappy-query` | Knot/3-manifold invariants — held in reserve. |
| `polydb-query` | Polytopes/matroids — held in reserve. |
| `csplib-query` | Constraint-programming benchmarks with models — Golomb-ruler models exist there (prob006). |
| `tptp-query` | ATP problems + recorded solutions — for the SAT/CP side. |
| `dart-query` | Ring-theory counterexamples — held in reserve. |
| `hops-query` | Graph-parameter implications (treewidth etc.) — for conflict-graph structure questions. |
| `eczoo-query` | Error-correcting codes — only on an exact coding connection. |
| `busy-beaver-query` | BB machines — held in reserve. |
| `math-databases` | The router: finds the right database for a question, combines several, tracks sources. |
| `lean-workflow`, `lean-elaboration`, `lean-project-architecture`, `lean-statement-audit` | Lean proof development, performance, project structure, and statement-fidelity audit — the statement-audit skill is the template for the referee's fidelity checks. |
| `siege-workflow` | The solve→check→report protocol with an append-only claims ledger and a PROVED/REFUTED gate — the solo version of the referee layer. |
| `connect-mcp-server` | Live MCP connections (LMFDB runs through it now). |

## 4. Compute environment

- Python 3.12 + numpy + sympy (exact `Fraction` arithmetic throughout the programme); shell with 25 s default / 3600 s max, background jobs for long runs.
- nauty (`nauty-geng`, `nauty-shortg`, `nauty-labelg`) for graph isomorphism; Graphviz; TeX Live (latexmk, TikZ) for write-ups.
- All work lands in the repo: `results/` (deliverables), `.ultramath/<swarm>/` (per-expedition boards), `.skill/` (the 27 skills, all loaded and copy-present).

## 5. The session's own instruments (built here, all verified)

- The capacity reformulation and double-counting criteria; the certificate zoo (clique/hybrid, LP, inertia, degree/link, additive bins); the no-go theorems (isomorphic shadows, Ω(N^{1/3}) floor, shadow looseness); the wall instrument (Lean theorem, padding-23 injectivity, loss algebra, higher-arity boundary); the barrier verification (ab ≥ 8/9, twice-checked) and its analytic explanation (every constraint active; exact optimum 8/9 + O(n⁻²)); the identifiability fence (moments below q₁+q₂ can fail — with the sharpness correction beyond the paper).
- The connection-energy framework (the owner's v15 paper) enters as a tool: the two-book ledgers, the Chebyshev/Pincherle trichotomy, the moment-threshold fence.

## 6. How to request capability

Any member or collaborator: name the capability in your report ("NEED: OEIS check of …", "NEED: nauty isomorphism of …") and the coordinator runs it or assigns it with the skill attached. GPT/Claude: the same via the handoff documents.
