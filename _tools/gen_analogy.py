"""Topic 02 Figure Analogy: 30 rules x 2 instances. N = 'A : B :: C : ?' (24 questions), P = 'choose the pair with the same relation' (36).
A rule is a list of operations. The answer applies the rule; every wrong figure applies a rule with one named mistake."""
from figkit import PATHS
NAME = "Figure Analogy"; SHORT = "analogy"
PATTERN = ("MAH-CET format, both types of the paper: 24 questions 'A is to B as C is to ?' (like Q1 and Q19) and 36 questions 'choose the pair with the same relation' (like Q2, Q7 and Q21). "
           "Choices are printed in the paper's own order: (A) 2, (B) 3, (C) 1, (D) 4, (E) 5.")
FORMATS = "24 of type A : B :: C : ?, 36 of type 'pair with the same relation'"
DIRS = {"N": "Figure A is related to figure B in a certain way. Figure C is related to the missing figure (?) in the same way. Select it from the answer figures 1 to 5.",
        "P": "In the first pair on the left, figure I is changed into figure II in a certain way. Select the numbered pair (1 to 5) in which I is changed into II in the same way."}
SEC = {"easy": "One change only.", "medium": "CET level: usually two changes, or one change of several parts.", "difficult": "Three changes together, or parts that follow different rules."}
SQ8 = PATHS["sq8"]
CYC = (0, 3, 1)   # white, grey, black


def e(id, k, s, f=0, p=None, x=50, y=50, o=0, n=0, ch=None):
    if p is not None: x, y = SQ8[p]
    d = dict(id=id, k=k, s=s, f=f, x=x, y=y, o=(0, o), n=n)
    if k[0].isdigit(): d.update(k="poly", n=int(k))
    if len(k) == 1 and k.isupper(): d.update(k="letter", ch=k)
    return d


