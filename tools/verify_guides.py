#!/usr/bin/env python3
"""Checks that every algorithm written in the guides exists in the Kiube app and does what the text says.

    python3 tools/verify_guides.py [scrambles]        (default 300; the app is only read, never modified)

1. every [[ ... ]] sequence of every guide and language must be a single move or come from the app
   (lib/method/*.dart, assets/lessons/*.json), or be one of the app's 48 pyramid commutators;
2. it is applied to a simulated puzzle of the right size (tools/cubesim.py);
3. the effects quoted in the texts are asserted piece by piece;
4. the whole methods are played on random scrambles with exactly the rules of the guides
   (tools/verify_method.py for 3x3, 2x2 and 4x4 parity; tools/verify_pyramid.dart.in for the pyramid);
5. the simulator is cross-checked against the app's Dart engine on random sequences.
The Dart parts are skipped (with a warning) when the app or dart is not available.
"""
import json
import os
import pathlib
import random
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import guides  # noqa: E402
import cubesim  # noqa: E402
import verify_method as vm  # noqa: E402
from cubesim import Cube, N, dot, inverse, FACE_OF  # noqa: E402

APP = pathlib.Path(os.environ.get("KIUBE_APP", "/Users/gilbertoamaral/Developer/Kiube/kiube"))
FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("  FAIL:", msg)


# ------------------------------------------------------------------ 1. collect the algorithms of the guides
def walk(x, out):
    if isinstance(x, str):
        out.extend(m.group(1) for m in guides._ALG.finditer(x))
    elif isinstance(x, (list, tuple)):
        if len(x) >= 2 and x[0] == "alg":
            out.append(x[1])
            return
        for y in x:
            walk(y, out)


def guide_algs():
    res = []
    for lang in ("en", "pt", "es"):
        ui, g = guides.content(lang)
        for key in guides.KEYS:
            algs = []
            walk(g[key]["lead"], algs)
            for s in g[key]["sections"]:
                walk(s["h2"], algs)
                walk(s["blocks"], algs)
            res.extend((lang, key, a) for a in algs)
    return res


MOVE = r"(?:[2-9]?[UDFBLR]w?|[UDFBLR]|[xyz])(?:2|')?"
TOKEN = re.compile("^%s$" % MOVE)
PYRA_TOKEN = re.compile(r"^[ULRBulrb]'?$")


def app_algorithms():
    """Sequences that appear in the app: Dart string literals and {{...}} markers of the lesson texts."""
    found = set()
    if not APP.exists():
        return None
    def norm(s):
        return " ".join(s.split())
    for f in (APP / "lib" / "method").glob("*.dart"):
        for m in re.finditer(r'"([^"\n$]*)"|\'([^\'\n$]*)\'', f.read_text()):
            s = norm(m.group(1) or m.group(2) or "")
            toks = s.split()
            if toks and all(TOKEN.match(t) or PYRA_TOKEN.match(t) for t in toks):
                found.add(s)
    for f in (APP / "assets" / "lessons").glob("*_en.json"):
        for v in json.load(open(f)).values():
            for m in re.finditer(r"\{\{(?:pyra:)?([^}:]+)\}\}", v):
                toks = m.group(1).split()
                if all(TOKEN.match(t) or PYRA_TOKEN.match(t) for t in toks):
                    found.add(norm(m.group(1)))
    return found


def pyra_commutators():
    out = set()
    letters = "ULRB"
    for a in letters:
        for b in letters:
            if a == b:
                continue
            for x in (a, a + "'"):
                for y in (b, b + "'"):
                    inv = lambda t: t[:-1] if t.endswith("'") else t + "'"
                    out.add("%s %s %s %s" % (x, y, inv(x), inv(y)))
    return out


