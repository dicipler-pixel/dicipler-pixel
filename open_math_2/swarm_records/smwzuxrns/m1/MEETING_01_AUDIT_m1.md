# MEETING-01 audit — m1: Target A / Target B formalization and scope

**Front:** free front, owner connection-energy formalization  
**Audit date:** 28 Nov 2026  
**Verdict:** the two main Lean developments survive a clean independent rebuild. No counterexample was found to their main formal statements. The necessary corrections concern **statement scope and application**, not the kernel-checked proofs.

No claim about an asymptotic sidon/ruler function, a cash award, or priority is made here.

## 1. Artifacts audited and provenance

- Current Target A replay sources: `.ultramath/smwzuxrns/m9/targetA_replay/`, derived from the accepted Target A work in `smwzl6xpo/m2`.
- Target B builder source: `.ultramath/smwzk834a/m3/TargetB.lean`.
- Independent Target B critic and controls: `.ultramath/smwzk834a/m4/`.
- Primary paper: Jeromie Beasley, *Non-Normality Is Connection Energy*, v15, [Zenodo record 23787997](https://doi.org/10.5281/zenodo.23787997).

I downloaded the primary PDF from Zenodo into this directory and verified locally:

| Property | Re-derived value |
|---|---|
| Byte count | 3,830,208 |
| MD5 | `50727776f82817bc5e49baf5415eb222` |
| SHA-256 | `ef551a910ec431359f918cd5f8c6ad3c0252694e482294a34606e442add32436` |
| PDF extent reported by `pdfinfo` | 94 pages |

These values agree with Zenodo's API response. This is **COMPUTATION: source identity only**, not validation of the paper as a whole.

Only source files were copied into `m1/audit_connection/`; existing `.olean` files were not used. The active compiler was Lean 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`.

## 2. Independent replay performed

From `.ultramath/smwzuxrns/m1/`:

```bash
python3 audit_connection/verify_formal.py
python3 audit_connection/exact_checks.py   # also invoked by the first command
```

The first command deletes my copied modules' `.olean` files, rebuilds in dependency order, scans for placeholders/new axioms, audits axiom dependencies across line wrapping, runs the expected-failure controls, and invokes the exact computations. My complete clean run passed in 282 seconds.

| Check | Result | Grade and scope |
|---|---:|---|
| Target A: six component modules, aggregate, and all-public audit | PASS | **PROOF:** the declarations elaborated from source in the active Lean/Mathlib environment |
| Target B: builder, added zero-denominator certificate, independent critic | PASS | **PROOF:** same scope |
| Target A public declaration axiom reports | 52 reports | **PROOF:** only `propext`, `Classical.choice`, `Quot.sound`; includes helper declarations omitted from the original aggregate print list |
| Target B declaration axiom reports | 61 reports | **PROOF:** every builder definition/theorem, same permitted set |
| Added Target B zero-denominator certificates | 4 reports | **PROOF:** same permitted set |
| Expected failures | 3 Target A + 8 Target B | **COMPUTATION:** all rejected with Lean errors; Target A failure signatures also matched the intended contradictions |
| Exact finite replay | 197 raw rows | **COMPUTATION:** `Fraction` and exact $a+b\sqrt5$ arithmetic, with no floating-point certificates |
| Build diagnostics | 34 warnings | **COMPUTATION:** lint/style warnings, not proof failures or additional axioms |

Machine-readable results are in `audit_connection/logs/formal_summary.json` and `exact_summary.json`; all finite values are beside the report in `audit_connection/logs/exact_tables.tsv`. Source hashes are included in `formal_summary.json`.

## 3. Target A — what is actually proved

### 3.1 General theorem: accepted

`MomentRecovery.two_channel_moment_recovery` proves, for arbitrary finite complex matrices with conformable maps $B_i,C_i$,

$$
(\forall t\in\mathbb R,\ K_1(t)=K_2(t))
\iff
(\forall n<q_1+q_2,\ B_1D_1^nC_1=B_2D_2^nC_2),
$$

where $K_i(t)=B_i\exp(-itD_i)C_i$.

The proof has all required components: the block moment identity, analytic recovery of every moment from equality on $\mathbb R$, Cayley–Hamilton reduction of all higher powers, and convergence of the exponential series. It needs no Hermitian or diagonalizability hypothesis. `two_channel_moment_recovery_star_fin` specializes to `Fin` dimensions and $C_i=B_i^*$, with numerical horizon $q_1+q_2$.

**Grade: PROOF.** Scope: represented finite-dimensional two-channel systems. The dimension is that of the chosen representation; the file does not prove minimality of a representation.

### 3.2 Finite examples: values independently re-derived

The paper example uses squared weights $(1/2,1/2)$:

| Channel | Spectra | Moments $n=0,1,2,3,4$ | Kernel at $\pi$ |
|---|---|---|---|
| $D_1$ | $(0,2)$ | $1,1,2,4,8$ | $1$ |
| $D_2$ | $(1,1)$ | $1,1,1,1,1$ | $-1$ |

The new rational endpoint example gives:

| Channel | Moments $n=0,1,2,3,4$ | Kernel at $\pi/2$ |
|---|---|---|
| $B_1=(1,1)$, $D_1=\operatorname{diag}(7,-7)$ | $2,0,98,0,4802$ | $0$ |
| $B_2=(7/5,1/5)$, $D_2=\operatorname{diag}(1,-49)$ | $2,0,98,-4704,230594$ | $-48i/25$ |

Thus moments agree for $n<3$ and differ at $n=3$.

**Grade: PROOF for the Lean identities; independently replayed as exact COMPUTATION.** Scope: the displayed matrices. In particular, this proves that for $(q_1,q_2)=(2,2)$ the adjoint-specialized criterion cannot be weakened from $n<4$ to $n<3$.

### 3.3 Scope correction A — no universal capacity-certificate corollary

`results/MASTER_PLAN.md:115` says **“any capacity certificate … consumes records up to moment order $q_1+q_2-1$”**. `results/meeting01/MEETING_01_OPENMATH.md:87–88` has similar universal wording.

**Grade of that unqualified application: GUESS.** The Lean theorem supplies no definition of a capacity certificate and no encoding of one as a two-channel system. A direct exhaustive certificate need not consume moments at all. The earlier `TargetA_Critic.md` had the correct limitation: an application requires an explicit encoding of the certificate's data and candidate hidden systems.

**Required replacement:** “For a certificate explicitly modeled as such a finite two-channel linear observation system, equality of its kernels is equivalent to moment agreement through the represented horizon. Agreement below that horizon need not identify the future. No consequence for an arbitrary capacity certificate follows without an encoding.”

### 3.4 Scope correction B — quantify “exactly sharp”

The endpoint certificate is valuable and correct, but it is one dimensional cell.

**Grade of “sharp for every $q_1,q_2$ in the $C_i=B_i^*$ corollary”: GUESS.** That stronger assertion is not proved by this artifact.

**Recommended wording:** “The rational pair proves exact sharpness at $(q_1,q_2)=(2,2)$: $n<3$ agreement is insufficient there.” The surrounding text in MEETING-01 already supplies most of this context; retaining it is necessary. The paper's general shift example concerns the more general $B,D,C$ formulation and is not rebuilt in this replay.

## 4. Target B — what is actually proved

### 4.1 Recurrence trichotomy: accepted

For the real constant recurrence

$$
x_{n+2}=c\,x_{n+1}-x_n,
$$

Target B defines minimality using the projective ratio

$$
\frac{|x_n|}{|x_n|+|y_n|}\longrightarrow0
$$

against every independent solution. This avoids silently assigning meaning to an ordinary ratio when its denominator vanishes.

The file proves:

- $t_n(c)=2T_n(c/2)$ and $u_n(c)=U_n(c/2)$, including recurrence and determinant identities;
- for $|c|>2$, both signs of the explicit reciprocal roots, a projectively minimal subordinate root power, continued-fraction convergence, and geometric error bounds;
- for $|c|<2$, trigonometric solutions and nonexistence of a nonzero projectively minimal solution;
- for $|c|=2$, the Jordan form of solutions, polynomial minimality, convergents $\sigma(n+1)/n$, and exact error $1/n$ for $n\ge1$.

**Grade: PROOF.** Scope: this constant-coefficient scalar recurrence and the file's stated projective definition. This is not a formal proof of Pincherle's theorem for general variable-coefficient recurrences.

Independent exact checks used $c=3$ in $\mathbb Q(\sqrt5)$ through $n=12$, both boundary signs through $n=12$, and the negative-$c$ symmetry. Raw root forms, convergents, errors, and bounds are in the TSV.

### 4.2 The inside continued-fraction qualification is essential

The formal nonconvergence theorem has the additional hypothesis

$$
\forall n,\quad u_n(c)\ne0.
$$

The paper's prose says the convergents “never settle” while also noting that rational $\theta/\pi$ creates zero denominators. These two facts must not be collapsed into an unqualified formal statement.

I added `audit_connection/targetB/TargetBZero.lean`, which proves:

- $u_{2k}(0)=(-1)^k$ and $u_{2k+1}(0)=0$;
- for every $n\ge1$, Lean's totalized real ratio `convergent 0 n` equals $0$;
- the totalized tail tends to $0$.

At $c=0$, the actual continued fraction has zero denominators at even positive indices. The Lean result is therefore **not** a claim that the honest partial continued fraction converges. It is a counterexample to an unqualified theorem about Lean's totalized ratio sequence.

The exact recurrence also gives, at $c=1$,

$$
(u_0,\ldots,u_5)=(1,1,0,-1,-1,0),
$$

so the all-denominators-nonzero hypothesis fails there as well.

**Grade of the conditional nonconvergence theorem: PROOF.**  
**Grade of an unqualified `Tendsto`-negation for every $|c|<2$: GUESS, and false under Lean totalization by the certified $c=0$ example.**

`TargetB.md` and the independent `TargetB_Fence.md` already state this caveat correctly. Any shorter ledger summary must preserve it.

### 4.3 Scope correction C — the programme application remains conditional

Target B contains no Akwei renewal map, no identification of its coefficients with $c$, no proof that a numerical threshold corresponds to $|c|=2$, and no graph-zeta definitions. `TargetB.md` correctly calls the proposed connection a conjecture to check.

**Grade of the proposed certificate/barrier application: GUESS.** The proved result is a candidate mechanism, not a derivation of a programme threshold or certificate loss law. `results/MASTER_PLAN.md:92` should use the same conditional formulation as its later section and `TargetB.md`.

**Recommended wording:** “If the renewal map is reduced to this recurrence and the candidate threshold is proved to correspond to $|c|=2$, the Jordan degeneration would predict polynomial rather than geometric separation. Both encoding steps remain to be proved.”

## 5. Consolidated correction list

1. **MASTER_PLAN line 115 and MEETING-01 Part 5:** replace “any capacity certificate” with a statement conditional on an explicit two-channel encoding.
2. **MASTER_PLAN line 113 / MEETING-01 Part 5:** retain the dimensional quantifier on sharpness: the new witness settles $(2,2)$, not every adjoint-specialized dimension pair.
3. **CAPABILITIES line 53:** clarify “moments below $q_1+q_2$ can fail” to “agreement strictly below the represented two-channel horizon can fail to determine the kernels”; the moments themselves do not “fail.”
4. **MASTER_PLAN line 92:** make the Target B programme link explicitly conditional on the missing recurrence reduction and parameter identification.
5. **Every Target B summary:** retain the nonzero-denominator hypothesis for inside-regime continued-fraction nonconvergence; do not quote the paper's “never settle” phrase without its denominator caveat.

The formal files themselves require no mathematical correction from these five items.

## 6. What this audit did not establish

- It did not rebuild the owner's full paper repository or audit all of its other declarations and numerical experiments.
- It did not independently verify the cited `RamanujanChallenge` library or the paper's graph census.
- It did not produce a general graph-zeta, capacity-certificate, or renewal-map theorem.
- It did not prove all-dimensions adjoint sharpness for Target A.
- A successful Lean replay validates the encoded statements under Lean/Mathlib, not an unexamined prose interpretation of them.

These exclusions are scope limits, not counterexamples to the corresponding source papers.
