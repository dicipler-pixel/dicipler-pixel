# Singer-gap transfer audit — member m5 (direction d5)

## Outcome and scope

**PROOF (general transfer).** The printed cyclic-to-integer transfer is correct,
including its off-by-one convention. A cyclic gap of forward length `g` cuts to
an integer Sidon set of `q+1` marks in an interval containing
`N = v-g+1` integers, where `v=q^2+q+1`. Thus, with `h(N)` defined using subsets
of an integer interval of `N` positions,

\[
 h(N)-\sqrt N\ge q+1-\sqrt{v-g+1}
 =\frac{q-1+g}{q+1+\sqrt{v-g+1}}.
\]

The denominator is the entire expression `q+1+sqrt(v-g+1)`; the numerator is
`q-1+g`.

**COMPUTATION (98 rows, conditional on the printed census gaps).** I mechanically
parsed Appendix E and computed the exact lower-bound expression for every row.
All 98 expressions are positive. The complete table is in
`transfer_excess_98.csv`; exact program output and rational log certificates are
in `transfer_audit_results.json`. The reported `M(q)` and `T_d(r)` values are
inputs to this arithmetic, not finite-field objects reconstructed by this lane.

**OPEN.** Neither the uniform logarithmic gap target nor any asymptotic excess is
proved by this finite table. This is only a lower-construction lane, and it gives
no upper bound for `h(N)`.

## 1. Exact cutting proof

Let `D` be a Singer difference set in `Z/v`, `|D|=k=q+1`, and suppose a projected
support `uP` modulo `d`, for a proper divisor `d|v`, has a cyclic gap `g`.

1. **Unit lift.** The reduction `U(v) -> U(d)` is surjective. Choose a unit
   `U` modulo `v` reducing to `u`; for primes dividing `v` but not `d`, prescribe
   the residue 1 and use CRT. The projection of `UD` is therefore `uP`.
2. **Gap lift.** Reduce the `g-1` interior positions of the projected gap modulo
   `d`. Any consecutive integer representatives of those positions form an empty
   window for `UD`. Hence some cyclic gap of `UD` has length `G >= g`.
3. **Complementary arc.** If the gap runs from `a` to `b`, so its forward length
   is `G=(b-a) mod v`, start at `b` and traverse the complementary arc through
   `a`. Its span is `v-G`; including both endpoints gives
   `N_G=v-G+1` integer positions. Since `N_G <= v-g+1=N`, monotonicity of `h`
   reduces the assertion to the interval of `N` positions.
4. **Integer Sidon property.** Lift every mark to that complementary arc. If two
   ordered pairs have the same positive integer difference, that difference lies
   between 1 and `v-1`. Reducing modulo `v` gives the same nonzero Singer
   difference, whose ordered representation is unique. The pairs therefore
   coincide. So the `q+1` lifted marks form an integer Sidon set.

Consequently `h(N)>=q+1`. Rationalizing `q+1-sqrt(N)` gives

\[
 q+1-\sqrt N
 =\frac{(q+1)^2-N}{q+1+\sqrt N}
 =\frac{q-1+g}{q+1+\sqrt N},
\]

because `N=q^2+q+2-g`. This matches the PDF exactly.

## 2. Ninety-eight exact finite implications

For each printed row I use its maximum reported projected gap `g=M(q)` and set

\[
 N_q=q^2+q+2-M(q),\qquad E_q=q+1-\sqrt{N_q}
 =\frac{q-1+M(q)}{q+1+\sqrt{N_q}}.
\]

The finite implication is `h(N_q)>=q+1` and hence
`h(N_q)-sqrt(N_q) >= E_q`; it is **not** an assertion that the actual maximum
`h(N_q)` equals `q+1` or that its excess equals `E_q`.

The script checked, with integers and `Fraction` only:

- exactly 114 prime powers `q<=500`, of which exactly 98 have composite `v`,
  and all 98 appear once and in order in Appendix E;
- `d*n=v`, `d=v/p_min(v)`, and the printed Euler `phi(d)` in all 98 rows;
- `T>=phi`, `r<=M`, and elementary support-size constraints in all 98 rows;
- every `r=ceil((d/k) log k)` using rigorous rational atanh-series bounds;
- `k^2-N_q=q-1+M(q)` in all 98 rows, certifying the rationalized expression;
- all `N_q` are distinct and all `E_q>0`, since `q-1+M(q)>0`;
- rational lower and upper brackets for every `E_q`, certified by `isqrt`.
  No floating-point operation is used.

Selected exact rows, especially the entire `q=4^m` subsequence within the census,
are:

| q | printed M(q) | N_q | certified lower-bound expression E_q |
|---:|---:|---:|:---|
| 4 | 3 | 19 | `5-sqrt(19)` |
| 16 | 19 | 255 | `17-sqrt(255)` |
| 64 | 157 | 4005 | `65-sqrt(4005)` |
| 256 | 899 | 64895 | `257-sqrt(64895)` |
| 409 | 2465 | 165227 | `410-sqrt(165227)` |
| 461 | 13 | 212971 | `462-sqrt(212971)` |
| 499 | 2618 | 246884 | `500-sqrt(246884)` |

All other rows are in the CSV, including exact rational brackets. The minimum
and maximum **of these lower-bound expressions**, not of actual Sidon excesses,
are

