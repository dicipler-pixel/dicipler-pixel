#!/usr/bin/env python3
"""Identify hyperbolic 3-manifolds and knot and link exteriors, compute their invariants, and
search the census tables that come with SnapPy. SnapPy runs locally: python3 must be able to
import snappy (the PyPI package "snappy"). Nothing is sent over the network.

    manifolds.py identify SPEC
                         the manifolds isometric to SPEC in every SnapPy table, table by table
    manifolds.py invariants SPEC [--group] [--symmetry] [--verify]
                         volume, Chern-Simons invariant, homology, cusps, isometry signature;
                         optionally the fundamental group and the symmetry group
    manifolds.py census TABLE [FILTER ...] [--sort volume] [--limit N] [--offset N]
                         count the manifolds of a table matching every FILTER and list them
    manifolds.py fillings SPEC [--cusp K] [--max N] [--verify]
                         the Dehn fillings p/q of one cusp with |p| <= N and 0 <= q <= N,
                         and its slopes of length at most 6
    manifolds.py tables  the tables, their sizes and name formats
    manifolds.py version SnapPy, its census data, Python and Sage

SPEC is a manifold name, optionally with Dehn filling coefficients, one (p,q) per cusp and
(0,0) for a cusp left open: m004, m003(-3,1), 4_1, 5^2_1, K11n34, L5a1, K5_2, v1539(5,1),
m125(1,2)(0,0), otet02_00001. Instead of a name, give --isosig SIG (a triangulation
isomorphism signature), --dt CODE (a DT code: "4,8,10,2,6" for a knot, "(6,8),(2,4)" for a
link) or --braid WORD (a braid word: "1,-2,1,-2", i for sigma_i and -i for its inverse); each
of these takes --fill "(p,q)..." for fillings.

A FILTER for census is volume>=2, volume<3, volume=2.0299 (the volumes that round to this),
cusps=1, betti=1, tets=5, solids=4 (Platonic tables), homology=Z/5+Z, crossings=12
(HTLinkExteriors and LinkExteriors) or alternating=no (HTLinkExteriors). Integer filters also
take < <= > >=. census lists 50 rows unless --limit (at most 1000); --offset skips rows.
--verify needs SnapPy running inside SageMath.
"""
import importlib.util
import math
import re
import sys
import warnings
from decimal import Decimal, InvalidOperation, localcontext

SHOWN = 50
MAX_LIMIT = 1000
MAX_OFFSET = 10 ** 7
MAX_COEFF = 10 ** 6
MAX_SLOPE_RANGE = 15
DEFAULT_SLOPE_RANGE = 5
MAX_RELATORS_CHARS = 4000
MISSING = (
    "Mathematical SnapPy is unavailable for %s. If you used a different Python and "
    ".venv-snappy/bin/python exists, retry with it. Ask the user before installing SnapPy "
    "(about 100 MB to download). With approval, create the environment if needed with "
    "python3 -m venv --system-site-packages .venv-snappy and install with "
    ".venv-snappy/bin/python -m pip install snappy. On Open Math OS use /opt/math/bin/python "
    "for the venv creation so it can import SageMath. Do not use pip install --user on a shared VM.")

ASCII = re.ASCII
NAME_FORMS = [
    (r"[msvtxy][0-9]{3,5}", "census manifold: m003, s596, v1539, t12845; nonorientable m000, x050, y100"),
    (r"o9_[0-9]{5}|o10_[0-9]{6}", "9- and 10-tetrahedron census: o9_00000, o10_150721"),
    (r"[Kk][0-9]{1,2}_[0-9]{1,5}", "census knot: K2_1, K5_2"),
    (r"[0-9]{1,2}_[0-9]{1,4}", "Rolfsen-table knot: 4_1, 10_124, 11_51"),
    (r"[0-9]{1,2}\^[0-9]_[0-9]{1,4}", "Rolfsen-table link: 5^2_1, 10^3_72"),
    (r"[KL][0-9]{1,2}[an][0-9]{1,6}", "Hoste-Thistlethwaite knot or link: K11n34, L5a1, L14n24425"),
    (r"[on](?:tet|oct|cube|dode|icocld|cubecld|dodecld)[0-9]{2}_[0-9]{5,6}",
     "Platonic census: otet02_00001, ntet20_010000, ooct01_00001, ocubecld05_00000"),
    (r"ribbon_[0-9]_[0-9]{1,3}_[0-9a-f]{8}", "ribbon link: ribbon_2_16_3079d007"),
]
NAME_RE = re.compile("|".join("(?:%s)" % p for p, _ in NAME_FORMS), ASCII)
LINK_NAME_RE = re.compile(r"[0-9]{1,2}_[0-9]+|[0-9]{1,2}\^[0-9]_[0-9]+|[KL][0-9]{1,2}[an][0-9]+|"
                          r"[Kk][0-9]{1,2}_[0-9]+|ribbon_.*", ASCII)
ISOSIG_RE = re.compile(r"[A-Za-z0-9+-]{2,2000}(?:_[A-Za-z0-9+-]{1,2000})?", ASCII)
FILL_RE = re.compile(r"\(\s*(-?[0-9]{1,7})\s*,\s*(-?[0-9]{1,7})\s*\)", ASCII)
FILLS_RE = re.compile(r"(?:\(\s*-?[0-9]{1,7}\s*,\s*-?[0-9]{1,7}\s*\))+", ASCII)

