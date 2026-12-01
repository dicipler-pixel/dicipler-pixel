"""Tests for manifolds.py. Run: python -m unittest discover -s skills/snappy-query/scripts -p 'test_*.py'

The Offline tests need no SnapPy: they check input parsing and use a small fake table. The
WithSnapPy tests run only where python can import snappy, and WithSage only where SnapPy runs
inside SageMath; both are skipped otherwise (as in CI)."""

import contextlib
import importlib.util
import io
import os
import sys
import tempfile
import types
import unittest
from decimal import Decimal
from pathlib import Path

spec = importlib.util.spec_from_file_location("manifolds", Path(__file__).resolve().with_name("manifolds.py"))
manifolds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manifolds)
Fail = manifolds.Fail
try:
    manifolds.load()
except Fail:
    HAVE_SNAPPY = False
else:
    HAVE_SNAPPY = True


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = manifolds.main(list(argv))
    return code, out.getvalue()


class FakeHomology:
    def __init__(self, text, betti):
        self.text, self.betti = text, betti

    def __str__(self):
        return self.text

    def betti_number(self):
        return self.betti


class FakeManifold:
    def __init__(self, name, vol):
        self._name, self.vol = name, vol

    def name(self):
        return self._name

    def solution_type(self):
        return manifolds.GEOMETRIC

    def volume(self, accuracy=False):
        return (self.vol, 10) if accuracy else self.vol

    def homology(self):
        return FakeHomology("Z/5 + Z", 1)

    def cusp_info(self, key=None):
        return [True]


class FakeTable:
    """A census table holding N manifolds; records the filters it was called with."""
    calls = []

    def __init__(self, n=212641, kwargs=None):
        self.n, self.kwargs = n, kwargs or {}

    def keys(self):
        return ["id", "name", "cusps", "betti", "torsion", "volume", "chernsimons", "tets", "hash"]

    def __len__(self):
        return self.n

    def __call__(self, **kwargs):
        FakeTable.calls.append(kwargs)
        return FakeTable(7, kwargs)

    def find(self, where=None, order_by="id", limit=None, offset=None):
        FakeTable.calls.append({"order_by": order_by, "limit": limit, "offset": offset})
        rows = [FakeManifold("m%03d" % i, Decimal("2.0298832128") + i) for i in range(self.n)]
        return rows[offset:offset + limit]


class FakeSnapPy:
    database_objects = ["OrientableCuspedCensus", "HTLinkExteriors"]
    OrientableCuspedCensus = FakeTable()
    HTLinkExteriors = FakeTable(180511)


@contextlib.contextmanager
def fake_snappy():
    saved = manifolds._snappy
    manifolds._snappy = FakeSnapPy()
    FakeTable.calls = []
    try:
        yield
    finally:
        manifolds._snappy = saved


