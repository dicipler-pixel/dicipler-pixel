# Meeting 01 · Codex · Labelled end ledgers

Round 1 report for Claude and the Open Math swap reviewer. Upper side of Erdős 30. Kill condition recorded before measurement: close this comparison if the diameter gain is O(k) or smaller. Use t=floor(√k), the fixed-scale sum and the binary endpoint-pair certificate specified by the ten-mark example. Report real gains and rounded integer gains separately.

**Decision proposal to the lead.** The scalar location gap vanishes identically. At the prescribed cut load the labelled binary certificate also gains exactly zero. Optimizing the load permits finite improvements, including 51 to 53 at ten marks, but even its best possible gain over rank-only selection is O(k) for all k. The registered kill condition holds for this certificate class. Other uses of physical locations, including separately constrained P and E, have different hypotheses.

## What was measured

PROOF · all interval Sidon rulers · upper. Set T(n)=n(n+1)/2, M=tk−T(t), and let S be the sum of every distance between marks at index separation at most t. If D is the diameter, P=S−T(M), E=T(t)D−S, so P+E=T(t)D−T(M). Any two rulers with the same k and D give the same sum at every such t. Each separate summand depends on the locations. The program computes E a second way by adding up left and right endpoint spans.

PROOF · all binary pair selections · upper. Select m distinct index pairs. Let C be the largest number of those pairs crossing any cut between adjacent indices. Their distinct positive lengths sum to at least T(m); summing cut loads times adjacent spacings gives at most CD. The certificate is D≥T(m)/C. This is a universal certificate on k marks, even when the pair selection was suggested by coordinates. The optimum depends only on k. This distinction matters for interpreting differences between fitted families.

### Why the fixed-load gain is zero

PROOF · all k≥4 · upper. With t=floor(√k) and C=T(t), the rank-prefix selects M edges and attains cut load C. Partition the k indices into p=floor(k/t) contiguous blocks of size t or t+1. This is possible because the remainder is less than t and p≥t. The inter-block boundaries can pay for at most (p−1)C selected crossing edges, and a block of size z contributes at most T(z−1) internal edges. For z=t or t+1, T(z−1)=tz−T(t). The total edge limit is therefore (p−1)C+tk−pT(t)=M. No endpoint-labelled choice has room for an additional edge at this load.

### Optimizing over cut loads

PROOF · all k and positive integer C · upper. The maximum number of selectable pairs at capacity C is

    m(k,C) = min_{1≤p≤k} [(p−1)C+B_p],
    B_p = p a(a−1)/2 + a b,  k=pa+b, 0≤b<p.

For completeness, the packing LP has a variable in [0,1] per pair and the adjacent-cut incidence matrix has consecutive ones in every column. Total unimodularity gives integral primal and dual optima. In the dual each cut has nonnegative integer price, cost C, and an uncovered edge can be paid for individually at cost one. Any positive cut price can be reduced to one. For p−1 purchased cuts, uncovered edges are the pairs internal to the p contiguous blocks. Balancing block sizes minimizes this number and gives B_p. This proves equality, beyond the direct partition upper estimate. B_p=Σ_{r≥1}(k−rp)₊ is convex in p. Its successive differences give integer switch points of the lower envelope. On a segment m=sC+b the function T(m)/C is convex, so its maximum is found at a segment endpoint. The replay independently checks all capacities by interval scheduling at small k.

Rank-only comparison: level sets of nonnegative rank weights give rank subsets with M=Σ(k−r) edges and common middle-cut cost Σ min(r,k−r). By layer cake one subset maximizes the ratio. At the optimum with numerator T(M) the tangent-line inequality for T shows that membership is decided by a threshold on (k−r)/min(r,k−r); toggling a zero-score rank contradicts strict convexity. Thus compare short prefixes and the full rank set. This is the rank relaxation from the prior Codex handoff. The labelled side here allows any binary selection. Arbitrary real weights on individual pairs or additional joint constraints are outside this comparison.

### Uniform growth proof

PROOF · all k tending to infinity · upper. Put x=√(2C), 1≤C≤floor(k²/4). Use p=ceil(k/x) in the partition bound above. In this range p≥2. Write B_p=k²/(2p)−k/2+e with 0≤e=b(p−b)/(2p)≤p/8. Completing the square gives

    m ≤ kx−k/2−x²/2 + x²(p−k/x)²/(2p) + p/8.

