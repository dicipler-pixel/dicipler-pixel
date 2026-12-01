# MEETING 01 / ROUND 1 — m2 exact reproduction and six-mark census

## Scope and fixed decision rule

**COMPUTATION.** This is the m2 component: mandatory reproduction, the complete six-mark homometric census, the two hard controls, and the listed transport witness. Algebraic-Ruzsa and optimal-ruler growth fits belong to the other tracks.

The kill condition was fixed before measurement and is not revised here: if X grows more slowly than k^(3/2) on every ruler family, close the door; one clean k^(3/2) or faster family keeps it open. The census below has fixed k=6, so it cannot by itself identify a growth exponent or decide that global condition.

## Exact definitions used

For B_ij=1 exactly when i<j and a_j-a_i<w, Q(w)=||BB^T-B^T B||_F^2 was calculated by integer bit-set row intersections and independently by the explicit matrix formula. Put

S(w)=sum_{i<j}(j-i) max(w-(a_j-a_i),0),
F(w)=12 S(w)^2/[k(k^2-1)],
X(w)=Q(w)-F(w).

Q, S, and w are Python integers. F and X are `fractions.Fraction` values and every profile stores their exact numerator and denominator; JSON decimal fields are display conveniences only. `max_w` scans every integer w=1,...,D+1. At odd D, the requested D/2 table entry is w=floor(D/2). The natural widths use integer square roots: floor(k^(3/2))=isqrt(k^3).

## Step 1: both Q claims reproduce; the claimed universal floor fails

| ruler | Q(5) | S(5) | F(5) | X(5) |
|:--|---:|---:|---:|---:|
| (0,1,4,10,12,17) | 14 | 11 | 242/35 | 248/35 |
| (0,1,8,11,13,17) | 4 | 10 | 40/7 | -12/7 |

Thus the audit's Q=14 versus Q=4 statement is exactly correct. But the second ruler gives Q=4 < 40/7=F. Therefore **the stated universal inequality Q>=F is false**, and X is not established to be a nonnegative excess. All remaining results below measure X literally as defined, with signs retained. This is a counterexample to the floor statement, not to the computed Q values.

The two implementations agree on Q at every width of every emitted profile (62 homometric rulers plus five controls).

## Step 2(a): exhaustive census and 31/31 separation

Normalization: remove translation by starting at 0 and identify a ruler with its reflection. For each D=15,...,40, enumerate all four interior marks. Retain rulers for which all 21 sums a_i+a_j with i<=j are distinct (the strong Sidon test), then group by the sorted multiset of all 15 positive pairwise differences.

| enumeration count | value |
|:--|---:|
| canonical rulers tested | 329,108 |
| canonical Sidon rulers | 66,457 |
| positive-difference multisets | 66,426 |
| ambiguous multisets | **31** |
| ambiguous-family sizes | **2 for every family** |
| rulers in ambiguous families | **62** |
| families separated by their full Q(width) profiles | **31/31** |

The first separating width ranges from 3 through 12. A separate JSON profile is provided for each of the 62 rulers, and the raw table below lists all marks, exact X values, and separation widths. This exactly reproduces the claimed 31-pair census and 31/31 separation count.

## Step 3: six-mark and control measurements

For the 62 homometric rulers:

* max_w X is positive for every ruler, with exact range 68/35 through 46/5 (approximately 1.942857 through 9.2); the median is 122/35 (approximately 3.485714).
* First maximizing widths range from 2 through 8. Exactly one ruler has a tied maximum: family 18, member 2, at w=2 and w=6. The full list of maximizing widths is in each JSON file.
* X(floor(D/2)) is negative for **62/62** rulers.
* At floor(k^(3/2))=14, X(14) is negative for **62/62** rulers. Consequently no ordinary log(k),log(X) fit is defined at that natural width; no absolute-value or signed-log response has been substituted.
* At floor(k^(3/2)/2)=7, X is negative for 40/62 rulers.
* max_w X / k^(3/2) ranges numerically from 0.1321947 through 0.6259807. Since k is fixed at 6, this is cross-sectional variation, **not** a rising, flat, or falling growth trend.

**Six-mark verdict:** no within-family growth exponent is identifiable. This family supplies no positive k^(3/2) evidence, and its signed values at the prescribed natural width do not support a log-log fit. This does not decide the global kill condition without the other families.

Hard controls are included in the full raw table and individual profiles. Both diameter-31 six-mark controls are strong Sidon rulers and occur as census family 24. The listed 16-mark transport witness also passes the strong Sidon test. Its first and last marks are 0 and 312, so **its actual diameter is 312, not 205** as the prose label says; no different diameter-205 ruler was invented. Its max_w X=764/85 at w=11, while X(64)=-6969409/340 and X(floor(312/2))=-17427298/17. A single k=16 point cannot supply a fit.

## Reproduction commands and artifacts