ALIASES = {"cusped": "OrientableCuspedCensus", "closed": "OrientableClosedCensus",
           "nonorientable-cusped": "NonorientableCuspedCensus",
           "nonorientable-closed": "NonorientableClosedCensus", "census-knots": "CensusKnots",
           "rolfsen": "LinkExteriors", "ht": "HTLinkExteriors", "ribbon": "RibbonLinks"}
NOTES = {
    "OrientableCuspedCensus": "orientable cusped hyperbolic manifolds: m (2-5), s (6), v (7), "
                              "t (8), o9_ (9), o10_ (10 since snappy_manifolds 1.4)",
    "NonorientableCuspedCensus": "nonorientable cusped hyperbolic manifolds with 1 to 7 ideal "
                                 "tetrahedra: m (1-5), x (6), y (7)",
    "OrientableClosedCensus": "closed orientable hyperbolic manifolds of Hodgson and Weeks, as "
                              "fillings such as m003(-3,1); not known to be complete",
    "NonorientableClosedCensus": "closed nonorientable hyperbolic manifolds of Hodgson and Weeks",
    "CensusKnots": "knot exteriors in S^3 from the installed cusped census: K2_1, K5_2",
    "LinkExteriors": "Rolfsen-table names: knots up to 11 crossings, links up to 10 (4_1, 5^2_1); "
                     "includes non-hyperbolic ones",
    "HTLinkExteriors": "Hoste-Thistlethwaite knots and links up to 14 crossings (K11n34, L5a1), "
                       "15-crossing knots with snappy_15_knots; includes non-hyperbolic ones",
    "RibbonLinks": "ribbon links of Dunfield and Gong, with ribbon certificates",
}
SOLUTION = {
    "all tetrahedra positively oriented": "geometric",
    "contains negatively oriented tetrahedra": "negatively oriented",
    "contains flat tetrahedra": "flat",
    "contains degenerate tetrahedra": "degenerate",
    "unrecognized solution type": "unrecognized",
    "no solution found": "no solution",
    "not attempted": "not attempted",
}
GEOMETRIC = "all tetrahedra positively oriented"
NEGATIVE = "contains negatively oriented tetrahedra"
SPEC_OPTIONS = ("--isosig", "--dt", "--braid", "--fill")

_snappy = None


class Fail(Exception):
    pass


def load():
    """Import SnapPy once, quietly (its GUI parts warn when tkinter is missing)."""
    global _snappy
    if _snappy is None:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                import snappy
        except ImportError as e:
            if getattr(e, "name", None) not in (None, "snappy"):
                raise Fail("snappy is installed but cannot be imported: %s; with the user's "
                           "approval reinstall it in the project's environment "
                           "(.venv-snappy/bin/python -m pip install --force-reinstall snappy)" % e)
            raise Fail(MISSING % sys.executable)
        except Exception as e:
            raise Fail("importing snappy failed (%s); check the installation with the user" % short(e))
        if not callable(getattr(snappy, "Manifold", None)):
            raise Fail(MISSING % sys.executable)
        _snappy = snappy
    return _snappy


def within_sage(snappy):
    return bool(getattr(getattr(snappy, "sage_helper", None), "_within_sage", False))


def need_sage(snappy):
    if not within_sage(snappy):
        raise Fail("--verify needs SnapPy running inside SageMath. Run version with the same Python "
                   "to check SageMath availability. Use a project venv created from the SageMath "
                   "Python with --system-site-packages, or report that only numerical results are available.")


# ---------------------------------------------------------------- input parsing

def parse_options(args, flags, valued):
    """ARGS -> (positional arguments, {option: value or True}). Refuses unknown, repeated or
    valueless options."""
    pos, opts = [], {}
    i = 0
    while i < len(args):
        a = args[i]
        if a.startswith("--"):
            if a in opts:
                raise Fail("%s is given twice" % a)
            if a in flags:
                opts[a] = True
            elif a in valued:
                if i + 1 >= len(args) or args[i + 1] == "":
                    raise Fail("%s needs a value" % a)
                opts[a] = args[i + 1]
                i += 1
            else:
                known = sorted(set(flags) | set(valued))
                raise Fail("unknown option %s; this command takes %s" % (a, ", ".join(known) or "no options"))
        else:
            pos.append(a)
        i += 1
    return pos, opts


def parse_fills(text):
    """'(1,2)(0,0)' -> [(1, 2), (0, 0)]: integers, (0,0) for an open cusp, else coprime."""
    text = text.strip()
    if not FILLS_RE.fullmatch(text):
        raise Fail("Dehn filling coefficients are integer pairs, one per cusp, such as (-3,1) or "
                   "(1,2)(0,0); not %r" % text)
    fills = []
    for p, q in FILL_RE.findall(text):
        p, q = int(p), int(q)
        if abs(p) > MAX_COEFF or abs(q) > MAX_COEFF:
            raise Fail("filling coefficients must be at most %d in absolute value" % MAX_COEFF)
        if (p, q) != (0, 0) and math.gcd(p, q) != 1:
            raise Fail("(%d,%d) is not a primitive slope: the filling would be an orbifold, not a "
                       "manifold; use coprime p and q, or (0,0) for an open cusp" % (p, q))
        fills.append((p, q))
    return fills


def split_name(text):
    """'m003(-3,1)' -> ('m003', [(-3, 1)]); a bare name -> (name, None)."""
    text = (text or "").strip()
    i = text.find("(")
    base, fills = (text, None) if i < 0 else (text[:i], parse_fills(text[i:]))
    return base.strip(), fills


def check_name(base):
    if not NAME_RE.fullmatch(base):
        raise Fail("%r is not a manifold name SnapPy's tables use. Names look like:\n  %s\n"
                   "Use --isosig, --dt or --braid for other inputs." %
                   (base, "\n  ".join(desc for _, desc in NAME_FORMS)))
    return base