\[
 \min_q E_q=E_{461}=462-\sqrt{212971},\qquad
 \max_q E_q=E_{409}=410-\sqrt{165227}.
\]

Exact disjoint rational brackets certify these comparisons. In particular,

\[
 \frac{512188676667}{10^{12}}<E_{461}<
 \frac{512188676668}{10^{12}},
\]

\[
 \frac{3518758120377}{10^{12}}<E_{409}<
 \frac{3518758120378}{10^{12}}.
\]

The `q=4^m` rows are only four finite constructions at `q=4,16,64,256`; they do
not extend themselves to `m>=5`.

## 3. What a uniform logarithmic estimate would buy

**PROOF (conditional asymptotic statement).** For `q=4^m`, `v` is odd and
divisible by 3, so `p_min(v)=3` and `d*=v/3`. Suppose that on this sequence a
projected gap satisfies `g >= c(d*/k) log k` with an absolute `c>0`. Use the cut
`N=v-g+1`. The exact inequalities `N<=v<=4q^2`, `k<=2q`, and `d*>=q^2/3` imply
`k+sqrt(N)<=4q`, hence

\[
 h(N)-\sqrt N
 \ge \frac{q-1+g}{k+\sqrt N}
 \ge \frac{g}{4q}
 \ge \frac{c}{24}\log k.
\]

So a uniform gap theorem would give an unbounded `Omega(log q)` lower excess on
this sequence. The constant `1/24` is just an explicit consequence of the
displayed coarse bounds, not an optimized claim.

**What the census itself buys:** 98 distinct, explicit finite interval sizes and
lower bounds, together with exact threshold arithmetic and a useful table for
choosing further tests. **What it does not buy:** the hypothesis on `g` at
infinitely many `q`, an asymptotic `Omega(log q)` result, monotonic behavior of
the tabulated optima, or the requested upper error bound
`h(N)=sqrt(N)+O_eps(N^eps)`. A positive logarithmic lower excess would in fact be
compatible with that upper-error formulation.

## 4. Deliberately false certificate, caught

The PDF prints the Singer set `D=[3,6,7,12,14]` modulo 21. The checker first
verified all 20 nonzero ordered differences. At the cyclic gap `14 -> 3` of
length 10, the complementary lift is exactly

```
[3, 6, 7, 12, 14]  in  3 <= x <= 14,
```

which has `21-10+1=12` integer positions. The deliberately false certificate

```json
{"q":4,"gap":10,"claimed_N":11}
```

was rejected both by the formula and by endpoint containment: the interval
`3 <= x < 14` has only 11 positions and omits the mark 14. Every one of the five
cyclic cuts of this `D` was also checked directly for unique positive integer
differences.

**REPAIR:** Replace the false off-by-one length `v-g` by `v-g+1`; equivalently,
translate the cut to `[0,N-1]` with `N=v-g+1`, retaining both support endpoints.

## 5. Independent replay and artifacts

**COMPUTATION (named second worker).** Member **m8** independently parsed the
same 98 printed rows with `synthesis_checks.py` and emitted
`finite_delivery.csv`. I compared that file against my CSV with exact string and
integer equality: all 98 pairs `(N_q, exact_excess)` agree, as do the underlying
`v,M,r,T,phi` columns. m8 then explicitly replayed this entire report with their
own `second_replays.py`, importing/executing neither worker's code. Their posted
receipt `second_replays.json` says `REPLAY PASSED` for all 98 rationalization and
positive-excess rows, both extrema, the raw `q=4` cut with `g=10,N=12`, the
projected cut with `g=3,N=19`, and rejection of the false `N=11` certificate.
The comparison and hashes are saved in `m8_replay_comparison.json`, and
`compare_m8_replay.py` rechecks them without executing or modifying m8's files.
This replay certifies the transfer arithmetic, not the finite-field origin of
`M(q)` or `T_d(r)`.

Reproduce my run from this member directory with:

```bash
python3 transfer_audit.py
python3 compare_m8_replay.py  # requires m8's generated sibling artifacts
python3 -m py_compile transfer_audit.py compare_m8_replay.py
```

The script rereads `audit_full.txt`, so parsing and every assertion are replayed,
not just the final summary. Source provenance:

- PDF SHA-256: `cf51a735fe5a9a23ee70e7e5fa2948114260cca91bc852c1c88b0b20bc02f5a1`
- extracted text SHA-256: `c02fee4aae14e0f3cd6e07c6102113dd943fc513dbf59020483ef74f40f4cd09`

Artifacts are `MEETING_SINGERGAP_m5.md`, `transfer_audit.py`,
`transfer_excess_98.csv`, `transfer_audit_results.json`, `compare_m8_replay.py`,
`m8_replay_comparison.json`, `audit_full.txt`, the two `*_run.log` files, and
`SHA256SUMS`. The unavailable `pdf_extract` operation was replaced by local
`pdftotext -layout`; the full 35-page extraction was read before the audit.

NEEDS: Finite-field certification of every printed M(q) and T_d(r) input remains outside this lane; m8 has independently replayed the 98 transfer rows, and no uniform logarithmic estimate is available.
FOR THE OWNER: Keep the exact transfer and the 98 pointwise lower bounds, but do not present them as an asymptotic logarithmic theorem or as evidence for the upper-bound side of Erdos problem 30.
