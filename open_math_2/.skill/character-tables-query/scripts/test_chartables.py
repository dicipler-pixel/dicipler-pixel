"""Tests for chartables.py. Run: python -m unittest discover -s skills/character-tables-query/scripts -p 'test_*.py'

The Offline tests need no GAP. The WithGap tests run only where python can import Sage or
passagemath with GAP's Character Table Library, and are skipped otherwise (as in CI)."""

import contextlib
import importlib.util
import io
import sys
import unittest
from fractions import Fraction
from pathlib import Path

spec = importlib.util.spec_from_file_location("chartables", Path(__file__).resolve().with_name("chartables.py"))
chartables = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chartables)
Fail = chartables.Fail
HAVE_GAP = importlib.util.find_spec("sage") is not None and any(
    importlib.util.find_spec(module) is not None for module in ("sage.all__sagemath_gap", "sage.all")
)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = chartables.main(list(argv))
    return code, out.getvalue()


class Offline(unittest.TestCase):
    def test_names(self):
        self.assertEqual(chartables.clean_name(" L2( 7 ) "), "L2(7)")
        self.assertEqual(chartables.clean_name("3^2:Q8.2"), "3^2:Q8.2")
        self.assertEqual(chartables.clean_name("Isoclinic((3^2x2).U4(3).2_3')"), "Isoclinic((3^2x2).U4(3).2_3')")
        for bad in ("", "  ", 'M11"); Exec("x', "M11;", "L\u2082(7)", "a\\b", "x" * 81, "M11\nM12"[:3] + "#"):
            with self.assertRaises(Fail, msg=bad):
                chartables.clean_name(bad)

    def test_numbers(self):
        self.assertEqual(chartables.parse_prime("11"), 11)
        for bad in ("1", "4", "0", "-2", "2.0", "x", "", "\u0661\u0661", "99999999"):
            with self.assertRaises(Fail, msg=bad):
                chartables.parse_prime(bad)
        self.assertEqual(chartables.parse_selection("1,3-5", 10), [1, 3, 4, 5])
        for bad in ("0", "11", "5-3", "1,1", "1-", "a", "", "\u0662"):
            with self.assertRaises(Fail, msg=bad):
                chartables.parse_selection(bad, 10)

    def test_values(self):
        self.assertEqual(chartables.value_tokens(["12,4,3,0", "-1", "1/2"]),
                         [("int", "12"), ("int", "4"), ("int", "3"), ("int", "0"), ("int", "-1"), ("frac", "1/2")])
        self.assertEqual(chartables.value_tokens(["b11,b11**,-i2,2+r5,z3"]),
                         [("irr", "b11"), ("irr", "b11**"), ("irr", "-i2"), ("irr", "2+r5"), ("irr", "z3")])
        self.assertEqual(chartables.value_tokens(["y'24,b7*2,-1+r5,2b7,b27&5"])[0], ("irr", "y'24"))
        for bad in ([""], ["1/0"], ["E(3)"], ["b7;Exec(1)"], ["z99999"], ["(1)"], ["\u0661"], ["1.5"],
                    ["r"], ["b7+"], ["qq"], ["b"], ["x"], ["1+2"]):
            with self.assertRaises(Fail, msg=bad):
                chartables.value_tokens(bad)

    def test_filters(self):
        f = chartables.parse_filters(["simple", "abelian=no", "order>=100", "order<1000", "classes=5"])
        self.assertEqual([(k, kind, v) for _, k, kind, v in f],
                         [("simple", "flag", True), ("abelian", "flag", False),
                          ("classes", "bound", (5, 5)), ("order", "bound", (100, 999))])
        self.assertEqual(f[3][0], "order>=100 order<=999")
        self.assertEqual(chartables.parse_filters(["Almost-Simple", "size>10"])[1][3], (11, None))
        for bad in (["simple", "simple=no"], ["order>=10", "order>20"], ["order>=100", "order<=10"],
                    ["order=5", "order<=10"], ["order=x"], ["order"], ["simple=maybe"], ["huge"],
                    ["order=\u0665"], ["sporadic>1"], ["sporadic bananas"], ["order>=1);Exec(1"]):
            with self.assertRaises(Fail, msg=bad):
                chartables.parse_filters(bad)

    def test_options(self):
        allowed = chartables.OPTIONS["table"]
        self.assertEqual(chartables.parse_options(["M11", "--mod", "2", "--all"], allowed),
                         ({"--mod": "2", "--all": True}, ["M11"]))
        self.assertEqual(chartables.parse_options(["M11", "--chars=1-3"], allowed)[0], {"--chars": "1-3"})
        self.assertEqual(chartables.parse_options(["M11", "-1,2"], chartables.OPTIONS["decompose"])[1], ["M11", "-1,2"])
        for bad in (["--mod"], ["--all", "--all"], ["--bogus"], ["--all=1"]):
            with self.assertRaises(Fail, msg=bad):
                chartables.parse_options(bad, allowed)

    def test_formatting(self):
        F = Fraction
        self.assertEqual(chartables.combination([F(1), F(0), F(2), F(-1)], [1, 10, 10, 11]),
                         ("X.1 + 2*X.3 - X.4", "1 + 2*10 - 11"))
        self.assertEqual(chartables.combination([F(-1), F(1)], [1, 5])[0], "-X.1 + X.2")
        self.assertEqual(chartables.combination([F(0)], [1]), ("0", "0"))
        self.assertEqual(chartables.decomposition_line([F(1), F(1, 2)], [1, 5]), "= X.1 + 1/2*X.2")
        self.assertEqual(chartables.decomposition_line([F(0), F(1)], [1, 5]), "= X.2   (degree 5)")
        self.assertEqual(chartables.degrees_text([1, 10, 10, 10, 11]), "1, 10 x3, 11")
        self.assertIn("... 5 more distinct degrees", chartables.degrees_text(list(range(45)), show_all=False))
        self.assertEqual(chartables.columns([["a", "bb", "c"], ["ddd", "e"]]), ["a    bb  c", "ddd  e"])
        self.assertEqual(chartables.capped(list("abcd"), 2, False), ["a", "b", "... 2 more; add --all to see them"])
        self.assertTrue(chartables.is_prime(7919) and not chartables.is_prime(7917))

    def test_usage(self):
        self.assertEqual(run()[0], 2)
        self.assertEqual(run("--help")[0], 0)
        self.assertEqual(run("bogus")[0], 2)
        with self.assertRaises(Fail):          # a bad option is reported before GAP starts
            run("show", "M11", "--mod", "2")
        with self.assertRaises(Fail):
            run("list", "huge")

    def test_missing_gap(self):
        saved, saved_gap = dict(sys.modules), chartables._gap
        try:
            chartables._gap = None
            for name in [m for m in sys.modules if m == "sage" or m.startswith("sage.")]:
                del sys.modules[name]
            sys.modules["sage"] = None          # makes every import of sage fail
            with self.assertRaises(Fail) as e:
                chartables.main(["show", "M11"])
            self.assertIn("passagemath-gap-pkg-ctbllib-data", str(e.exception))
        finally:
            sys.modules.clear()
            sys.modules.update(saved)
            chartables._gap = saved_gap