# manual exceptions: partial sequences that the app texts describe move by move, and trivial examples
MANUAL = {
    "R' D' R": "app whiteCross.step4: R' ... D' ... R (the edge from the middle layer to the bottom)",
    "R R'": "notation example: a move followed by its opposite cancels",
    "U R U' R'": "inverse of R U R' U'; the app has it as first.dfr.right.inverse",
    "R U R' U' R U R' U' R U R' U' R U R' U' R U R' U' R U R' U'": "six repeats of R U R' U' (notation practice)",
}


def check_algorithms():
    print("1. algorithms of the guides")
    app = app_algorithms()
    if app is None:
        print("  (app not found: the 'exists in the app' check is skipped)")
    comm = pyra_commutators()
    algs = guide_algs()
    uniq = {}
    for lang, key, a in algs:
        uniq.setdefault((key, a), set()).add(lang)
    bad = 0
    sizes = {"solve3": 3, "notation": 5, "solve2": 2, "solve4": 4, "solve5": 5}
    for (key, a), langs in sorted(uniq.items()):
        toks = a.split()
        if key == "pyra":
            check(all(PYRA_TOKEN.match(t) for t in toks), "pyramid notation: %r" % a)
            if len(toks) > 1 and app is not None and a not in app and a not in comm:
                check(False, "pyramid sequence not in the app: %r" % a)
            continue
        check(all(TOKEN.match(t) for t in toks), "notation: %r in %s" % (a, key))
        if not all(TOKEN.match(t) for t in toks):
            continue
        n = sizes[key]
        try:
            Cube(n).do(a)
        except Exception as e:  # pragma: no cover
            check(False, "cannot apply %r to a %dx%d: %s" % (a, n, n, e))
        if key == "solve2":
            check(all(t[0] in "RUF" for t in toks), "2x2 guide uses a face other than R U F: %r" % a)
        if len(toks) > 1 and app is not None and a not in app and a not in MANUAL:
            check(False, "sequence not found in the app: %r (%s)" % (a, key))
    print("  %d distinct sequences checked (%d occurrences in 3 languages)" % (len(uniq), len(algs)))
    # the same algorithms in the three languages
    sets = {l: sorted({a for (lang, key, a) in algs if lang == l}) for l in ("en", "pt", "es")}
    check(sets["en"] == sets["pt"] == sets["es"], "the three languages use different sets of sequences")


# ------------------------------------------------------------------ 2. effects quoted in the texts
def name(p):
    s = ""
    x, y, z = p
    if y:
        s += "U" if y > 0 else "D"
    if z:
        s += "F" if z > 0 else "B"
    if x:
        s += "R" if x > 0 else "L"
    return s


def cubie_effect3(alg, start=None):
    """{home cubie: (new cubie, {colour: face the sticker is on now})} for the cubies that moved or twisted."""
    c = (start or Cube(3)).copy().do(alg)
    base = Cube(3)
    homes, cur = {}, {}
    for (p, nrm), col in base.s.items():
        homes.setdefault(p, {})[col] = nrm
    for (p, nrm), col in c.s.items():
        cur.setdefault(p, {})[col] = nrm
    byset = {frozenset(d): p for p, d in homes.items()}
    res = {}
    for p, d in cur.items():
        h = byset[frozenset(d)]
        if h == p and all(homes[h][k] == d[k] for k in d):
            continue
        res[name(h)] = (name(p), {k: FACE_OF[d[k]] for k in d})
    return res


def top_layer(n):
    return "U" in n


