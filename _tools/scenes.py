"""Scenes and named mistakes for mirror-image and water-image questions. A scene = element list + a name for every element.
picture(figs) draws figures off-screen so that two figures are compared by what is seen, not by how they are stored."""
import io, random
import numpy as np, pymupdf
from PIL import Image, ImageFilter
from reportlab.pdfgen import canvas
import pdfkit   # registers the fonts
from figkit import draw_figure
from gen_analogy import e, apply, to_draw
DIRN = ["up", "up-right", "right", "down-right", "down", "down-left", "left", "up-left"]


def picture(figs, px=240):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(62, 62))
    for f in figs: draw_figure(c, f, 0, 0, 62); c.showPage()
    c.save(); out = []
    for p in pymupdf.open(stream=b.getvalue(), filetype="pdf"):
        m = p.get_pixmap(dpi=200, clip=pymupdf.Rect(1, 1, 61, 61)); out.append(np.array(Image.frombytes("RGB", (m.width, m.height), m.samples).convert("L").resize((px, px), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)), float))
    return out
def diff(a, b): return float(np.abs(a-b).mean())


def prim(id, d, f=0, x=50, y=50, o=0): return dict(id=id, k="prim", d=d, s=50, f=f, x=x, y=y, o=(0, o), n=0)   # free drawing, coordinates from the centre (x, y)
def seg(id, x1, y1, x2, y2, w=3): cx, cy = (x1+x2)/2, (y1+y2)/2; return prim(id, [("l", x1-cx, y1-cy, x2-cx, y2-cy, w)], x=cx, y=cy)
def cellsq(id, r, c, n, f, S=84): z = S/n; h = z/2; return prim(id, [("p", [(-h, -h), (h, -h), (h, h), (-h, h)], f)], x=8+z*(c+.5), y=92-z*(r+.5))
def frame(n, S=84, id="frame"): z = S/n; h = S/2; return prim(id, [("l", -h+z*i, -h, -h+z*i, h, 2) for i in range(n+1)]+[("l", -h, -h+z*i, h, -h+z*i, 2) for i in range(n+1)])


# ------------ scenes: each returns (elements, {id: name}); g = random source, w = 1 for water images --------------
NM = {"cir": "circle", "sq": "square", "tri": "triangle", "dia": "diamond", "3": "triangle", "4": "diamond", "5": "pentagon", "6": "hexagon", "star": "star", "semi": "semicircle", "flag": "flag", "arrow": "arrow", "key": "key", "pin": "pin", "ell": "L-shape", "rtri": "right triangle", "cup": "open box", "plus": "plus sign", "cross": "cross"}
COL = {0: "white", 1: "black", 3: "grey"}


def arrow_dot(g, w):
    p = g.choice([0, 2, 4, 6]); return [e("a", "arrow", 26, o=g.choice([1, 3, 5, 7])), e("m", g.choice(["cir", "sq", "star"]), 11, 1, p)], {"a": "arrow"}
def two_corners(g, w):
    k = g.sample(["flag", "key", "rtri", "ell"], 2); p = g.sample([(27, 70), (73, 70), (27, 28), (73, 28)], 2); return [e("a", k[0], 21, g.randint(0, 1), x=p[0][0], y=p[0][1], o=g.randrange(4)*2), e("b", k[1], 21, g.randint(0, 1), x=p[1][0], y=p[1][1], o=g.randrange(4)*2)], {}
def one_flag(g, w): return [e("a", g.choice(["flag", "key"]), 30, 1, o=g.randrange(8)), e("m", "cir", 9, 0, g.randrange(8))], {}
def diag_grid(g, w):
    L = [frame(2)]; N = {}
    for i, (r, c) in enumerate(g.sample([(0, 0), (0, 1), (1, 0), (1, 1)], 3)):
        x0, y0 = 8+42*c, 92-42*(r+1); up = g.randint(0, 1); L.append(seg("pqr"[i], x0, y0 if up else y0+42, x0+42, y0+42 if up else y0)); N["pqr"[i]] = f"slanted line in the {['upper', 'lower'][r]} {['left', 'right'][c]} cell"
    return L, N
def shade_grid(g, w, n=3, k=4):
    S = g.sample([(r, c) for r in range(n) for c in range(n)], k); L = [cellsq(f"c{i}", r, c, n, 1) for i, (r, c) in enumerate(S)]+[frame(n)]; return L, {f"c{i}": f"black cell in row {r+1}, column {c+1}" for i, (r, c) in enumerate(S)}
