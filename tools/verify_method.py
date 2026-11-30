#!/usr/bin/env python3
"""Plays the layer-by-layer method of the 3x3 guide, exactly as the guide words
it, on random scrambles, using only the sequences of the guide. If a rule of the
guide were wrong, some scramble would end unsolved (or the step counts quoted in
the guide would be exceeded).  Also checks the 2x2 method.

    python3 tools/verify_method.py
"""
import random
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cubesim import Cube, N, dot, inverse  # noqa: E402

SCRAMBLE_MOVES = ["U", "D", "F", "B", "L", "R"]


def scramble(n, length=30, rng=random):
    toks = []
    last = None
    for _ in range(length):
        f = rng.choice([m for m in SCRAMBLE_MOVES if m != last])
        last = f
        toks.append(f + rng.choice(["", "2", "'"]))
    return " ".join(toks)


# ---- helpers on a 3x3 (doubled coordinates -2, 0, 2) ----
def center(c, f):
    return c.at(tuple(x * 2 for x in N[f]), f)


def faces_of(pos):
    return [f for f in "UDFBLR" if dot(N[f], pos) == 2]


def piece_ok(c, pos):
    return all(c.at(pos, f) == center(c, f) for f in faces_of(pos))


def colors_of(c, pos):
    return {c.at(pos, f) for f in faces_of(pos)}


def find(c, colors):
    """Position of the edge/corner that has exactly these colours."""
    for x in (-2, 0, 2):
        for y in (-2, 0, 2):
            for z in (-2, 0, 2):
                if sum(1 for v in (x, y, z) if v) == len(colors) and colors_of(c, (x, y, z)) == set(colors):
                    return (x, y, z)
    raise KeyError(colors)


def sticker_face(c, pos, color):
    for f in faces_of(pos):
        if c.at(pos, f) == color:
            return f


class Log:
    def __init__(self):
        self.moves = 0
        self.max = {}
        self.table = {}

    def note(self, key, n):
        self.max[key] = max(self.max.get(key, 0), n)


YROT = ["y", "y2", "y'"]


class Restart(Exception):
    pass


class SwapParity(Exception):
    pass