def check_effects_3x3():
    print("2. effects quoted in the 3x3 guide")
    # step 2: R U R' U' repeated 1, 3, 5 times (white facing right, up, front)
    expect = {1: "R", 3: "U", 5: "F"}
    for k, face in expect.items():
        e = cubie_effect3(inverse(" ".join(["R U R' U'"] * k)))
        check(e["DFR"][0] == "UFR" and e["DFR"][1]["W"] == face, "white corner: %d repeats should match white facing %s" % (k, face))
        check(all(top_layer(n) or n in ("DFR", "FR") for n in e), "R U R' U' x%d touches the other bottom pieces: %s" % (k, sorted(e)))
    # step 3: the two formulas move only the top layer and the target slot
    right = cubie_effect3("U R U' R' U' F' U F")
    check(right["UF"] == ("FR", {"Y": "R", "G": "F"}), "right formula: UF edge goes to FR with its top sticker on R")
    check(all(top_layer(n) or n == "FR" for n in right), "right formula touches %s" % sorted(right))
    left = cubie_effect3("U' L' U L U F U' F'")
    check(left["UF"] == ("FL", {"Y": "L", "G": "F"}), "left formula: UF edge goes to FL with its top sticker on L")
    check(all(top_layer(n) or n == "FL" for n in left), "left formula touches %s" % sorted(left))
    # step 4: top layer only; the line / L / dot counts
    ycross = cubie_effect3("F R U R' U' F'")
    check(all(top_layer(n) for n in ycross), "yellow cross formula leaves the first two layers")
    def flipped_top(flips):
        c = Cube(3)
        for pos, side in flips:  # flip an edge: swap its two stickers
            a, b = (pos, N["U"]), (pos, N[side])
            c.s[a], c.s[b] = c.s[b], c.s[a]
        return c
    UB, UR, UF, UL = ((0, 2, -2), "B"), ((2, 2, 0), "R"), ((0, 2, 2), "F"), ((-2, 2, 0), "L")
    ups = [(0, 2, -2), (2, 2, 0), (0, 2, 2), (-2, 2, 0)]  # UB UR UF UL
    def yel(c):
        return [c.at(p, "U") == "Y" for p in ups]
    def count(c):  # the rules of step 4 of the guide
        n = 0
        while sum(yel(c)) < 4:
            o = yel(c)
            if sum(o) == 2 and o[0] == o[2]:           # line: lay it flat (left to right)
                if not (o[1] and o[3]):
                    c.do("U")
                    continue
            elif sum(o) == 2:                          # L: it must point to the back and the left
                if not (o[0] and o[3]):
                    c.do("U")
                    continue
            c.do("F R U R' U' F'")
            n += 1
            assert n < 6
        return n
    check(count(flipped_top([UB, UR, UF, UL])) == 3, "dot needs 3 applications")
    check(count(flipped_top([UF, UR])) == 2, "L needs 2 applications")
    check(count(flipped_top([UB, UF])) == 1, "line needs 1 application")
    # step 5
    ye = cubie_effect3("R U R' U R U2 R' U")
    check(all(top_layer(n) for n in ye), "yellow edges formula leaves the first two layers")
    check(ye["UF"][0] == "UL" and ye["UL"][0] == "UF" and "UB" not in ye and "UR" not in ye, "yellow edges formula swaps UF and UL only")
    # step 6
    cp = cubie_effect3("U R U' L' U R' U' L")
    check(all(n.startswith("U") and len(n) == 3 for n in cp) and set(cp) == {"UBL", "UBR", "UFL"}, "corner formula: UFR stays, the other three cycle, no edge moves")
    check({cp[k][0] for k in cp} == {"UBL", "UBR", "UFL"}, "corner formula cycles three corners")
    # step 7: yellow facing right 2 repeats, facing front 4
    for face, k in (("R", 2), ("F", 4)):
        c = Cube(3)
        # a corner at UFR with yellow on `face`, undone by k repeats: the inverse of the repeats from solved
        s = Cube(3).do(inverse(" ".join(["R' D' R D"] * k)))
        # find the yellow sticker of the piece that sits at UFR after the inverse
        got = [FACE_OF[nrm] for (p, nrm), col in s.s.items() if p == (2, 2, 2) and col == "Y"]
        check(got == [face], "R' D' R D x%d should solve a corner whose yellow looks %s (got %s)" % (k, face, got))