def shade_grid4(g, w): return shade_grid(g, w, 4, 6)
def wheel(g, w):
    S = g.sample(range(8), 3); return [e("w", "wheel", 43)]+[e("pqr"[i], "sector", 43, (1, 1, 3)[i], o=s) for i, s in enumerate(S)], {"p": "first black part", "q": "second black part", "r": "grey part"}
def letters(g, w, n=3, pool=None):
    pool = pool or ("FGJLPRZNSE4" if not w else "AFGJLPRVYMT"); pool = pool.replace("4", ""); S = g.sample(pool, n); z = {2: 24, 3: 17, 4: 13, 5: 11.5}[n]; st = 92/n
    return [e(f"l{i}", c, z, 1, x=50+(i-(n-1)/2)*st, y=50) for i, c in enumerate(S)], {f"l{i}": f"letter {c}" for i, c in enumerate(S)}
def letters2(g, w): return letters(g, w, 2)
def letters4(g, w): return letters(g, w, 4, "BCDEFGJKLNPQRSZ" if not w else "AFGJLMPQRTUVWY")
def letters5(g, w): return letters(g, w, 5, "BCDEFGKLNPQRSZ" if not w else "AFGLMPQRTUVWY")
def digits(g, w):
    S = g.sample("2345679", 4); return [dict(e(f"l{i}", "X", 14, 1, x=50+(i-1.5)*23, y=50), ch=c) for i, c in enumerate(S)], {f"l{i}": f"digit {c}" for i, c in enumerate(S)}
def lettdig(g, w):
    S = g.sample("FGJLPR", 2)+g.sample("234579", 2); g.shuffle(S); return [dict(e(f"l{i}", "X", 14, 1, x=50+(i-1.5)*23, y=50), ch=c) for i, c in enumerate(S)], {f"l{i}": f"{'digit' if c.isdigit() else 'letter'} {c}" for i, c in enumerate(S)}
def clock(g, w):
    h, m = g.randrange(1, 12), g.choice([5, 10, 15, 20, 25, 35, 40, 45, 50, 55])
    tick = prim("t", [("c", 0, 0, 43, 0)]+[("l", *pol(38 if i % 3 else 34, 30*i), *pol(43, 30*i), 2.4 if i % 3 else 4.5) for i in range(12)])
    return [tick, prim("h", [("l", 0, 0, *pol(19, 30*h+m/2), 5.5)]), prim("n", [("l", 0, 0, *pol(31, 6*m), 3)]), prim("z", [("c", 0, 0, 3, 1)])], {"h": "hour hand", "n": "minute hand", "_time": (h, m)}
def pol(R, a): import math; a = math.radians(a); return R*math.sin(a), R*math.cos(a)
def arcs(g, w):
    a = g.randrange(8)*45; x, y = pol(28, g.choice([45, 135, 225, 315])); return [prim("a", [("a", 0, 0, 42, a, 215, 0, 1)]), e("f", "flag", 13, 0, o=g.randrange(4)*2), e("m", "sq", 7, 1, x=50+x, y=50+y)], {"a": "long curved arrow", "f": "flag", "m": "black square"}
def arc_dots(g, w):
    a = g.randrange(8)*45; return [prim("a", [("a", 0, 0, 40, a, 130, 0, 1)]), prim("b", [("a", 0, 0, 40, a+180, 80, 0, 1)]), e("m", "cir", 9, 1, x=50+g.choice([-14, 14]), y=50+g.choice([-14, 14]))], {"a": "long arc", "b": "short arc", "m": "black dot"}
def cross_arrows(g, w):
    dd = g.choice([1, -1]); u, v = g.choice([(0, 1), (1, 0)]), g.choice([(0, 1), (1, 0)]); return [prim("a", [("ar", -24, -24*dd, 24, 24*dd, *u)], x=40, y=50+10*dd), prim("b", [("ar", -24, -24*dd, 24, 24*dd, *v)], x=60, y=50-10*dd), e("d", "semi", 11, 1, x=80, y=50+30*dd, o=g.randrange(4)*2), e("x", "ell", 11, 0, x=18, y=50-32*dd, o=g.randrange(4)*2)], {"a": "left slanted arrow", "b": "right slanted arrow", "d": "black semicircle", "x": "L-shape"}