def solve_3x3(c, log, parity=None, white_up=True):
    """c has white on top and green in front (a scrambled cube). Returns c solved.

    parity: for a 4x4 whose centres and edges are done, an object with .flip(c) and
    .swap(c) (the parity formulas); the guide's symptoms are then checked."""
    # ---- step 1: white cross (white on top) ----
    W = center(c, "U")
    for _ in range(40):
        pending = []
        for f in "FRBL":
            col = center(c, f)
            pos = find(c, {W, col})
            target = tuple(2 * N[f][i] + (2 if i == 1 else 0) for i in range(3))
            if not (pos == target and c.at(pos, "U") == W):
                pending.append((f, col, pos))
        if not pending:
            break
        # the guide: deal first with edges that are not on top, then drop a misplaced top one
        pending.sort(key=lambda t: t[2][1] == 2)
        f0, X, pos = pending[0]
        # rotate the whole cube so that X's centre is on the right (the guide's
        # hand-turn); the sticker positions change with the frame.
        while center(c, "R") != X:
            c.do("y")
        pos = find(c, {W, X})
        y = pos[1]
        wf = sticker_face(c, pos, W)
        if y == 2:  # top layer, wrong place or flipped: drop it with a half turn of its side face
            side = [f for f in faces_of(pos) if f != "U"][0]
            c.do(side + "2")
            log.moves += 1
            continue
        if y == 0:  # middle layer: down with the side face, D once, back
            # edge is at one of FR, FL, BR, BL; the side face that takes it to the bottom is its R/L/F/B face
            fs = faces_of(pos)
            face = fs[0] if fs[0] in "FB" else fs[1]
            face = fs[0]
            # pick one of its two faces; turn it so the edge goes down
            # (try both directions and keep the one that sends it to y=-2)
            for t in ("'", ""):
                d = c.copy().do(face + t)
                if find(d, {W, X})[1] == -2:
                    c.do(face + t + " D' " + face + (t == "'" and "" or "'"))
                    break
            continue
        # bottom layer
        if wf == "D":
            # turn D until the other colour sits under its centre, then half turn that side
            while True:
                pos = find(c, {W, X})
                side = [f for f in faces_of(pos) if f != "D"][0]
                if center(c, side) == X:
                    c.do(side + "2")
                    break
                c.do("D")
        else:
            # white on the side: X's centre is on the right; D until the edge is at DF with white on F
            for _ in range(4):
                pos = find(c, {W, X})
                if pos == (0, -2, 2) and c.at(pos, "F") == W:
                    break
                c.do("D")
            c.do("F' R F")
    assert all(piece_ok(c, find(c, {W, center(c, f)})) for f in "FRBL"), "cross"
    # ---- step 2: flip, white corners ----
    c.do("z2")
    W = center(c, "D")
    for _ in range(30):
        todo = []
        for a, b in (("F", "R"), ("R", "B"), ("B", "L"), ("L", "F")):
            cols = {W, center(c, a), center(c, b)}
            pos = find(c, cols)
            if not piece_ok(c, pos):
                todo.append(cols)
        if not todo:
            break
        cols = todo[0]
        pos = find(c, cols)
        if pos[1] == -2:  # bottom layer, wrong place/twisted: put at DFR, one repeat
            while find(c, cols) != (2, -2, 2):
                c.do("y")
            c.do("R U R' U'")
            continue
        # top layer: turn U until above its slot, then turn the cube so that slot is front right
        others = cols - {W}
        for _ in range(4):
            pos = find(c, cols)
            # slot below pos has the same x,z; the centres on its faces are the other two colours
            below = (pos[0], -2, pos[2])
            if {center(c, f) for f in faces_of(below) if f != "D"} == others and False:
                break
            sf = [f for f in faces_of(pos) if f != "U"]
            if {center(c, f) for f in sf} == others:
                break
            c.do("U")
        while find(c, cols) != (2, 2, 2):
            c.do("y")
        w = sticker_face(c, (2, 2, 2), W)
        expected = {"R": 1, "U": 3, "F": 5}[w]
        n = 0
        while not piece_ok(c, find(c, cols)):
            c.do("R U R' U'")
            n += 1
            assert n <= 5
        assert n == expected, (n, expected)
        log.note("corner repeats", n)
    assert all(piece_ok(c, p) for p in [(2, -2, 2), (-2, -2, 2), (2, -2, -2), (-2, -2, -2)]), "white corners"
    # ---- step 3: middle layer ----
    mids = [(2, 0, 2), (-2, 0, 2), (2, 0, -2), (-2, 0, -2)]
    Y = center(c, "U")
    for it in range(40):
        if all(piece_ok(c, p) for p in mids):
            break
        top_edges = [p for p in [(0, 2, 2), (2, 2, 0), (0, 2, -2), (-2, 2, 0)] if Y not in colors_of(c, p)]
        if top_edges:
            cols = colors_of(c, top_edges[0])
            p = find(c, cols)
            side_col = [k for k in cols if sticker_face(c, p, k) != "U"][0]
            # the guide: put the side colour over its own centre (turn U), then that face to the front
            while center(c, "F") != side_col:
                c.do("y")
            while find(c, cols) != (0, 2, 2):
                c.do("U")
            top = c.at((0, 2, 2), "U")
            if top == center(c, "R"):
                c.do("U R U' R' U' F' U F")
            else:
                assert top == center(c, "L"), "top colour matches neither side"
                c.do("U' L' U L U F U' F'")
        else:
            # stuck edge in the middle layer: put it at front right and do the right formula once
            stuck = [colors_of(c, p) for p in mids if not piece_ok(c, p)][0]
            while find(c, stuck) != (2, 0, 2):
                c.do("y")
            c.do("U R U' R' U' F' U F")
    assert all(piece_ok(c, p) for p in mids), "middle layer"
    # ---- step 4: yellow cross ----
    ups = [(0, 2, -2), (2, 2, 0), (0, 2, 2), (-2, 2, 0)]  # UB UR UF UL (clockwise from above)
    def yel(c):
        return [c.at(p, "U") == Y for p in ups]
    n = 0
    if parity is not None and sum(yel(c)) in (1, 3):
        log.note("flip parity seen", 1)
        parity.flip(c)
        raise Restart()
    while sum(yel(c)) < 4:
        o = yel(c)
        if sum(o) == 2 and o[0] == o[2]:  # line: lay it flat, left to right (UL and UR)
            if not (o[1] and o[3]):
                c.do("U")
                continue
        elif sum(o) == 2:  # L: turn U until it points to the back and the left (UB and UL)
            if not (o[0] and o[3]):
                c.do("U")
                continue
        c.do("F R U R' U' F'")
        n += 1
        assert n <= 3
    log.note("yellow cross repeats", n)
    # ---- steps 5 and 6 (step 5 and 6 are repeated if the swap parity shows up) ----
    tops = [(2, 2, 2), (-2, 2, 2), (-2, 2, -2), (2, 2, -2)]

    def edge_match(c):
        return [c.at(p, f) == center(c, f) for p, f in ((ups[0], "B"), (ups[1], "R"), (ups[2], "F"), (ups[3], "L"))]

    def in_place(c, p):
        cols = colors_of(c, p)
        return cols == {c.at(p, f) for f in faces_of(p)} and {center(c, f) for f in faces_of(p)} == cols

    def step5(c):
        n = 0
        while True:
            for t in range(4):  # turn U until at least two edges match
                if sum(edge_match(c)) >= 2:
                    break
                c.do("U")
            if sum(edge_match(c)) == 4:
                break
            m = edge_match(c)
            if sum(m) >= 2 and not (sum(m) == 2 and m[0] == m[2]):
                for _ in range(4):  # adjacent pair: put them at the back and on the right
                    m = edge_match(c)
                    if m[0] and m[1]:
                        break
                    c.do("y")
            c.do("R U R' U R U2 R' U")  # opposite pair or none: the formula once, then look again
            n += 1
            assert n <= 4, "yellow edges takes too long"
        log.note("yellow edges repeats", n)

    def step6(c):
        n = 0
        while not all(in_place(c, p) for p in tops):
            good = [p for p in tops if in_place(c, p)]
            if parity is not None and len(good) == 2:
                raise SwapParity()
            if good:
                for _ in range(4):
                    if in_place(c, (2, 2, 2)):
                        break
                    c.do("y")
            c.do("U R U' L' U R' U' L")
            n += 1
            assert n <= (4 if parity is None else 6), "corner positions take too long"
        log.note("corner position repeats", n)

    while True:
        step5(c)
        try:
            step6(c)
            break
        except SwapParity:
            log.note("swap parity seen", 1)
            parity.swap(c)
    # ---- step 7: orient the yellow corners ----
    guard = 0
    while True:
        guard += 1
        assert guard < 20
        if all(c.at(p, "U") == Y for p in tops):
            break
        # pick a corner with yellow not up and bring it to the front right with U turns
        for _ in range(4):
            if c.at((2, 2, 2), "U") != Y:
                break
            c.do("U")
        k = 0
        f = sticker_face(c, (2, 2, 2), Y)
        while c.at((2, 2, 2), "U") != Y:
            c.do("R' D' R D")
            k += 1
            assert k <= 4
        log.note("corner twist repeats", k)
        log.table.setdefault(f, set()).add(k)
        c.do("U")
    while not c.solved():
        c.do("U")
        guard += 1
        assert guard < 40
    assert c.solved()
    return c


