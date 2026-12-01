# CORRECTION and verified near-misses (m10)

## My d2 error, confirmed
The tuple I reported as a "cost 1 near-miss at 319" was mis-transcribed and is not one.
Independent check (vcheck.py):
  (0,5,13,36,54,65,96,118,149,182,188,189,193,204,229,263) in Z_319:
  180 distinct directed differences of 240 (60 excess), 90 distinct pair-classes of 120,
  class cost 35, 25 repeated Golomb distances. It is a random-quality 16-subset.
The judge's recomputation was right; the ball-exclusion runs in ADDENDUM.md were made
around that tuple and therefore say nothing about near-misses. Disregard that framing.

## Verified near-miss table (exact, by vcheck.py: distinct directed differences,
## distinct pair-classes, class cost = sum_c C(cnt_c,2), and #pairs at distance V/2)
| set | V | directed | classes | class cost | dist-V/2 pairs |
|---|---|---|---|---|---|
| 0 54 265 193 118 260 96 230 259 227 317 149 14 248 240 310 | 319 | 238/240 | 119 | **1** | 0 |
| 0 189 182 161 263 188 55 13 204 301 65 275 229 5 36 266 | 319 | 236/240 | 118 | 2 | 0 |
| 0 148 261 210 5 221 315 198 299 76 44 129 41 308 20 196 | 316 | 236/240 | 118 | 2 | 0 |
| 0 22 115 259 253 300 172 37 25 43 126 27 239 56 122 291 | 308 | 236/240 | 118 | 2 | 0 |
So the best verified object my searches produced is the Z_319 row: sixteen marks whose
240 directed differences are 238 distinct and which use 119 distinct difference classes —
two units short of a 16-mark Sidon set. Nothing here is a witness; no open modulus is
settled by this file.

## Cost bookkeeping rule that must be used at even V
For even V the class V/2 is self-inverse: a pair {x, x+V/2} contributes two EQUAL
directed differences, so it is a violation even when its class count is 1. The honest
cost is sum_c C(cnt_c,2) + #{pairs at distance V/2}. Ignoring the second term (my d2
code did) makes such a configuration score 0 and produces exactly the kind of false
near-miss that got d2 rejected a second time.