def parse_dt(text):
    """'4,8,10,2,6' or '(4,8,10,2,6)' or '[(6,8),(2,4)]' -> list of tuples of even integers."""
    t = re.sub(r"\s+", "", re.sub(r"(?<=[0-9])\s+(?=-?[0-9])", ",", (text or "").strip()))
    if t.startswith("[") and t.endswith("]"):
        t = t[1:-1]
    if not t:
        raise Fail("--dt needs a DT code such as 4,8,10,2,6 or (6,8),(2,4)")
    if "(" in t:
        component = r"\((?:-?[0-9]{1,4},)*-?[0-9]{1,4},?\)"
        if not re.fullmatch(r"%s(?:,%s)*" % (component, component), t, ASCII):
            raise Fail("not a DT code: %r (write components as (6,8),(2,4))" % text)
        parts = re.findall(r"\(([^()]*)\)", t)
    else:
        if not re.fullmatch(r"(?:-?[0-9]{1,4},)*-?[0-9]{1,4}", t, ASCII):
            raise Fail("not a DT code: %r (write the even integers separated by commas)" % text)
        parts = [t]
    code = [tuple(int(x) for x in part.split(",") if x) for part in parts]
    labels = sorted(abs(x) for comp in code for x in comp)
    if not labels or labels != list(range(2, 2 * len(labels) + 1, 2)):
        raise Fail("a DT code with n crossings uses each of 2, 4, ..., 2n once, up to sign; %r does "
                   "not" % text)
    if len(labels) > 200:
        raise Fail("this DT code has more than 200 crossings")
    return code


def parse_braid(text):
    t = re.sub(r"\s+", "", re.sub(r"(?<=[0-9])\s+(?=-?[0-9])", ",", (text or "").strip("[]() ")))
    if not re.fullmatch(r"(?:-?[0-9]{1,2},)*-?[0-9]{1,2}", t, ASCII):
        raise Fail("--braid needs a braid word of nonzero integers such as 1,-2,1,-2, not %r" % text)
    word = [int(x) for x in t.split(",")]
    if 0 in word:
        raise Fail("braid generators are nonzero: i is sigma_i and -i its inverse")
    if len(word) > 500:
        raise Fail("this braid word has more than 500 letters")
    return word


def parse_spec(pos, opts):
    """The manifold named by the positional argument or by --isosig/--dt/--braid."""
    sources = [o for o in ("--isosig", "--dt", "--braid") if o in opts]
    if len(sources) > 1 or (sources and pos):
        raise Fail("give one manifold: a name, or one of --isosig, --dt, --braid")
    if not sources and not pos:
        raise Fail("give one manifold name (such as m004, 4_1 or m003(-3,1)) or one of --isosig, "
                   "--dt, --braid")
    if not sources and len(pos) > 1:
        raise Fail("give one manifold; extra arguments: %s" % " ".join(pos[1:]))
    spec = {"fills": None}
    if sources:
        kind = sources[0]
        if kind == "--isosig":
            base, fills = split_name(opts[kind])
            if not ISOSIG_RE.fullmatch(base):
                raise Fail("an isomorphism signature has letters, digits, + and -, optionally "
                           "with _ and a decoration; not %r" % base)
            spec.update(kind="isosig", base=base, fills=fills, label=opts[kind].strip())
        elif kind == "--dt":
            code = parse_dt(opts[kind])
            spec.update(kind="dt", code=code, label="DT %s" % code)
        else:
            word = parse_braid(opts[kind])
            spec.update(kind="braid", word=word, label="braid %s" % word)
    else:
        base, fills = split_name(pos[0])
        spec.update(kind="name", base=check_name(base), fills=fills, label=pos[0].strip())
    if "--fill" in opts:
        if spec["fills"] is not None:
            raise Fail("give the filling once: inside the name or with --fill")
        spec["fills"] = parse_fills(opts["--fill"])
        spec["label"] += opts["--fill"].strip()
    spec["meridians"] = spec["kind"] in ("dt", "braid") or (
        spec["kind"] == "name" and bool(LINK_NAME_RE.fullmatch(spec["base"])))
    return spec


# ---------------------------------------------------------------- building manifolds

def short(e):
    text = str(e).strip().splitlines()
    return "%s: %s" % (type(e).__name__, text[0] if text else "")


def named_manifold(snappy, name):
    if name.startswith("k"):
        name = "K" + name[1:]
    for table in table_names(snappy):
        if table in ("OrientableClosedCensus", "NonorientableClosedCensus"):
            # Their base names refer to unfilled cusped manifolds until a slope is given.
            continue
        try:
            return getattr(snappy, table)[name]
        except KeyError:
            continue
    raise KeyError(name)