def check_effects_2x2():
    print("3. effects quoted in the 2x2 guide")
    # first layer: each sequence changes only its slot and the top layer
    slot = {"R U R' U'": (1, -1, 1), "R' U' R U": (1, -1, -1), "F U F' U'": (-1, -1, 1)}
    for alg, pos in slot.items():
        c = Cube(2).do(alg)
        diff = cubesim.diff_pieces(c)
        bottom = {k[0] for k in diff if k[0][1] < 0}
        check(bottom <= {pos}, "2x2 %r changes other bottom corners: %s" % (alg, bottom))
    for alg in ("R U R' U R U2 R'", "R U2 R' U' R U' R'", "R U' R F2 R' U R F2 R2"):
        diff = cubesim.diff_pieces(Cube(2).do(alg))
        check(all(k[0][1] > 0 for k in diff), "2x2 %r changes the bottom layer" % alg)
    # the cycle: UFR stays, the others cycle, yellow stays up
    c = Cube(2).do("R U' R F2 R' U R F2 R2")
    check(all(c.s[(p, N["U"])] == "Y" for p in vm.TOP2), "2x2 cycle keeps every yellow up")
    check(c.s[((1, 1, 1), N["U"])] == "Y" and ((1, 1, 1), N["R"]) in c.s and c.s[((1, 1, 1), N["R"])] == "O" and c.s[((1, 1, 1), N["F"])] == "G", "2x2 cycle keeps UFR in place")


def check_notation():
    print("4. notation table")
    def tr(move, face, rc, n=3):
        m = n - 1
        lab = Cube(n)
        for k in list(lab.s):
            lab.s[k] = k
        lab.do(move)
        r, c = rc
        pos = tuple(N[face][i] * m + cubesim.RIGHT[face][i] * (2 * c - m) + cubesim.DOWN[face][i] * (2 * r - m) for i in range(3))
        for k, v in lab.s.items():
            if v == (pos, N[face]):
                f = FACE_OF[k[1]]
                return f, (dot(k[0], cubesim.DOWN[f]) + m) // 2, (dot(k[0], cubesim.RIGHT[f]) + m) // 2
    want = [("U", "F", (0, 1), "L"), ("D", "F", (2, 1), "R"), ("R", "F", (1, 2), "U"), ("L", "F", (1, 0), "D"),
            ("F", "U", (2, 1), "R"), ("B", "U", (0, 1), "L"), ("R2", "F", (1, 2), "B"), ("U2", "F", (0, 1), "B"),
            ("x", "F", (1, 1), "U"), ("y", "F", (1, 1), "L"), ("z", "U", (1, 1), "R")]
    for mv, face, rc, dest in want:
        check(tr(mv, face, rc)[0] == dest, "notation: %s moves %s%s to %s" % (mv, face, rc, tr(mv, face, rc)))
    check(Cube(3).do(" ".join(["R U R' U'"] * 6)).solved(), "R U R' U' has order 6")
    check(not Cube(3).do(" ".join(["R U R' U'"] * 3)).solved(), "R U R' U' x3 is not the identity")
    check(Cube(4).do("Rw").facelets() == Cube(4).do("R 2R").facelets(), "Rw = R + 2R")
    check(Cube(5).do("3Rw").facelets() == Cube(5).do("R 2R 3R").facelets(), "3Rw = R + 2R + 3R")
    check(Cube(3).do("R U R' U' U R U' R'").solved(), "inverse of R U R' U' is U R U' R'")


def moved_counts(alg, n):
    lab = Cube(n)
    for k in list(lab.s):
        lab.s[k] = k
    lab.do(alg)
    kinds = {}
    for key, orig in lab.s.items():
        if orig != key:
            m = n - 1
            k = sum(1 for v in key[0] if abs(v) == m)
            kinds[{3: "corner", 2: "edge", 1: "center"}[k]] = kinds.get({3: "corner", 2: "edge", 1: "center"}[k], 0) + 1
    return kinds


