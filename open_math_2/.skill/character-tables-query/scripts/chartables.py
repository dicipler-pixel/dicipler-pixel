#!/usr/bin/env python3
"""Look up character tables in GAP's Character Table Library (CTblLib): the ordinary and Brauer
tables of the ATLAS of Finite Groups and the ATLAS of Brauer Characters and of many other
groups, with maximal subgroups, class fusions and power maps.
GAP runs locally through the libgap of Sage or passagemath, so python3 must be able to import
sage. Nothing is sent over the network.

    chartables.py show NAME [--all]            order, classes with power maps, degrees, maxes
    chartables.py table NAME [--mod P] [--chars LIST] [--all]
                                               the irreducible characters as GAP displays them
    chartables.py maxes NAME [--all]           maximal subgroups: order, index, permutation character
    chartables.py brauer NAME P [--all]        P-modular table: degrees, blocks, decomposition matrices
    chartables.py induce NAME SUB [CHAR] [--all]
                                               the permutation character on the cosets of SUB, or
                                               a character CHAR of SUB induced to NAME
    chartables.py restrict NAME SUB [--all]    the irreducible characters of NAME restricted to SUB
    chartables.py decompose NAME VALUES        a class function as a combination of irreducibles
    chartables.py search TEXT [--all]          table names containing TEXT (case-insensitive)
    chartables.py list [FILTER ...] [--duplicates] [--all]
                                               library tables with all the properties, by order
    chartables.py version                      GAP, CTblLib, table counts, citations

NAME is a table name of the library in ATLAS notation, case-insensitive: M11, L2(7) (found as
L3(2)), A5.2, 2.A5, 3^2:Q8.2. SUB is a table name with a class fusion into NAME stored in the
library, or a number N for the N-th maximal subgroup listed by maxes. VALUES are a class
function's values in the class order that show prints, separated by commas: integers,
fractions, or ATLAS irrationalities such as b7, -i2, r5, z3. CHAR is X.N (the N-th irreducible
character of SUB) or such VALUES on the classes of SUB. LIST selects characters: 1,3-5.
A FILTER is a property, optionally =no (simple, sporadic, perfect, abelian, almost_simple,
quasisimple, atlas, direct_product, maxes) or a bound (order=, order>=, order<=, order>,
order<, and the same for classes). Lists show the first 50 entries unless --all.
"""
import re
import sys
from fractions import Fraction

WIDTH = 100              # GAP's screen width for displayed tables
SHOWN = 50               # entries of a list shown without --all
CLASS_LINES = 60         # classes shown by show without --all
TABLE_LINES = 150        # lines of a displayed table without --all
MATRIX_ROWS = 60         # decomposition matrix rows shown by brauer without --all
INFO_LINES = 8           # lines of a table's info text shown without --all
TERMS = 10               # constituents written out in the maxes summary
DEGREES = 40             # distinct degrees listed without --all
MISSING = ("GAP is not available: python3 cannot import Sage's or passagemath's libgap. In Open "
           "Math OS, use the project VM's Python with Sage if available. With the user's approval, "
           "install passagemath in a virtual environment: pip install passagemath-gap "
           "passagemath-gap-pkg-ctbllib-data")
NO_CTBLLIB = ("the GAP package CTblLib (ctbllib) cannot be loaded; with the user's approval, install "
              "it (passagemath: pip install passagemath-gap-pkg-ctbllib-data)")
NAME_RE = re.compile(r"[A-Za-z0-9()*+,./:\[\]^_'`{}-]{1,80}\Z")
INT_RE = re.compile(r"[+-]?[0-9]{1,80}\Z")
FRAC_RE = re.compile(r"[+-]?[0-9]{1,40}/[0-9]{1,40}\Z")
_ATOM = r"(?:[0-9]{1,4}\*?)?[a-z]'{0,3}[0-9]{1,4}(?:\*\*|\*[0-9]{0,4}|&[0-9]{1,4})*"
_TERM = r"(?:%s|[0-9]{1,4})" % _ATOM
IRR_RE = re.compile(r"[+-]?%s(?:[+-]%s){0,7}\Z" % (_TERM, _TERM))   # ATLAS notation: b7, -i2, 2+r5, b7*2
CHAR_RE = re.compile(r"[Xx]\.([0-9]{1,5})\Z")
FLAGS = {"simple": "IsSimple", "sporadic": "IsSporadicSimple", "perfect": "IsPerfect",
         "abelian": "IsAbelian", "almost_simple": "IsAlmostSimple", "quasisimple": "IsQuasisimple",
         "atlas": "InfoText", "direct_product": "IsNontrivialDirectProduct", "maxes": "Maxes"}
BOUNDS = {"order": "Size", "classes": "NrConjugacyClasses"}
ALIASES = {"almostsimple": "almost_simple", "quasi_simple": "quasisimple", "size": "order",
           "directproduct": "direct_product", "max": "maxes", "nccl": "classes"}
YES, NO = {"yes", "y", "true", "1"}, {"no", "n", "false", "0"}
OPTIONS = {"show": {"--all": False}, "table": {"--all": False, "--mod": True, "--chars": True},
           "maxes": {"--all": False}, "brauer": {"--all": False}, "induce": {"--all": False},
           "restrict": {"--all": False}, "decompose": {}, "search": {"--all": False},
           "list": {"--all": False, "--duplicates": False}, "version": {}}