# ------------------------------------------------------------------ 2x2
from cubesim import COLOR  # noqa: E402

CORNERS2 = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]


def faces2(pos):
    return [f for f in "UDFBLR" if dot(N[f], pos) == 1]


def ok2(c, pos):
    return all(c.s[(pos, N[f])] == COLOR[f] for f in faces2(pos))


def find2(c, colors):
    for p in CORNERS2:
        if {c.s[(p, N[f])] for f in faces2(p)} == set(colors):
            return p


def sticker_face2(c, pos, color):
    for f in faces2(pos):
        if c.s[(pos, N[f])] == color:
            return f


SLOTS2 = {  # slot position -> (colours, formula that works on that slot)
    (1, -1, 1): ({"W", "G", "O"}, "R U R' U'"),
    (1, -1, -1): ({"W", "B", "O"}, "R' U' R U"),
    (-1, -1, 1): ({"W", "G", "R"}, "F U F' U'"),
}
TOP2 = [(1, 1, 1), (-1, 1, 1), (-1, 1, -1), (1, 1, -1)]  # UFR UFL UBL UBR


def solve_2x2(c, log):
    # step 1: the white layer (the reference corner, white-red-blue, stays at DBL)
    assert ok2(c, (-1, -1, -1))
    for _ in range(60):
        todo = [(pos, cols, f) for pos, (cols, f) in SLOTS2.items() if not ok2(c, pos)]
        if not todo:
            break
        pos, cols, formula = todo[0]
        cur = find2(c, cols)
        if cur[1] == -1:  # in the bottom layer, wrong place or twisted: its own slot's formula once
            _, f2 = SLOTS2[cur] if cur in SLOTS2 else (None, None)
            assert f2, "corner stuck in the reference slot?"
            c.do(f2)
            continue
        # top layer: turn U until it is right above its slot
        k = 0
        while find2(c, cols)[0] != pos[0] or find2(c, cols)[2] != pos[2]:
            c.do("U")
        n = 0
        while not ok2(c, pos):
            c.do(formula)
            n += 1
            assert n <= 5
        log.note("2x2 layer repeats", n)
    assert all(ok2(c, p) for p in [(-1, -1, -1)] + list(SLOTS2)), "2x2 first layer"
    # step 2: yellow up
    n = 0
    while not all(c.s[(p, N["U"])] == "Y" for p in TOP2):
        up = [c.s[(p, N["U"])] == "Y" for p in TOP2]
        yface = lambda pos: sticker_face2(c, pos, "Y")  # noqa: E731
        if sum(up) == 1:
            while not c.s[((-1, 1, 1), N["U"])] == "Y":
                c.do("U")
            f = yface((-1, 1, -1))
            if f == "B":
                c.do("R U R' U R U2 R'")
            else:
                assert f == "L"
                c.do("U2 R U2 R' U' R U' R'")
        elif sum(up) == 0:
            while yface((-1, 1, 1)) != "L":  # front-left corner: yellow looks left
                c.do("U")
            c.do("R U R' U R U2 R'")
        else:
            while yface((-1, 1, 1)) != "F":  # front-left corner: yellow looks to the front
                c.do("U")
            c.do("R U R' U R U2 R'")
        n += 1
        assert n <= 2, "2x2 orient takes too long"
        log.note("2x2 orient steps", n)
    # step 3: permute (colours of the faces are read off the finished first layer)
    def frame(c):
        return {"F": c.s[((1, -1, 1), N["F"])], "R": c.s[((1, -1, 1), N["R"])],
                "B": c.s[((-1, -1, -1), N["B"])], "L": c.s[((-1, -1, -1), N["L"])]}
    def top_ok(c, pos):
        fr = frame(c)
        return all(c.s[(pos, N[f])] == fr[f] for f in faces2(pos) if f != "U")
    n = 0
    while True:
        scores = []
        for t in range(4):
            scores.append(sum(1 for p in TOP2 if top_ok(c, p)))
            c.do("U")
        if 4 in scores:
            for _ in range(scores.index(4)):
                c.do("U")
            break
        if 1 in scores:
            for _ in range(scores.index(1)):
                c.do("U")
            while not top_ok(c, (1, 1, 1)):
                c.do("y")  # the guide: turn the whole cube so that the placed corner is front right, top
        c.do("R U' R F2 R' U R F2 R2")
        n += 1
        assert n <= 3, "2x2 permute takes too long"
    log.note("2x2 permute repeats", n)
    # turning the whole cube does not change the puzzle: solved when each face is one colour
    assert c.solved()