def nested(g, w):
    k = g.sample(["5", "3", "semi", "cup"], 1)[0]; return [e("o", k, 43, 0, o=g.choice([1, 2, 3, 5, 6, 7])), e("i", "rtri", 15, 1, o=g.randrange(4)*2), e("m", "sq", 7, 0, g.choice([0, 2, 4, 6]))], {"o": f"outer {NM[k]}", "i": "black right triangle", "m": "small square"}
def semis(g, w): return [e("pqr"[i], "semi", 15, g.randint(0, 1), x=(24, 50, 76)[i], y=(74, 50, 26)[i], o=g.randrange(8)) for i in range(3)], {"p": "upper semicircle", "q": "middle semicircle", "r": "lower semicircle"}
def comb(g, w):
    n = 5; L = [g.choice([10, 18, 26]) for _ in range(n)]
    if len(set(L)) < 3: L[0], L[2], L[3] = 10, 26, 18
    return [prim("c", [("l", -38, -14, 38, -14, 4)]+[("l", -34+17*i, -14, -34+17*i, -14+h, 4) for i, h in enumerate(L)]), prim("e", [("c", 0, 0, 6, 1)], x=88 if g.random() < .5 else 12, y=36), e("a", "arrow", 13, x=g.choice([28, 72]), y=18, o=g.choice([2, 6]))], {"c": "comb", "e": "black dot at the end of the rod", "a": "arrow"}
def zigzag(g, w):
    y = [g.choice([-26, -10, 8, 24]) for _ in range(6)]
    for i in range(1, 6):
        if y[i] == y[i-1]: y[i] = -y[i-1]+2
    p = [(-40+16*i, v) for i, v in enumerate(y)]; return [prim("z", [("l", *p[i], *p[i+1], 3.2) for i in range(5)]), prim("d", [("c", 0, 0, 6, 1)], x=50+p[0][0], y=50+p[0][1]), prim("s", [("p", [(-6, -6), (6, -6), (6, 6), (-6, 6)], 0)], x=50+p[5][0], y=50+p[5][1])], {"z": "zigzag line", "d": "black dot", "s": "white square"}
def stairs(g, w):
    p = [(-40, -30), (-20, -30), (-20, -8), (2, -8), (2, 12), (24, 12), (24, 34), (40, 34)]; return [prim("s", [("l", *p[i], *p[i+1], 3.2) for i in range(7)]), e("a", "flag", 14, 1, x=g.choice([24, 36]), y=70, o=g.choice([0, 1, 7])), e("b", "cir", 9, g.randint(0, 1), x=80, y=26)], {"s": "staircase", "a": "flag", "b": "circle"}
def hatched(g, w):
    a, b = g.sample(["h", "v"], 2); sx, sy = g.choice([1, -1]), g.choice([1, -1])
    return [prim("p", [("hp", [(-17, -17), (17, -17), (17, 17), (-17, 17)], a)], x=50-23*sx, y=50+22*sy), prim("q", [("hp", [(-19, -17), (19, -17), (g.choice([-19, 19]), 19)], b)], x=50+23*sx, y=50-22*sy), e("a", "arrow", 16, x=50+24*sx, y=50+24*sy, o=g.choice([1, 3, 5, 7])), e("c", "cir", 8, 1, x=50-26*sx, y=50-28*sy)], {"p": "hatched square", "q": "hatched triangle", "a": "arrow", "c": "black dot"}
def machine(g, w):
    y = g.choice([-14, 14]); s = g.choice([1, -1]); return [prim("b", [("p", [(-15, -30), (15, -30), (15, 30), (-15, 30)], 0)], x=50+8*s), prim("s", [("l", -12, 0, 12, 0, 3.4), ("l", -12, -9, -12, 9, 3.4)] if s > 0 else [("l", -12, 0, 12, 0, 3.4), ("l", 12, -9, 12, 9, 3.4)], x=50-19*s, y=50+y), e("i", "cup", 10, 0, x=50+8*s, y=50-y, o=g.choice([0, 2, 4, 6])), e("k", "5", 8, 1, x=50+8*s, y=50+y, o=g.choice([0, 4])), e("d", g.choice(["sq", "cir"]), 7, 1, x=50+35*s, y=50+g.choice([-1, 1])*20)], {"b": "tall box", "s": "T-shaped arm", "i": "open box inside", "k": "black pentagon"}
