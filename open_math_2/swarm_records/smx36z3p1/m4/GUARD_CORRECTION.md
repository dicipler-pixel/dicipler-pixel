# Correction before the successful guard-audit run

The two-role assertion in GUARD_PREDECLARATION.md omitted a third way a restricted row can fail to preserve the **exact** original killed set K: it can keep every original target and remain nonnegative while making a previously nonpositive atom strictly positive.

Add the binary role **spread control**: removing coordinate d creates a positive score on some atom of B\K. Save the least such new-positive atom ID. Now inclusion-minimality implies that every coordinate is guard, demand, or spread-control, possibly in several roles; assert that three-way invariant. The original kill rule is unchanged: the supplier-guard interpretation dies if no guard coordinate occurs anywhere. No result from the aborted two-role run is used.