def edge_state(c):
    res = {}
    for fa, fb in [("U", "F"), ("U", "B"), ("U", "L"), ("U", "R"), ("D", "F"), ("D", "B"), ("D", "L"), ("D", "R"),
                   ("F", "L"), ("F", "R"), ("B", "L"), ("B", "R")]:
        wings = []
        for t in (-1, 1):
            pos = [0, 0, 0]
            for f in (fa, fb):
                for i in range(3):
                    if N[f][i]:
                        pos[i] = N[f][i] * 3
            pos[[i for i in range(3) if pos[i] == 0][0]] = t
            wings.append((c.at(tuple(pos), fa), c.at(tuple(pos), fb)))
        res[fa + fb] = wings
    return res


def check_big():
    print("5. effects quoted in the 4x4 and 5x5 guides")
    centers = {"c1": ("U 2F 2D 2F' U' 2F 2D' 2F'", (4, 5)), "c3": ("2D' F' 2U2 F 2D F' 2U2 F", (4, 5)),
               "c5": ("U 2F 3U 2F' U' 2F 3U' 2F'", (5,)), "c6": ("U 3F 2U 3F' U' 3F 2U' 3F'", (5,))}
    for nm, (alg, sizes) in centers.items():
        for n in sizes:
            check(moved_counts(alg, n) == {"center": 3}, "%s on %dx%d must move exactly three center stickers: %s" % (nm, n, n, moved_counts(alg, n)))
            # with a setup turn, still pure
            check(moved_counts("D %s D'" % alg, n) == {"center": 3}, "D %s D' not pure on %dx%d" % (nm, n, n))
    wings = {"w1": "U F 2U2 F' U' F 2U2 F'", "w2": "U F 2D F' U' F 2D' F'"}
    for nm, alg in wings.items():
        for n in (4, 5):
            check(moved_counts(alg, n) == {"edge": 6}, "%s on %dx%d must move exactly three wings (6 stickers): %s" % (nm, n, n, moved_counts(alg, n)))
            check(moved_counts("R %s R'" % alg, n) == {"edge": 6}, "R %s R' not pure on %dx%d" % (nm, n, n))
    # the exact cycle described for the 4x4 formula c3: R lower-right -> F lower-right -> B upper-right -> R lower-right
    lab = Cube(4)
    for k in list(lab.s):
        lab.s[k] = k
    lab.do("2D' F' 2U2 F 2D F' 2U2 F")
    def fc(key):
        f = FACE_OF[key[1]]
        return f, (dot(key[0], cubesim.DOWN[f]) + 3) // 2, (dot(key[0], cubesim.RIGHT[f]) + 3) // 2
    moves = {fc(o): fc(k) for k, o in lab.s.items() if o != k}
    check(moves == {("R", 2, 2): ("F", 2, 2), ("F", 2, 2): ("B", 1, 2), ("B", 1, 2): ("R", 2, 2)}, "4x4 c3 cycle as described: %s" % moves)
    lab = Cube(4)
    for k in list(lab.s):
        lab.s[k] = k
    lab.do("U 2F 2D 2F' U' 2F 2D' 2F'")
    moves = {fc(o): fc(k) for k, o in lab.s.items() if o != k}
    check({k[0] for k in moves} | {v[0] for v in moves.values()} == {"U", "F"} and sum(1 for k in moves if k[0] == "U") == 2, "4x4 c1: two pieces on U, one on F: %s" % moves)
    # parity formulas
    base = edge_state(Cube(4))
    sw = edge_state(Cube(4).do("2R2 U2 2R2 Uw2 2R2 2U2"))
    check({k for k in sw if sw[k] != base[k]} == {"UF", "UB"} and sw["UF"] == base["UB"] and sw["UB"] == base["UF"], "edge swap parity formula swaps UF and UB only")
    cs = Cube(4).do("2R2 U2 2R2 Uw2 2R2 2U2")
    other = [k for k in cs.s if cs.s[k] != Cube(4).s[k] and sum(1 for v in k[0] if abs(v) == 3) != 2]
    check(not other, "edge swap parity formula moves a corner or a center")
    fl = edge_state(Cube(4).do("Rw U2 2R' F2 Rw2 D2 2R' D2 Rw2 F2 2L U2 2R2 Rw'"))
    check({k for k in fl if fl[k] != base[k]} == {"UF", "UB", "DF", "DB"}, "edge flip parity formula should touch only UF UB DF DB")
    cf = Cube(4).do("Rw U2 2R' F2 Rw2 D2 2R' D2 Rw2 F2 2L U2 2R2 Rw'")
    other = [k for k in cf.s if cf.s[k] != Cube(4).s[k] and sum(1 for v in k[0] if abs(v) == 3) != 2]
    check(not other, "edge flip parity formula moves a corner or a center")
    # wing swap: only two wings differ in colour
    c = Cube(4).do("2R2 F2 2R' F2 2L F2 2L' F2 D2 2L' D2 2R'")
    diff = [k for k in c.s if c.s[k] != Cube(4).s[k]]
    check(len(diff) == 4 and all(sum(1 for v in k[0] if abs(v) == 3) == 2 for k in diff), "wing swap should change exactly two wings in colour: %d stickers" % len(diff))