def petals(g, w): n = g.choice([3, 4, 5, 6]); r = g.randrange(1, 8); return [e("p", "petals", 44, o=r, n=n), e("c", "flag", 10, 1, o=g.randrange(4)*2)], {"p": "row of black petals", "c": "small flag"}
def octopen(g, w): return [e("o", "open", 42, n=g.choice([3, 4, 5]), o=g.randrange(8)), e("i", "cup", 15, o=g.randrange(4)*2), e("d", "cir", 6, 1, x=50+g.choice([-1, 1])*27, y=50)], {"o": "open outer line", "i": "open box", "d": "black dot"}
def dots9(g, w):
    S = g.sample([(i, j) for i in range(3) for j in range(3)], 5); B = g.sample(range(5), 2); return [e(f"d{n}", "cir", 11, int(n in B), x=22+28*j, y=78-28*i) for n, (i, j) in enumerate(S)], {f"d{n}": f"{'black' if n in B else 'white'} dot in row {i+1}" for n, (i, j) in enumerate(S)}
def bent(g, w):
    a, b = g.choice([1, -1]), g.choice([1, -1]); return [prim("a", [("l", -20, 20*a, -20, -16*a, 3.4), ("ar", -20, -16*a, 24, -16*a, 0, 1)], x=48, y=66 if a > 0 else 70), prim("b", [("l", 20, 10, -6, 10, 3.4), ("ar", -6, 10, -6, -16, 0, 1)], x=50, y=26), e("m", g.choice(["sq", "star", "cir"]), 9, g.randint(0, 1), x=84, y=50+20*b)], {"a": "upper bent arrow", "b": "lower bent arrow"}
def rungs(g, w): return [dict(e("a", "cir", 34, o=g.choice([1, 2, 3, 5, 6, 7])), k="rungs", ch=g.choice(["1321", "3121", "2313", "1232", "3112"])), e("m", "sq", 9, 1, g.choice([0, 2, 4, 6]))], {"a": "rod with cross-bars", "m": "black square"}
def house(g, w):
    c, d = g.choice([-1, 1]), g.choice([-1, 1]); return [prim("h", [("p", [(-28, -30), (28, -30), (28, 6), (0, 32), (-28, 6)], 0)]), prim("k", [("p", [(-5, -9), (5, -9), (5, 9), (-5, 9)], 1)], x=50+18*c, y=76), prim("d", [("p", [(-6, -11), (6, -11), (6, 11), (-6, 11)], 3)], x=50+14*d, y=31), prim("f", [("l", -9, -9, 9, 9, 3), ("l", -9, -9, -9, 9, 3)], x=50-12*d, y=44), e("s", "cir", 8, 0, x=50-c*38, y=86)], {"h": "house", "k": "black chimney", "d": "grey door", "f": "small sign", "s": "circle above the house"}
def spiral(g, w): p = [(-36, 36), (36, 36), (36, -36), (-28, -36), (-28, 20), (20, 20), (20, -20), (-8, -20)]; r = g.randrange(4)*2; return [prim("s", [("l", *p[i], *p[i+1], 3.2) for i in range(7)], o=r), e("a", "arrow", 11, x=52, y=50, o=g.randrange(4)*2)], {"s": "spiral", "a": "arrow"}
def corners4(g, w):
    K = g.sample(["flag", "rtri", "ell", "key", "semi"], 4); P = [(26, 74), (74, 74), (74, 26), (26, 26)]; return [e("pqrs"[i], k, 18, int(g.random() < .5), x=P[i][0], y=P[i][1], o=g.randrange(4)*2) for i, k in enumerate(K)], {}