Run from the m2 directory:

```bash
python3 homometric_census.py --out results_m2 > enumeration_stdout.json
python3 summarize_m2.py > summary_stdout.txt
python3 validate_m2.py > validation_stdout.txt
```

* `homometric_census.py`: exhaustive enumeration, exact computation, independent explicit-matrix checks, and JSON profile generation.
* `summarize_m2.py`: raw CSV/Markdown tables, summary statistics, and verification log.
* `validate_m2.py`: independent second validation pass over every emitted profile; `validation_stdout.txt` records all checks passing.
* `results_m2/homometric_f01_r1.json` through `results_m2/homometric_f31_r2.json`: all 62 full profiles.
* `results_m2/control_A.json`, `control_B.json`, `classic_A.json`, `classic_B.json`, `transport_314_witness.json`: control profiles.
* `results_m2/homometric_census.json`: family grouping and summary with links to every member profile.
* `results_m2/homometric_raw_table.csv` and `controls_raw_table.csv`: machine-readable raw tables.
* `results_m2/VERIFICATION_LOG.txt`: pass/fail log, including the failed floor assertion.
* `results_m2/PROFILE_MANIFEST.sha256`: checksums and complete list of all JSON artifacts.

No OEIS ruler, algebraic family, external literature, h(N), or prize claim is made in this component.

# Raw tables

The following tables are also stored as `results_m2/RAW_TABLES.md`.
# Six-mark raw table

All values are exact. `X_D/2` uses floor(D/2); `X_k32` uses floor(k^(3/2))=14; `X_half_k32` uses floor(14/2)=7.