# GAP functions defined once per run. They are fixed code; user input reaches GAP only as
# strings and numbers converted by libgap, never as code.
SETUP = (
    'if IsBound(GAPInfo.PackagesLoaded.atlasrep) then '
    'SetUserPreference("AtlasRep", "AtlasRepAccessRemoteFiles", false); fi',
    'SizeScreen([%d, 24])' % WIDTH,
    '_ctq_capture := function(f) local s, out; s := ""; out := OutputTextString(s, true); '
    'SetPrintFormattingStatus(out, false); PrintTo1(out, f); CloseStream(out); return s; end',
    '_ctq_display := function(t, opts) return _ctq_capture(function() Display(t, opts); end); end',
    '_ctq_cite := function(pkg) return _ctq_capture(function() Cite(pkg); end); end',
    '_ctq_attr := function(name, id) local a, v; v := fail; '
    'if IsBound(CTblLib.Data.IdEnumerator.attributes.(name)) then '
    'a := CTblLib.Data.IdEnumerator.attributes.(name); v := a.attributeValue(a, id); fi; '
    'if v = fail then v := ValueGlobal(name)(CharacterTable(id)); fi; return v; end',
    '_ctq_sizes := ids -> List(ids, id -> [_ctq_attr("Size", id), _ctq_attr("NrConjugacyClasses", id)])',
    '_ctq_allnames := function() if IsBound(LIBLIST.allnames) and IsBound(LIBLIST.position) then '
    'return [LIBLIST.allnames, LIBLIST.firstnames{LIBLIST.position}]; fi; '
    'return [List(AllCharacterTableNames(), LowercaseString), AllCharacterTableNames()]; end',
    '_ctq_between := function(lo, hi) return x -> (lo = fail or x >= lo) and (hi = fail or x <= hi); end',
    '_ctq_select := args -> CallFuncList(AllCharacterTableNames, args)',
    '_ctq_powers := t -> List(PrimeDivisors(Size(t)), p -> '
    '[p, IsBound(ComputedPowerMaps(t)[p]) and ComputedPowerMaps(t)[p] <> fail])',
    '_ctq_powermap := function(t, p) return ComputedPowerMaps(t)[p]; end',
    '_ctq_blocks := function(m) local dec; dec := DecompositionMatrix(m); return List(BlocksInfo(m), '
    'b -> [b.defect, b.ordchars, b.modchars, List(b.ordchars, i -> dec[i]{b.modchars})]); end',
    '_ctq_decompose := function(t, chi) return List(MatScalarProducts(t, Irr(t), [chi])[1], '
    'ComplexConjugate); end',
    '_ctq_fusions := function(h, t) return Number(ComputedClassFusions(h), '
    'r -> r.name = Identifier(t)); end',
    '_ctq_induce := function(h, t, chi, fus) return InducedClassFunctionsByFusionMap(h, t, [chi], fus)[1]; end',
    '_ctq_restrict := function(t, h, fus) return List(Irr(t), '
    'x -> MatScalarProducts(h, Irr(h), [ClassFunction(h, x{fus})])[1]); end',
    '_ctq_names := function(m) return Concatenation(m.FirstNames, " ", m.LastName); end',
    # CTblLib's own test for ATLAS tables (IsAtlasCharacterTable, which older versions lack)
    '_ctq_atlastext := x -> IsString(x) and PositionSublist(x, "origin: ATLAS of finite groups") <> fail',
    '_ctq_notatlastext := x -> not _ctq_atlastext(x)',
    '_ctq_atlas := t -> HasInfoText(t) and _ctq_atlastext(InfoText(t))',
)

_gap = None


class Fail(Exception):
    pass


def libgap():
    global _gap
    if _gap is None:
        try:
            try:
                import sage.all__sagemath_gap  # noqa: F401  (passagemath)
            except ImportError:
                import sage.all  # noqa: F401  (Sage)
            from sage.libs.gap.libgap import libgap as lg
        except ImportError:
            raise Fail(MISSING)
        try:
            loaded = str(lg.LoadPackage("ctbllib")) == "true"
        except Exception:
            loaded = False
        if not loaded:
            raise Fail(NO_CTBLLIB)
        for code in SETUP:
            lg.eval(code)
        try:
            data = str(lg.eval('CharacterTable("A5") <> fail')) == "true"
        except Exception:
            data = False
        if not data:
            raise Fail("CTblLib is loaded but its data files are missing; " + NO_CTBLLIB.split("; ", 1)[1])
        _gap = lg
    return _gap


def call(f, *args):
    """Call a GAP function and turn a GAP error into one Fail."""
    try:
        return f(*args)
    except Exception as e:     # GAP errors arrive as sage.libs.gap.util.GAPError
        lines = [line.strip() for line in str(e).splitlines() if line.strip()]
        raise Fail("GAP: " + (lines[0] if lines else type(e).__name__))


def fn(name):
    return libgap().eval(name)


def is_fail(x):
    return str(x) == "fail"


def ints(lst):
    return [int(e) for e in lst]


def strs(lst):
    return [str(e) for e in lst]


# ---- input checks (no GAP needed) ----

def clean_name(text, what="NAME"):
    name = re.sub(r"\s+", "", text or "")
    if not name:
        raise Fail("%s is empty; give a table name such as M11 or L2(7)" % what)
    if not NAME_RE.match(name):
        raise Fail("%s %r is not a table name: use ATLAS notation in ASCII, such as M11, L2(7), "
                   "2.A5, A5.2 or 3^2:Q8.2 (chartables.py search TEXT finds names)" % (what, text))
    return name


def positive(text, what, limit=10 ** 6):
    if not re.fullmatch(r"[0-9]{1,7}", text or "") or not 1 <= int(text) <= limit:
        raise Fail("%s must be a positive integer up to %d, not %r" % (what, limit, text))
    return int(text)


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def parse_prime(text):
    p = positive(text, "P")
    if not is_prime(p):
        raise Fail("P must be a prime, not %d" % p)
    return p


def parse_selection(text, total, what="--chars"):
    """'1,3-5' -> [1, 3, 4, 5] within 1..total."""
    if not re.fullmatch(r"[0-9]{1,6}(-[0-9]{1,6})?(,[0-9]{1,6}(-[0-9]{1,6})?)*", (text or "").replace(" ", "")):
        raise Fail("%s takes numbers and ranges such as 1,3-5, not %r" % (what, text))
    out = []
    for part in text.replace(" ", "").split(","):
        a, _, b = part.partition("-")
        lo, hi = int(a), int(b or a)
        if lo > hi:
            raise Fail("%s: the range %s is reversed" % (what, part))
        if lo < 1 or hi > total:
            raise Fail("%s: positions run from 1 to %d, not %s" % (what, total, part))
        out.extend(range(lo, hi + 1))
    if len(set(out)) != len(out):
        raise Fail("%s names a position twice" % what)
    return out