def flags3(g, w): return [e("pqr"[i], "flag", 14, (1, 0, 3)[i], x=(22, 50, 78)[i], y=50+g.choice([-18, 0, 18]), o=g.randrange(8)) for i in range(3)], {"p": "black flag", "q": "white flag", "r": "grey flag"}
def wordarrow(g, w): S = g.sample("FGJLPR", 2); return [e("l0", S[0], 18, 1, x=28, y=70), e("l1", S[1], 18, 1, x=72, y=70), e("a", "arrow", 22, x=38, y=26, o=g.choice([2, 6])), e("m", "sq", 9, g.randint(0, 1), x=82, y=26)], {"l0": f"letter {S[0]}", "l1": f"letter {S[1]}", "a": "arrow", "m": "square"}
def rod_ends(g, w): k = g.sample(["3", "sq", "cir", "star"], 2); o = g.choice([1, 2, 3, 5, 6, 7]); x, y = pol(30, 45*o); return [prim("r", [("l", -x, -y, x, y, 3.4)]), e("p", k[0], 12, 1, x=50+x, y=50+y), e("q", k[1], 12, 0, x=50-x, y=50-y), e("f", "flag", 13, 1, x=50+(22 if abs(x) < 15 else 0)*g.choice([1, -1]), y=50+(24 if abs(x) >= 15 else 0)*g.choice([1, -1]), o=g.randrange(4)*2)], {"r": "rod", "p": f"black {NM[k[0]]}", "q": f"white {NM[k[1]]}", "f": "flag"}
def strip(g, w): B = g.sample(range(5), 2); return [prim("b", [("p", [(-42, -15), (42, -15), (42, 15), (-42, 15)], 0)]+[("l", -42+16.8*i, -15, -42+16.8*i, 15, 2) for i in range(1, 5)], y=66)]+[prim(f"c{i}", [("p", [(-8.4, -15), (8.4, -15), (8.4, 15), (-8.4, 15)], 1)], x=50-42+16.8*(b+.5), y=66) for i, b in enumerate(B)]+[e("a", "arrow", 17, x=g.choice([32, 68]), y=25, o=g.choice([1, 2, 3, 5, 6, 7]))], {"b": "strip", "c0": "black part of the strip", "c1": "other black part of the strip", "a": "arrow"}
def tri_lines(g, w): a = g.choice([1, -1]); return [prim("t", [("l", -36*a, -32, 36*a, -32, 3), ("l", 36*a, -32, 36*a, 34, 3), ("l", 36*a, 34, -36*a, -32, 3)]), prim("u", [("l", 10*a, -32, 10*a, 10, 3)]), e("d", "cir", 7, 1, x=50+22*a, y=34), e("s", "flag", 13, 0, x=50-20*a, y=70, o=g.randrange(4)*2)], {"t": "large triangle", "u": "upright line in the triangle", "d": "black dot", "s": "flag"}
def hands2(g, w): a, b = g.sample(range(8), 2); return [e("o", "ring", 43), e("h", "hand", 38, o=a), e("c", "handc", 30, o=b), e("m", "sq", 7, 1, x=50+pol(30, 45*a+g.choice([67.5, -67.5]))[0], y=50+pol(30, 45*a+67.5)[1])], {"o": "ring", "h": "arrow hand", "c": "ring-ended hand", "m": "black square"}


# ------------ named mistakes ------------
def where(d):
    x, y = d["x"], d["y"]; v = "top" if y > 56 else "bottom" if y < 44 else ""; h = "left" if x < 44 else "right" if x > 56 else ""
    return f"{v} {h}".strip() or "middle"
def name(d, N): return N.get(d["id"]) or f"{COL.get(d['f'], '')+' ' if d['k'] in ('flag', 'rtri', 'ell', 'semi', 'cir', 'sq', 'star', 'poly', 'key') else ''}{NM.get(d['k'] if d['k'] != 'poly' else str(d['n']), 'shape')}"
def mistakes(F, N, w):
    ax, lf, pf, ot, lot, pot = ("fy", "lfy", "pfy", "fx", "lfx", "pfx") if w else ("fx", "lfx", "pfx", "fy", "lfy", "pfy")
    side = ("top and bottom", "left and right") if w else ("left and right", "top and bottom"); R = apply(F, [(ax,)]); out = []
    G = [([("rot", 4)], "the figure was turned by 180°, not reflected"), ([(ot,)], f"this is the {'mirror' if w else 'water'} image: {side[1]} were exchanged instead of {side[0]}"), ([], "this is the figure itself; nothing was reflected"), ([("rot", 2)], "the figure was turned by 90°, not reflected")]
    out += [("g", apply(F, r), t) for r, t in G]; ids = [d["id"] for d in F if d["id"] in N or d["k"] not in ("ring", "wheel")]
    if len(ids) > 1:
        out.append(("g", apply(R, [(lf, i) for i in ids]), "every part is in the right place, but no part itself was reversed")); out.append(("g", apply(R, [(pf, i) for i in ids]), f"every part was reversed, but the parts kept their old places"))
    for d in F:
        i, n = d["id"], name(d, N)
        if i not in ids: continue
        if d["k"] == "sector":
            out += [("l", apply(R, [(lf, i)]), f"the {n} stayed in its old place"), ("l", apply(R, [(lot, i)]), f"the {n} is on the correct {'side' if not w else 'level'} but {'at the wrong height' if not w else 'on the wrong side'}" if 0 else f"the {n} is in the place opposite to the correct one")]; continue
        out += [("l", apply(R, [(lf, i)]), f"the {n} is in the right place but was not turned upside down" if w else f"the {n} is in the right place but was not reversed"), ("l", apply(R, [(pf, i)]), f"the {n} stayed {'at its old height' if w else 'on its old side'}"),
                ("l", apply(R, [(pot, i)]), f"the {n} is {'on the wrong side (left and right must stay)' if w else 'at the wrong height (top and bottom must stay)'}"), ("l", apply(R, [(lot, i)]), f"the {n} points the wrong way: it was turned by 180° instead of reflected")]
        if d["f"] in (0, 1) and d["k"] not in ("arrow", "letter", "hand", "handc", "ring", "wheel", "prim", "rungs", "cup", "open", "cross", "petals"): out.append(("l", apply(R, [("f", i, 1-d["f"])]), f"the shading of the {n} was changed"))
    L = [d for d in F if d["k"] == "letter"]
    for a, b in zip(L, L[1:]): out.append(("l", apply(R, [("xp", a["id"], b["id"])]), f"the {name(a, N)} and the {name(b, N)} have exchanged places"))
    return R, out