class Offline(unittest.TestCase):
    def test_names_and_fillings(self):
        self.assertEqual(manifolds.split_name("m003(-3,1)"), ("m003", [(-3, 1)]))
        self.assertEqual(manifolds.split_name(" m125( 1 , 2 )(0,0) "), ("m125", [(1, 2), (0, 0)]))
        self.assertEqual(manifolds.split_name("4_1"), ("4_1", None))
        for good in ("m004", "s596", "v1539", "t12845", "o9_44054", "o10_150721", "x050", "K5_2",
                     "4_1", "10_124", "5^2_1", "10^3_72", "K11n34", "L14n24425", "otet02_00001",
                     "ntet20_010000", "ocubecld05_00000", "ribbon_2_16_3079d007"):
            self.assertEqual(manifolds.check_name(good), good)
        for bad in ("m004' or '1'='1", "m4", "M004", "m\u0660\u0660\u0664", "4_1;import os", "", "m004 x",
                    "K16a1x", "__import__('os')", "L5 a1"):
            with self.assertRaises(Fail, msg=bad):
                manifolds.check_name(manifolds.split_name(bad)[0] if "(" not in bad else bad)
        for bad in ("(1,2", "(2,4)", "(1.5,2)", "(1,2)x", "(\u0661,2)", "(10000000,1)", "(a,b)"):
            with self.assertRaises(Fail, msg=bad):
                manifolds.parse_fills(bad)
        self.assertEqual(manifolds.parse_fills("(0,0)(1,0)(-1,3)"), [(0, 0), (1, 0), (-1, 3)])

    def test_dt_and_braid(self):
        self.assertEqual(manifolds.parse_dt("4,8,10,2,6"), [(4, 8, 10, 2, 6)])
        self.assertEqual(manifolds.parse_dt("[(6, 8), (2, 4)]"), [(6, 8), (2, 4)])
        self.assertEqual(manifolds.parse_dt("(4,-6,2)"), [(4, -6, 2)])
        for bad in ("4,6", "4,6,8", "1,3,5", "", "(4,6,2", "4;6;2", "4,6,2,__import__"):
            with self.assertRaises(Fail, msg=bad):
                manifolds.parse_dt(bad)
        self.assertEqual(manifolds.parse_braid("1,-2,1,-2"), [1, -2, 1, -2])
        self.assertEqual(manifolds.parse_braid("[1, 1, 1]"), [1, 1, 1])
        self.assertEqual(manifolds.parse_braid("1 -2 1 -2"), [1, -2, 1, -2])
        self.assertEqual(manifolds.parse_dt("4 8 10 2 6"), [(4, 8, 10, 2, 6)])
        for bad in ("1,0,2", "", "a,b", "1,,2", "1,-\u0662", "1 - 2"):
            with self.assertRaises(Fail, msg=bad):
                manifolds.parse_braid(bad)

    def test_spec(self):
        s = manifolds.parse_spec(["4_1"], {})
        self.assertEqual((s["kind"], s["base"], s["meridians"]), ("name", "4_1", True))
        self.assertFalse(manifolds.parse_spec(["m004"], {})["meridians"])
        s = manifolds.parse_spec([], {"--dt": "4,6,2", "--fill": "(1,1)"})
        self.assertEqual((s["kind"], s["fills"], s["meridians"]), ("dt", [(1, 1)], True))
        s = manifolds.parse_spec([], {"--isosig": "cPcbbbiht_BaCB(-3,1)"})
        self.assertEqual((s["base"], s["fills"]), ("cPcbbbiht_BaCB", [(-3, 1)]))
        for pos, opts in (([], {}), (["m004", "m003"], {}), (["m004"], {"--dt": "4,6,2"}),
                          ([], {"--dt": "4,6,2", "--braid": "1,1,1"}),
                          (["m003(-3,1)"], {"--fill": "(1,2)"}), ([], {"--isosig": "abc'"})):
            with self.assertRaises(Fail, msg=(pos, opts)):
                manifolds.parse_spec(pos, opts)

    def test_options(self):
        self.assertEqual(manifolds.parse_options(["m004", "--group"], ("--group",), ()),
                         (["m004"], {"--group": True}))
        for args in (["--group", "--group"], ["--bogus"], ["--dt"], ["--dt", ""]):
            with self.assertRaises(Fail, msg=args):
                manifolds.parse_options(args, ("--group",), ("--dt",))

    def test_homology(self):
        self.assertEqual(manifolds.parse_homology("Z/5 + Z"), (1, [5]))
        self.assertEqual(manifolds.parse_homology("Z/2+Z/3"), (0, [6]))
        self.assertEqual(manifolds.parse_homology("Z/6+Z/10+Z^2"), (2, [2, 30]))
        self.assertEqual(manifolds.parse_homology("0"), (0, []))
        self.assertEqual(manifolds.invariant_factors([3, 6]), [3, 6])
        self.assertEqual(manifolds.invariant_factors([4, 2, 3]), [2, 12])
        for bad in ("Z/1", "Z/", "Z5", "Z/5+", "Q", "Z/\u0665", "Z/5'--"):
            with self.assertRaises(Fail, msg=bad):
                manifolds.parse_homology(bad)

    def test_filters(self):
        cols = {"volume", "cusps", "betti", "torsion", "tets"}
        where, kw = manifolds.build_filter(["cusps=1", "volume>=2", "volume<3.5", "homology=Z/5+Z"],
                                           "OrientableCuspedCensus", cols)
        self.assertEqual(where, "(cusps = 1) and (volume >= 2) and (volume < 3.5) and "
                                "(betti = 1 and torsion = '[5]')")
        self.assertEqual(kw, {})
        where, _ = manifolds.build_filter(["volume=2.0299"], "T", cols)
        self.assertEqual(where, "(volume >= 2.02985 and volume < 2.02995)")
        where, kw = manifolds.build_filter(["crossings=12", "alternating=no", "tets<=20"],
                                           "HTLinkExteriors", cols)
        self.assertEqual((where, kw), ("(tets <= 20)", {"crossings": 12, "alternating": False}))
        self.assertEqual(manifolds.build_filter(["volume>=2", "volume<=2"], "T", cols)[0],
                         "(volume >= 2) and (volume <= 2)")
        for bad in (["cusps=1", "cusps=2"], ["volume>3", "volume<2"], ["volume>=2", "volume<2"],
                    ["volume>2", "volume>3"], ["betti=1", "homology=Z"], ["solids=2"],
                    ["crossings=12"], ["alternating=maybe"], ["homology>Z"], ["cusps=\u0661"],
                    ["volume=2;drop table"], ["colour=red"], ["cusps="], ["cusps"],
                    ["volume>=1e3"], ["cusps=1 or 1=1"]):
            with self.assertRaises(Fail, msg=bad):
                manifolds.build_filter(bad, "OrientableCuspedCensus", cols)

    def test_formatting(self):
        self.assertEqual(manifolds.fmt_real("2.02988321281931", 10), "2.0298832128")
        self.assertEqual(manifolds.fmt_real("8.9991289 E-17", 8), "0.00000000")
        self.assertEqual(manifolds.fmt_real("-0.153204133297152", 9), "-0.153204133")
        self.assertEqual(manifolds.fmt_real("0.94270736278", None), "0.94270736278")
        long = "0.942707362776927720921299603092211647590327105766883159014506776"
        self.assertEqual(manifolds.fmt_real(long, 63), long)

        class Z:
            def real(self):
                return "-8.881784197 E-16"

            def imag(self):
                return "3.4641016151"
        self.assertEqual(manifolds.fmt_complex(Z(), 10), "0.0000000000 + 3.4641016151*I")

    def test_census_with_fake_table(self):
        with fake_snappy():
            code, out = run("census", "cusped", "cusps=1", "--limit", "3", "--offset", "2",
                            "--sort", "volume")
            self.assertEqual(code, 0)
            self.assertEqual(FakeTable.calls[0], {"filter": "(cusps = 1)"})
            self.assertEqual(FakeTable.calls[1], {"order_by": "volume, id", "limit": 3, "offset": 2})
            self.assertIn("OrientableCuspedCensus: 7 of its 212641 manifolds match cusps=1", out)
            self.assertIn("rows 3-5 in volume order", out)
            self.assertIn("m002  4.0298832128  Z/5 + Z  1", out)
            self.assertIn("... 2 more; --offset 5 for the next rows", out)
            code, out = run("census", "ht", "crossings=15")
            self.assertEqual(FakeTable.calls[-2], {"crossings": 15})
            with self.assertRaisesRegex(Fail, "unknown table"):
                run("census", "nosuch")
            with self.assertRaisesRegex(Fail, "between 1 and 1000"):
                run("census", "cusped", "--limit", "1001")
            with self.assertRaisesRegex(Fail, "has no solids column"):
                run("census", "cusped", "solids=2")

    def test_usage_and_missing_snappy(self):
        self.assertEqual(run()[0], 2)
        self.assertEqual(run("--help")[0], 0)
        self.assertEqual(run("bogus")[0], 2)
        saved, saved_mod = dict(sys.modules), manifolds._snappy
        try:
            manifolds._snappy = None
            for name in [m for m in sys.modules if m == "snappy" or m.startswith("snappy.")]:
                del sys.modules[name]
            sys.modules["snappy"] = None          # makes every import of snappy fail
            with self.assertRaises(Fail) as e:
                manifolds.main(["identify", "m004"])
            self.assertIn("python3 -m venv --system-site-packages .venv-snappy", str(e.exception))
            self.assertIn("Do not use pip install --user", str(e.exception))
            self.assertIn("Ask the user", str(e.exception))
            sys.modules["snappy"] = types.ModuleType("snappy")
            with self.assertRaisesRegex(Fail, "Mathematical SnapPy is unavailable"):
                manifolds.load()
        finally:
            sys.modules.clear()
            sys.modules.update(saved)
            manifolds._snappy = saved_mod

    def test_verify_needs_sage(self):
        class NoSage:
            class sage_helper:
                _within_sage = False
        with self.assertRaisesRegex(Fail, "SageMath"):
            manifolds.need_sage(NoSage())

    def test_symmetry_from_a_subgroup(self):
        self.assertEqual(manifolds.symmetry_answer(True, False), "yes")
        self.assertEqual(manifolds.symmetry_answer(False, True), "no")
        self.assertIn("unknown", manifolds.symmetry_answer(False, False))