def build(spec, snappy, init_cs=False):
    """The SnapPy manifold of SPEC, with its fillings. With INIT_CS the Chern-Simons invariant
    is computed before filling, which SnapPy needs to know it for the filled manifold."""
    try:
        if spec["kind"] == "name":
            M = named_manifold(snappy, spec["base"])
        elif spec["kind"] == "isosig":
            M = snappy.Manifold("empty")
            M._from_isosig(spec["base"])
            M.set_name(spec["base"])
        else:
            if spec["kind"] == "dt":
                from spherogram.codecs import DTcodec
                L = DTcodec(spec["code"]).link()
            else:
                L = snappy.Link(braid_closure=spec["word"])
            dropped = getattr(L, "unlinked_unknot_components", 0)
            if dropped:
                raise Fail("SnapPy dropped %d unlinked unknotted component%s from this %s, so it cannot "
                           "compute the requested exterior" % (dropped, "s" if dropped > 1 else "", spec["kind"]))
            if not L.crossings:
                raise Fail("this %s gives a link without crossings (an unlink); it has no "
                           "hyperbolic exterior" % spec["kind"])
            M = L.exterior()
            M.set_name(spec["kind"])
    except Fail:
        raise
    except KeyError as e:
        raise Fail("SnapPy has no manifold %r (%s). Check the name against `manifolds.py tables`; "
                   "15-crossing knots need the optional snappy_15_knots, and larger knots have no names here"
                   % (spec.get("base", spec["label"]), short(e)))
    except Exception as e:
        raise Fail("SnapPy could not build %s: %s" % (spec["label"], short(e)))
    n = M.num_cusps()
    fills = spec["fills"]
    if fills is not None:
        if len(fills) != n:
            example = " (it is closed already)" if n == 0 else ", such as %s" % ("(1,2)" + "(0,0)" * (n - 1))
            raise Fail("%s has %d cusp%s: give one (p,q) per cusp, with (0,0) for a cusp left open%s"
                       % (spec["label"], n, "" if n == 1 else "s", example))
        if init_cs and M.is_orientable():
            try:
                M.chern_simons()
            except Exception:
                pass
        try:
            M.dehn_fill(fills)
        except Exception as e:
            raise Fail("SnapPy could not fill %s: %s" % (spec["label"], short(e)))
        for i, (slope, complete) in enumerate(zip(fills, M.cusp_info("is_complete"))):
            if complete != (slope == (0, 0)):
                raise Fail("SnapPy did not apply filling (%d,%d) to cusp %d (%s)" %
                           (*slope, i, M.cusp_info(i)["topology"]))
    return M


def name_of(M):
    """SnapPy's notation, without the (0,0) of open cusps when no cusp is filled."""
    if all(M.cusp_info("is_complete")):
        return M.name()
    return str(M)


def fmt_real(x, acc=None):
    """A SnapPy real (plain or Sage) as text, to ACC decimal places when SnapPea estimates them."""
    s = str(x).replace(" ", "")
    with localcontext() as ctx:
        ctx.prec = 200
        try:
            d = Decimal(s)
        except InvalidOperation:
            return s
        if acc is None or not d.is_finite():
            return s
        acc = max(0, min(int(acc), 80))
        q = d.quantize(Decimal(1).scaleb(-acc))
        return format(abs(q) if q == 0 else q, "f")


def fmt_complex(z, acc=None):
    try:
        re_, im = z.real(), z.imag()
    except Exception:
        return str(z)
    a, b = fmt_real(re_, acc), fmt_real(im, acc)
    return "%s %s %s*I" % (a, "-" if b.startswith("-") else "+", b.lstrip("-"))


def cusp_summary(M):
    n, complete = M.num_cusps(), M.cusp_info("is_complete")
    if n == 0:
        return "closed"
    open_ = complete.count(True)
    if open_ == n:
        return "%d cusp%s" % (n, "" if n == 1 else "s")
    if open_ == 0:
        return "closed (%d cusp%s filled)" % (n, "" if n == 1 else "s")
    return "%d of %d cusps open" % (open_, n)


def header(M, spec):
    return "%s: %s, %d ideal tetrahedra, %s; solution type: %s" % (
        spec["label"], cusp_summary(M), M.num_tetrahedra(),
        "orientable" if M.is_orientable() else "nonorientable", M.solution_type())


def volume_text(M):
    vol, acc = M.volume(accuracy=True)
    return fmt_real(vol, acc), acc


def recognize(M):
    """For a closed orientable manifold whose simplified fundamental group has at most one
    generator, what that group forces (by geometrization); otherwise None."""
    if M.num_cusps() and any(M.cusp_info("is_complete")) or not M.is_orientable():
        return None
    try:
        gens = M.fundamental_group().num_generators()
    except Exception:
        return None
    if gens == 0:
        return "S^3 (trivial fundamental group)"
    if gens == 1:
        H = M.homology()
        if H.betti_number() == 1:
            return "S^2 x S^1 (fundamental group Z)"
        if not [d for d in H.elementary_divisors() if d not in (0, 1)]:
            return "S^3 (cyclic fundamental group with trivial H_1)"
        return "lens space with H_1 = %s (cyclic fundamental group)" % H
    return None


def table_names(snappy):
    names = [n for n in getattr(snappy, "database_objects", []) if hasattr(snappy, n)]
    if not names:
        raise Fail("this SnapPy lists no census tables (snappy.database_objects is empty); "
                   "reinstall snappy and snappy_manifolds")
    return names


# ---------------------------------------------------------------- identify

def identify_all(snappy, M):
    """(found [(table, manifold)], inconclusive [table], errors [(table, message)])."""
    found, unsure, errors = [], [], []
    for name in table_names(snappy):
        try:
            r = getattr(snappy, name).identify(M)
        except Exception as e:
            errors.append((name, short(e)))
            continue
        if r is None:
            unsure.append(name)
        elif r is not False:
            found.append((name, r))
    return found, unsure, errors