# ------------------------------------------------------------------ Dart parts
def have_dart():
    return APP.exists() and shutil.which("dart") is not None


def dart_template(name, stdin=None, args=()):
    src = (HERE / name).read_text().replace("__APP__", str(APP))
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "run.dart"
        f.write_text(src)
        return subprocess.run(["dart", "run", str(f)] + list(args), input=stdin, capture_output=True, text=True, cwd=d)


def check_dart(scrambles):
    print("6. pyramid method on the app's own engine, and simulator vs engine")
    if not have_dart():
        print("  (dart or the app not found: skipped)")
        return
    r = dart_template("verify_pyramid.dart.in", args=[str(max(scrambles * 4, 1000))])
    print(" ", r.stdout.strip() or r.stderr.strip()[:300])
    check(r.returncode == 0 and re.search(r"\b0 failures", r.stdout) is not None, "pyramid method failed")
    rng = random.Random(1)
    cases = []
    for _ in range(150):
        n = rng.choice([2, 3, 4, 5])
        toks = []
        for _ in range(rng.randint(3, 25)):
            f = rng.choice("UDFBLR")
            kind = "o" if n == 2 else rng.choice("owi")
            suf = rng.choice(["", "2", "'"])
            t = f if kind == "o" else (f + "w" if kind == "w" and (n < 5 or rng.random() < .5) else ("3" + f + "w" if kind == "w" else str(rng.randint(2, n - 1)) + f))
            toks.append(t + suf)
        cases.append((n, " ".join(toks)))
    r = dart_template("engine_dump.dart.in", stdin="\n".join("%d|%s" % c for c in cases) + "\n")
    out = r.stdout.split()
    bad = sum(1 for (n, a), o in zip(cases, out) if cubesim.apply(a, n).facelets() != o)
    print("  simulator vs app engine: %d random sequences, %d mismatches" % (len(cases), bad))
    check(len(out) == len(cases) and bad == 0, "simulator differs from the app's engine")


def main():
    scr = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    check_algorithms()
    check_effects_3x3()
    check_effects_2x2()
    check_notation()
    check_big()
    check_dart(scr)
    print("7. whole methods on random scrambles")
    l3 = vm.run(scr)
    print("  3x3: %d scrambles solved; max repeats %s" % (scr, l3.max))
    l2 = vm.run2(scr)
    print("  2x2: %d scrambles solved; max %s" % (scr, l2.max))
    l4 = vm.run4(max(scr // 2, 50))
    print("  4x4 reduced (with the parity rules): %d states solved; max %s" % (max(scr // 2, 50), l4.max))
    if FAILS:
        print("\n%d FAILURE(S)" % len(FAILS))
        sys.exit(1)
    print("\nall checks passed")


if __name__ == "__main__":
    main()