|Fam|r|Marks|D|max X|argmax w|X(D/2)|X(14)|X(7)|first separating w|# separating w|
|---:|---:|:--|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|0 1 4 10 12 17|17|248/35|5|-1548/35|-36542/35|-802/35|5|7|
|1|2|0 1 8 11 13 17|17|122/35|3|-1758/35|-36542/35|-592/35|5|7|
|2|1|0 1 3 8 14 18|18|46/5|4|-2972/35|-28788/35|-180/7|3|8|
|2|2|0 1 5 7 15 18|18|138/35|4|-3158/35|-29142/35|-592/35|3|8|
|3|1|0 2 3 10 14 19|19|46/5|4|-556/7|-3836/5|-662/35|3|13|
|3|2|0 2 11 12 16 19|19|138/35|4|-1892/35|-27672/35|-548/35|3|13|
|4|1|0 2 3 10 16 21|21|46/5|4|-3998/35|-20098/35|-478/35|3|14|
|4|2|0 2 7 8 18 21|21|138/35|4|-476/5|-598|-302/35|3|14|
|5|1|0 1 5 12 14 20|20|152/35|6|-3602/35|-588|-232/35|6|7|
|5|2|0 1 9 13 15 20|20|122/35|3|-3602/35|-20862/35|-228/35|6|7|
|6|1|0 1 6 14 16 23|23|122/35|3|-3978/35|-13288/35|8/7|7|7|
|6|2|0 1 10 15 17 23|23|122/35|3|-3978/35|-1816/5|-36/5|7|7|
|7|1|0 1 7 16 18 26|26|122/35|3|-6812/35|-9738/35|-148/35|8|7|
|7|2|0 1 11 17 19 26|26|122/35|3|-6812/35|-9738/35|-148/35|8|7|
|8|1|0 1 8 18 20 29|29|122/35|3|-1044/5|-1044/5|-102/35|9|7|
|8|2|0 1 12 19 21 29|29|122/35|3|-1044/5|-1044/5|-102/35|9|7|
|9|1|0 1 9 20 22 32|32|122/35|3|-10922/35|-5202/35|-102/35|10|7|
|9|2|0 1 13 21 23 32|32|122/35|3|-10922/35|-5202/35|-102/35|10|7|
|10|1|0 1 10 22 24 35|35|122/35|3|-11538/35|-684/7|-102/35|11|7|
|10|2|0 1 14 23 25 35|35|122/35|3|-11538/35|-726/7|-102/35|11|7|
|11|1|0 1 11 24 26 38|38|122/35|3|-2276/5|-2538/35|-102/35|12|7|
|11|2|0 1 15 25 27 38|38|122/35|3|-2276/5|-2328/35|-102/35|12|7|
|12|1|0 1 4 10 18 23|23|292/35|5|-4358/35|-2166/5|-302/35|4|8|
|12|2|0 1 6 9 19 23|23|16/5|5|-4572/35|-15808/35|-158/35|4|8|
|13|1|0 3 4 14 20 27|27|292/35|5|-1356/7|-9452/35|-88/35|4|19|
|13|2|0 3 16 17 23 27|27|16/5|5|-6218/35|-9692/35|-36/5|4|19|
|14|1|0 3 4 14 22 29|29|292/35|5|-8558/35|-8558/35|-92/35|4|20|
|14|2|0 3 10 11 25 29|29|16/5|5|-238|-238|-128/35|4|20|
|15|1|0 1 5 12 22 28|28|258/35|6|-9108/35|-9108/35|14/5|5|8|
|15|2|0 1 7 11 23 28|28|18/7|5|-9398/35|-9398/35|-148/35|5|8|
|16|1|0 4 5 18 26 35|35|258/35|6|-2476/7|-5268/35|82/35|5|25|
|16|2|0 4 21 22 30 35|35|18/7|5|-12308/35|-888/7|-32/35|5|25|
|17|1|0 4 5 18 28 37|37|258/35|6|-14718/35|-4852/35|82/35|5|26|
|17|2|0 4 13 14 32 37|37|18/7|5|-2156/5|-3858/35|-32/35|5|26|
|18|1|0 1 6 14 26 33|33|44/7|7|-11222/35|-1126/7|44/7|6|8|
|18|2|0 1 8 13 27 33|33|68/35|2,6|-2308/7|-686/5|48/35|6|8|
|19|1|0 1 7 16 30 38|38|178/35|8|-2564/5|-3812/35|-4/5|7|8|
|19|2|0 1 9 15 31 38|38|68/35|2|-18342/35|-3452/35|6/5|7|8|
|20|1|0 2 5 14 18 25|25|248/35|6|-4572/35|-2152/7|-22/35|4|14|
|20|2|0 2 13 16 20 25|25|122/35|4|-4782/35|-1494/5|-36/5|4|14|
|21|1|0 3 5 16 22 30|30|258/35|6|-9452/35|-1356/7|14/5|4|20|
|21|2|0 3 17 19 25 30|30|122/35|4|-9398/35|-5972/35|-148/35|4|20|
|22|1|0 2 5 14 24 31|31|258/35|6|-9398/35|-7022/35|82/35|4|16|
|22|2|0 2 9 12 26 31|31|122/35|4|-1998/7|-924/5|-32/35|4|16|
|23|1|0 3 5 16 26 34|34|258/35|6|-13532/35|-836/5|82/35|4|22|
|23|2|0 3 11 13 29 34|34|122/35|4|-14582/35|-916/7|-32/35|4|22|
|24|1|0 2 7 18 22 31|31|108/35|5|-7562/35|-1084/7|-12/7|8|14|
|24|2|0 2 15 20 24 31|31|108/35|5|-7772/35|-1126/7|-12/7|8|14|
|25|1|0 2 8 20 24 34|34|108/35|5|-1604/5|-4258/35|-22/35|9|14|
|25|2|0 2 16 22 26 34|34|108/35|5|-1604/5|-4048/35|-22/35|9|14|
|26|1|0 2 6 16 28 36|36|44/7|7|-15668/35|-930/7|44/7|5|16|
|26|2|0 2 10 14 30 36|36|108/35|5|-16412/35|-4048/35|48/35|5|16|
|27|1|0 4 6 20 28 38|38|44/7|7|-2276/5|-4118/35|44/7|5|26|
|27|2|0 4 22 24 32 38|38|108/35|5|-16412/35|-3452/35|48/35|5|26|
|28|1|0 2 9 22 26 37|37|108/35|5|-11852/35|-3348/35|12/35|10|14|
|28|2|0 2 17 24 28 37|37|108/35|5|-11852/35|-424/5|12/35|10|14|
|29|1|0 2 10 24 28 40|40|108/35|5|-16298/35|-2398/35|12/35|11|14|
|29|2|0 2 18 26 30 40|40|108/35|5|-16298/35|-2172/35|12/35|11|14|
|30|1|0 3 7 20 26 36|36|152/35|8|-12818/35|-4258/35|12/35|5|21|
|30|2|0 3 19 23 29 36|36|122/35|5|-12518/35|-3672/35|12/35|5|21|
|31|1|0 3 8 22 28 39|39|68/35|4|-12818/35|-3208/35|6/5|6|21|
|31|2|0 3 20 25 31 39|39|108/35|6|-13028/35|-556/7|6/5|6|21|

# Hard-control raw table

|Name|k|D|max X|argmax w|X(D/2)|X(k^1.5 floor)|X(half)|Q(5)|S(5)|X(5)|
|:--|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|control_A|6|31|108/35|5|-7562/35|-1084/7|-12/7|4|4|108/35|
|control_B|6|31|108/35|5|-7772/35|-1126/7|-12/7|4|4|108/35|
|transport_314_witness|16|312|764/85|11|-17427298/17|-6969409/340|-40614/85|6|7|1991/340|
|classic_A|6|17|248/35|5|-1548/35|-36542/35|-802/35|14|11|248/35|
|classic_B|6|17|122/35|3|-1758/35|-36542/35|-592/35|4|10|-12/7|