def cmd_identify(args):
    pos, opts = parse_options(args, (), SPEC_OPTIONS)
    spec = parse_spec(pos, opts)
    snappy = load()
    M = build(spec, snappy)
    print(header(M, spec))
    known = recognize(M)
    if known:
        print("recognized: %s; it is not hyperbolic" % known)
    elif M.solution_type() in (GEOMETRIC, NEGATIVE):
        print("volume: %s" % volume_text(M)[0])
    if M.solution_type() != GEOMETRIC:
        print("note: without a geometric solution SnapPy's isometry search can miss matches; "
              "see SKILL.md")
    found, unsure, errors = identify_all(snappy, M)
    tables = len(table_names(snappy))
    if found:
        print("isometric to a manifold in %d of %d tables:" % (len(found), tables))
        print_rows([[t, name_of(N)] for t, N in found])
    elif unsure or errors:
        print("no match confirmed across the %d tables" % tables)
    else:
        print("no match in the %d tables" % tables)
    if unsure:
        print("inconclusive in %s: a manifold there has the same SnapPy hash (volume, homology, "
              "cusps) but no isometry was found" % ", ".join(unsure))
    for t, msg in errors:
        print("%s: SnapPy failed (%s)" % (t, msg))


# ---------------------------------------------------------------- invariants

def cmd_invariants(args):
    pos, opts = parse_options(args, ("--group", "--symmetry", "--verify"), SPEC_OPTIONS)
    spec = parse_spec(pos, opts)
    snappy = load()
    verify = "--verify" in opts
    if verify:
        need_sage(snappy)
    M = build(spec, snappy, init_cs=True)
    print(header(M, spec))
    st = M.solution_type()
    vol, acc = volume_text(M)
    known = recognize(M)
    if known:
        print("recognized: %s, so not hyperbolic; SnapPy's volume %s is meaningless" % (known, vol))
    elif st == GEOMETRIC:
        print("volume: %s (SnapPea estimates %s correct decimal places)" % (vol, acc))
    elif st == NEGATIVE:
        print("volume: %s, from a solution with negatively oriented tetrahedra: often the "
              "hyperbolic volume, but no evidence of hyperbolicity (--verify can certify it)" % vol)
    else:
        print("volume: %s is not a hyperbolic volume: no geometric solution was found" % vol)
    if M.is_orientable():
        try:
            cs, cacc = M.chern_simons(accuracy=True)
            print("Chern-Simons invariant CS/(2 pi^2), defined modulo 1/2: %s (%s decimal places)%s"
                  % (fmt_real(cs, cacc), cacc, "" if st == GEOMETRIC else
                     ", from a non-geometric solution: not reliable"))
        except Exception as e:
            print("Chern-Simons invariant: not computed (%s)" % short(e))
    else:
        print("Chern-Simons invariant: not defined (nonorientable)")
    H = M.homology()
    print("first homology H_1: %s (Betti number %d)" % (H, H.betti_number()))
    for i, c in enumerate(M.cusp_info()):
        if c["is_complete"]:
            print("cusp %d: open, %s, shape %s (longitude/meridian)"
                  % (i, c["topology"], fmt_complex(c["shape"], c.get("shape_accuracy"))))
        else:
            p, q = c["filling"]
            print("cusp %d: filled (%d,%d)" % (i, int(p), int(q)))
    try:
        print("isometry signature: %s" % M.isometry_signature())
    except Exception as e:
        print("isometry signature: not computed (%s)" % short(e))
    if "--group" in opts:
        group_lines(M)
    if "--symmetry" in opts:
        symmetry_lines(M, spec)
    if verify:
        verified_lines(M)


def group_lines(M):
    try:
        G = M.fundamental_group()
        gens, rels = list(G.generators()), list(G.relators())
    except Exception as e:
        print("fundamental group: not computed (%s)" % short(e))
        return
    text = ", ".join(rels)
    if len(text) > MAX_RELATORS_CHARS:
        text = text[:MAX_RELATORS_CHARS] + " ... (%d characters in all)" % len(text)
    print("fundamental group: %d generator%s %s; %d relator%s: %s"
          % (len(gens), "" if len(gens) == 1 else "s", ", ".join(gens), len(rels),
             "" if len(rels) == 1 else "s", text or "none"))
    try:
        curves = G.peripheral_curves()
    except Exception:
        curves = []
    for i, curve in enumerate(curves):
        if M.cusp_info(i)["is_complete"]:
            print("cusp %d peripheral curves: meridian %s, longitude %s" % (i, curve[0], curve[1]))


def symmetry_answer(found, full):
    if found:
        return "yes"
    return "no" if full else "unknown (only a subgroup found)"


def symmetry_lines(M, spec):
    try:
        G = M.symmetry_group()
    except Exception as e:
        print("symmetry group: not computed (%s)" % short(e))
        return
    full = G.is_full_group()
    print("symmetry group (isometries of the manifold): %s, order %d%s"
          % (G, G.order(), "" if full else "; SnapPy found this subgroup and the full group may be larger"))
    if M.is_orientable():
        print("orientation-reversing isometry (amphicheiral): %s" % symmetry_answer(G.is_amphicheiral(), full))
    open_ = M.cusp_info("is_complete")
    if spec["meridians"] and all(open_):
        try:
            K = M.symmetry_group(of_link=True)
            full_link = K.is_full_group()
            print("symmetries taking meridians to meridians (of the knot or link): %s, order %d%s"
                  % (K, K.order(), "" if full_link else "; possibly a subgroup"))
            if open_ == [True]:
                print("invertible knot: %s" % symmetry_answer(K.is_invertible_knot(), full_link))
        except Exception as e:
            print("symmetries of the knot or link: not computed (%s)" % short(e))