@unittest.skipUnless(HAVE_GAP, "needs Sage or passagemath with GAP and CTblLib")
class WithGap(unittest.TestCase):
    def test_show(self):
        out = run("show", "M11")[1]
        self.assertIn("order 7920 = 2^4 * 3^2 * 5 * 11", out)
        self.assertIn("sporadic simple", out)
        self.assertIn("6A     6      6            1320  2P=3A 3P=2A", out)
        self.assertIn("character degrees: 1, 10 x3, 11, 16 x2, 44, 45, 55", out)
        self.assertIn("maximal subgroups: 5 classes stored", out)
        self.assertIn("p = 2, 3, 5, 11", out)
        out = run("show", "l2(7)")[1]
        self.assertTrue(out.startswith("L3(2): "))
        self.assertIn("(l2(7) is another name of this table)", out)
        self.assertIn("... 134 more; add --all", run("show", "M")[1])
        with self.assertRaisesRegex(Fail, "no character table named"):
            run("show", "NoSuchGroup")
        with self.assertRaisesRegex(Fail, "is a Brauer table; use chartables.py brauer M11 2"):
            run("show", "M11mod2")

    def test_table(self):
        out = run("table", "M11")[1]
        self.assertIn("X.10    +    55 -1  1 -1  . -1  1  1   .   .", out)
        self.assertIn("= (-1+Sqrt(-11))/2 = b11", out)
        out = run("table", "M11", "--chars", "6")[1]
        self.assertIn("X.6", out)
        self.assertNotIn("X.5", out.split("rows X.i")[0])
        out = run("table", "A5", "--mod", "2")[1]
        self.assertIn("Y.4", out)
        self.assertIn("2-regular", out)
        self.assertIn("more lines of the table", run("table", "M")[1])
        with self.assertRaisesRegex(Fail, "does not divide"):
            run("table", "A5", "--mod", "7")
        with self.assertRaisesRegex(Fail, "no 2-modular table of M"):
            run("table", "M", "--mod", "2")
        with self.assertRaises(Fail):
            run("table", "M11", "--chars", "11")

    def test_maxes(self):
        out = run("maxes", "M11")[1]
        self.assertIn("5 classes of maximal subgroups", out)
        self.assertRegex(out, r"2\s+L2\(11\)\s+660\s+12\s+X\.1 \+ X\.5  \(1 \+ 11\); rank 2, multiplicity-free")
        out = run("maxes", "M12")[1]
        self.assertIn("M12M2 (the table of M11)", out)
        with self.assertRaisesRegex(Fail, "no complete list"):
            run("maxes", "L2(16)")

    def test_brauer(self):
        out = run("brauer", "M11", "2")[1]
        self.assertIn("degrees 1, 10, 16 x2, 44", out)
        self.assertIn("block 1: defect 4; 8 ordinary", out)
        self.assertIn("block 2: defect 0; X.6 = Y.3 (degree 16)", out)
        self.assertIn("X.10     55   1   1   1", out)
        self.assertIn("every 7-block has defect 0", run("brauer", "A5", "7")[1])
        with self.assertRaises(Fail):
            run("brauer", "A5", "4")

    def test_induce_restrict_decompose(self):
        out = run("induce", "M11", "2")[1]
        self.assertIn("index 12", out)
        self.assertIn("= X.1 + X.5   (degrees 1 + 11)", out)
        self.assertIn("rank 2", out)
        self.assertIn("5B->5A", out)
        out = run("induce", "M11", "L2(11)", "X.2")[1]
        self.assertIn("= X.6 + X.8   (degrees 16 + 44)", out)
        out = run("induce", "M11", "L2(11)", "1,1,1,1,1,1,1,1")[1]
        self.assertIn("= X.1 + X.5", out)
        out = run("restrict", "M11", "L2(11)")[1]
        self.assertRegex(out, r"X\.8\s+44\s+-> X\.2 \+ X\.3 \+ X\.5 \+ X\.7 \+ X\.8")
        out = run("decompose", "M11", "16,0,-2,0,1,0,0,0,b11,b11**")[1]
        self.assertIn("= X.6   (degree 16)", out)
        self.assertIn("a character of degree 16", out)
        out = run("decompose", "M11", "-1,-1,-1,3,-1,-1,1,1,-1,-1")[1]
        self.assertIn("= X.2 - X.5   (degrees 10 - 11)", out)
        self.assertIn("virtual", out)
        self.assertIn("not a generalized character", run("decompose", "M11", "1", "-1", "0,0,0,0,0,0,0,0")[1])
        with self.assertRaisesRegex(Fail, "10 classes"):
            run("decompose", "M11", "1,2,3")
        with self.assertRaisesRegex(Fail, "ATLAS irrationality"):
            run("decompose", "M11", "1,1,1,1,1,1,1,1,1,qq")
        with self.assertRaisesRegex(Fail, "no class fusion"):
            run("induce", "M11", "A7")
        with self.assertRaisesRegex(Fail, "SUB must be 1 to 5"):
            run("restrict", "M11", "6")

    def test_cyclotomic_coefficients_and_quotient_maps(self):
        out = run("decompose", "A5", ",".join(["z3"] * 5))[1]
        self.assertIn("= (E(3))*X.1", out)
        self.assertIn("not a generalized character", out)
        out = run("induce", "M11", "2", ",".join(["z3"] * 8))[1]
        self.assertIn("= (E(3))*X.1 + (E(3))*X.5", out)
        for command in ("induce", "restrict"):
            with self.assertRaisesRegex(Fail, "fails the subgroup check"):
                run(command, "A5", "2.A5")

    def test_search_and_list(self):
        out = run("search", "L2(7)")[1]
        self.assertIn('"l2(7)" is a name of the table L3(2)', out)
        out = run("list", "sporadic")[1]
        self.assertTrue(out.startswith("26 library tables match sporadic"))
        self.assertIn("M11  ", out)
        out = run("list", "simple", "abelian=no", "order<=10000")[1]
        self.assertTrue(out.startswith("16 library tables"))
        self.assertIn("more; add --all", run("list")[1][-200:])
        self.assertIn('no table name contains "zzzz"', run("search", "zzzz")[1])

    def test_version(self):
        out = run("version")[1]
        self.assertIn("CTblLib", out)
        self.assertIn("Breuer, T., CTblLib", out)


if __name__ == "__main__":
    unittest.main()