def value_tokens(args):
    """VALUES arguments -> list of ('int'|'frac'|'irr', text)."""
    text = " ".join(args).strip()
    if not text:
        raise Fail("give the values, separated by commas, such as 12,4,3,0,2,1,0,0,1,1")
    toks = [t for t in re.split(r"[,\s]+", text) if t]
    out = []
    for t in toks:
        if INT_RE.match(t):
            out.append(("int", t))
        elif FRAC_RE.match(t):
            if int(t.split("/")[1]) == 0:
                raise Fail("division by zero in value %r" % t)
            out.append(("frac", t))
        elif IRR_RE.match(t) and re.search(r"[a-z]", t):
            out.append(("irr", t))
        else:
            raise Fail("value %r is not an integer, a fraction or an ATLAS irrationality such as "
                       "b7, -i2, r5, z3, b11**, 2+r5 (numbers in an irrationality up to 9999)" % t)
    return out


def parse_filters(args):
    """FILTER words -> list of (word, key, kind, value); checks duplicates and ranges."""
    out, seen, bounds = [], set(), {}
    for a in args:
        m = re.fullmatch(r"([A-Za-z_-]+)\s*(>=|<=|=|>|<)?\s*(.*)", a.strip())
        if not m:
            raise Fail("not a filter: %r" % a)
        key = m.group(1).lower().replace("-", "_")
        key = ALIASES.get(key, key)
        op, value = m.group(2), m.group(3).strip()
        if key in FLAGS:
            if op not in (None, "=") or (op is None and value):
                raise Fail("%s takes no value or =yes / =no, not %r" % (key, a))
            v = value.lower()
            if op is None or v in YES:
                flag = True
            elif v in NO:
                flag = False
            else:
                raise Fail("%s takes no value or =yes / =no, not %r" % (key, value))
            if key in seen:
                raise Fail("the filter %s is given twice" % key)
            seen.add(key)
            out.append((a, key, "flag", flag))
        elif key in BOUNDS:
            if op is None or not re.fullmatch(r"[0-9]{1,200}", value):
                raise Fail("%s needs a comparison with a whole number, such as %s<=10000" % (key, key))
            n = int(value)
            lo, hi = bounds.get(key, (None, None))
            if op == "=":
                new = (n, n)
            elif op in (">=", ">"):
                new = (n + (op == ">"), None)
            else:
                new = (None, n - (op == "<"))
            if (new[0] is not None and lo is not None) or (new[1] is not None and hi is not None):
                raise Fail("%s has two lower or two upper bounds" % key)
            lo = new[0] if new[0] is not None else lo
            hi = new[1] if new[1] is not None else hi
            if lo is not None and hi is not None and lo > hi:
                raise Fail("the bounds on %s exclude every table (%d > %d)" % (key, lo, hi))
            bounds[key] = (lo, hi)
        else:
            raise Fail("unknown filter %r; known: %s, and bounds on %s" % (a, ", ".join(sorted(FLAGS)),
                                                                          " and ".join(sorted(BOUNDS))))
    for key, (lo, hi) in sorted(bounds.items()):
        words = ([">=%d" % lo] if lo is not None else []) + (["<=%d" % hi] if hi is not None else [])
        out.append((" ".join(key + w for w in words) if lo != hi else "%s=%d" % (key, lo), key, "bound", (lo, hi)))
    return out


def parse_options(argv, allowed):
    opts, args, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        if a.startswith("--"):
            key, eq, value = a.partition("=")
            if key not in allowed:
                raise Fail("unknown option %s here; this command takes %s"
                           % (key, ", ".join(sorted(allowed)) or "no options"))
            if key in opts:
                raise Fail("%s is given twice" % key)
            if allowed[key]:
                if not eq:
                    if i + 1 >= len(argv):
                        raise Fail("%s needs a value" % key)
                    value = argv[i + 1]
                    i += 1
                opts[key] = value
            elif eq:
                raise Fail("%s takes no value" % key)
            else:
                opts[key] = True
        else:
            args.append(a)
        i += 1
    return opts, args


# ---- output helpers ----

def degrees_text(degs, show_all=True):
    count = {}
    for d in degs:
        count[d] = count.get(d, 0) + 1
    items = ["%d x%d" % (d, c) if c > 1 else str(d) for d, c in sorted(count.items())]
    if not show_all and len(items) > DEGREES:
        items = items[:DEGREES] + ["... %d more distinct degrees (--all)" % (len(items) - DEGREES)]
    return ", ".join(items)


def combination(coeffs, degrees, prefix="X."):
    """Nonzero coefficients -> ('X.1 + 2*X.3 - X.4', '1 + 2*10 - 10')."""
    terms, degs = [], []
    for i, c in enumerate(coeffs, 1):
        if c == 0:
            continue
        if isinstance(c, str):  # An exact nonrational cyclotomic from GAP.
            terms.append(("+", "(%s)*%s%d" % (c, prefix, i)))
            continue
        sign = "-" if c < 0 else "+"
        a = abs(c)
        mult = "" if a == 1 else "%s*" % a
        terms.append((sign, "%s%s%d" % (mult, prefix, i)))
        degs.append((sign, "%s%s" % (mult, degrees[i - 1])))

    def join(parts):
        if not parts:
            return "0"
        s = ("-" if parts[0][0] == "-" else "") + parts[0][1]
        for sign, t in parts[1:]:
            s += " %s %s" % (sign, t)
        return s
    return join(terms), join(degs)


def integral_coefficients(coeffs):
    return all(isinstance(c, Fraction) and c.denominator == 1 for c in coeffs)


def decompose_coefficients(t, chi):
    g = libgap()
    coeffs = call(fn("_ctq_decompose"), t, chi)
    return [Fraction(str(c)) if str(g.IsRat(c)) == "true" else str(c) for c in coeffs]


def decomposition_line(coeffs, degs):
    terms, degterms = combination(coeffs, degs)
    if not integral_coefficients(coeffs):
        return "= %s" % terms
    return "= %s   (degree%s %s)" % (terms, "s" if sum(1 for c in coeffs if c) > 1 else "", degterms)


