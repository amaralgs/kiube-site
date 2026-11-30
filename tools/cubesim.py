"""A small, independent sticker-level simulator of NxN cubes (2x2 to 5x5).

Used by tools/verify_guides.py to check that every sequence written in the
guides does what the text says. It is deliberately separate from the app's
Dart engine (the two are cross-checked with random sequences).

Frame (same as the Kiube app): U yellow, D white, F green, B blue, R orange,
L red.  Axes: U=+y, D=-y, F=+z, B=-z, R=+x, L=-x.  Coordinates are doubled, so
on a cube of size n each coordinate is in {-(n-1), ..., n-1} (step 2).
Notation: R U F L D B, ' and 2, Rw (two layers), 3Rw (three layers), 2R
(only the second layer).  Whole-cube turns: x y z.
"""
import re

N = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}
COLOR = {"U": "Y", "D": "W", "F": "G", "B": "B", "R": "O", "L": "R"}
RIGHT = {"U": (1, 0, 0), "D": (1, 0, 0), "F": (1, 0, 0), "B": (-1, 0, 0), "R": (0, 0, -1), "L": (0, 0, 1)}
DOWN = {"U": (0, 0, 1), "D": (0, 0, -1), "F": (0, -1, 0), "B": (0, -1, 0), "R": (0, -1, 0), "L": (0, -1, 0)}
ORDER = "URFDLB"
FACE_OF = {v: k for k, v in N.items()}


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def rot_cw(v, a):
    """v turned 90 degrees clockwise seen from the tip of the unit axis a."""
    d = dot(a, v)
    c = cross(a, v)
    return (a[0] * d - c[0], a[1] * d - c[1], a[2] * d - c[2])


_TOKEN = re.compile(r"^(?:([2-9])?([UDFBLR])(w)?|([xyz]))(2|')?$")


def parse(alg):
    """List of (axis face letter or xyz, first layer, last layer, quarter turns cw)."""
    out = []
    for tok in alg.split():
        m = _TOKEN.match(tok)
        if not m:
            raise ValueError("bad move: %r" % tok)
        num, face, wide, rot, suf = m.groups()
        turns = 1 if suf is None else (2 if suf == "2" else 3)
        if rot:
            out.append((rot, None, None, turns))
        elif wide:
            out.append((face, 0, (int(num) if num else 2) - 1, turns))
        elif num:
            k = int(num) - 1
            out.append((face, k, k, turns))
        else:
            out.append((face, 0, 0, turns))
    return out


class Cube:
    def __init__(self, n=3, stickers=None):
        self.n = n
        if stickers is not None:
            self.s = dict(stickers)
            return
        m = n - 1
        self.s = {}
        for f in ORDER:
            for r in range(n):
                for c in range(n):
                    p = tuple(N[f][i] * m + RIGHT[f][i] * (2 * c - m) + DOWN[f][i] * (2 * r - m) for i in range(3))
                    self.s[(p, N[f])] = COLOR[f]

    def copy(self):
        return Cube(self.n, self.s)

    def _turn(self, axis, lo_layer, hi_layer, turns):
        m = self.n - 1
        a = N[axis]
        lo, hi = m - 2 * hi_layer, m - 2 * lo_layer
        for _ in range(turns):
            new = {}
            for (p, nrm), col in self.s.items():
                if lo <= dot(p, a) <= hi:
                    new[(rot_cw(p, a), rot_cw(nrm, a))] = col
                else:
                    new[(p, nrm)] = col
            self.s = new

    def do(self, alg):
        for axis, lo, hi, turns in parse(alg):
            if axis in "xyz":
                face = {"x": "R", "y": "U", "z": "F"}[axis]
                self._turn(face, 0, self.n - 1, turns)
            else:
                self._turn(axis, lo, hi, turns)
        return self

    def facelets(self):
        n, m = self.n, self.n - 1
        out = []
        for f in ORDER:
            for r in range(n):
                for c in range(n):
                    p = tuple(N[f][i] * m + RIGHT[f][i] * (2 * c - m) + DOWN[f][i] * (2 * r - m) for i in range(3))
                    out.append(self.s[(p, N[f])])
        return "".join(out)

    def solved(self):
        n2 = self.n * self.n
        fl = self.facelets()
        return all(len(set(fl[i * n2:(i + 1) * n2])) == 1 for i in range(6))

    def at(self, pos, face):
        """Colour of the sticker of the cubie at pos looking towards face."""
        return self.s[(tuple(pos), N[face])]


def inverse(alg):
    out = []
    for tok in reversed(alg.split()):
        if tok.endswith("2"):
            out.append(tok)
        elif tok.endswith("'"):
            out.append(tok[:-1])
        else:
            out.append(tok + "'")
    return " ".join(out)


def solved_cube(n=3):
    return Cube(n)


def apply(alg, n=3):
    return Cube(n).do(alg)


def diff_pieces(cube):
    """Stickers that are not where they were in the solved cube."""
    base = Cube(cube.n)
    return {k: (base.s[k], cube.s[k]) for k in cube.s if base.s[k] != cube.s[k]}