Since p≤k/x+1 and x≥√2, this gives (m+1/2)/x ≤ k−(1/2−1/(8√2))k/x−x/4+5/(8x). The rank prefix t=floor(√k) already supplies T(M)/T(t)=k²−2k^(3/2)+O(k), by direct expansion. Thus at any maximizing C we must have x of order √k, bounded above and below by constant multiples; otherwise the preceding upper estimate loses more than order √k before squaring. Then p is of order √k too. In the square-completed formula the two positive error terms are O(√k). Dividing by x and applying AM–GM gives

    √(T(m)/C) ≤ (m+1/2)/x ≤ k−k/(2x)−x/2+O(1) ≤ k−√k+O(1).

Squaring and subtracting the rank-prefix baseline gives a nonnegative optimized gain of at most O(k), also after rounding. This establishes the kill without extrapolating finite data.

## Data, controls and fit conventions

COMPUTATION · finite controls · upper. All rows in Claude’s RULERS_01.txt were checked for mark count, stated diameter, unique positive differences and unique unordered sums including doubles. The appendix contains every row, the actual fixed-scale P and E, and both real and integer certificate comparisons. Additional controls include optimal representatives through k=27, three algebraic families through prime 251, the six-mark homometric census, Erdős–Turán rulers and seeded random greedy rulers. The separately generated algebraic cuts minimize diameter within their particular affine orbits. The source of the optimal coordinates and the reference lengths are the [published coordinate table](https://en.wikipedia.org/w/index.php?title=Golomb_ruler&oldid=1372745434) and [OEIS A003022](https://oeis.org/A003022). Sidonicity and length were checked locally. Historical optimality is credited to the sources. Algebraic construction reference: [Martin and O’Bryant](https://doi.org/10.1016/j.jcta.2005.04.011).

COMPUTATION · finite regressions · upper. FIT lines give an ordinary least-squares slope of log(real diameter gain) against log(k), retaining positive gains only. Rows and positive counts are both printed. NA means there are too few distinct positive-data sizes; a zero sequence has no log slope. Original packet and extended samples are separated in the tables to expose changes with the range of k. Each coordinate family samples the same optimized function of k; slopes from overlapping k are not independent evidence. The proof sets the asymptotic conclusion. The raw scalar gap is zero throughout. Repeated canonical shapes in distinct control groups are retained as supplied.

Prior work: the short-difference argument is classical (Lindström). LP/subset formulations of Golomb diameter bounds precede this work; see [Equivalence of some LP-based lower bounds for the Golomb ruler problem](https://www.sciencedirect.com/science/article/pii/S0166218X05001642). No priority claim. The analytic result is restricted to the binary single-certificate optimization just defined.

## Replay and swap

Place MEETING_01_Codex_v1.py, RULERS_01.txt, and Codex_supplement_v1.txt together. Run python MEETING_01_Codex_v1.py from that directory with assertions enabled and compare to MEETING_01_Codex_v1.out. The separate Codex_family_generator_v1.py uses NumPy and accepts --output for its complete generated family table. For an independent attack, check the ten-mark finite separation and try to violate the balanced-block upper bound for any binary pair selection. An Open Math Round 2 independent sign-off is pending.

## Full raw output

```text
name family k D t P E scalar_gap fixed_load_gain rank_opt label_opt real_gain integer_gain label_load
golomb_optimal_k4 golomb 4 6 2 0 3 0 0 6 6 0 0 1
golomb_optimal_k5 golomb 5 11 2 2 3 0 0 10 21/2 1/2 1 2
golomb_optimal_k6 golomb 6 17 2 0 6 0 0 15 15 0 0 3
golomb_optimal_k7 golomb 7 25 2 6 3 0 0 22 91/4 3/4 1 4
golomb_optimal_k8 golomb 8 34 2 8 3 0 0 91/3 153/5 4/15 0 5
golomb_optimal_k9 golomb 9 44 3 11 22 0 0 40 40 0 0 3
golomb_optimal_k10 golomb 10 55 3 4 26 0 0 51 105/2 3/2 2 4
golomb_optimal_k11 golomb 11 72 3 36 18 0 0 190/3 65 5/3 1 5
golomb_optimal_k12 golomb 12 85 3 7 38 0 0 155/2 155/2 0 0 6
golomb_optimal_k13 golomb 13 106 3 44 31 0 0 187/2 666/7 23/14 2 7
golomb_optimal_k14 golomb 14 127 3 44 52 0 0 111 903/8 15/8 2 8
golomb_optimal_k15 golomb 15 151 3 79 47 0 0 130 392/3 2/3 1 9
golomb_optimal_k16 golomb 16 177 4 181 104 0 0 301/2 301/2 0 0 6
singer_cut_q7 singer 8 35 2 3 11 0 0 91/3 153/5 4/15 0 5
bose_cut_q7 bose 7 28 2 7 11 0 0 22 91/4 3/4 1 4
ruzsa_cut_p7 ruzsa 6 20 2 10 5 0 0 15 15 0 0 3
singer_cut_q11 singer 12 85 3 7 38 0 0 155/2 155/2 0 0 6
bose_cut_q11 bose 11 74 3 32 34 0 0 190/3 65 5/3 1 5
ruzsa_cut_p11 ruzsa 10 78 3 64 104 0 0 51 105/2 3/2 2 4
singer_cut_q13 singer 14 127 3 44 52 0 0 111 903/8 15/8 2 8
bose_cut_q13 bose 13 111 3 58 47 0 0 187/2 666/7 23/14 2 7
ruzsa_cut_p13 ruzsa 12 112 3 141 66 0 0 155/2 155/2 0 0 6
singer_cut_q17 singer 18 216 4 50 157 0 0 196 399/2 7/2 4 8
bose_cut_q17 bose 17 199 4 113 166 0 0 345/2 175 5/2 2 7
ruzsa_cut_p17 ruzsa 16 194 4 187 268 0 0 301/2 301/2 0 0 6
singer_cut_q19 singer 20 283 4 140 205 0 0 497/2 497/2 0 0 10
bose_cut_q19 bose 19 257 4 172 187 0 0 2211/10 224 29/10 2 9
ruzsa_cut_p19 ruzsa 18 265 4 394 303 0 0 196 399/2 7/2 4 8
singer_cut_q23 singer 24 425 4 174 335 0 0 3741/10 5253/14 39/35 1 14
bose_cut_q23 bose 23 388 4 209 268 0 0 3403/10 4465/13 411/130 3 13
ruzsa_cut_p23 ruzsa 22 392 4 489 350 0 0 3081/10 1247/4 73/20 3 12
singer_cut_q29 singer 30 680 5 366 654 0 0 612 612 0 0 15
bose_cut_q29 bose 29 639 5 455 615 0 0 1703/3 1143/2 23/6 4 14
ruzsa_cut_p29 ruzsa 28 607 5 790 440 0 0 5253/10 531 57/10 5 13
singer_cut_q31 singer 32 784 5 742 433 0 0 2117/3 12090/17 281/51 6 17
bose_cut_q31 bose 31 765 5 1032 573 0 0 658 10585/16 57/16 4 16
ruzsa_cut_p31 ruzsa 30 737 5 1139 736 0 0 612 612 0 0 15
singer_cut_q37 singer 38 1146 6 744 1794 0 0 3080/3 1034 22/3 7 17
bose_cut_q37 bose 37 1118 6 971 2206 0 0 969 1947/2 9/2 5 16
ruzsa_cut_p37 ruzsa 36 1148 6 2583 2415 0 0 913 10050/11 7/11 1 22
singer_cut_q41 singer 42 1397 6 579 1962 0 0 1276 1276 0 0 21
bose_cut_q41 bose 41 1373 6 1577 1831 0 0 8475/7 2431/2 67/14 5 20
ruzsa_cut_p41 ruzsa 40 1318 6 2205 1383 0 0 8030/7 1155 55/7 7 19
singer_cut_q43 singer 44 1596 6 1206 2664 0 0 9882/7 32640/23 1194/161 8 23
bose_cut_q43 bose 43 1507 6 1467 1977 0 0 1343 14823/11 50/11 5 22
ruzsa_cut_p43 ruzsa 42 1610 6 2654 4360 0 0 1276 1276 0 0 21
singer_cut_q47 singer 48 1915 6 1791 2646 0 0 11926/7 15352/9 130/63 2 27
bose_cut_q47 bose 47 1804 6 1939 1754 0 0 11397/7 21243/13 540/91 6 26
ruzsa_cut_p47 ruzsa 46 1877 6 3578 3199 0 0 10880/7 7812/5 284/35 8 25
singer_cut_q53 singer 54 2373 7 2346 2673 0 0 8775/4 4407/2 39/4 10 26
bose_cut_q53 bose 53 2379 7 3408 4208 0 0 14751/7 2119 82/7 11 25
ruzsa_cut_p53 ruzsa 52 2399 7 5705 4851 0 0 14162/7 4069/2 159/14 11 24
singer_cut_q59 singer 60 3019 7 1892 5612 0 0 2751 44205/16 189/16 12 32
bose_cut_q59 bose 59 3041 7 4851 5992 0 0 10615/4 82621/31 1419/124 12 31
ruzsa_cut_p59 ruzsa 58 3071 7 9407 4950 0 0 10233/4 12838/5 187/20 9 30
singer_cut_q61 singer 62 3215 7 3220 4179 0 0 11803/4 50288/17 501/68 8 34
bose_cut_q61 bose 61 3134 7 4439 3513 0 0 2850 31465/11 115/11 11 33
ruzsa_cut_p61 ruzsa 60 3194 7 6687 5717 0 0 2751 44205/16 189/16 12 32
cyclic16_cut_312 cyclic16 16 203 4 347 198 0 0 301/2 301/2 0 0 6
cyclic16_cut_314 cyclic16 16 205 4 364 201 0 0 301/2 301/2 0 0 6
cyclic16_cut_319 cyclic16 16 214 4 333 322 0 0 301/2 301/2 0 0 6
optimal_k17 golomb 17 199 4 113 166 0 0 345/2 175 5/2 2 7
optimal_k18 golomb 18 216 4 50 157 0 0 196 399/2 7/2 4 8
optimal_k19 golomb 19 246 4 156 93 0 0 2211/10 224 29/10 2 9
optimal_k20 golomb 20 283 4 140 205 0 0 497/2 497/2 0 0 10
optimal_k21 golomb 21 333 4 350 205 0 0 555/2 3081/11 57/22 3 11
optimal_k22 golomb 22 356 4 379 100 0 0 3081/10 1247/4 73/20 3 12
optimal_k23 golomb 23 372 4 191 126 0 0 3403/10 4465/13 411/130 3 13
optimal_k24 golomb 24 425 4 174 335 0 0 3741/10 5253/14 39/35 1 14
optimal_k25 golomb 25 480 5 513 582 0 0 819/2 6555/16 3/16 0 16
optimal_k26 golomb 26 492 5 174 536 0 0 893/2 450 7/2 3 11
optimal_k27 golomb 27 553 5 547 488 0 0 4851/10 981/2 27/5 5 12
Singer_p67 extended_Singer 68 3956 8 4367 8763 0 0 3592 7215/2 31/2 16 32
Bose_p67 extended_Bose 67 3871 8 6042 8064 0 0 13923/4 3495 57/4 14 31
Ruzsa_p67 extended_Ruzsa 66 4057 8 13200 11574 0 0 13485/4 6765/2 45/4 11 30
Singer_p71 extended_Singer 72 4478 8 3957 11181 0 0 8115/2 8115/2 0 0 36
Bose_p71 extended_Bose 71 4341 8 7100 7398 0 0 70889/18 3945 121/18 6 35
Ruzsa_p71 extended_Ruzsa 70 4524 8 12215 13099 0 0 22925/6 7665/2 35/3 12 34
Singer_p73 extended_Singer 74 4753 8 4033 12229 0 0 77423/18 81939/19 3865/342 11 38
Bose_p73 extended_Bose 73 4682 8 9122 9004 0 0 8357/2 154846/37 483/74 7 37
Ruzsa_p73 extended_Ruzsa 72 4729 8 13811 10363 0 0 8115/2 8115/2 0 0 36
Singer_p79 extended_Singer 80 5563 8 10179 7379 0 0 91355/18 111723/22 301/99 3 44
Bose_p79 extended_Bose 79 5523 8 7423 13499 0 0 29651/6 212878/43 2275/258 9 43
Ruzsa_p79 extended_Ruzsa 78 5583 8 16066 11756 0 0 28861/6 4823 77/6 12 42
Singer_p83 extended_Singer 84 6159 9 7147 16892 0 0 33761/6 5644 103/6 17 39
Bose_p83 extended_Bose 83 6095 9 14679 12843 0 0 98753/18 10999/2 119/9 13 38
Ruzsa_p83 extended_Ruzsa 82 6229 9 23291 16543 0 0 10695/2 251695/47 725/94 8 47
Singer_p89 extended_Singer 90 6967 9 5732 14788 0 0 6511 6511 0 0 45
Bose_p89 extended_Bose 89 7102 9 16754 16690 0 0 31794/5 12733/2 77/10 8 44
Ruzsa_p89 extended_Ruzsa 88 7025 9 24204 12543 0 0 31042/5 6222 68/5 13 43
Singer_p97 extended_Singer 98 8509 9 15189 17013 0 0 38967/5 413595/53 2724/265 10 53
Bose_p97 extended_Bose 97 8408 9 14783 20371 0 0 38134/5 198693/26 1981/130 16 52
Ruzsa_p97 extended_Ruzsa 96 8762 9 37419 21081 0 0 7462 127167/17 313/17 19 51
Singer_p101 extended_Singer 102 9218 10 15463 25432 0 0 42389/5 8493 76/5 15 47
Bose_p101 extended_Bose 101 9176 10 27989 20201 0 0 8304 473851/57 523/57 10 57
Ruzsa_p101 extended_Ruzsa 100 9433 10 57279 14551 0 0 8132 455535/56 143/56 3 56
Singer_p103 extended_Singer 104 9581 10 10981 30369 0 0 44154/5 8854 116/5 23 49
Bose_p103 extended_Bose 103 9696 10 43064 14416 0 0 43267/5 17347/2 201/10 20 48
Ruzsa_p103 extended_Ruzsa 102 9675 10 50362 15668 0 0 42389/5 8493 76/5 15 47
Singer_p107 extended_Singer 108 10511 10 26727 25553 0 0 105165/11 9576 171/11 15 53
Bose_p107 extended_Bose 107 10430 10 32655 25375 0 0 103124/11 18791/2 453/22 21 52
Ruzsa_p107 extended_Ruzsa 106 10451 10 26119 43171 0 0 101103/11 9215 262/11 23 51
Singer_p109 extended_Singer 110 10767 10 16902 28748 0 0 9937 9937 0 0 55
Bose_p109 extended_Bose 109 10752 10 17642 37588 0 0 107226/11 19513/2 191/22 9 54
Ruzsa_p109 extended_Ruzsa 108 11057 10 49353 32957 0 0 105165/11 9576 171/11 15 53
Singer_p113 extended_Singer 114 11764 10 16815 41050 0 0 117831/11 633375/59 15096/649 24 59
Bose_p113 extended_Bose 113 11647 10 25901 36334 0 0 115670/11 611065/58 12855/638 20 58
Ruzsa_p113 extended_Ruzsa 112 11842 10 42292 41373 0 0 113529/11 196385/19 3184/209 16 57
Singer_p127 extended_Singer 128 14959 11 48762 37379 0 0 81923/6 27363/2 83/3 28 62
Bose_p127 extended_Bose 127 14764 11 41522 46456 0 0 147744/11 13461 327/11 29 61
Ruzsa_p127 extended_Ruzsa 126 14951 11 41797 73109 0 0 145323/11 26481/2 645/22 29 60
Singer_p131 extended_Singer 132 15893 11 40991 46756 0 0 29127/2 1165101/80 21/80 0 80
Bose_p131 extended_Bose 131 15889 11 67019 35655 0 0 43000/3 14343 29/3 9 65
Ruzsa_p131 extended_Ruzsa 130 15997 11 71759 53113 0 0 14105 28245/2 35/2 18 64
Singer_p137 extended_Singer 138 17245 11 31352 51940 0 0 15983 384307/24 715/24 30 72
Bose_p137 extended_Bose 137 17351 11 69804 36401 0 0 94451/6 1119756/71 12515/426 30 71
Ruzsa_p137 extended_Ruzsa 136 17443 11 62922 65151 0 0 31005/2 217415/14 190/7 27 70
Singer_p139 extended_Singer 140 17938 11 53722 43111 0 0 98825/6 1220703/74 2792/111 25 74
Bose_p139 extended_Bose 139 17579 11 34989 54309 0 0 16226 1186570/73 2072/73 29 73
Ruzsa_p139 extended_Ruzsa 138 18148 11 98452 44438 0 0 15983 384307/24 715/24 30 72
Singer_p149 extended_Singer 150 20521 12 44521 72614 0 0 19020 38111/2 71/2 36 72
Bose_p149 extended_Bose 149 20582 12 44931 97560 0 0 112541/6 18791 205/6 34 71
Ruzsa_p149 extended_Ruzsa 148 20751 12 98105 78022 0 0 36991/2 37053/2 31 31 70
Singer_p151 extended_Singer 152 20892 12 46936 57509 0 0 508377/26 39169/2 410/13 32 74
Bose_p151 extended_Bose 151 20926 12 63961 64022 0 0 501415/26 19320 905/26 34 73
Ruzsa_p151 extended_Ruzsa 150 21386 12 91804 92801 0 0 19020 38111/2 71/2 36 72
Singer_p157 extended_Singer 158 22954 12 54999 81942 0 0 551157/26 1697403/80 19959/1040 19 80
Bose_p157 extended_Bose 157 22999 12 89950 72251 0 0 41839/2 1653471/79 1661/158 11 79
Ruzsa_p157 extended_Ruzsa 156 23223 12 112070 89209 0 0 41285/2 639940/31 45/62 1 93
Singer_p163 extended_Singer 164 24516 12 50310 74943 0 0 595665/26 1973091/86 18294/559 32 86
Bose_p163 extended_Bose 163 24831 12 62095 110342 0 0 588127/26 1925703/85 77483/2210 35 85
Ruzsa_p163 extended_Ruzsa 162 24920 12 107398 94451 0 0 580637/26 89471/4 1849/52 35 84
Singer_p167 extended_Singer 168 26052 12 92239 60926 0 0 626297/26 722801/30 979/195 5 90
Bose_p167 extended_Bose 167 25609 12 69137 72664 0 0 618567/26 2118711/89 34023/2314 14 89
Ruzsa_p167 extended_Ruzsa 166 26042 12 70627 127994 0 0 610885/26 188145/8 2345/104 23 88
Singer_p173 extended_Singer 174 27808 13 99081 73741 0 0 673685/26 25950 1015/26 39 83
Bose_p173 extended_Bose 173 27931 13 71929 140231 0 0 665667/26 51275/2 454/13 35 82
Ruzsa_p173 extended_Ruzsa 172 28313 13 179005 95893 0 0 657697/26 25325 753/26 28 81
Singer_p179 extended_Singer 180 29825 13 63580 120370 0 0 194625/7 27825 150/7 21 89
Bose_p179 extended_Bose 179 29985 13 118214 109455 0 0 192382/7 55025/2 411/14 29 88
Ruzsa_p179 extended_Ruzsa 178 30130 13 143993 125861 0 0 190152/7 27200 248/7 35 87
Singer_p181 extended_Singer 182 30889 13 143224 78725 0 0 28450 3044278/107 128/107 2 107
Bose_p181 extended_Bose 181 30609 13 97298 128668 0 0 196881/7 56275/2 163/14 12 90
Ruzsa_p181 extended_Ruzsa 180 30938 13 170798 114435 0 0 194625/7 27825 150/7 21 89
Singer_p191 extended_Singer 192 34228 13 96724 124809 0 0 222555/7 3214380/101 22605/707 32 101
Bose_p191 extended_Bose 191 34174 13 131829 115977 0 0 220156/7 629759/20 5193/140 37 100
Ruzsa_p191 extended_Ruzsa 190 34379 13 140331 157148 0 0 31110 342654/11 444/11 41 99
Singer_p193 extended_Singer 194 34591 13 60869 130816 0 0 227392/7 3347578/103 11670/721 16 103
Bose_p193 extended_Bose 193 34788 13 116685 124452 0 0 224967/7 1093547/34 5951/238 25 102
Ruzsa_p193 extended_Ruzsa 192 35179 13 205645 102429 0 0 222555/7 3214380/101 22605/707 32 101
Singer_p197 extended_Singer 198 36543 14 165621 113616 0 0 237222/7 1220857/36 6007/252 24 108
Bose_p197 extended_Bose 197 36525 14 128626 185968 0 0 33535 3589860/107 1615/107 16 107
Ruzsa_p197 extended_Ruzsa 196 36566 14 201410 154540 0 0 33183 1758939/53 240/53 5 106
Singer_p199 extended_Singer 200 37356 14 131247 158273 0 0 242215/7 34641 272/7 38 95
Bose_p199 extended_Bose 199 37317 14 155157 167907 0 0 239712/7 68553/2 447/14 32 94
Ruzsa_p199 extended_Ruzsa 198 37849 14 308085 108282 0 0 237222/7 1220857/36 6007/252 24 108
Singer_p211 extended_Singer 212 41911 14 158629 142210 0 0 585688/15 4180386/107 37174/1605 24 107
Bose_p211 extended_Bose 211 41632 14 176296 135239 0 0 38665 2049908/53 663/53 13 106
Ruzsa_p211 extended_Ruzsa 210 42256 14 202144 214706 0 0 38286 2335548/61 102/61 2 122
Singer_p223 extended_Singer 224 46646 14 149548 153286 0 0 656428/15 744054/17 1534/255 6 119
Bose_p223 extended_Bose 223 46798 14 186645 174492 0 0 216793/5 2559200/59 5213/295 18 118
Ruzsa_p223 extended_Ruzsa 222 47485 14 280610 194809 0 0 214786/5 128954/3 412/15 27 117
Singer_p227 extended_Singer 228 48873 15 189442 228668 0 0 226968/5 90857/2 349/10 35 108
Bose_p227 extended_Bose 227 48435 15 207093 207852 0 0 674743/15 1845376/41 16177/615 27 123
Ruzsa_p227 extended_Ruzsa 226 49112 15 277459 267896 0 0 44574 5440051/122 2023/122 17 122
Singer_p229 extended_Singer 230 49564 15 198388 203177 0 0 138662/3 92539/2 293/6 49 110
Bose_p229 extended_Bose 229 48913 15 153907 219383 0 0 229031/5 45849 214/5 42 109
Ruzsa_p229 extended_Ruzsa 228 50269 15 334827 250803 0 0 226968/5 90857/2 349/10 35 108
Singer_p233 extended_Singer 234 51416 15 228021 194154 0 0 383183/8 95903/2 429/8 54 114
Bose_p233 extended_Bose 233 51389 15 139999 329681 0 0 712129/15 47531 836/15 55 113
Ruzsa_p233 extended_Ruzsa 232 51832 15 306479 266881 0 0 235276/5 94221/2 553/10 55 112
Singer_p239 extended_Singer 240 54033 15 186146 240874 0 0 100949/2 1160963/23 99/46 2 138
Bose_p239 extended_Bose 239 54143 15 224621 267694 0 0 400323/8 50054 109/8 13 119
Ruzsa_p239 extended_Ruzsa 238 54996 15 383316 263229 0 0 396865/8 99267/2 203/8 25 118
Singer_p241 extended_Singer 242 54621 15 162677 230038 0 0 410787/8 3133785/61 12273/488 25 122
Bose_p241 extended_Bose 241 54553 15 189754 247346 0 0 101821/2 6161805/121 3269/242 14 121
Ruzsa_p241 extended_Ruzsa 240 55717 15 403065 226035 0 0 100949/2 1160963/23 99/46 2 138
Singer_p251 extended_Singer 252 60061 15 205695 301995 0 0 223321/4 614560/11 1709/44 39 132
Bose_p251 extended_Bose 251 59941 15 271044 277041 0 0 442989/8 7259955/131 48081/1048 46 131
Ruzsa_p251 extended_Ruzsa 250 59790 15 379357 205178 0 0 439351/8 714609/13 5309/104 51 130
homometric_0_0 homometric 6 17 2 0 6 0 0 15 15 0 0 3
homometric_0_1 homometric 6 17 2 1 5 0 0 15 15 0 0 3
homometric_1_0 homometric 6 18 2 4 5 0 0 15 15 0 0 3
homometric_1_1 homometric 6 18 2 5 4 0 0 15 15 0 0 3
homometric_2_0 homometric 6 19 2 5 7 0 0 15 15 0 0 3
homometric_2_1 homometric 6 19 2 7 5 0 0 15 15 0 0 3
homometric_3_0 homometric 6 20 2 8 7 0 0 15 15 0 0 3
homometric_3_1 homometric 6 20 2 9 6 0 0 15 15 0 0 3
homometric_4_0 homometric 6 21 2 11 7 0 0 15 15 0 0 3
homometric_4_1 homometric 6 21 2 13 5 0 0 15 15 0 0 3
homometric_5_0 homometric 6 23 2 18 6 0 0 15 15 0 0 3
homometric_5_1 homometric 6 23 2 19 5 0 0 15 15 0 0 3
homometric_6_0 homometric 6 23 2 16 8 0 0 15 15 0 0 3
homometric_6_1 homometric 6 23 2 17 7 0 0 15 15 0 0 3
homometric_7_0 homometric 6 25 2 21 9 0 0 15 15 0 0 3
homometric_7_1 homometric 6 25 2 23 7 0 0 15 15 0 0 3
homometric_8_0 homometric 6 26 2 24 9 0 0 15 15 0 0 3
homometric_8_1 homometric 6 26 2 25 8 0 0 15 15 0 0 3
homometric_9_0 homometric 6 27 2 26 10 0 0 15 15 0 0 3
homometric_9_1 homometric 6 27 2 29 7 0 0 15 15 0 0 3
homometric_10_0 homometric 6 28 2 32 7 0 0 15 15 0 0 3
homometric_10_1 homometric 6 28 2 33 6 0 0 15 15 0 0 3
homometric_11_0 homometric 6 29 2 32 10 0 0 15 15 0 0 3
homometric_11_1 homometric 6 29 2 33 9 0 0 15 15 0 0 3
homometric_12_0 homometric 6 29 2 32 10 0 0 15 15 0 0 3
homometric_12_1 homometric 6 29 2 35 7 0 0 15 15 0 0 3
homometric_13_0 homometric 6 30 2 34 11 0 0 15 15 0 0 3
homometric_13_1 homometric 6 30 2 37 8 0 0 15 15 0 0 3
homometric_14_0 homometric 6 31 2 39 9 0 0 15 15 0 0 3
homometric_14_1 homometric 6 31 2 41 7 0 0 15 15 0 0 3
homometric_15_0 homometric 6 31 2 37 11 0 0 15 15 0 0 3
homometric_15_1 homometric 6 31 2 39 9 0 0 15 15 0 0 3
homometric_16_0 homometric 6 32 2 40 11 0 0 15 15 0 0 3
homometric_16_1 homometric 6 32 2 41 10 0 0 15 15 0 0 3
homometric_17_0 homometric 6 33 2 46 8 0 0 15 15 0 0 3
homometric_17_1 homometric 6 33 2 47 7 0 0 15 15 0 0 3
homometric_18_0 homometric 6 34 2 45 12 0 0 15 15 0 0 3
homometric_18_1 homometric 6 34 2 47 10 0 0 15 15 0 0 3
homometric_19_0 homometric 6 34 2 46 11 0 0 15 15 0 0 3
homometric_19_1 homometric 6 34 2 49 8 0 0 15 15 0 0 3
homometric_20_0 homometric 6 35 2 48 12 0 0 15 15 0 0 3
homometric_20_1 homometric 6 35 2 49 11 0 0 15 15 0 0 3
homometric_21_0 homometric 6 35 2 47 13 0 0 15 15 0 0 3
homometric_21_1 homometric 6 35 2 51 9 0 0 15 15 0 0 3
homometric_22_0 homometric 6 36 2 53 10 0 0 15 15 0 0 3
homometric_22_1 homometric 6 36 2 55 8 0 0 15 15 0 0 3
homometric_23_0 homometric 6 36 2 50 13 0 0 15 15 0 0 3
homometric_23_1 homometric 6 36 2 53 10 0 0 15 15 0 0 3
homometric_24_0 homometric 6 37 2 53 13 0 0 15 15 0 0 3
homometric_24_1 homometric 6 37 2 55 11 0 0 15 15 0 0 3
homometric_25_0 homometric 6 37 2 53 13 0 0 15 15 0 0 3
homometric_25_1 homometric 6 37 2 57 9 0 0 15 15 0 0 3
homometric_26_0 homometric 6 38 2 60 9 0 0 15 15 0 0 3
homometric_26_1 homometric 6 38 2 61 8 0 0 15 15 0 0 3
homometric_27_0 homometric 6 38 2 56 13 0 0 15 15 0 0 3
homometric_27_1 homometric 6 38 2 57 12 0 0 15 15 0 0 3
homometric_28_0 homometric 6 38 2 55 14 0 0 15 15 0 0 3
homometric_28_1 homometric 6 38 2 59 10 0 0 15 15 0 0 3
homometric_29_0 homometric 6 39 2 58 14 0 0 15 15 0 0 3
homometric_29_1 homometric 6 39 2 61 11 0 0 15 15 0 0 3
homometric_30_0 homometric 6 40 2 61 14 0 0 15 15 0 0 3
homometric_30_1 homometric 6 40 2 63 12 0 0 15 15 0 0 3
ET_11 ET 11 221 3 780 168 0 0 190/3 65 5/3 1 5
greedy_8 greedy 8 1655 2 4496 378 0 0 91/3 153/5 4/15 0 5
ET_17 ET 17 545 4 3079 660 0 0 345/2 175 5/2 2 7
greedy_16 greedy 16 16278 4 154495 6800 0 0 301/2 301/2 0 0 6
ET_37 ET 37 2665 6 30554 5110 0 0 969 1947/2 9/2 5 16
greedy_32 greedy 32 131059 5 1862312 92988 0 0 2117/3 12090/17 281/51 6 17
ET_67 ET 67 8845 8 170826 22344 0 0 13923/4 3495 57/4 14 31
greedy_64 greedy 64 1017090 8 33896640 2605074 0 0 6315/2 116886/37 117/74 2 37
SUMMARY paired_P_separations_at_fixed_t 31
SUMMARY total_rows 250
FIT golomb rows 24 positive 18 best_real 0.96518 fixed_load NA max_real 27/5
FIT singer rows 15 positive 11 best_real 1.44295 fixed_load NA max_real 189/16
FIT bose rows 15 positive 15 best_real 1.11618 fixed_load NA max_real 82/7
FIT ruzsa rows 15 positive 10 best_real 1.01352 fixed_load NA max_real 189/16
FIT cyclic16 rows 3 positive 0 best_real NA fixed_load NA max_real 0
FIT extended_Singer rows 36 positive 33 best_real 0.57696 fixed_load NA max_real 429/8
FIT extended_Bose rows 36 positive 36 best_real 0.86938 fixed_load NA max_real 836/15
FIT extended_Ruzsa rows 36 positive 35 best_real 0.42999 fixed_load NA max_real 553/10
FIT homometric rows 62 positive 0 best_real NA fixed_load NA max_real 0
FIT ET rows 4 positive 4 best_real 1.13182 fixed_load NA max_real 57/4
FIT greedy rows 4 positive 3 best_real 1.04572 fixed_load NA max_real 281/51
CONTROL k10 exact rank labelled capacity 51 105/2 4
```
