# Ball 1 replay — generated summary

**Scope:** exact Face Lab walls; five-mark literal H and its stated fixed-span generalization for six-mark controls.

| ruler | marks LEFT→RIGHT | gaps | integer repeated distances | nearest exact distance² | axes / faces | FFT integer audit |
|---|---|---|---:|---:|---:|---|
| WALL18_A | [0, 1, 5, 7, 15, 18] | [1, 4, 2, 8, 3] | none | 5/16 | 38 / 76 | PASS, max err 3.8097077979262712e-16 |
| WALL18_B | [0, 1, 3, 8, 14, 18] | [1, 2, 5, 6, 4] | none | 5/14 | 38 / 76 | PASS, max err 8.8817841970012523e-16 |
| FACE11 | [0, 1, 4, 9, 11] | [1, 3, 5, 2] | none | 4/11 | 17 / 34 | PASS, max err 8.8817841970012523e-16 |
| FACE16 | [0, 1, 4, 9, 16] | [1, 3, 5, 7] | none | 4/11 | 17 / 34 | PASS, max err 8.8817841970012523e-16 |
| COLLIDE09 | [0, 1, 4, 7, 9] | [1, 3, 3, 2] | 3(mult 2) | 0 | 17 / 34 | PASS, max err 8.8817841970012523e-16 |
| SEP24_A | [0, 1, 4, 12, 17, 19] | [1, 3, 8, 5, 2] | none | 5/14 | 38 / 76 | PASS, max err 8.8817841970012523e-16 |
| SEP24_B | [0, 2, 3, 8, 15, 19] | [2, 1, 5, 7, 4] | none | 5/16 | 38 / 76 | PASS, max err 9.9920072216264089e-16 |
| SEP14_A | [0, 1, 4, 6, 13] | [1, 3, 2, 7] | none | 1/3 | 17 / 34 | PASS, max err 2.631639762074445e-16 |
| SEP14_B | [0, 1, 6, 9, 13] | [1, 5, 3, 4] | none | 1/4 | 17 / 34 | PASS, max err 5.5511151231257827e-16 |

## Two-ruler wall test

WALL18_A nearest squared distance = **5/16**; WALL18_B = **5/14**. Their ordinary integer distance ladders are identical: **True**.

The winning labelled walls are in `ball1.json`; the second ruler has three tied nearest comparisons. Equality of full spectra is an integer fact; the wall split is fixed-span tangent geometry. Neither statement alone supplies integer extension validity.

## Census FFT audit

```json
{
  "scope": "every five-mark interval Sidon ruler, left endpoint 0, diameters 11..30; reflections retained",
  "endpoint_candidates_checked": 27195,
  "ordered_sidon_gap_vectors": 12178,
  "expected_source_population": 12178,
  "per_diameter": {
    "11": 4,
    "12": 14,
    "13": 28,
    "14": 42,
    "15": 76,
    "16": 100,
    "17": 160,
    "18": 190,
    "19": 284,
    "20": 316,
    "21": 480,
    "22": 490,
    "23": 692,
    "24": 762,
    "25": 980,
    "26": 1028,
    "27": 1400,
    "28": 1432,
    "29": 1820,
    "30": 1880
  },
  "zero_padded_fft_length": "2D+1 for each ruler",
  "all_rounded_fft_counts_equal_exact_integer_counts": true,
  "max_absolute_pre_rounding_error": "2.6645352591003757e-15",
  "worst_error_location": {
    "marks": [
      0,
      1,
      4,
      18,
      20
    ],
    "lag": 0
  }
}
```

All exported wall records contain the LEFT and RIGHT rank pairs and coordinates. Actual collisions additionally list every pair and shared mark. The aligned solid includes the exact projected normal of each wall, proving sampled=true (zero overestimate) by Cauchy–Schwarz, not by rounding.