def columns(rows, header=None):
    """Left-aligned text columns (the last column is not padded)."""
    rows = ([header] if header else []) + rows
    if not rows:
        return []
    n = max(len(r) for r in rows)
    widths = [max(len(r[k]) for r in rows if len(r) > k) for k in range(n)]
    return ["  ".join(c.ljust(widths[k]) if k < len(r) - 1 else c for k, c in enumerate(r)).rstrip()
            for r in rows]


def capped(lines, limit, show_all, hint="add --all to see them"):
    if show_all or len(lines) <= limit:
        return lines
    return lines[:limit] + ["... %d more; %s" % (len(lines) - limit, hint)]


def factored(n):
    if n == 1:
        return "1"
    pairs = libgap().eval("Collected(Factors(%d))" % n)
    return " * ".join("%s^%s" % (p, e) if int(e) > 1 else str(p) for p, e in ((pp[0], pp[1]) for pp in pairs))


# ---- library access ----

def table(name, what="NAME"):
    """The ordinary library table called NAME."""
    g = libgap()
    n = clean_name(name, what)
    if is_fail(call(g.LibInfoCharacterTable, g(n))):
        raise Fail("CTblLib has no character table named %r; names are case-insensitive ATLAS names "
                   "such as L2(7) or 2.A5 (chartables.py search %s lists similar names)" % (n, n[:12]))
    t = call(g.CharacterTable, g(n))
    if is_fail(t):
        raise Fail("CTblLib could not construct the table %r" % n)
    if str(g.IsBrauerTable(t)) == "true":
        m = re.fullmatch(r"(.*)mod([0-9]+)", n, re.IGNORECASE)
        raise Fail("%r is a Brauer table; use chartables.py brauer %s %s" % (n, m.group(1) if m else "NAME",
                                                                          m.group(2) if m else "P"))
    return t


def brauer_table(t, p):
    g = libgap()
    m = call(g.BrauerTable, t, g(p))
    return None if is_fail(m) else m


def brauer_primes(t):
    g = libgap()
    ps = ints(g.PrimeDivisors(g.Size(t)))
    return [p for p in ps if brauer_table(t, p) is not None], ps


def subgroup(t, text):
    """SUB: a number N (the N-th maximal subgroup) or a table name -> (table, identifier, note, fusion)."""
    g = libgap()
    ident = str(g.Identifier(t))
    if re.fullmatch(r"[0-9]{1,4}", text or ""):
        k = int(text)
        if str(g.HasMaxes(t)) != "true":
            raise Fail("CTblLib stores no list of maximal subgroups of %s; give SUB by name" % ident)
        maxes = strs(g.Maxes(t))
        if not 1 <= k <= len(maxes):
            raise Fail("%s has %d classes of maximal subgroups; SUB must be 1 to %d" % (ident, len(maxes), len(maxes)))
        h = table(maxes[k - 1])
        note = "maximal subgroup %d of %s" % (k, ident)
    else:
        h = table(text, "SUB")
        note = ""
    if str(g.IsDuplicateTable(h)) == "true":
        note += ("; " if note else "") + "the same table as %s" % g.IdentifierOfMainTable(h)
    fus = g.GetFusionMap(h, t)
    if is_fail(fus):
        sources = strs(g.NamesOfFusionSources(t))
        raise Fail("CTblLib stores no class fusion from %s into %s; candidate sources to check: %s%s"
                   % (g.Identifier(h), ident, ", ".join(sources[:20]) or "none",
                      " (and %d more)" % (len(sources) - 20) if len(sources) > 20 else ""))
    if int(g.Size(t)) % int(g.Size(h)) or [i for i, c in enumerate(fus) if int(c) == 1] != [0]:
        raise Fail("the stored fusion %s -> %s fails the subgroup check (orders must divide and the kernel "
                   "must be trivial)" % (g.Identifier(h), ident))
    return h, str(g.Identifier(h)), note, fus


def show_values(t, chi, label):
    """Print a class function as GAP displays it: values under the class names, then a legend."""
    g = libgap()
    opts = {"centralizers": False, "powermap": False, "classnames": g.ClassNames(t, g("ATLAS")),
            "chars": [chi], "charnames": [label]}
    lines = str(call(g.eval("_ctq_display"), t, g(opts))).rstrip("\n").splitlines()[1:]
    while lines and not lines[0].strip():
        lines.pop(0)
    for line in lines:
        print(("  " + line).rstrip())


def class_function(t, args, what):
    """VALUES (or X.N) -> a GAP class function on the table t."""
    g = libgap()
    n = int(g.NrConjugacyClasses(t))
    if len(args) == 1 and CHAR_RE.match(args[0].strip()):
        k = int(CHAR_RE.match(args[0].strip()).group(1))
        if not 1 <= k <= n:
            raise Fail("%s has %d irreducible characters, X.1 to X.%d" % (what, n, n))
        return g.Irr(t)[k - 1], "X.%d of %s" % (k, what)
    toks = value_tokens(args)
    if len(toks) != n:
        raise Fail("%s has %d classes; give %d values in the class order that show prints, not %d"
                   % (what, n, n, len(toks)))
    vals = []
    for kind, tok in toks:
        if kind == "int":
            vals.append(g(int(tok)))
        elif kind == "frac":
            a, b = tok.split("/")
            vals.append(g(int(a)) / g(int(b)))
        else:
            try:
                x = g.AtlasIrrationality(g(tok))
                ok = str(g.IsCyc(x)) == "true"
            except Exception:
                ok = False
            if not ok:
                raise Fail("%r is not an ATLAS irrationality that CTblLib can read (b7, -i2, r5, z3, "
                           "b11**, 2+r5, ...)" % tok)
            vals.append(x)
    return call(g.ClassFunction, t, g(vals)), "the class function"


# ---- commands ----