def run2(count=300, seed=11):
    rng = random.Random(seed)
    log = Log()
    for _ in range(count):
        toks = []
        for _ in range(25):
            toks.append(rng.choice("RUF") + rng.choice(["", "2", "'"]))
        c = Cube(2).do(" ".join(toks))
        solve_2x2(c, log)
    return log


# ------------------------------------------------------------------ 4x4 (reduced cube)
EDGE_SWAP = "2R2 U2 2R2 Uw2 2R2 2U2"
EDGE_FLIP = "Rw U2 2R' F2 Rw2 D2 2R' D2 Rw2 F2 2L U2 2R2 Rw'"


class Reduced4:
    """A 4x4 whose centres are done and whose edges are paired, seen as a 3x3."""

    def __init__(self, cube):
        self.c = cube

    def do(self, alg):
        self.c.do(alg)
        return self

    def copy(self):
        return Reduced4(self.c.copy())

    def at(self, pos, face):
        return self.c.at(tuple(3 if v == 2 else (-3 if v == -2 else -1) for v in pos), face)

    def solved(self):
        return self.c.solved()


class Parity:
    def flip(self, c):
        c.do(EDGE_FLIP)

    def swap(self, c):
        c.do(EDGE_SWAP)


def run4(count=200, seed=21):
    rng = random.Random(seed)
    log = Log()
    for _ in range(count):
        c4 = Cube(4).do(scramble(4, 30, rng))
        extra = rng.choice([None, EDGE_FLIP, EDGE_SWAP, EDGE_FLIP + " " + EDGE_SWAP])
        if extra:
            c4.do(extra)
        c4.do(scramble(4, 30, rng))
        c = Reduced4(c4).do("z2")
        for _try in range(3):
            try:
                solve_3x3(c, log, parity=Parity())
                break
            except Restart:
                log.note("restarts", _try + 1)
                c.do("z2")
        else:
            raise AssertionError("too many restarts")
        assert c.solved()
    return log


def run(count=300, seed=7):
    rng = random.Random(seed)
    log = Log()
    for i in range(count):
        c = Cube(3).do("z2").do(scramble(3, 30, rng))
        solve_3x3(c, log)
    return log


if __name__ == "__main__":
    log = run(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
    print("3x3: all scrambles solved. Max repeats per step:", log.max)
    log4 = run4(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
    print("4x4 (reduced, with parity): all solved. Max per step:", log4.max)
    log2 = run2(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
    print("2x2: all scrambles solved. Max per step:", log2.max)
    print("yellow on this face -> repeats of R' D' R D:", log.table)
