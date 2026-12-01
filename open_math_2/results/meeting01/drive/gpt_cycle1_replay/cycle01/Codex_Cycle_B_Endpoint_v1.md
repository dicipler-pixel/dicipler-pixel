# Cycle B · Endpoint weights versus labelled mean profiles

28 November 2026. The census covers every pair (k,D) with 6≤k≤14 and optimal diameter ≤ D ≤ optimal diameter+10. Endpoints are fixed at 0 and D. An honest comparison always includes both orientations of every ruler. This is finite evidence about the relaxation.

## Results

The literal unnormalized objective has supremum +∞ in all 90 nonempty cells. Every cell admits a rational direction with strictly positive support difference. Multiplying that direction by positive integers makes the objective arbitrarily large. There is no finite optimal weight vector. The nine other cells contain no ruler at the specified exact diameter, so their honest maximum is undefined. They are (10,56), (10,57), (11,73), (12,86), (12,87), (12,88), (12,89), (13,107), (13,108).

The CSV records a finite normalized experiment for all 90 cells, including optimal weights. Write g_i=a_(i+1)−a_i, s_1=g_1+g_(k−1), s_2=g_2+g_(k−2). The two coefficients (u,v) satisfy |u|+|v|≤1. For example, at (6,17) the target gaps (3,6,2,5,1) give s_2=11; the honest maximum is 9, so (u,v)=(0,1) attains the projected optimum 2. At (14,137) the analogous values are 2364/35 and 31, giving 1279/35. Each endpoint-layer weight in the induced full vector appears twice, so the restricted answers divide by two if one instead imposes unit norm on the induced gap vector. These weights may depend on (k,D).

|k|Nonempty exact diameters|Reflection classes over all 11 diameters|Smallest projected optimum|Largest projected optimum|
|---:|---:|---:|---:|---:|
|6|11|2535|1/4|5|
|7|11|6266|1/2|13/2|
|8|11|7948|47/18|10|
|9|11|4952|30/7|13|
|10|9|1329|10|21|
|11|10|3872|136/11|23|
|12|7|187|157/9|533/18|
|13|9|561|363/14|151/4|
|14|11|381|270/11|1156/23|

All 28,031 recorded representatives pass the integer difference test. The census completed locally for 81 cells. For 18 further cells, complete public coordinate lists or equality of independently verified unique counts with the public exhaustive count supply completeness. The search node figure on CATALOG rows is the bounded local prefix's recorded node count, not the work done to produce the published catalogue. All 99 cell counts agree with the public table. Source, including mirror convention and complete lists for the linked cells: https://www.feiri.de/ogr/nearopt.html .

## Polytope and quantifiers

For fixed D let P consist of nonnegative real gaps summing to D. The M=k(k−1)/2 labelled span sums d_ij are their consecutive subsums. For each subset of t spans impose T_t≤Σd_ij≤t(D+1)−T_t, T_t=t(t+1)/2. These constraints are equivalent to their mean vector being in the convex hull of injections of the span labels into {1,…,D}. Sorting and the rearrangement inequality give the equivalence. No samplewise triangle equations are imposed. Denote by H the convex hull of the honest profiles. The requested maximization over target and weights is max_w[h_P(w)−h_H(w)]. Optimizing over both w and the target profile at once introduces a bilinear term. For fixed w, the target support is one linear program.

In two dimensions h_H is linear in each cone of the honest polygon's normal fan. Intersect that cone with any closed orthant and the unit weight diamond. The difference h_P−h_H is convex on this piece, so its maximum is attained at a vertex. The only directions required are coordinate axes and primitive outward edge normals. Segments use both normals; a point requires only the axes. Taking the maximum over these directions proves the finite optimum. Every optimized support comes with a rational feasible primal, nonnegative dual inequality multipliers, and a signed multiplier for the sum constraint. The verifier checks all prefix and suffix inequalities on the rational primal and exact primal–dual equality. The LP solver is used to discover certificates.

For the full gap vector with ||w||₁≤1, the k=6,D=17 maximum is 11/8. One optimizer is (−1/2,0,−1/4,1/4,0). At target gaps (1,4,5/2,7,5/2), the unnormalized weight (−2,0,−1,1,0) gives 5/2 on the target and at most −3 on every honest ruler. Dividing by four gives 11/8. The rays are obtained by intersecting honest-vertex normal cones with coordinate orthants. Each extreme ray has k−2 linearly independent binding equations from coordinate zeros and ties with other honest gap vectors. Exact rational nullspaces generated all 112 admissible directions. For cells with one honest reflection class, H is a segment; its cones have only one possible noncoordinate boundary. There the full set of rays consists of axes and two-coordinate directions perpendicular to the segment. Reflection identifies pairs of objective directions. The dedicated JSON files and b_full_summary.csv store the full normalized solutions for these ten one-class cells and the separate (6,17) anchor, eleven cells in total. The remaining normalized cells have a proven two-layer optimum, which provides a lower bound after converting to full-vector normalization.

## Census and checks

b_census.cpp performs exact ordered-prefix search using the published optimal diameters of smaller subrulers, distinct remaining gap lengths, unique endpoints and reflection. All reported finished searches can be repeated by supplying a sufficiently high node cap. The canonical orientation has first gap smaller than last, mandatory for distinct gaps in either orientation. Source for optimal diameters: https://www.feiri.de/ogr/nearopt.html .

At (14,137) a second search fixes the shorter outer gap f. The intervening 12 marks have diameter at least 85, so 2f+1≤137−85 and 1≤f≤25. b_stubs.cpp fills successively from opposite ends, bounds unknown subrulers by optimum, rejects exhausted ordered differences and midpoints, and tests a disjoint conflict matching. If n candidate positions contain t disjoint pairs of incompatible positions, at most n−t can be used. All 25 first-gap searches finished, with 3,671,040,616 visited nodes and 188 reflection classes. b_merge137.py checks every stub and recombines them. b_import.py checks all reported counts and verifies any supplemental coordinates directly.

To replay offline from the bundle, unpack it and run python b_verify.py for the rational certificate and raw-coordinate checks. Run python b_import.py to compare with the included source snapshots, and python b_merge137.py to reconstruct the largest locally completed case. To regenerate a two-layer LP certificate, run python b_gap.py 6 17 (SciPy and NumPy). To regenerate the full-vector anchor run python b_full_anchor.py (also SymPy); b_segment.py regenerates the segment cases. To rerun a local DFS, compile the C++ source with g++ -std=c++17 -O3. For example b_census takes 12 85 100000000 as arguments, and b_stubs takes 14 137 2000000000 f for each f=1,…,25. Coordinate rows go to stdout and completion status to stderr. The JSON primal/dual verifications and arithmetic checks need only Python's standard library.
