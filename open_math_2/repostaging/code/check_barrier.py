# SCRIPT: check_barrier
#!/usr/bin/env python3
"""Exact consistency replay for the smoothing barrier and the n=512 certificate.

Every assertion uses int/Fraction. Decimal values in the JSON are informational.
The universal lower-bound proof is in REPORT.md; this script checks the explicit
certificate against it, not the continuum theorem by enumeration.
"""
import hashlib
import json
from copy import deepcopy
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

from verify_certificate import require, verify

HERE = Path(__file__).resolve().parent
raw = (HERE / "certificate.json").read_bytes()
require(hashlib.sha256(raw).hexdigest() ==
        "fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab",
        "unexpected certificate")
c = json.loads(raw)
r = verify(c)
n = c["n"]
a = Fraction(r["a"])
b = Fraction(r["b"])
ab = Fraction(r["gamma_squared"])
require(ab == a*b, "ab recomputation")
require(a == Fraction(4, 3) - Fraction(1, 3*n*n), "uniform energy formula")
barrier = Fraction(8, 9)
optimal_b_for_a = barrier/a  # 8/(9a), the optimized dual lower bound on b.
require(b >= optimal_b_for_a, "dual b lower bound failed")
require(ab >= barrier, "8/9 barrier failed for explicit certificate")
require(r["covering_inequalities_passed"] == 2*c["L"]*n + 1,
        "not every covering inequality passed")

# A negative control is part of the replay: this corruption must break covering.
bad = deepcopy(c)
bad["renewal_numerators"][0] = 0
try:
    verify(bad)
except ValueError as exc:
    require("covering inequality failed" in str(exc), "wrong corruption failure")
    negative_control = str(exc)
else:
    raise AssertionError("corrupted certificate accepted")

with localcontext() as ctx:
    ctx.prec = 45
    def dec(x):
        return str(Decimal(x.numerator)/Decimal(x.denominator))
    informational = {
        "ab_decimal": dec(ab),
        "ab_minus_8/9_decimal": dec(ab-barrier),
        "n^2*(ab-8/9)_decimal": dec(n*n*(ab-barrier)),
        "b_dual_slack_decimal": dec(b-optimal_b_for_a),
    }
out = {
    "exact_rational_checks_passed": True,
    "certificate_sha256": hashlib.sha256(raw).hexdigest(),
    "n": n, "m": 2*n, "L": c["L"],
    "covering_inequalities_passed": r["covering_inequalities_passed"],
    "a": str(a), "b": str(b), "ab": str(ab),
    "8/(9a)": str(optimal_b_for_a),
    "b_minus_8/(9a)": str(b-optimal_b_for_a),
    "ab_minus_8/9": str(ab-barrier),
    "n^2_times_ab_minus_8/9": str(n*n*(ab-barrier)),
    "corrupted_certificate_rejected": negative_control,
    "informational_decimals_not_acceptance_steps": informational,
}
(HERE / "barrier_replay.json").write_text(json.dumps(out, indent=2)+"\n")
print(json.dumps(out, indent=2))