def verified_lines(M):
    if not M.is_orientable():
        print("verified: SnapPy verifies orientable manifolds only")
        return
    try:
        ok = M.verify_hyperbolicity()[0]
    except Exception as e:
        print("verified hyperbolicity: failed (%s)" % short(e))
        ok = False
    else:
        print("verified hyperbolicity: %s" % ("yes (interval arithmetic)" if ok else
                                              "not verified (this does not show it is not hyperbolic)"))
    if not ok:
        return
    for label, fn in (("verified volume", lambda: M.volume(verified=True)),
                      ("verified isometry signature", lambda: M.isometry_signature(verified=True))):
        try:
            print("%s: %s" % (label, fn()))
        except Exception as e:
            print("%s: failed (%s)" % (label, short(e)))
    filled = M.cusp_info("is_complete").count(False)
    if filled == 0 or M.num_cusps() == 1:
        try:
            print("verified complex volume vol + i CS (CS modulo pi^2/2): %s"
                  % M.complex_volume(verified_modulo_2_torsion=True))
        except Exception as e:
            print("verified complex volume: failed (%s)" % short(e))


# ---------------------------------------------------------------- census

def parse_number(value, key):
    if not re.fullmatch(r"[0-9]{1,6}", value, ASCII):
        raise Fail("%s needs a whole number, not %r" % (key, value))
    return int(value)


def parse_volume(value):
    if not re.fullmatch(r"[0-9]{1,3}(?:\.[0-9]{1,15})?", value, ASCII):
        raise Fail("volume needs a decimal number such as 2.0299, not %r" % value)
    return Decimal(value)


def invariant_factors(orders):
    """Cyclic orders [2, 3, 4] -> invariant factors [2, 12] (each divides the next)."""
    powers = {}
    for n in orders:
        m, p = n, 2
        while p * p <= m:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            if e:
                powers.setdefault(p, []).append(p ** e)
            p += 1
        if m > 1:
            powers.setdefault(m, []).append(m)
    length = max((len(v) for v in powers.values()), default=0)
    factors = [1] * length
    for v in powers.values():
        v.sort(reverse=True)
        for i, pe in enumerate(v):
            factors[i] *= pe
    return sorted(factors)


def parse_homology(value):
    """'Z/5 + Z' -> (betti 1, torsion invariant factors [5]); '0' is the trivial group."""
    t = re.sub(r"\s+", "", value)
    if t == "0":
        return 0, []
    term = r"(?:Z(?:/[0-9]{1,6})?|Z\^[0-9]{1,2})"
    if not re.fullmatch(r"%s(?:\+%s)*" % (term, term), t, ASCII):
        raise Fail("homology looks like Z/5+Z, Z^2 or 0 (the trivial group), not %r" % value)
    betti, orders = 0, []
    for term in t.split("+"):
        if term == "Z":
            betti += 1
        elif term.startswith("Z^"):
            betti += int(term[2:])
        else:
            n = int(term[2:])
            if n < 2:
                raise Fail("a cyclic summand Z/n needs n >= 2, not %s" % term)
            orders.append(n)
    return betti, invariant_factors(orders)


FILTER_RE = re.compile(r"([a-z_]+)(<=|>=|=|<|>)(.*)", ASCII)
INT_KEYS = ("cusps", "betti", "tets", "solids")


def build_filter(words, table, columns):
    """FILTER words -> (SQL condition built only from validated numbers, keyword filters)."""
    conds, kwargs, seen, bounds = [], {}, {}, {}
    for w in words:
        m = FILTER_RE.fullmatch(w.replace(" ", ""))
        if not m:
            raise Fail("a filter looks like volume>=2, cusps=1 or homology=Z/5+Z; not %r" % w)
        key, op, value = m.groups()
        if not value:
            raise Fail("%s%s needs a value" % (key, op))
        slot = "=" if op == "=" else ("low" if op[0] == ">" else "high")
        used = seen.setdefault(key, set())
        if slot in used or "=" in used or (slot == "=" and used):
            raise Fail("%s is filtered twice; give it once, or one lower and one upper bound" % key)
        used.add(slot)
        if key in ("homology", "crossings", "alternating") and op != "=":
            raise Fail("%s takes = only" % key)
        if key in INT_KEYS or key in ("volume", "homology"):
            needed = ("betti", "torsion") if key == "homology" else (key,)
            missing = [c for c in needed if c not in columns]
            if missing:
                usable = [c for c in ("volume",) + INT_KEYS if c in columns]
                raise Fail("%s has no %s column; its numeric filters are %s"
                           % (table, missing[0], ", ".join(usable)))
        if key == "volume":
            x = parse_volume(value)
            if op == "=":
                half = Decimal(5).scaleb(x.as_tuple().exponent - 1)
                conds.append("volume >= %s and volume < %s" % (x - half, x + half))
            else:
                conds.append("volume %s %s" % (op, x))
                bounds.setdefault(key, {})[slot] = (op, x)
        elif key in INT_KEYS:
            n = parse_number(value, key)
            conds.append("%s %s %d" % (key, op, n))
            if slot != "=":
                bounds.setdefault(key, {})[slot] = (op, Decimal(n))
        elif key == "homology":
            betti, torsion = parse_homology(value)
            conds.append("betti = %d and torsion = '[%s]'" % (betti, ", ".join(str(d) for d in torsion)))
        elif key == "crossings":
            if table not in ("HTLinkExteriors", "LinkExteriors"):
                raise Fail("crossings= works for HTLinkExteriors and LinkExteriors only")
            kwargs["crossings"] = parse_number(value, key)
        elif key == "alternating":
            if table != "HTLinkExteriors":
                raise Fail("alternating= works for HTLinkExteriors only")
            if value.lower() not in ("yes", "no"):
                raise Fail("alternating takes yes or no, not %r" % value)
            kwargs["alternating"] = value.lower() == "yes"
        else:
            raise Fail("unknown filter %r; filters: volume, cusps, betti, tets, solids, homology, "
                       "crossings, alternating" % key)
    if "homology" in seen and "betti" in seen:
        raise Fail("homology= already fixes the Betti number; drop betti")
    for key, b in bounds.items():
        if "low" in b and "high" in b:
            (lop, lo), (hop, hi) = b["low"], b["high"]
            if lo > hi or (lo == hi and (lop, hop) != (">=", "<=")):
                raise Fail("the %s bounds leave nothing: give the lower bound below the upper one" % key)
    return " and ".join("(%s)" % c for c in conds), kwargs


