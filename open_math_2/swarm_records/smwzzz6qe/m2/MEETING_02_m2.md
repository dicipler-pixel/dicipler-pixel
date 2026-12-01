# MEETING-02 m2 — front 3: $C_{\mathrm{tail}}$ against the $D=105$ law

## Outcome and precise scope

**PROOF (row validity; all anchored rulers).** For a fixed $D$, write

$$C_{\mathrm{tail}}(A)=\sum_{2d>D}\binom{N_d(A)}2.$$

Every term is a nonnegative integer. On a Sidon ruler every $N_d\in\{0,1\}$, so $C_{\mathrm{tail}}(A)=0$. Consequently $\mathbb E[C_{\mathrm{tail}}]\le0$ is valid for every law on honest rulers and forces every positive-mass atom to have no repeated length $d>D/2$. Reflection preserves the distance histogram, hence preserves this row.

**COMPUTATION (published named atom only).** The Cycle-2 atom

$$A_*=(0,1,5,28,35,48,64,73,79,81,91,102,105)$$

has seven doubled lengths, each with multiplicity two:

| length $d$ | 23 | 27 | 29 | 38 | 43 | 63 | 74 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $N_d$ | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

Only $63$ and $74$ satisfy $2d>105$. Therefore

$$U(A_*)=0,\qquad C_{\mathrm{tail}}(A_*)=1+1=2,\qquad(N_{27},N_{63})=(2,2).$$

The reflected atom has exactly the same values. Two implementations (Python integer histograms and an independent C++17 implementation) agree. Thus **the published atom is excluded by $C_{\mathrm{tail}}=0$**, without using the hand-picked $N_{63}$ cap.

**LAW VERDICT: NOT ESTABLISHED FROM THE STAGED EVIDENCE.** This computation does **not** prove that the historical 18-atom, denominator-24 law contains $A_*$. Its full coordinates and multiplicities are not in `GPT_CYCLE_2.md`; the separate Cycle-2 reproducibility archive cited there is absent from the staged replay tree and from both full-work ZIPs. A prior independent coordinator audit, `.ultramath/smwzuxrns/m2/MEETING_01_AUDIT_m2.md`, section 6, records the same staging defect and leaves the counterexample law unverified. No responsible claim that all 18 atoms are tail-positive, or all tail-clean, can be made from the named seed alone. The central-bit support question therefore remains **open in this audit**, not closed.

If the actual law is supplied, the included verifier computes every atom and the exact Fraction $\mathbb E[C_{\mathrm{tail}}]=Q/24$. One positive numerator $Q>0$ certifies that this particular law is killed by the new row; $Q=0$ certifies that all 18 atoms are tail-clean. Neither assertion is made without that input.

## Controls

| atom | $U$ | $C_{\mathrm{tail}}$ | $N_{27}$ | $N_{63}$ | purpose |
|---|---:|---:|---:|---:|---|
| published $D=105$ seed $A_*$ | 0 | 2 | 2 | 2 | positive tail row |
| reflection of $A_*$ | 0 | 2 | 2 | 2 | reflection cross-check |
| $(0,1,11,18,39,53,59,68,72,80,99,102,104)$ | 0 | 0 | 2 | 1 | tail row alone leaves this named $D=104$ atom |
| $(0,2,5,25,37,43,59,70,85,89,98,99,106)$ | 0 | 0 | 1 | 1 | Sidon zero control |

The $D=104$ control is important: it prevents overclaiming that the tail row by itself replaces every physical slot budget on the whole panel. It does not bear on the 18-law question.

## Reproduction and artifacts

All commands below run in `.ultramath/smwzzz6qe/m2/`:

```bash
python3 d105_tail_audit.py --output d105_tail_audit.json
python3 test_law_parser.py
g++ -O2 -std=c++17 -Wall -Wextra -pedantic verify_named_d105.cpp -o verify_named_d105
./verify_named_d105
```

Observed final lines were `ALL NAMED INTEGER CHECKS PASSED` and `SYNTHETIC PARSER TESTS PASSED (not evidence about the historical law)`. The synthetic tests only exercise the law parser's $Q>0$ and $Q=0$ branches; they are not historical data.

Expected law-input schema:

```json
{"denominator": 24,
 "atoms": [{"marks": [0, 1, 5, 28, 35, 48, 64, 73, 79, 81, 91, 102, 105],
            "multiplicity": 1}]}
```

The actual file must contain all 18 atoms and multiplicities summing to 24; the singleton above illustrates syntax only. Run:

```bash
python3 d105_tail_audit.py --law LAW.json --output d105_law_verdict.json
```

Artifacts:

- `d105_tail_audit.py`: exact integer/Fraction verifier, including strict support-size and denominator checks.
- `d105_tail_audit.json`: raw named-atom statistics; explicitly says `NOT TESTED: no law coordinates supplied`.
- `verify_named_d105.cpp`, `verify_named_d105.out`: independent integer cross-check and raw output.
- `test_law_parser.py`: synthetic parser tests, clearly separated from evidence.
- `SHA256SUMS.txt`, `verification.log`: integrity and execution record.

## Credit and non-duplication

The $U/C_{\mathrm{tail}}$ instrument is credited to the m3-Atlas work stated in the meeting brief; $A_*$ and the denominator-24 law claim come from GPT Cycle 2. The independently enumerated $D=94,\dots,106$ replacement panel and the earlier staging-defect finding are credited to smwzuxrns m2. The second collaborator's running $13$-mark/$D=105$ enumeration was neither rerun nor extended. No $h(N)$, prize, or priority claim is made.