def cmd_show(args, show_all):
    if len(args) != 1:
        raise Fail("show takes one NAME, such as show M11")
    g = libgap()
    t = table(args[0])
    ident = str(g.Identifier(t))
    size = int(g.Size(t))
    ncl = int(g.NrConjugacyClasses(t))
    out = ["%s: ordinary character table from the GAP Character Table Library" % ident]
    asked = clean_name(args[0])
    if asked.lower() != ident.lower():
        out.append("(%s is another name of this table)" % asked)
    out.append("order %d = %s" % (size, factored(size)) if size > 1 else "order 1")
    out.append("%d conjugacy class%s, so %d irreducible character%s" % (ncl, "es" if ncl > 1 else "", ncl,
                                                                     "s" if ncl > 1 else ""))
    yes = lambda f: str(fn(f)(t)) == "true"   # noqa: E731
    props = ["abelian" if yes("IsAbelian") else "nonabelian"]
    if yes("IsSimple"):
        props.append("sporadic simple" if yes("IsSporadicSimple") else "simple")
    else:
        if yes("IsNilpotentCharacterTable"):
            props.append("nilpotent")
        props.append("solvable" if yes("IsSolvableCharacterTable") else "not solvable")
        if size > 1 and yes("IsPerfectCharacterTable"):
            props.append("perfect")
        if yes("IsQuasisimple"):
            props.append("quasisimple")
        if yes("IsAlmostSimple"):
            props.append("almost simple")
    props.append("ATLAS table" if yes("_ctq_atlas") else "not marked as an ATLAS table")
    out.append("properties: " + ", ".join(props))
    names_all = g.eval("_ctq_allnames()")
    aliases = sorted(n for n, i in zip(strs(names_all[0]), strs(names_all[1])) if i == ident and n != ident.lower())
    if aliases:
        shown = aliases if show_all or len(aliases) <= 30 else aliases[:30] + ["... %d more (--all)" % (len(aliases) - 30)]
        out.append("other names (case-insensitive): " + ", ".join(shown))
    if yes("IsDuplicateTable"):
        out.append("duplicate table: equivalent to %s up to permutations of rows and columns"
                   % g.IdentifierOfMainTable(t))
    else:
        dups = strs(g.IdentifiersOfDuplicateTables(t))
        if dups:
            out.append("duplicate tables (the same table stored again under other identifiers, for "
                       "example with another class fusion): " + ", ".join(dups))
    if str(g.HasInfoText(t)) == "true":
        info = [line for line in str(g.InfoText(t)).splitlines() if line.strip()]
        info = capped(info, INFO_LINES, show_all, "add --all for the whole text")
        out.append("info: " + info[0] if info else "info: (empty)")
        out.extend("      " + line for line in info[1:])
    # classes
    names = strs(g.ClassNames(t, g("ATLAS")))
    orders = ints(g.OrdersClassRepresentatives(t))
    cents = ints(g.SizesCentralizers(t))
    sizes = ints(g.SizesConjugacyClasses(t))
    powers = [(int(p), str(ok) == "true") for p, ok in g.eval("_ctq_powers")(t)]
    maps = {p: ints(g.eval("_ctq_powermap")(t, g(p))) for p, ok in powers if ok}
    rows = []
    for k in range(ncl):
        pw = ["%dP=%s" % (p, names[maps[p][k] - 1]) for p in sorted(maps) if orders[k] % p == 0]
        rows.append([names[k], str(orders[k]), str(cents[k]), str(sizes[k])] + ([" ".join(pw)] if pw else []))
    out.append("classes (ATLAS class name, element order, centralizer order, class size, and the class "
               "of the p-th power for each prime p dividing the element order):")
    lines = ["  " + r for r in columns(rows, ["class", "order", "centralizer", "size", "powers"])]
    out.extend(capped(lines, CLASS_LINES + 1, show_all, "add --all for every class"))
    missing = [p for p, ok in powers if not ok]
    if missing:
        out.append("power maps not stored for p = %s" % ", ".join(map(str, missing)))
    degs = [int(e) for e in g.List(g.Irr(t), g.eval("x -> x[1]"))]
    out.append("character degrees: " + degrees_text(degs, show_all) + " (chartables.py table %s shows the "
               "characters)" % ident)
    if str(g.HasMaxes(t)) == "true":
        out.append("maximal subgroups: %d classes stored (chartables.py maxes %s)" % (int(g.Length(g.Maxes(t))), ident))
    else:
        out.append("maximal subgroups: no complete list stored in CTblLib")
    have, primes = brauer_primes(t)
    out.append("Brauer tables in the library: %s" % ("p = " + ", ".join(map(str, have)) +
                                                     " (chartables.py brauer %s P)" % ident if have else "none"))
    if [p for p in primes if p not in have]:
        out.append("no Brauer table for p = %s" % ", ".join(str(p) for p in primes if p not in have))
    for line in out:
        print(line)


def display(t, chars, brauer, show_all, ident, extra):
    g = libgap()
    opts = {"centralizers": "ATLAS", "powermap": False, "classnames": g.ClassNames(t, g("ATLAS"))}
    if chars:
        opts["chars"] = chars
    if brauer:
        opts["letter"] = "Y"
    else:
        opts["indicator"] = True
    text = str(call(g.eval("_ctq_display"), t, g(opts)))
    lines = text.rstrip("\n").splitlines()
    legend = next((k for k, line in enumerate(lines) if re.match(r"[A-Za-z]+ = ", line)), len(lines))
    body, tail = lines[:legend], lines[legend:]
    if not show_all and len(body) > TABLE_LINES:
        body = body[:TABLE_LINES] + ["", "... %d more lines of the table; add --all for all of it, or "
                                         "choose characters with --chars 1-5" % (legend - TABLE_LINES), ""]
    for line in body + tail:
        print(line.rstrip())
    print("")
    print(extra)