def resolve_table(snappy, word):
    names = table_names(snappy)
    key = (word or "").strip().lower()
    target = ALIASES.get(key)
    for n in names:
        if n.lower() == key or n == target:
            return n
    raise Fail("unknown table %r. Tables: %s; short names: %s"
               % (word, ", ".join(names), ", ".join("%s (%s)" % kv for kv in ALIASES.items())))


def row_fields(M):
    st = M.solution_type()
    vol = volume_text(M)[0] if st in (GEOMETRIC, NEGATIVE) else "-"
    note = "" if st == GEOMETRIC else "[%s]" % SOLUTION.get(st, st)
    return [name_of(M), vol, str(M.homology()), str(M.cusp_info("is_complete").count(True)), note]


def print_rows(rows):
    """Rows of text fields, left-aligned in columns."""
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    for r in rows:
        print("  " + "  ".join(f.ljust(w) for f, w in zip(r, widths)).rstrip())


def cmd_census(args):
    pos, opts = parse_options(args, (), ("--sort", "--limit", "--offset"))
    if not pos:
        raise Fail("census takes a TABLE (see `manifolds.py tables`) and optional FILTERs")
    sort = opts.get("--sort", "id")
    if sort not in ("id", "volume"):
        raise Fail("--sort takes id (the table's order) or volume")
    limit = parse_number(opts.get("--limit", str(SHOWN)), "--limit")
    offset = parse_number(opts.get("--offset", "0"), "--offset")
    if not 1 <= limit <= MAX_LIMIT:
        raise Fail("--limit must be between 1 and %d" % MAX_LIMIT)
    if offset > MAX_OFFSET:
        raise Fail("--offset must be at most %d" % MAX_OFFSET)
    snappy = load()
    table = resolve_table(snappy, pos[0])
    T = getattr(snappy, table)
    where, kwargs = build_filter(pos[1:], table, set(T.keys()))
    total = len(T)
    try:
        if where:
            kwargs["filter"] = where
        F = T(**kwargs) if kwargs else T
        count = len(F)
        rows = F.find(order_by="volume, id" if sort == "volume" else "id", limit=limit, offset=offset)
    except Fail:
        raise
    except Exception as e:
        raise Fail("SnapPy could not search %s: %s" % (table, short(e)))
    filters = " ".join(pos[1:])
    if filters:
        print("%s: %d of its %d manifolds match %s" % (table, count, total, filters))
    else:
        print("%s: %d manifolds" % (table, total))
    if not rows:
        if count and offset >= count:
            print("--offset %d is past the last match" % offset)
        elif kwargs.get("crossings", 0) >= 15 and table == "HTLinkExteriors":
            print("note: 15-crossing knots need the optional package snappy_15_knots (ask the user "
                  "before installing it); SnapPy has no 15-crossing links or larger tables by name")
        return
    print("rows %d-%d in %s order: name, volume, H_1, open cusps, [solution type if not geometric]"
          % (offset + 1, offset + len(rows), "volume" if sort == "volume" else "the table's"))
    print_rows([row_fields(M) for M in rows])
    rest = count - offset - len(rows)
    if rest > 0:
        print("... %d more; --offset %d for the next rows" % (rest, offset + len(rows)))


# ---------------------------------------------------------------- fillings

def verified_flag(X):
    if not X.is_orientable():
        return "-"
    try:
        return "hyperbolic" if X.verify_hyperbolicity()[0] else "unverified"
    except Exception as e:
        return "unverified (%s)" % short(e)