def apply(fig, rule):
    F = [dict(d) for d in fig]; by = lambda i: next(d for d in F if d["id"] == i)
    def shape(d): return {a: d.get(a) for a in ("k", "n", "ch")}
    def turn(d, g):   # g = ("rot", k) or ("fx",) or ("fy",) on the orientation
        f, r = d["o"]; d["o"] = (f, (r+g[1]) % 8) if g[0] == "rot" else (1-f, (-r if g[0] == "fx" else 4-r) % 8)
    def pos(d, g):
        X, Y = d["x"]-50, d["y"]-50
        if g[0] == "rot":
            if (X, Y) != (0, 0):
                assert g[1] % 2 == 0
                for _ in range(g[1] % 8//2): X, Y = Y, -X
        elif g[0] == "fx": X = -X
        else: Y = -Y
        d["x"], d["y"] = X+50, Y+50
    for op in rule:
        t, a = op[0], op[1:]
        if t in ("rot", "fx", "fy"):
            for d in F: turn(d, op); pos(d, op)
        elif t in ("lrot", "lfx", "lfy"): turn(by(a[0]), (t[1:],)+a[1:])
        elif t == "pfx": pos(by(a[0]), ("fx",))
        elif t == "pfy": pos(by(a[0]), ("fy",))
        elif t == "prot": pos(by(a[0]), ("rot", a[1]))
        elif t == "inv":
            for d in F: d["f"] = {0: 1, 1: 0}.get(d["f"], d["f"])
        elif t == "cyc":
            for d in F:
                if len(a) == 1 or d["id"] in a[1]: d["f"] = CYC[(CYC.index(d["f"])+a[0]) % 3]
        elif t == "f": by(a[0])["f"] = a[1]
        elif t == "s": by(a[0])["s"] = a[1]
        elif t == "rm": F = [d for d in F if d["id"] != a[0]]
        elif t == "mv": d = by(a[0]); d["x"], d["y"] = SQ8[(SQ8.index((d["x"], d["y"]))+a[1]) % 8]
        elif t == "n": by(a[0])["n"] += a[1]
        elif t == "nset": by(a[0])["n"] = a[1]
        elif t == "mul": v = by(a[0])["n"]*a[1]; assert v == int(v); by(a[0])["n"] = int(v)
        elif t == "xk": i, j = by(a[0]), by(a[1]); u, v = shape(i), shape(j); i.update(v); j.update(u)
        elif t == "xf": i, j = by(a[0]), by(a[1]); i["f"], j["f"] = j["f"], i["f"]
        elif t == "xp": i, j = by(a[0]), by(a[1]); i["x"], i["y"], j["x"], j["y"] = j["x"], j["y"], i["x"], i["y"]
        elif t == "cpk": by(a[0]).update(shape(by(a[1])))
        elif t == "k": by(a[0]).update(shape(e("z", a[1], 1)))
        elif t == "layer":   # shapes move through the layers / places a..c by d; shading stays with the place
            S = [shape(by(i)) for i in "abc"]
            for j, i in enumerate("abc"): by(i).update(S[(j-a[0]) % 3])
        elif t == "flayer":
            S = [by(i)["f"] for i in "abc"]
            for j, i in enumerate("abc"): by(i)["f"] = S[(j-a[0]) % 3]
        elif t == "add": src = by(a[1]); F.append({**src, "id": a[0], "s": a[2], "f": a[3], **(shape(e("z", a[4], 1)) if len(a) > 4 else {})}); F.sort(key=lambda d: -d["s"])
        else: raise ValueError(t)
    return F


def build(q):
    def N(tid, concept, A, C, rule, method, wrong): q(tid, "N", concept, [("A", A), ("B", apply(A, rule)), ("C", C), ("?", None)], [apply(C, rule)], [([apply(C, r)], w) for r, w in wrong], method)
    def P(tid, concept, X, rule, K, method, wrong): q(tid, "P", concept, [("I", X), ("II", apply(X, rule))], [K, apply(K, rule)], [([I, apply(I, r)], w) for I, r, w in wrong], method)
    easy(N, P); med_n(N); med_p1(P); med_p2(P); diff(N, P)


R = lambda d: ("rot", d)
ROW = [(20, 50), (50, 50), (80, 50)]; COL = [(50, 80), (50, 50), (50, 20)]


def tri3(L, ks, fs, s=13): return [e(i, k, s, f, x=x, y=y) for i, k, f, (x, y) in zip("abc", ks, fs, L)]
def nest(ks, fs): return [e(i, k, s, f) for i, k, f, s in zip("abc", ks, fs, (45, 20, 10))]
def two(a, b, fa, fb, s=17): return [e("a", a, s, fa, x=50, y=74), e("b", b, s, fb, x=50, y=26)]
def io(o, i, fi=0, fo=0): return [e("o", o, 44, fo), e("i", i, 15, fi)]


def easy(N, P):
    c = "one figure turns"
    N("E1", c, [e("a", "flag", 36, 1)], [e("a", "ell", 34, 0, o=2)], [R(2)], "A is turned 90° clockwise to give B. Turn C by 90° clockwise.",
      [([R(-2)], "turned 90° anticlockwise"), ([R(4)], "turned 180°"), ([("fx",)], "mirror image of C, not a turn"), ([R(1)], "turned only 45°")])
    N("E1", c, [e("a", "key", 36, 1)], [e("a", "R", 30, o=0)], [R(3)], "A is turned 135° clockwise to give B. Turn C by 135° clockwise.",
      [([R(-3)], "turned 135° anticlockwise"), ([R(2)], "turned only 90°"), ([R(4)], "turned 180°"), ([R(-1)], "turned 45° anticlockwise")])
    c = "black and white are exchanged"
    N("E2", c, two("sq", "cir", 0, 1), two("3", "star", 0, 1), [("inv",)], "Shapes and places stay. White becomes black and black becomes white in both shapes.",
      [([("f", "a", 1)], "only the upper shape was changed"), ([("f", "b", 0)], "only the lower shape was changed"), ([("xp", "a", "b")], "the shapes changed places, colours and all"), ([("xk", "a", "b")], "the shapes were exchanged, the colours were not")])
    N("E2", c, tri3(ROW, ("cir", "4", "sq"), (1, 0, 1)), tri3(ROW, ("3", "6", "star"), (1, 0, 1)), [("inv",)], "Shapes and places stay. Every black shape becomes white and the white one becomes black.",
      [([("inv",), ("f", "b", 0)], "the middle shape was not changed"), ([("f", "b", 1)], "only the middle shape was changed"), ([("inv",), ("f", "c", 1)], "the last shape was not changed"), ([("inv",), ("xk", "a", "c")], "colours are right, but the end shapes changed places")])
    c = "number of sides changes by one"; g = lambda k, f=0: [e("g", k, 38, f)]; h = lambda k, f=0: [e("g", k, 40, f), e("d", "cir", 8, 1)]
    P("E3", c, g("3"), [("n", "g", 1)], g("5"), "A triangle becomes a figure with 4 sides: one side more. In the right pair 5 sides become 6.",
      [(g("4"), [("n", "g", 2)], "two sides more"), (g("6"), [("n", "g", -1)], "one side less"), (g("4"), [R(1)], "the sides stay; the figure is only turned"), (g("5"), [("f", "g", 1)], "the sides stay; only the colour changes")])
    P("E3", c, h("6"), [("n", "g", -1)], h("4"), "6 sides become 5: one side less, and the dot stays. In the right pair 4 sides become 3.",
      [(h("5"), [("n", "g", -2)], "two sides less"), (h("3"), [("n", "g", 1)], "one side more"), (h("7"), [("n", "g", -1), ("f", "d", 0)], "one side less, but the dot also became white"), (h("4"), [R(1)], "the sides stay; the figure is only turned")])
    c = "one flip"
    P("E4", c, [e("a", "ell", 34, 1)], [("fy",)], [e("a", "F", 34)], "Figure II is the top-bottom mirror image of figure I (as in water). The right pair does the same.",
      [([e("a", "flag", 34, 1)], [("fx",)], "left-right mirror image"), ([e("a", "key", 34, 0)], [R(4)], "half turn, not a flip"), ([e("a", "rtri", 34, 0)], [R(2)], "turned 90° clockwise"), ([e("a", "R", 32)], [R(-2)], "turned 90° anticlockwise")])
    P("E4", c, [e("a", "flag", 36, 0)], [("fx",)], [e("a", "rtri", 36, 1)], "Figure II is the left-right mirror image of figure I. The right pair does the same.",
      [([e("a", "G", 32)], [("fy",)], "top-bottom mirror image"), ([e("a", "J", 34)], [R(4)], "half turn, not a flip"), ([e("a", "ell", 34, 0)], [R(2)], "turned 90° clockwise"), ([e("a", "key", 34, 1)], [R(1)], "turned 45° clockwise")])
    c = "two shapes exchange places"
    P("E5", c, io("sq", "3"), [("xk", "o", "i")], io("cir", "5"), "The inner shape becomes the outer one and the outer shape becomes the inner one.",
      [(io("6", "star"), [("cpk", "i", "o")], "the outer shape is repeated inside; the inner one is lost"), (io("4", "cir"), [("cpk", "o", "i")], "the inner shape is repeated outside; the outer one is lost"), (io("5", "sq"), [("f", "i", 1)], "nothing is exchanged; the inner shape becomes black"),
       (io("3", "cir"), [("k", "o", "6")], "the outer shape is replaced by a new one")])
    P("E5", c, two("cir", "3", 0, 0), [("xp", "a", "b")], two("5", "sq", 0, 0), "The upper and the lower shape change places. Neither is turned.",
      [(two("3", "cir", 0, 0), [R(4)], "places change, but the triangle is also turned over"), (two("sq", "star", 0, 0), [("cpk", "b", "a")], "the upper shape is repeated below; the lower one is lost"), (two("6", "3", 0, 0), [("xp", "a", "b"), ("f", "a", 1)], "places change, but one shape also becomes black"),
       (two("star", "4", 0, 0), [("f", "a", 1)], "places stay; one shape becomes black")])


def med_n(N):
    c = "the figure turns and its marker changes colour"; b = lambda k, f, mk, mf, p, o=0, s=24: [e("a", k, s, f, o=o), e("m", mk, 10, mf, p)]
    N("M1", c, b("flag", 0, "cir", 1, 0), b("key", 0, "sq", 1, 2), [R(4), ("f", "m", 0)], "The whole figure makes a half turn (180°) and the black marker becomes white.",
      [([R(4)], "the marker stayed black"), ([("fy",), ("f", "m", 0)], "flipped top-bottom instead of a half turn"), ([("prot", "m", 4), ("f", "m", 0)], "the centre was not turned"), ([("lrot", "a", 4), ("f", "m", 0)], "the marker did not move with the figure")])
    N("M1", c, b("ell", 1, "cir", 0, 2), b("rtri", 1, "sq", 0, 6), [R(2), ("f", "m", 3)], "The whole figure turns 90° clockwise and the white marker becomes grey.",
      [([R(2)], "the marker stayed white"), ([R(-2), ("f", "m", 3)], "turned anticlockwise"), ([R(4), ("f", "m", 3)], "turned 180°"), ([R(2), ("f", "m", 1)], "the marker became black, not grey")])
    c = "outer and inner sides change by one, in opposite ways"; g = lambda a, i: [e("o", str(a), 45), e("i", str(i), 18, 1)]
    N("M2", c, g(5, 4), g(4, 6), [("n", "o", 1), ("n", "i", -1)], "Outer shape: one side more (5 to 6). Inner shape: one side less (4 to 3). So C's 4 and 6 sides become 5 and 5.",
      [([("n", "o", 1)], "the inner shape was not changed"), ([("n", "i", -1)], "the outer shape was not changed"), ([("n", "o", -1), ("n", "i", -1)], "the outer shape lost a side"), ([("n", "o", 1), ("n", "i", -2)], "the inner shape lost two sides")])
    N("M2", c, g(7, 3), g(5, 5), [("n", "o", -1), ("n", "i", 1)], "Outer shape: one side less (7 to 6). Inner shape: one side more (3 to 4). So C's 5 and 5 sides become 4 and 6.",
      [([("n", "o", -1)], "the inner shape was not changed"), ([("n", "i", 1)], "the outer shape was not changed"), ([("n", "o", -1), ("n", "i", -2)], "the inner shape lost two sides"), ([("n", "o", -2), ("n", "i", 1)], "the outer shape lost two sides")])
    c = "centre turns, marker moves round the border"
    N("M3", c, b("arrow", 0, "cir", 1, 1, s=19), b("pin", 0, "sq", 1, 6, s=19), [("lrot", "a", 2), ("mv", "m", 3)], "Number the corners and mid-sides 1 to 8. The centre turns 90° clockwise; the marker moves 3 places clockwise.",
      [([("lrot", "a", -2), ("mv", "m", 3)], "the centre was turned anticlockwise"), ([("lrot", "a", 2), ("mv", "m", -3)], "the marker moved anticlockwise"), ([("lrot", "a", 2)], "the marker was not moved"), ([("mv", "m", 3)], "the centre was not turned")])
    N("M3", c, b("flag", 1, "3", 1, 4, s=19), b("ell", 0, "cir", 1, 7, s=19), [("lrot", "a", -3), ("mv", "m", -2)], "The centre turns 135° anticlockwise; the marker moves 2 places anticlockwise (one place = half a side).",
      [([("lrot", "a", 3), ("mv", "m", -2)], "the centre was turned clockwise"), ([("lrot", "a", -3), ("mv", "m", 2)], "the marker moved clockwise"), ([("lrot", "a", -2), ("mv", "m", -2)], "the centre was turned only 90°"), ([("lrot", "a", -3), ("mv", "m", -1)], "the marker moved one place only")])
    c = "flip with exchange of black and white"
    N("M4", c, b("ell", 1, "cir", 0, 2), b("flag", 1, "sq", 0, 4), [("fx",), ("inv",)], "The figure is flipped left-right, and black and white are exchanged.",
      [([("fy",), ("inv",)], "flipped top-bottom instead of left-right"), ([R(4), ("inv",)], "turned 180° instead of flipped"), ([("fx",)], "flipped, but the colours were not exchanged"), ([("inv",)], "colours exchanged, but not flipped")])
    N("M4", c, b("rtri", 0, "sq", 1, 1), b("key", 0, "3", 1, 4), [("fy",), ("inv",)], "The figure is flipped top-bottom (water image), and black and white are exchanged.",
      [([("fx",), ("inv",)], "flipped left-right instead of top-bottom"), ([R(4), ("inv",)], "turned 180° instead of flipped"), ([("fy",)], "flipped, but the colours were not exchanged"), ([("fy",), ("inv",), ("f", "m", 1)], "the marker kept its colour")])
    c = "three nested shapes move one layer"; F = (0, 0, 1)
    N("M5", c, nest(("sq", "cir", "3"), F), nest(("6", "4", "cir"), F), [("layer", -1)], "Every shape moves one layer outwards; the outermost goes to the centre. The innermost is always black.",
      [([("layer", 1)], "moved inwards instead of outwards"), ([("xk", "a", "b")], "only the two larger shapes were exchanged"), ([("xk", "b", "c")], "the outer shape stayed; the two inner ones were exchanged"), ([("xk", "a", "c")], "outermost and innermost were exchanged; the middle one stayed")])
    N("M5", c, nest(("5", "sq", "cir"), F), nest(("cir", "3", "4"), F), [("layer", 1)], "Every shape moves one layer inwards; the innermost comes outside. The innermost is always black.",
      [([("layer", -1)], "moved outwards instead of inwards"), ([("xk", "a", "b")], "only the two larger shapes were exchanged"), ([("xk", "b", "c")], "the outer shape stayed; the two inner ones were exchanged"), ([("xk", "a", "c")], "outermost and innermost were exchanged; the middle one stayed")])
    c = "a count is doubled or halved and the sign above turns"; d = lambda n, k, f: [e("a", k, 15, f, x=50, y=76), dict(id="d", k="dots", n=n, w2=4, rows=2, g=19, d=6, s=0, f=0, x=50, y=30, o=(0, 0))]
    N("M6", c, d(3, "3", 1), d(2, "semi", 1), [("mul", "d", 2), ("lrot", "a", 4)], "The number of dots is doubled (3 to 6, so 2 to 4) and the shape above is turned over.",
      [([("nset", "d", 4)], "the dots are right, but the shape was not turned over"), ([("nset", "d", 3), ("lrot", "a", 4)], "one dot was added instead of doubling"), ([("lrot", "a", 4)], "the number of dots was not changed"), ([("nset", "d", 8), ("lrot", "a", 4)], "8 dots: doubled twice")])
    N("M6", c, d(8, "pin", 0), d(6, "arrow", 0), [("mul", "d", .5), ("lrot", "a", 2)], "The number of dots is halved (8 to 4, so 6 to 3) and the sign above turns 90° clockwise.",
      [([("nset", "d", 3)], "the dots are right, but the sign was not turned"), ([("nset", "d", 5), ("lrot", "a", 2)], "one dot was removed instead of half"), ([("lrot", "a", 2)], "the number of dots was not changed"), ([("nset", "d", 3), ("lrot", "a", -2)], "the sign was turned anticlockwise")])
    c = "corner symbols change places while the centre turns"; t = lambda k, f, u, uf, v, vf, p, o=0: [e("u", u, 11, uf, p), e("v", v, 11, vf, p+4), e("a", k, 20, f, o=o)]
    N("M7", c, t("flag", 0, "cir", 1, "sq", 0, 0), t("ell", 1, "star", 1, "cir", 0, 0), [("xp", "u", "v"), ("lrot", "a", 2)], "The two corner symbols change places and the centre turns 90° clockwise.",
      [([("lrot", "a", 2)], "the corner symbols did not change places"), ([("xp", "u", "v")], "the centre was not turned"), ([("xp", "u", "v"), ("lrot", "a", -2)], "the centre was turned anticlockwise"), ([("xf", "u", "v"), ("lrot", "a", 2)], "the corner symbols exchanged colours, not places")])
    N("M7", c, t("key", 0, "sq", 1, "3", 0, 2), t("R", 0, "cir", 1, "4", 0, 1), [("xp", "u", "v"), ("lrot", "a", -2)], "The two border symbols change places and the centre turns 90° anticlockwise.",
      [([("lrot", "a", -2)], "the border symbols did not change places"), ([("xp", "u", "v")], "the centre was not turned"), ([("xp", "u", "v"), ("lrot", "a", 2)], "the centre was turned clockwise"), ([("xp", "u", "v"), ("lrot", "a", 4)], "the centre was turned 180°")])
    c = "two hands turn different ways"; h = lambda a, r: [e("o", "ring", 43), e("h", "hand", 39, o=a), e("c", "handc", 27, o=r)]
    N("M8", c, h(0, 5), h(4, 1), [("lrot", "h", 2), ("lrot", "c", -1)], "The arrow hand turns 90° clockwise; the ring-ended hand turns 45° anticlockwise.",
      [([("lrot", "h", -2), ("lrot", "c", -1)], "the arrow hand was turned anticlockwise"), ([("lrot", "h", 2), ("lrot", "c", 1)], "the ring-ended hand was turned clockwise"), ([("lrot", "c", -1)], "the arrow hand was not turned"), ([("lrot", "h", 2)], "the ring-ended hand was not turned")])
    N("M8", c, h(1, 4), h(5, 0), [("lrot", "h", -3), ("lrot", "c", 1)], "The arrow hand turns 135° anticlockwise; the ring-ended hand turns 45° clockwise.",
      [([("lrot", "h", 3), ("lrot", "c", 1)], "the arrow hand was turned clockwise"), ([("lrot", "h", -3), ("lrot", "c", -1)], "the ring-ended hand was turned anticlockwise"), ([("lrot", "c", 1)], "the arrow hand was not turned"), ([("lrot", "h", -3)], "the ring-ended hand was not turned")])


def med_p1(P):
    b = lambda k, f, mk, mf, p, o=0, s=24: [e("a", k, s, f, o=o), e("m", mk, 11, mf, p)]
    c = "the whole figure turns, marker included"
    P("M9", c, b("flag", 1, "cir", 0, 0), [R(4)], b("key", 0, "sq", 1, 2), "Figure I makes a half turn (180°): the centre is upside down and reversed, and the marker goes to the opposite corner.",
      [(b("ell", 0, "cir", 1, 0), [("fy",)], "flipped top-bottom"), (b("F", 0, "3", 1, 2), [("fx",)], "flipped left-right"), (b("rtri", 1, "cir", 0, 4), [R(2)], "turned only 90°"), (b("R", 0, "sq", 1, 0), [("lrot", "a", 4)], "the centre turns, but the marker stays")])
    P("M9", c, b("ell", 0, "sq", 1, 2), [R(-2)], b("flag", 0, "cir", 1, 4), "Figure I turns 90° anticlockwise, marker included.",
      [(b("rtri", 0, "sq", 1, 0), [R(2)], "turned clockwise"), (b("key", 1, "cir", 1, 2), [("fx",)], "flipped left-right"), (b("G", 0, "cir", 1, 6), [R(4)], "turned 180°"), (b("flag", 1, "sq", 0, 0), [("lrot", "a", -2)], "the centre turns, but the marker stays")])
    c = "one figure turns and changes colour"; g = lambda k, f, o=0: [e("a", k, 35, f, o=o)]
    P("M10", c, g("ell", 0), [R(-2), ("f", "a", 3)], g("rtri", 0), "The figure turns 90° anticlockwise and white becomes grey.",
      [(g("flag", 0), [R(2), ("f", "a", 3)], "turned clockwise"), (g("key", 0), [R(-2)], "turned correctly, but the colour did not change"), (g("rtri", 0, 2), [R(4), ("f", "a", 3)], "turned 180°"), (g("ell", 0, 2), [R(-2), ("f", "a", 1)], "white became black, not grey")])
    P("M10", c, g("flag", 1), [R(3), ("f", "a", 0)], g("ell", 1), "The figure turns 135° clockwise and black becomes white.",
      [(g("key", 1), [R(-3), ("f", "a", 0)], "turned anticlockwise"), (g("rtri", 1), [R(2), ("f", "a", 0)], "turned only 90°"), (g("flag", 1, 2), [R(3)], "turned correctly, but the colour did not change"), (g("semi", 1), [R(4), ("f", "a", 0)], "turned 180°")])
    c = "one part is removed and the rest turns"
    P("M11", c, b("flag", 1, "cir", 1, 2, s=30), [("rm", "m"), R(4)], b("ell", 0, "sq", 1, 0, s=26), "The corner marker is removed and the rest makes a half turn.",
      [(b("key", 0, "cir", 1, 0, s=26), [("rm", "m")], "the marker is removed, but the rest is not turned"), (b("F", 0, "sq", 1, 2), [R(4)], "half turn, but the marker is still there"), (b("rtri", 1, "cir", 1, 2, s=26), [("rm", "m"), ("fy",)], "the rest is flipped top-bottom, not turned"), (b("R", 0, "cir", 1, 4), [("rm", "m"), R(2)], "the rest is turned only 90°")])
    f = lambda o, i, fi=0: [e("o", o, 46), e("i", i, 20, fi)]
    P("M11", c, f("cir", "arrow"), [("rm", "o"), R(4)], f("6", "pin"), "The outer frame is removed and the inner figure is turned upside down. Its size stays.",
      [(f("sq", "arrow"), [("rm", "o"), ("s", "i", 36)], "the inner figure is enlarged and not turned"), (f("sq", "semi", 1), [("rm", "o")], "the frame is removed, but nothing is turned"), (f("cir", "pin"), [R(4)], "the inner figure turns, but the frame is still there"), (f("6", "arrow"), [("rm", "o"), R(2)], "turned only 90°")])
    c = "one of three nested shapes is removed"
    P("M12", c, nest(("6", "cir", "sq"), (0, 0, 1)), [("rm", "b"), ("f", "c", 0)], nest(("cir", "4", "star"), (0, 0, 1)), "The middle shape is removed and the innermost one changes from black to white.",
      [(nest(("sq", "5", "cir"), (0, 0, 1)), [("rm", "a"), ("f", "c", 0)], "the outer shape is removed, not the middle one"), (nest(("cir", "sq", "4"), (0, 0, 1)), [("rm", "b")], "the innermost shape stays black"), (nest(("5", "cir", "sq"), (0, 0, 1)), [("rm", "c")], "the innermost shape is removed"),
       (nest(("6", "cir", "3"), (0, 0, 1)), [("rm", "b"), ("f", "c", 0), ("xk", "a", "c")], "the two remaining shapes also change places")])
    P("M12", c, nest(("sq", "4", "cir"), (0, 0, 0)), [("rm", "c"), ("f", "b", 1)], nest(("cir", "5", "sq"), (0, 0, 0)), "The innermost shape is removed and the middle one becomes black.",
      [(nest(("6", "sq", "star"), (0, 0, 0)), [("rm", "c")], "nothing becomes black"), (nest(("cir", "4", "3"), (0, 0, 0)), [("rm", "b"), ("f", "c", 1)], "the middle shape is removed, not the innermost"), (nest(("sq", "5", "cir"), (0, 0, 0)), [("rm", "a"), ("f", "b", 1), ("f", "c", 0)], "the outer shape is removed"),
       (nest(("6", "cir", "4"), (0, 0, 0)), [("rm", "c"), ("f", "b", 3)], "the middle shape becomes grey, not black")])
    c = "three shades change in a cycle"
    P("M13", c, tri3(COL, ("sq", "cir", "3"), (0, 1, 0)), [("cyc", 1)], tri3(COL, ("cir", "4", "sq"), (3, 1, 0)), "Each shade moves one step: white to grey, grey to black, black to white. Shapes stay.",
      [(tri3(COL, ("5", "sq", "cir"), (0, 3, 3)), [("cyc", -1)], "the shades go the other way: white to black, grey to white"), (tri3(COL, ("3", "cir", "4"), (1, 0, 0)), [("inv",)], "white and black are simply exchanged"), (tri3(COL, ("sq", "star", "cir"), (1, 3, 0)), [("cyc", 1, "ab")], "the lowest shape does not change"),
       (tri3(COL, ("6", "sq", "3"), (3, 0, 1)), [("cyc", 1), ("xk", "a", "c")], "the shades are right, but two shapes change places")])
    P("M13", c, tri3(ROW, ("4", "sq", "cir"), (1, 0, 1)), [("cyc", -1)], tri3(ROW, ("3", "cir", "6"), (0, 3, 1)), "Each shade moves one step: black to grey, grey to white, white to black. Shapes stay.",
      [(tri3(ROW, ("sq", "4", "3"), (3, 0, 0)), [("cyc", 1)], "the shades go the other way: white to grey, grey to black"), (tri3(ROW, ("cir", "5", "sq"), (0, 1, 1)), [("inv",)], "white and black are simply exchanged"), (tri3(ROW, ("5", "3", "4"), (3, 1, 0)), [("cyc", -1, "bc")], "the first shape does not change"),
       (tri3(ROW, ("star", "sq", "cir"), (3, 1, 0)), [("cyc", -1), ("xk", "a", "b")], "the shades are right, but two shapes change places")])
    c = "three shapes in a line move one place"; mv = lambda d: [("layer", d), ("flayer", d)]
    P("M14", c, tri3(COL, ("cir", "sq", "3"), (1, 0, 3)), mv(1), tri3(COL, ("4", "cir", "sq"), (0, 1, 0)), "Every shape moves down one place with its colour; the lowest goes to the top.",
      [(tri3(COL, ("sq", "3", "5"), (1, 0, 0)), mv(-1), "the shapes move up"), (tri3(COL, ("3", "4", "cir"), (0, 0, 1)), [("xk", "a", "c"), ("xf", "a", "c")], "only the two end shapes change places"), (tri3(COL, ("5", "cir", "sq"), (0, 0, 1)), [("layer", 1)], "the shapes move down, but the colours stay behind"),
       (tri3(COL, ("sq", "star", "cir"), (1, 0, 0)), [("flayer", 1)], "only the colour moves down; the shapes stay")])
    P("M14", c, tri3(ROW, ("3", "cir", "4"), (0, 3, 1)), mv(-1), tri3(ROW, ("sq", "5", "cir"), (1, 0, 0)), "Every shape moves one place to the left with its colour; the first goes to the end.",
      [(tri3(ROW, ("cir", "4", "sq"), (0, 0, 1)), mv(1), "the shapes move to the right"), (tri3(ROW, ("5", "sq", "star"), (0, 1, 0)), [("xk", "a", "b"), ("xf", "a", "b")], "only the first two shapes change places"), (tri3(ROW, ("star", "sq", "cir"), (1, 0, 0)), [("layer", -1)], "the shapes move, but the colours stay behind"),
       (tri3(ROW, ("cir", "3", "5"), (0, 0, 1)), [("flayer", -1)], "only the colour moves; the shapes stay")])


def med_p2(P):
    c = "outer shape gains or loses a side and the inner one changes colour"
    P("M15", c, io("4", "cir", 1), [("n", "o", 1), ("f", "i", 0)], io("5", "sq", 1), "The outer shape gains one side (4 to 5, so 5 to 6) and the black inner shape becomes white.",
      [(io("5", "cir", 1), [("n", "o", -1), ("f", "i", 0)], "the outer shape loses a side"), (io("3", "sq", 1), [("n", "o", 1)], "the inner shape stays black"), (io("4", "star", 1), [("n", "o", 2), ("f", "i", 0)], "the outer shape gains two sides"), (io("6", "sq", 1), [("f", "i", 0)], "the outer shape does not change")])
    P("M15", c, io("7", "sq", 0), [("n", "o", -1), ("f", "i", 1)], io("4", "cir", 0), "The outer shape loses one side (7 to 6, so 4 to 3) and the white inner shape becomes black.",
      [(io("3", "cir", 0), [("n", "o", 1), ("f", "i", 1)], "the outer shape gains a side"), (io("6", "cir", 0), [("n", "o", -1)], "the inner shape stays white"), (io("5", "sq", 0), [("n", "o", -2), ("f", "i", 1)], "the outer shape loses two sides"), (io("6", "sq", 0), [("n", "o", -1), ("f", "i", 3)], "the inner shape becomes grey, not black")])
    c = "the centre is flipped but the marker stays"; b = lambda k, f, mk, mf, p: [e("a", k, 24, f), e("m", mk, 11, mf, p)]
    P("M16", c, b("flag", 1, "cir", 1, 6), [("lfy", "a")], b("ell", 0, "sq", 1, 2), "Only the centre is flipped top-bottom. The corner marker stays where it is.",
      [(b("key", 0, "cir", 1, 0), [("fy",)], "the marker is flipped too"), (b("rtri", 1, "sq", 1, 2), [("lfx", "a")], "the centre is flipped left-right"), (b("F", 0, "cir", 1, 4), [("lrot", "a", 4)], "the centre is turned 180°, not flipped"), (b("flag", 0, "sq", 1, 0), [("pfy", "m")], "only the marker moves; the centre stays")])
    P("M16", c, b("R", 0, "sq", 1, 4), [("lfx", "a")], b("key", 1, "cir", 1, 6), "Only the centre is flipped left-right. The corner marker stays where it is.",
      [(b("flag", 0, "cir", 1, 2), [("fx",)], "the marker is flipped too"), (b("ell", 1, "sq", 1, 2), [("lfy", "a")], "the centre is flipped top-bottom"), (b("rtri", 0, "cir", 1, 4), [("lrot", "a", 4)], "the centre is turned 180°, not flipped"), (b("F", 0, "cir", 1, 0), [("pfx", "m")], "only the marker moves; the centre stays")])
    c = "arrow turns and its tail strokes change in number"; a = lambda n, o: [e("a", "arrow", 38, n=n, o=o)]
    P("M17", c, a(2, 0), [R(2), ("n", "a", 1)], a(3, 2), "The arrow turns 90° clockwise and gets one more tail stroke (2 to 3, so 3 to 4).",
      [(a(3, 0), [R(-2), ("n", "a", 1)], "the arrow turns anticlockwise"), (a(2, 4), [R(2), ("n", "a", 2)], "two strokes are added"), (a(5, 0), [R(2), ("n", "a", -1)], "one stroke is removed"), (a(1, 6), [R(4), ("n", "a", 1)], "the arrow turns 180°")])
    P("M17", c, a(4, 1), [R(-3), ("n", "a", -1)], a(2, 4), "The arrow turns 135° anticlockwise and loses one tail stroke (4 to 3, so 2 to 1).",
      [(a(3, 4), [R(3), ("n", "a", -1)], "the arrow turns clockwise"), (a(4, 5), [R(-3), ("n", "a", -2)], "two strokes are removed"), (a(3, 2), [R(-3), ("n", "a", 1)], "one stroke is added"), (a(5, 6), [R(-2), ("n", "a", -1)], "the arrow turns only 90°")])
    c = "two shaded sectors move different ways"; w = lambda k, g: [e("w", "wheel", 42), e("b", "sector", 42, 1, o=k), e("g", "sector", 42, 3, o=g)]; m = lambda x, y: [("lrot", "b", x), ("lrot", "g", y)]
    P("M18", c, w(0, 5), m(2, -1), w(3, 1), "The wheel has 8 parts. The black part moves 2 places clockwise; the grey part moves 1 place anticlockwise.",
      [(w(6, 3), m(-2, 1), "both parts move the wrong way"), (w(1, 6), [("xf", "b", "g")], "black and grey are only exchanged"), (w(2, 7), m(2, 0), "the grey part does not move"), (w(4, 0), m(1, -1), "the black part moves 1 place only")])
    P("M18", c, w(6, 1), m(-3, 1), w(1, 3), "The wheel has 8 parts. The black part moves 3 places anticlockwise; the grey part moves 1 place clockwise.",
      [(w(0, 6), m(3, -1), "both parts move the wrong way"), (w(4, 6), m(-3, 0), "the grey part does not move"), (w(7, 2), m(0, 1), "the black part does not move"), (w(5, 0), m(-3, -1), "the grey part moves anticlockwise too")])
    c = "outer and inner shapes exchange with a change of colour"
    P("M19", c, io("sq", "3"), [("xk", "o", "i"), ("f", "i", 1)], io("cir", "4"), "The two shapes exchange places, and the one that goes inside becomes black.",
      [(io("6", "cir"), [("xk", "o", "i")], "exchanged, but the inner shape stays white"), (io("5", "sq"), [("f", "i", 1)], "not exchanged; the inner shape only becomes black"), (io("4", "cir"), [("xk", "o", "i"), ("f", "o", 1)], "the outer shape becomes black, not the inner one"), (io("cir", "6"), [("cpk", "i", "o"), ("f", "i", 1)], "the outer shape is repeated inside; the inner one is lost")])
    P("M19", c, io("cir", "star", 1), [("xk", "o", "i"), ("f", "i", 3)], io("5", "cir", 1), "The two shapes exchange places, and the inner colour changes from black to grey.",
      [(io("sq", "cir", 1), [("xk", "o", "i")], "exchanged, but the inner shape stays black"), (io("6", "sq", 1), [("f", "i", 3)], "not exchanged; the inner shape only becomes grey"), (io("4", "sq", 1), [("xk", "o", "i"), ("f", "i", 0)], "the inner shape becomes white, not grey"), (io("sq", "5", 1), [("cpk", "o", "i"), ("f", "i", 3)], "the inner shape is repeated outside; the outer one is lost")])
    c = "a copy of the shape is added"; g = lambda k, s=42: [e("o", k, s)]
    P("M20", c, g("6"), [("add", "i", "o", 15, 1)], g("sq"), "A small black copy of the same shape appears in the centre.",
      [(g("4"), [("add", "i", "o", 15, 0)], "the small copy is white"), (g("cir"), [("add", "i", "o", 15, 1, "sq")], "a small square appears, not a copy of the circle"), (g("5"), [("add", "i", "o", 15, 0), ("f", "o", 1)], "the outer shape becomes black and the copy is white"), (g("3"), [("add", "i", "o", 15, 1), ("lrot", "i", 4)], "the small triangle is upside down")])
    P("M20", c, g("3", 19), [("add", "i", "o", 45, 0), ("f", "o", 3)], g("5", 19), "A large copy of the same shape is drawn outside, and the first shape becomes grey.",
      [(g("sq", 19), [("add", "i", "o", 45, 0)], "the inner shape stays white"), (g("cir", 19), [("add", "i", "o", 45, 0, "sq"), ("f", "o", 3)], "a square is drawn outside, not a copy of the circle"), (g("4", 19), [("add", "i", "o", 45, 0), ("f", "o", 1)], "the inner shape becomes black, not grey"),
       (g("6", 19), [("f", "o", 3)], "the shape becomes grey, but no copy is drawn")])


def diff(N, P):
    c = "three parts, three changes"; t = lambda fr, k, f, mk, p, o=0: [e("o", fr, 24), e("a", k, 13, f, o=o), e("m", mk, 9, 1, p)]
    N("D1", c, t("5", "arrow", 0, "cir", 0), t("4", "pin", 0, "sq", 3, 2), [("n", "o", 1), ("lrot", "a", 3), ("mv", "m", -3)], "Frame: one side more (5 to 6, so 4 to 5). Centre: 135° clockwise. Marker: 3 places anticlockwise.",
      [([("lrot", "a", 3), ("mv", "m", -3)], "the frame did not gain a side"), ([("n", "o", 1), ("lrot", "a", -3), ("mv", "m", -3)], "the centre was turned anticlockwise"), ([("n", "o", 1), ("lrot", "a", 3), ("mv", "m", 3)], "the marker moved clockwise"), ([("n", "o", 1), ("lrot", "a", 2), ("mv", "m", -3)], "the centre was turned only 90°")])
    N("D1", c, t("7", "pin", 0, "sq", 2, 1), t("5", "arrow", 0, "3", 5, 6), [("n", "o", -1), ("lrot", "a", -2), ("mv", "m", 3)], "Frame: one side less (7 to 6, so 5 to 4). Centre: 90° anticlockwise. Marker: 3 places clockwise.",
      [([("lrot", "a", -2), ("mv", "m", 3)], "the frame did not lose a side"), ([("n", "o", -1), ("lrot", "a", 2), ("mv", "m", 3)], "the centre was turned clockwise"), ([("n", "o", -1), ("lrot", "a", -2), ("mv", "m", 2)], "the marker moved 2 places only"), ([("n", "o", -1), ("mv", "m", 3)], "the centre was not turned")])
    c = "two parts turn opposite ways and exchange colours"; u = lambda k, l, fk, fl, a, b: [e("a", k, 18, fk, x=26, y=50, o=a), e("b", l, 18, fl, x=74, y=50, o=b)]
    N("D2", c, u("flag", "flag", 1, 0, 0, 0), u("ell", "ell", 1, 0, 2, 4), [("lrot", "a", 2), ("lrot", "b", -2), ("xf", "a", "b")], "Left part: 90° clockwise. Right part: 90° anticlockwise. Then black and white are exchanged.",
      [([("lrot", "a", 2), ("lrot", "b", -2)], "the colours were not exchanged"), ([("lrot", "a", 2), ("lrot", "b", 2), ("xf", "a", "b")], "both parts were turned clockwise"), ([("lrot", "a", -2), ("lrot", "b", 2), ("xf", "a", "b")], "each part was turned the wrong way"), ([("lrot", "b", -2), ("xf", "a", "b")], "the left part was not turned")])
    N("D2", c, u("key", "key", 1, 0, 4, 0), u("rtri", "rtri", 1, 0, 0, 2), [("lrot", "a", -1), ("lrot", "b", 3), ("xf", "a", "b")], "Left part: 45° anticlockwise. Right part: 135° clockwise. Then black and white are exchanged.",
      [([("lrot", "a", -1), ("lrot", "b", 3)], "the colours were not exchanged"), ([("lrot", "a", 1), ("lrot", "b", 3), ("xf", "a", "b")], "the left part was turned clockwise"), ([("lrot", "a", 3), ("lrot", "b", -1), ("xf", "a", "b")], "the two turns were given to the wrong parts"), ([("lrot", "a", -1), ("lrot", "b", 2), ("xf", "a", "b")], "the right part was turned only 90°")])
    c = "turn or flip, exchange of colours and one part removed"; v = lambda k, f, mk, p, r, q_: [e("a", k, 23, f), e("m", mk, 11, 1-f, p), e("r", r, 8, 1, q_)]
    P("D3", c, v("ell", 1, "sq", 0, "plus", 4), [("rm", "r"), R(-2), ("inv",)], v("flag", 1, "cir", 2, "plus", 6), "The plus sign is removed, the rest turns 90° anticlockwise, and black and white are exchanged.",
      [(v("key", 1, "sq", 2, "plus", 0), [("rm", "r"), R(2), ("inv",)], "the rest is turned clockwise"), (v("rtri", 1, "cir", 0, "plus", 2), [("rm", "r"), R(-2)], "the colours are not exchanged"), (v("ell", 1, "cir", 6, "plus", 2), [("rm", "r"), ("fy",), ("inv",)], "the rest is flipped top-bottom, not turned"),
       (v("flag", 1, "sq", 4, "plus", 0), [("rm", "m"), R(-2), ("f", "a", 0)], "the marker is removed and the plus sign stays")])
    P("D3", c, v("flag", 0, "cir", 4, "cross", 0), [("rm", "r"), ("fx",), ("inv",)], v("rtri", 0, "sq", 2, "cross", 4), "The cross is removed, the rest is flipped left-right, and black and white are exchanged.",
      [(v("ell", 0, "cir", 2, "cross", 6), [("rm", "r"), ("fy",), ("inv",)], "the rest is flipped top-bottom"), (v("key", 0, "sq", 0, "cross", 2), [("rm", "r"), R(4), ("inv",)], "the rest is turned 180°, not flipped"), (v("flag", 0, "sq", 6, "cross", 2), [("rm", "r"), ("fx",)], "the colours are not exchanged"),
       (v("ell", 0, "sq", 4, "cross", 0), [("rm", "r"), ("lfx", "a"), ("inv",)], "the marker is not flipped with the rest")])
    c = "shapes change layer but shading belongs to the layer"; F = (0, 3, 1)
    P("D4", c, nest(("sq", "cir", "3"), F), [("layer", -1)], nest(("cir", "5", "sq"), F), "Shapes move one layer outwards and the outermost goes to the centre. The shading stays with the layer: outer white, middle grey, inner black.",
      [(nest(("6", "sq", "cir"), F), [("layer", 1)], "the shapes move inwards"), (nest(("cir", "4", "3"), F), [("layer", -1), ("flayer", -1)], "the shading travels with the shapes"), (nest(("5", "cir", "4"), F), [("xk", "a", "c")], "only the outermost and innermost shapes are exchanged"), (nest(("sq", "6", "cir"), F), [("layer", -1), ("xf", "b", "c")], "the shapes are right, but grey and black are exchanged")])
    G = (3, 0, 1)
    P("D4", c, nest(("cir", "6", "sq"), G), [("layer", 1)], nest(("sq", "cir", "4"), G), "Shapes move one layer inwards and the innermost comes outside. The shading stays with the layer: outer grey, middle white, inner black.",
      [(nest(("5", "sq", "cir"), G), [("layer", -1)], "the shapes move outwards"), (nest(("sq", "5", "cir"), G), [("layer", 1), ("flayer", 1)], "the shading travels with the shapes"), (nest(("cir", "4", "3"), G), [("xk", "b", "c")], "the outer shape stays; only the two inner ones are exchanged"), (nest(("6", "cir", "5"), G), [("layer", 1), ("xf", "a", "b")], "the shapes are right, but grey and white are exchanged")])
    c = "centre and marker are flipped in different ways"; b = lambda k, f, mk, mf, p: [e("a", k, 24, f), e("m", mk, 11, mf, p)]
    P("D5", c, b("flag", 1, "cir", 1, 0), [("lfy", "a"), ("pfx", "m")], b("ell", 0, "sq", 1, 4), "The centre is flipped top-bottom, but the marker goes to the left-right opposite corner.",
      [(b("key", 0, "cir", 1, 0), [("fx",)], "centre and marker are both flipped left-right"), (b("rtri", 1, "sq", 1, 0), [("fy",)], "centre and marker are both flipped top-bottom"), (b("F", 0, "cir", 1, 2), [R(4)], "everything makes a half turn"), (b("flag", 0, "sq", 1, 6), [("pfx", "m")], "the marker is right, but the centre does not change")])
    P("D5", c, b("key", 1, "sq", 1, 2), [("lfx", "a"), ("pfy", "m")], b("R", 0, "cir", 1, 6), "The centre is flipped left-right, but the marker goes to the top-bottom opposite corner.",
      [(b("ell", 1, "cir", 1, 2), [("fy",)], "centre and marker are both flipped top-bottom"), (b("flag", 1, "cir", 1, 2), [("fx",)], "centre and marker are both flipped left-right"), (b("rtri", 0, "sq", 1, 0), [R(4)], "everything makes a half turn"), (b("ell", 0, "sq", 1, 4), [("lrot", "a", 4), ("pfy", "m")], "the centre makes a half turn instead of a flip")])


def to_draw(fig):
    """orientation (flip, then turn) -> drawing attributes of figkit"""
    out = []
    for d in fig:
        g = {k: v for k, v in d.items() if k != "o" and v is not None}; f, r = d["o"]; g.update(fx=f, r=-r % 8 if f else r)
        if d["k"] == "sector": g["w"] = 0
        out.append(g)
    return out


# signatures of the paper's own analogy questions (elements + changes) for the similarity gate
PYQ_SIG = {1: {"k:double frame", "k:cross", "k:mark", "k:cir", "style:dotted", "part removed", "place:other region"}, 2: {"k:own shapes", "whole:turn 180", "fill:exchange"}, 7: {"k:own shapes", "part removed", "size:changed"},
           19: {"k:arm", "k:flag", "k:semi", "part:turn 45", "place:other side"}, 21: {"k:own shapes", "part removed", "whole:turn 90"}}