def cmd_table(args, opts, show_all):
    if len(args) != 1:
        raise Fail("table takes one NAME, such as table M11")
    g = libgap()
    t = table(args[0])
    ident = str(g.Identifier(t))
    brauer = None
    if "--mod" in opts:
        p = parse_prime(opts["--mod"])
        if int(g.Size(t)) % p:
            raise Fail("%d does not divide the order of %s: the %d-modular table is the ordinary one "
                       "(chartables.py table %s)" % (p, ident, p, ident))
        brauer = brauer_table(t, p)
        if brauer is None:
            have = brauer_primes(t)[0]
            raise Fail("CTblLib has no %d-modular table of %s; it has p = %s" % (p, ident, ", ".join(map(str, have)) or "none"))
    tt = brauer if brauer is not None else t
    total = int(g.Length(g.Irr(tt)))
    chars = parse_selection(opts["--chars"], total) if "--chars" in opts else None
    if brauer is not None:
        extra = ("rows Y.j: the irreducible %d-modular Brauer characters (Y.1 to Y.%d) on the %d-regular "
                 "classes; '.' means 0; letters are irrationalities defined below the table" % (p, total, p))
    else:
        extra = ("rows X.i: the irreducible characters (X.1 to X.%d); first row: centralizer orders; column 2: "
                 "Frobenius-Schur indicator (+ afforded by a real representation, o not real-valued, - "
                 "real-valued but not afforded by a real representation); '.' means 0; letters are "
                 "irrationalities defined below the table, /A the complex conjugate of A" % total)
    display(tt, chars, brauer is not None, show_all, ident, extra)