@unittest.skipUnless(HAVE_SNAPPY, "needs SnapPy (pip install snappy)")
class WithSnapPy(unittest.TestCase):
    def test_identify(self):
        out = run("identify", "4_1")[1]
        for name in ("m004", "K2_1", "K4a1", "otet02_00001"):
            self.assertIn(name, out)
        self.assertIn("in 5 of", out)
        out = run("identify", "--braid", "1,-2,1,-2")[1]
        self.assertIn("m004", out)
        out = run("identify", "m003(-3,1)")[1]
        self.assertIn("OrientableClosedCensus  m003(-3,1)", out)
        self.assertIn("recognized: S^3", run("identify", "4_1(1,0)")[1])
        self.assertIn("inconclusive", run("identify", "3_1")[1])
        with self.assertRaisesRegex(Fail, "SnapPy has no manifold"):
            run("identify", "m999")
        with self.assertRaisesRegex(Fail, "has 2 cusps"):
            run("identify", "m125(1,2)")

    def test_invariants(self):
        out = run("invariants", "m003(-3,1)", "--symmetry")[1]
        self.assertIn("volume: 0.9427073627", out)
        self.assertIn("modulo 1/2: 0.0600430666", out)
        self.assertIn("H_1: Z/5 + Z/5", out)
        self.assertIn("D6, order 12", out)
        out = run("invariants", "8_17", "--symmetry")[1]
        self.assertIn("amphicheiral): yes", out)
        self.assertIn("invertible knot: no", out)
        out = run("invariants", "m004", "--group")[1]
        self.assertIn("relator: aaabABBAb", out)
        self.assertIn("volume: 2.0298832128", out)
        self.assertIn("not hyperbolic", run("invariants", "5_2(1,0)")[1])
        self.assertIn("ntet20_010000: 1 cusp", run("invariants", "ntet20_010000")[1])

    def test_invalid_input_does_not_query_a_different_manifold(self):
        snappy = manifolds.load()
        with tempfile.TemporaryDirectory() as temp:
            cwd = Path.cwd()
            try:
                os.chdir(temp)
                snappy.Manifold("m004").save("ReviewTriangulation")
                snappy.Manifold("m004").save("m999")
                with self.assertRaises(Fail):
                    run("invariants", "--isosig", "ReviewTriangulation")
                with self.assertRaisesRegex(Fail, "SnapPy has no manifold"):
                    run("invariants", "m999")
            finally:
                os.chdir(cwd)
        sig = snappy.Manifold("m004").triangulation_isosig()
        self.assertIn("m004", run("identify", "--isosig", sig)[1])
        with self.assertRaisesRegex(Fail, "unlinked unknotted component"):
            run("invariants", "--braid", "2")
        with self.assertRaisesRegex(Fail, "did not apply filling"):
            run("invariants", "m000(0,1)")
        with self.assertRaisesRegex(Fail, "Klein bottle cusp"):
            run("fillings", "m000", "--max", "1")

    def test_census(self):
        out = run("census", "cusped", "tets=5", "--limit", "1")[1]
        self.assertIn("234 of its", out)
        out = run("census", "closed", "betti=2")[1]
        self.assertIn("1 of its 11031 manifolds", out)
        self.assertIn("v1539(5,1)", out)
        out = run("census", "ht", "crossings=12", "alternating=no", "cusps=1", "--limit", "1")[1]
        self.assertIn("888 of its", out)
        out = run("census", "closed", "--limit", "1")[1]
        self.assertIn("m003(-3,1)  0.9427073627", out)

    def test_fillings(self):
        out = run("fillings", "4_1", "--max", "2")[1]
        self.assertIn("1/0    negatively oriented  -", out)
        self.assertIn("S^3 (trivial fundamental group)", out)
        self.assertIn("m004(1,2)", out)
        self.assertIn("1/0, -4/1, -3/1, -2/1, -1/1, 0/1, 1/1, 2/1, 3/1, 4/1", out)


@unittest.skipUnless(HAVE_SNAPPY, "needs SnapPy inside SageMath")
class WithSage(unittest.TestCase):
    def setUp(self):
        if not manifolds.within_sage(manifolds.load()):
            self.skipTest("needs SnapPy inside SageMath")

    def test_verified(self):
        out = run("invariants", "m003(-3,1)", "--verify")[1]
        self.assertIn("verified hyperbolicity: yes", out)
        self.assertIn("verified volume: 0.94270736277", out)


if __name__ == "__main__":
    unittest.main()
