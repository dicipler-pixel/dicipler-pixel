# Kill condition

The conjecture `C(v) >= B(v)-1 for every v` is decided by the least `v` for which `C(v) <= B(v)-2`. Stop and report immediately if such a `v` and a verified infeasibility certificate for size `B(v)-1` are found. Otherwise report only the largest initial range for which existence is independently verified, any verified infinite family, and the exact first undecided `v`; do not claim an exhaustive range from heuristic searches or solver output alone.