def cmd_maxes(args, show_all):
    if len(args) != 1:
        raise Fail("maxes takes one NAME, such as maxes M11")
    g = libgap()
    t = table(args[0])
    ident = str(g.Identifier(t))
    if str(g.HasMaxes(t)) != "true":
        raise Fail("CTblLib stores no complete list of maximal subgroups of %s (it stores one only when all "
                   "classes are known and their tables are in the library); chartables.py show %s lists "
                   "what is stored" % (ident, ident))
    size = int(g.Size(t))
    maxes = strs(g.Maxes(t))
    degs = [int(e) for e in g.List(g.Irr(t), g.eval("x -> x[1]"))]
    rows = []
    shown = maxes if show_all else maxes[:SHOWN]
    for k, name in enumerate(shown, 1):
        h = table(name)
        hid = str(g.Identifier(h))
        order = int(g.Size(h))
        fus = g.GetFusionMap(h, t)
        if is_fail(fus):
            perm = "(no class fusion stored)"
        else:
            pi = call(g.eval("_ctq_induce"), h, t, g.TrivialCharacter(h), fus)
            coeffs = [Fraction(str(c)) for c in call(g.eval("_ctq_decompose"), t, pi)]
            rank = sum(c * c for c in coeffs)
            nz = sum(1 for c in coeffs if c)
            if nz <= TERMS:
                perm = "%s  (%s); rank %s" % (combination(coeffs, degs) + (rank,))
            else:
                perm = "%d distinct constituents, rank %s (chartables.py induce %s %d)" % (nz, rank, ident, k)
            if all(c in (0, 1) for c in coeffs):
                perm += ", multiplicity-free"
        notes = [hid] if hid != name else []
        if str(g.IsDuplicateTable(h)) == "true":
            notes.append("the table of %s" % g.IdentifierOfMainTable(h))
        rows.append([str(k), name + (" (%s)" % ", ".join(notes) if notes else ""), str(order), str(size // order),
                     perm])
    print("%s (order %d): %d classes of maximal subgroups, in CTblLib's order" % (ident, size, len(maxes)))
    for line in columns(rows, ["#", "subgroup", "order", "index", "permutation character on the cosets"]):
        print(line)
    if len(maxes) > len(shown):
        print("... %d more; add --all to see them" % (len(maxes) - len(shown)))
    print("X.i are the irreducible characters of %s (chartables.py table %s); rank = the number of "
          "orbits of the subgroup on the cosets" % (ident, ident))


def cmd_brauer(args, show_all):
    if len(args) != 2:
        raise Fail("brauer takes NAME and a prime P, such as brauer M11 2")
    g = libgap()
    t = table(args[0])
    p = parse_prime(args[1])
    ident = str(g.Identifier(t))
    size = int(g.Size(t))
    if size % p:
        print("%d does not divide the order %d of %s: every %d-block has defect 0 and the %d-modular "
              "irreducibles are the ordinary ones (chartables.py table %s)" % (p, size, ident, p, p, ident))
        return
    m = brauer_table(t, p)
    if m is None:
        have = brauer_primes(t)[0]
        raise Fail("CTblLib has no %d-modular table of %s; it has p = %s" % (p, ident, ", ".join(map(str, have)) or "none"))
    names = strs(g.ClassNames(m, g("ATLAS")))
    bdegs = [int(e) for e in g.List(g.Irr(m), g.eval("x -> x[1]"))]
    odegs = [int(e) for e in g.List(g.Irr(t), g.eval("x -> x[1]"))]
    print("%s mod %d: %d-modular character table from the GAP Character Table Library" % (ident, p, p))
    if str(g.HasInfoText(m)) == "true":
        print("info: " + " ".join(str(g.InfoText(m)).split()))
    print("%d %d-regular classes: %s" % (len(names), p, " ".join(capped(names, 60, show_all, "--all"))))
    print("%d irreducible Brauer characters Y.1 to Y.%d, degrees %s" % (len(bdegs), len(bdegs),
                                                                       degrees_text(bdegs, show_all)))
    blocks = g.eval("_ctq_blocks")(m)
    info = []
    for b in blocks:
        info.append((int(b[0]), ints(b[1]), ints(b[2]), [ints(r) for r in b[3]]))
    print("%d blocks (defect d: the defect groups have order %d^d); X.i ordinary, Y.j Brauer characters:"
          % (len(info), p))
    lines = []
    for k, (d, oc, mc, _) in enumerate(info, 1):
        if d == 0:
            lines.append("  block %d: defect 0; X.%d = Y.%d (degree %d)" % (k, oc[0], mc[0], bdegs[mc[0] - 1]))
        else:
            lines.append("  block %d: defect %d; %d ordinary: %s; %d Brauer: %s" % (
                k, d, len(oc), " ".join("X.%d" % i for i in oc), len(mc),
                " ".join("Y.%d" % j for j in mc)))
    for line in capped(lines, SHOWN, show_all):
        print(line)
    rows_left = None if show_all else MATRIX_ROWS
    printed_any = False
    for k, (d, oc, mc, mat) in enumerate(info, 1):
        if d == 0:
            continue
        if rows_left is not None and rows_left <= 0:
            print("... decomposition matrices of later blocks omitted; add --all to see them")
            break
        if not printed_any:
            print("decomposition matrices of the blocks of positive defect (rows: ordinary characters X.i "
                  "with their degrees; columns: Brauer characters Y.j; '.' means 0):")
            printed_any = True
        print("  block %d, Brauer degrees: %s" % (k, ", ".join("Y.%d = %d" % (j, bdegs[j - 1]) for j in mc)))
        header = ["", "degree"] + ["Y.%d" % j for j in mc]
        body = [["X.%d" % i, str(odegs[i - 1])] + [str(v) if v else "." for v in row] for i, row in zip(oc, mat)]
        more = None
        if rows_left is not None and len(body) > rows_left:
            body, more = body[:rows_left], len(oc) - rows_left
        if rows_left is not None:
            rows_left -= len(oc)
        widths = [max(len(r[c]) for r in [header] + body) for c in range(len(header))]
        for r in [header] + body:
            print("    " + " ".join(cell.rjust(widths[c]) if c > 0 else cell.ljust(widths[c])
                                    for c, cell in enumerate(r)).rstrip())
        if more:
            print("    ... %d more rows of this block (--all)" % more)


def cmd_induce(args, show_all):
    if len(args) < 2:
        raise Fail("induce takes NAME, SUB and optionally a character of SUB (X.N or values)")
    g = libgap()
    t = table(args[0])
    ident = str(g.Identifier(t))
    h, hid, note, fus = subgroup(t, args[1])
    order, size = int(g.Size(h)), int(g.Size(t))
    where = "%s (%sorder %d, index %d)" % (hid, note + "; " if note else "", order, size // order)
    if len(args) > 2:
        chi, what = class_function(h, args[2:], hid)
        perm = False
        print("%s of %s induced to %s:" % (what.split(" of ")[0] if what.startswith("X.") else "a class function",
                                          where, ident))
    else:
        chi, perm = g.TrivialCharacter(h), True
        print("permutation character of %s on the cosets of %s:" % (ident, where))
    ind = call(g.eval("_ctq_induce"), h, t, chi, fus)
    coeffs = decompose_coefficients(t, ind)
    degs = [int(e) for e in g.List(g.Irr(t), g.eval("x -> x[1]"))]
    names = strs(g.ClassNames(t, g("ATLAS")))
    show_values(t, ind, "induced")
    print(decomposition_line(coeffs, degs))
    if perm:
        rank = sum(c * c for c in coeffs)
        print("rank %s (the number of orbits of %s on the cosets)%s" % (
            rank, hid, "; multiplicity-free" if all(c in (0, 1) for c in coeffs) else ""))
    elif not integral_coefficients(coeffs):
        print("not a generalized character: some multiplicities are not integers")
    n = fusion_count(h, t)
    hnames = strs(g.ClassNames(h, g("ATLAS")))
    pairs = ["%s->%s" % (a, names[int(b) - 1]) for a, b in zip(hnames, fus)]
    print("class fusion %s -> %s stored in CTblLib%s:" % (hid, ident, "" if n <= 1 else
                                                         " (%d fusions are stored; this is the first)" % n))
    text = " ".join(pairs)
    chunks = re.findall(r".{1,%d}(?:\s|$)" % (WIDTH - 2), text + " ")
    for line in capped([c.strip() for c in chunks if c.strip()], 12, show_all, "add --all for the whole map"):
        print("  " + line)


def fusion_count(h, t):
    return int(libgap().eval("_ctq_fusions")(h, t))


def cmd_restrict(args, show_all):
    if len(args) != 2:
        raise Fail("restrict takes NAME and SUB, such as restrict M11 L2(11) or restrict M11 2")
    g = libgap()
    t = table(args[0])
    ident = str(g.Identifier(t))
    h, hid, note, fus = subgroup(t, args[1])
    label = "%s (%s)" % (hid, note) if note else hid
    mats = g.eval("_ctq_restrict")(t, h, fus)
    degs = [int(e) for e in g.List(g.Irr(t), g.eval("x -> x[1]"))]
    hdegs = [int(e) for e in g.List(g.Irr(h), g.eval("x -> x[1]"))]
    print("restrictions of the irreducible characters of %s (left) to %s, written with the irreducible "
          "characters of %s (right; chartables.py table %s):" % (ident, label, hid, hid))
    rows = []
    for i, row in enumerate(mats, 1):
        coeffs = [Fraction(str(c)) for c in row]
        terms, degterms = combination(coeffs, hdegs)
        rows.append(["X.%d" % i, str(degs[i - 1]), "-> " + terms, "(%s)" % degterms])
    for line in capped(columns(rows), SHOWN, show_all):
        print("  " + line)
    n = fusion_count(h, t)
    if n > 1:
        print("%d class fusions from %s into %s are stored; this uses the first" % (n, hid, ident))


def cmd_decompose(args):
    if len(args) < 2:
        raise Fail("decompose takes NAME and the values, such as decompose M11 12,4,3,0,2,1,0,0,1,1")
    g = libgap()
    t = table(args[0])
    ident = str(g.Identifier(t))
    chi, _ = class_function(t, args[1:], ident)
    coeffs = decompose_coefficients(t, chi)
    degs = [int(e) for e in g.List(g.Irr(t), g.eval("x -> x[1]"))]
    print("class function on %s:" % ident)
    show_values(t, chi, "values")
    print(decomposition_line(coeffs, degs))
    if integral_coefficients(coeffs):
        if all(c >= 0 for c in coeffs) and any(coeffs):
            print("a character of degree %s (all multiplicities are nonnegative integers)" % str(chi[0]))
        elif not any(coeffs):
            print("the zero class function")
        else:
            print("a virtual (generalized) character: integer multiplicities, some negative")
    else:
        print("not a generalized character: some multiplicities are not integers")


def cmd_search(args, show_all):
    if not args:
        raise Fail("search takes TEXT, such as search L2(7)")
    g = libgap()
    q = clean_name(" ".join(args), "TEXT").lower()
    data = g.eval("_ctq_allnames()")
    names, ids = strs(data[0]), strs(data[1])
    exact = sorted({i for n, i in zip(names, ids) if n == q})
    found = {}
    for n, i in zip(names, ids):
        if q in n:
            found.setdefault(i, []).append(n)
    if not found:
        print('no table name contains "%s"; names use ATLAS notation (L2(7), U3(3), 2.A5, A5.2, 2^4:A5)' % q)
        return
    keys = sorted(found)
    sizes = dict(zip(keys, [(int(a), int(b)) for a, b in g.eval("_ctq_sizes")(g(keys))]))
    dups = set(strs(g.AllCharacterTableNames(fn("IsDuplicateTable"), g(True))))
    order = sorted(keys, key=lambda i: (i not in exact, sizes[i][0], i))
    for i in exact:
        print('"%s" is a name of the table %s' % (q, i))
    print('%d tables have a name containing "%s" (names are case-insensitive); exact matches first, then by order:'
          % (len(order), q))
    rows = []
    for i in (order if show_all else order[:SHOWN]):
        rows.append([i, "order %d" % sizes[i][0], "%d classes" % sizes[i][1],
                     "names: " + ", ".join(sorted(found[i])) + (" [duplicate table]" if i in dups else "")])
    for line in columns(rows):
        print(line)
    if not show_all and len(order) > SHOWN:
        print("... %d more; add --all to see them" % (len(order) - SHOWN))


def cmd_list(args, opts, show_all):
    g = libgap()
    filters = parse_filters(args)
    sel = []
    for word, key, kind, value in filters:
        if kind == "flag":
            if key == "maxes":
                sel += [fn("Maxes"), g.eval("x -> x <> fail" if value else "x -> x = fail")]
            elif key == "atlas":
                sel += [fn("InfoText"), fn("_ctq_atlastext" if value else "_ctq_notatlastext")]
            else:
                sel += [fn(FLAGS[key]), g(value)]
        else:
            lo, hi = value
            sel += [fn(BOUNDS[key]), g.eval("_ctq_between")(g(lo) if lo is not None else g.eval("fail"),
                                                            g(hi) if hi is not None else g.eval("fail"))]
    if "--duplicates" not in opts:
        sel += [fn("IsDuplicateTable"), g(False)]
    found = strs(call(g.eval("_ctq_select"), g(sel)))
    sizes = dict(zip(found, [(int(a), int(b)) for a, b in g.eval("_ctq_sizes")(g(found))])) if found else {}
    found.sort(key=lambda i: (sizes[i][0], i))
    what = " ".join(w for w, _, _, _ in filters) or "no filter"
    print("%d library tables match %s%s; sorted by order" % (
        len(found), what, "" if "--duplicates" in opts else " (duplicate tables left out; --duplicates keeps them)"))
    rows = [[i, "order %d" % sizes[i][0], "%d classes" % sizes[i][1]] for i in (found if show_all else found[:SHOWN])]
    for line in columns(rows):
        print(line)
    if not show_all and len(found) > SHOWN:
        print("... %d more; add --all to see them" % (len(found) - SHOWN))


def cite_line(pkg):
    text = str(libgap().eval("_ctq_cite")(libgap()(pkg)))
    lines = text.splitlines()
    for k, line in enumerate(lines):
        if line.strip() == "Text:":
            rest = [x.strip() for x in lines[k + 1:k + 6]]
            body = []
            for x in rest:
                if not x and body:
                    break
                if x:
                    body.append(x)
            return " ".join(" ".join(body).split())
    return None


def cmd_version():
    g = libgap()
    print("GAP %s" % g.eval("GAPInfo.Version"))
    info = g.eval('PackageInfo("ctbllib")[1]')
    authors = ", ".join(str(g.eval("_ctq_names")(p)) for p in info["Persons"] if str(p["IsAuthor"]) == "true")
    nall = int(g.Length(g.AllCharacterTableNames()))
    nmain = int(g.Length(g.AllCharacterTableNames(fn("IsDuplicateTable"), g(False))))
    natlas = int(g.Length(g.AllCharacterTableNames(fn("InfoText"), fn("_ctq_atlastext"), fn("IsDuplicateTable"),
                                                   g(False))))
    print("CTblLib %s (%s), %s: %d ordinary tables, %d without duplicate tables, %d of them ATLAS tables"
          % (g.eval("GAPInfo.PackagesLoaded.ctbllib[2]"), info["Date"], authors, nall, nmain, natlas))
    if str(g.eval("IsBound(GAPInfo.PackagesLoaded.atlasrep)")) == "true":
        print("AtlasRep %s is loaded because CTblLib needs it; this script turns its remote access off and "
              "reads only local data" % g.eval("GAPInfo.PackagesLoaded.atlasrep[2]"))
    print("cite:")
    for pkg in ("ctbllib", "gap"):
        line = cite_line(pkg if pkg != "gap" else "GAP")
        if line:
            print("  " + line)


def main(argv):
    if not argv or argv[0] not in OPTIONS:
        print(__doc__)
        return 0 if argv[:1] in (["-h"], ["--help"], ["help"]) else 2
    cmd = argv[0]
    opts, args = parse_options(argv[1:], OPTIONS[cmd])
    show_all = "--all" in opts
    if cmd == "list":
        parse_filters(args)                      # report a bad filter before starting GAP
    libgap()                                     # report a missing GAP before anything else
    if cmd == "show":
        cmd_show(args, show_all)
    elif cmd == "table":
        cmd_table(args, opts, show_all)
    elif cmd == "maxes":
        cmd_maxes(args, show_all)
    elif cmd == "brauer":
        cmd_brauer(args, show_all)
    elif cmd == "induce":
        cmd_induce(args, show_all)
    elif cmd == "restrict":
        cmd_restrict(args, show_all)
    elif cmd == "decompose":
        cmd_decompose(args)
    elif cmd == "search":
        cmd_search(args, show_all)
    elif cmd == "list":
        cmd_list(args, opts, show_all)
    else:
        if args:
            raise Fail("version takes no arguments")
        cmd_version()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Fail as e:
        print("chartables.py: %s" % e, file=sys.stderr)
        sys.exit(1)