def cmd_fillings(args):
    pos, opts = parse_options(args, ("--verify",), SPEC_OPTIONS + ("--cusp", "--max"))
    spec = parse_spec(pos, opts)
    rng = parse_number(opts.get("--max", str(DEFAULT_SLOPE_RANGE)), "--max")
    if not 1 <= rng <= MAX_SLOPE_RANGE:
        raise Fail("--max must be between 1 and %d" % MAX_SLOPE_RANGE)
    snappy = load()
    verify = "--verify" in opts
    if verify:
        need_sage(snappy)
    M = build(spec, snappy)
    open_ = M.cusp_info("is_complete")
    if not any(open_):
        raise Fail("%s has no open cusp to fill" % spec["label"])
    if "--cusp" in opts:
        k = parse_number(opts["--cusp"], "--cusp")
        if k >= len(open_) or not open_[k]:
            raise Fail("cusp %d is not an open cusp of %s; open cusps: %s"
                       % (k, spec["label"], ", ".join(str(i) for i, c in enumerate(open_) if c)))
    else:
        k = open_.index(True)
    topology = M.cusp_info(k)["topology"]
    if topology != "torus cusp":
        raise Fail("fillings enumerates torus slopes. Cusp %d of %s is a %s." %
                   (k, spec["label"], topology))
    print(header(M, spec))
    slopes = [(1, 0)] + [(p, q) for q in range(1, rng + 1) for p in range(-rng, rng + 1)
                         if math.gcd(p, q) == 1]
    left = open_.count(True) - 1
    print("fillings p/q of cusp %d with |p| <= %d and 0 <= q <= %d: %d slopes; %s"
          % (k, rng, rng, len(slopes), "the results are closed" if left == 0 else
             "%d cusp%s stay open" % (left, "" if left == 1 else "s")))
    rows = [["slope", "solution", "volume", "H_1", "identified as"] + (["verified"] if verify else [])]
    for p, q in slopes:
        X = M.copy()
        try:
            X.dehn_fill((p, q), k)
            if X.cusp_info(k)["is_complete"]:
                raise Fail("SnapPy left cusp %d open" % k)
            st = X.solution_type()
            known = recognize(X)
            hyp = st in (GEOMETRIC, NEGATIVE) and not known
            vol = volume_text(X)[0] if hyp else "-"
            found, unsure, _ = identify_all(snappy, X) if hyp else ([], [], [])
            ident = known or ", ".join(name_of(N) for _, N in found) or ("inconclusive" if unsure else "-")
            row = ["%d/%d" % (p, q), SOLUTION.get(st, st), vol, str(X.homology()), ident]
            if verify:
                row.append(verified_flag(X))
        except Exception as e:
            row = ["%d/%d" % (p, q), "SnapPy failed: %s" % short(e), "", "", ""] + ([""] if verify else [])
        rows.append(row)
    print_rows(rows)
    if M.solution_type() != GEOMETRIC:
        print("short slopes: not computed (the unfilled manifold has no geometric solution)")
        return
    try:
        short_slopes = M.short_slopes(verified=verify)[k]
    except Exception as e:
        print("short slopes: not computed (%s)" % short(e))
        return
    print("slopes of cusp %d with length at most 6 on disjoint cusp neighbourhoods (%s): %s"
          % (k, "verified list may include longer slopes" if verify else "numerical",
             ", ".join("%d/%d" % s for s in short_slopes) or "none"))
    if verify and M.is_orientable() and open_.count(True) == 1:
        print("By the 6-theorem and geometrization, every non-hyperbolic filling of this cusp "
              "uses a slope in the verified list.")


# ---------------------------------------------------------------- tables and version

PLATONIC_RE = re.compile(r"(Tetrahedral|Octahedral|Cubical|Dodecahedral|Icosahedral)"
                         r"(Orientable|Nonorientable)(Cusped|Closed)Census")
SOLID = {"Tetrahedral": "tetrahedra", "Octahedral": "octahedra", "Cubical": "cubes",
         "Dodecahedral": "dodecahedra", "Icosahedral": "icosahedra"}


def table_note(name, T):
    if name in NOTES:
        return NOTES[name]
    m = PLATONIC_RE.fullmatch(name)
    doc = " ".join((type(T).__doc__ or "").split())
    if m:
        solid, orient, kind = m.groups()
        upto = re.search(r"up to ([0-9]+ [a-z]+)", doc)
        return "%s %s manifolds tessellated by regular %s %s%s (Platonic census)" % (
            orient.lower(), kind.lower(), "ideal" if kind == "Cusped" else "finite", SOLID[solid],
            ", up to %s" % upto.group(1) if upto else "")
    return doc.split(". ")[0][:120] or "-"


def cmd_tables(args):
    if args:
        raise Fail("tables takes no arguments")
    snappy = load()
    names = table_names(snappy)
    width = max(len(n) for n in names)
    for n in names:
        T = getattr(snappy, n)
        print("%-*s  %7d  %s" % (width, n, len(T), table_note(n, T)))
    print("short names for census: %s" % ", ".join("%s = %s" % kv for kv in ALIASES.items()))


def cmd_version(args):
    if args:
        raise Fail("version takes no arguments")
    snappy = load()
    try:
        import snappy_manifolds
        data = snappy_manifolds.version()
    except Exception as e:
        data = "unknown (%s)" % short(e)
    print("SnapPy %s; census data snappy_manifolds %s" % (getattr(snappy, "__version__", "?"), data))
    big = importlib.util.find_spec("snappy_15_knots") is not None
    try:
        n15 = len(snappy.HTLinkExteriors(crossings=15))
    except Exception:
        n15 = 0
    print("15-crossing knots: %s" % ("%d (snappy_15_knots)" % n15 if big and n15 else
                                     "not installed (optional package snappy_15_knots, about 60 MB)"))
    print("SageMath: %s" % ("present; --verify available" if within_sage(snappy) else
                            "absent; --verify unavailable, numerical results only"))
    print("Python %s (%s)" % (sys.version.split()[0], sys.executable))
    print("tables: %d (see `manifolds.py tables`)" % len(table_names(snappy)))


COMMANDS = {"identify": cmd_identify, "invariants": cmd_invariants, "census": cmd_census,
            "fillings": cmd_fillings, "tables": cmd_tables, "version": cmd_version}


def main(argv):
    if argv[:1] in (["-h"], ["--help"], ["help"]):
        print(__doc__)
        return 0
    if not argv or argv[0] not in COMMANDS:
        print(__doc__)
        return 2
    COMMANDS[argv[0]](argv[1:])
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Fail as e:
        print("manifolds.py: %s" % e, file=sys.stderr)
        sys.exit(1)
    except Exception as e:      # an unexpected SnapPy error: one line, not a traceback
        print("manifolds.py: unexpected error (%s); report the command and this message"
              % short(e), file=sys.stderr)
        sys.exit(1)