def overlap(F):   # how much the parts cover one another
    P = [255-x for x in picture([to_draw([d]) for d in F]+[to_draw(F)])]; return sum(float((p > 60).sum()) for p in P[:-1])-float((P[-1] > 60).sum())


def make(g, scene, w, none, diff_code):
    """One question: figure X, right image, named wrong figures that can be told apart on paper."""
    for _ in range(400):
        F, N = scene(g, w); R, M = mistakes(F, N, w); P = picture([to_draw(R)]+[to_draw(f) for _, f, _ in M]+[to_draw(F)]); need = 4 if none else 3
        if diff(P[0], P[-1]) < 1.6: continue
        base = overlap(R)
        idx = list(range(len(M))); g.shuffle(idx); maxg = {"E": 3, "M": 2, "D": 1}[diff_code]; idx.sort(key=lambda i: (M[i][0] == "g") != (diff_code == "E")); pick = []; ng = 0
        order = idx if diff_code == "E" else [i for i in idx if M[i][0] == "g"][:maxg]+[i for i in idx if M[i][0] == "l"]+[i for i in idx if M[i][0] == "g"][maxg:]
        for i in order:
            if diff(P[i+1], P[0]) > 1.6 and all(diff(P[i+1], P[j+1]) > 1.6 for j in pick) and (M[i][0] == "g" and "kept" not in M[i][2] and "itself" not in M[i][2] or overlap(M[i][1]) <= base+150): pick.append(i)
            if len(pick) == need: break
        if len(pick) < need: continue
        return F, N, R, [(to_draw(M[i][1]), M[i][2]) for i in pick]
    raise SystemExit(f"no clear draw for {scene.__name__}")


def method(F, N, w):
    s = "Top and bottom exchange; left and right stay." if w else "Left and right exchange; heights stay."
    if "_time" in N:
        h, m = N["_time"]
        if w: return s+f" The hour hand keeps its left or right side but goes from the upper to the lower half, or the other way; the same holds for the minute hand. Original time {h}:{m:02d}."
        t = 720-(h*60+m); t = t if t >= 60 else t+720; return s+f" Original time {h}:{m:02d}; mirror time = 11:60 − {h}:{m:02d} = {t//60}:{t % 60:02d}."
    R = apply(F, [("fy" if w else "fx",)]); bits = []
    for a, b in zip(F, R):
        if a["id"] not in N and a["k"] in ("ring", "wheel"): continue
        n = name(a, N); t = []
        if a["k"] == "sector": a, b = ({**z, "x": 50+pol(30, 22.5+45*(z["o"][1]-z["o"][0]))[0], "y": 50+pol(30, 22.5+45*(z["o"][1]-z["o"][0]))[1]} for z in (a, b))
        if where(a) != where(b): t.append(f"goes from the {where(a)} to the {where(b)}")
        if a["k"] in ("arrow", "hand", "handc", "pin") and a["o"][1] != b["o"][1]: t.append(f"points {DIRN[b['o'][1]]} instead of {DIRN[a['o'][1]]}")
        if t and len(bits) < 3: bits.append(f"the {n} {' and '.join(t)}")
    return s+(" "+"T"+"; ".join(bits)[1:]+"." if bits else " Check one slanted line or one uneven part first.")


def sig(F, N): return {"k:"+d["k"] for d in F} | {"n:"+str(min(len(F), 5))} | {"w:"+v.split()[-1] for v in N.values() if isinstance(v, str)}
