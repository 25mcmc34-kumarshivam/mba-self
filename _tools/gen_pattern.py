"""Topic 05 Pattern Completion: a 2 x 2 square with one blank quarter. 15 tile styles x 10 laws, 30 rules x 2.
A tile = list of parts (name, fill or None, shapes); shapes are polylines l, polygons p and circles c on a 0-100 box, so every turn and flip is exact."""
import random, math
from scenes import picture, diff
NAME = "Pattern Completion"; SHORT = "pattern"; KIND = "N"; SIZES = (28, 14); SHOWZ = 14; OGAP = 4
PATTERN = "MAH-CET format, as in Q4, Q15 and Q24 of the paper: a square pattern (X) with one blank quarter, four small figures (a) to (d) and 'None of these'. Choices are printed in the paper's own order: (A) b, (B) c, (C) a, (D) d, (E) None of these."
FORMATS = "Mirror across the upright or level line, quarter turns and half turns round the centre, repeated squares, and black/white exchange."
DIRS = {"N": "Select the figure from (a) to (d) that completes the pattern in figure (X) when it is put in place of the question mark, without being turned. If none of them does, choose 'None of these'."}
SEC = {"easy": "One simple rule for the whole square.", "medium": "CET level: find the rule from the three given quarters, then check the details.", "difficult": "Two rules together, or options that differ in one small part."}
COL = {0: "white ", 1: "black ", 3: "grey ", None: ""}
OP = {"I": lambda x, y: (x, y), "H": lambda x, y: (100-x, y), "V": lambda x, y: (x, 100-y), "R": lambda x, y: (y, 100-x), "R2": lambda x, y: (100-x, 100-y), "R3": lambda x, y: (100-y, x), "D": lambda x, y: (y, x), "A": lambda x, y: (100-y, 100-x)}


def tf(T, o):
    f = OP[o]; return [(n, fl, [(s[0], [f(*p) for p in s[1]])+tuple(s[2:]) for s in S]) for n, fl, S in T]
def inv(T): return [(n, {0: 1, 1: 0}.get(fl, fl), S) for n, fl, S in T]
def el(T):
    d = []
    for n, fl, S in T:
        for s in S:
            if s[0] == "p": d.append(("p", s[1], fl))
            elif s[0] == "c": d.append(("c", *s[1][0], s[2], fl))
            else: d += [("l", *a, *b, 2.8) for a, b in zip(s[1], s[1][1:])]
    return [dict(id="t", k="prim", x=0, y=0, d=d)]
def nm(p): return COL[p[1]]+p[0]
def arc(x, y, r, a, b, n=24): return [(x+r*math.cos(math.radians(a+(b-a)*i/n)), y+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def L(n, *P): return (n, None, [("l", list(p)) for p in P])
def P(n, f, *q): return (n, f, [("p", list(p)) for p in q])
def C(n, f, x, y, r): return (n, f, [("c", [(x, y)], r)])
def sq(x, y, s): return [(x-s, y-s), (x+s, y-s), (x+s, y+s), (x-s, y+s)]

# ---------------- tile styles ----------------
def slants(g):
    a = g.choice([(90, 60, 30), (90, 60), (75, 45)]); return [L("slanted lines", *[[(0, k), (k, 0)] for k in a]), P("corner triangle", g.randint(0, 1), [(100, 100), (100, 60), (g.choice([45, 70]), 100)]), C("circle", g.randint(0, 1), *g.choice([(82, 18), (82, 38)]), 10)]
def nested(g):
    return [L("bent lines", [(22, 0), (22, 78), (100, 78)], [(50, 0), (50, 50), (100, 50)]), C("circle", g.randint(0, 1), 36, g.choice([16, 34]), 8), L("short bar", [(g.choice([55, 78]), 78), (0, 0)])][:2]+[(lambda x: L("short bar", [(x, 78), (x, 100)]))(g.choice([50, 75])), P("square", g.randint(0, 1), sq(78, 22, 11))]
def arcs(g):
    f = g.randint(0, 1); return [L("curved lines", arc(0, 0, 68, 0, 90), arc(0, 0, 90, 0, 90)), P("sector", f, [(0, 0)]+arc(0, 0, 44, *g.choice([(0, 45), (0, 30), (30, 90)]))), P("square", g.randint(0, 1), sq(84, 84, 9)), L("short bar", [(g.choice([15, 30]), 100), (g.choice([15, 30]), 91)])][:3]
def stairs(g):
    n = g.choice([3, 4]); s = 100/n; q = [(0, 0)]
    for i in range(n): q += [(i*s, (n-i)*s*.8), ((i+1)*s, (n-i)*s*.8)]
    return [P("staircase", g.choice([0, 1]), q+[(100, 0)]), C("circle", g.randint(0, 1), 84, g.choice([62, 82]), 11), L("slanted line", [(g.choice([40, 55]), 100), (62, 72)])]
def fan(g):
    a, b = g.choice([(35, 100), (45, 75), (30, 70)]); f = g.randint(0, 1); return [P("outer triangle of the fan", f, [(0, 0), (100, 0), (100, a)]), P("inner triangle of the fan", 1-f, [(0, 0), (100, a), (100, b)]), L("steep line", [(0, 0), (g.choice([25, 45]), 100)]), C("circle", g.randint(0, 1), 12, g.choice([72, 86]), 8)]
def petal(g):
    f = g.randint(0, 1); r = 70.71*1.35; m = math.degrees(math.asin(70.71/r)); k = math.sqrt(r*r-70.71**2); c1 = (50+k*.7071, 50-k*.7071); c2 = (50-k*.7071, 50+k*.7071)
    return [P("petal half nearer to the corner triangle", f, arc(*c2, r, -45-m, -45+m)), P("petal half nearer to the circle", 1-f, arc(*c1, r, 135-m, 135+m)), P("corner triangle", g.randint(0, 1), [(100, 0), (g.choice([55, 70]), 0), (100, g.choice([30, 45]))]), C("circle", g.randint(0, 1), 16, 84, 9)]
def bars(g):
    w = g.sample([30, 50, 70, 90], 4); f = [1, 0, 1, 0] if g.random() < .5 else [0, 1, 1, 0]; nmz = ["lowest bar", "second bar", "third bar", "highest bar"]; return [P(f"bar of length {w[i]//10}", f[i], [(0, 25*i+3), (w[i], 25*i+3), (w[i], 25*i+22), (0, 25*i+22)]) for i in range(4)]
def zigzag(g):
    y = g.choice([40, 52]); return [L("zigzag line", [(0, y), (25, y+24), (50, y), (75, y+24), (100, y)]), C("circle", g.randint(0, 1), g.choice([50, 88]), 86, 9), P("square", g.randint(0, 1), sq(g.choice([18, 30]), 18, 11)), L("short bar", [(g.choice([70, 85]), 0), (78, 20)])]
def cells(g):
    c = g.choice([[(0, 0), (1, 0), (2, 0), (2, 1)], [(0, 0), (0, 1), (1, 1)], [(0, 2), (0, 1), (1, 1), (1, 0)], [(0, 0), (1, 0), (1, 1), (2, 1)]]); fr = [(i, j) for i in range(3) for j in range(3) if (i, j) not in c]; u, v = g.sample(fr, 2); z = 100/3
    return [P("group of cells", 1, *[[(i*z, j*z), (i*z+z, j*z), (i*z+z, j*z+z), (i*z, j*z+z)] for i, j in c]), L("grid lines", *[[(0, z*i), (100, z*i)] for i in (1, 2)], *[[(z*i, 0), (z*i, 100)] for i in (1, 2)]), C("circle", 0, u[0]*z+z/2, u[1]*z+z/2, 9), P("small triangle", 1, [(v[0]*z+6, v[1]*z+6), (v[0]*z+27, v[1]*z+6), (v[0]*z+6, v[1]*z+27)])]
def strip(g):
    a = g.choice([15, 35]); return [P("slanted strip", 3, [(0, a), (0, a+28), (72-a, 100), (100-a, 100)]), C("circle", g.randint(0, 1), g.choice([72, 80]), 24, 11), L("slanted line", [(g.choice([40, 52]), 0), (100, g.choice([48, 60]))]), P("corner triangle", 1, [(100, 100), (100, 78), (84, 100)])]
def chevrons(g):
    return [L("arrow lines", [(8, 25), (34, 55), (8, 85)], [(32, 25), (58, 55), (32, 85)]), P("square", g.randint(0, 1), sq(82, g.choice([30, 55, 80]), 11)), L("level line", [(0, 12), (g.choice([60, 100]), 12)])]
def semis(g):
    return [P("semicircle", g.randint(0, 1), arc(100, g.choice([36, 50, 64]), 28, 90, 270)), P("triangle", g.randint(0, 1), [(8, 100), (48, 100), (g.choice([8, 48]), 64)]), L("slanted line", [(0, g.choice([15, 45])), (g.choice([40, 55]), 0)]), C("circle", g.randint(0, 1), 14, 48+g.choice([0, 6]), 7)][:3]
def wave(g):
    A = g.choice([16, 20]); return [L("wavy line", [(x, 50+A*math.sin(x/100*2*math.pi)) for x in range(0, 101, 4)]), C("circle", g.randint(0, 1), g.choice([22, 78]), g.choice([20]), 10), P("triangle", g.randint(0, 1), [(56, 92), (90, 92), (g.choice([56, 90]), 66)]), L("short bar", [(12, 100), (12, 82)])]
def spiral(g):
    return [L("square spiral", [(0, 88), (88, 88), (88, 12), (20, 12), (20, 62), (62, 62), (62, 36), (42, 36)]), P("triangle", g.randint(0, 1), g.choice([[(66, 84), (84, 84), (84, 66)], [(66, 16), (84, 16), (84, 34)]])), L("short bar", [(100, g.choice([30, 60])), (88, 45)])]
def kite(g):
    f = g.randint(0, 1); a = g.choice([22, 32]); return [P("kite half nearer to the slanted line", f, [(0, 0), (50+a*.8, 50-a), (100, 100)]), P("kite half nearer to the small square", 1-f, [(0, 0), (100, 100), (50-a, 50+a*.8)]), L("slanted line", [(g.choice([55, 70]), 0), (100, g.choice([25, 45]))]), P("square", g.randint(0, 1), sq(14, 86, 9))]

# ---------------- laws: tiles at TL TR BL BR from two base tiles ----------------
POS = ["upper left", "upper right", "lower left", "lower right"]
LAW = {"lr": ("mirror across the upright line", lambda a, b: (a, tf(a, "H"), b, tf(b, "H"))), "ud": ("mirror across the level line", lambda a, b: (a, b, tf(a, "V"), tf(b, "V"))),
 "four": ("mirror across both middle lines", lambda a, b: (a, tf(a, "H"), tf(a, "V"), tf(a, "R2"))), "cw": ("quarter turns round the centre", lambda a, b: (a, tf(a, "R"), tf(a, "R3"), tf(a, "R2"))),
 "half": ("half turn round the centre", lambda a, b: (a, b, tf(b, "R2"), tf(a, "R2"))), "copy": ("same square repeated in each row", lambda a, b: (a, a, b, b)), "cross": ("same square on the slanting line", lambda a, b: (a, b, b, a)),
 "lrx": ("upright mirror with black and white exchanged", lambda a, b: (a, inv(tf(a, "H")), b, inv(tf(b, "H")))), "udx": ("level mirror with black and white exchanged", lambda a, b: (a, b, inv(tf(a, "V")), inv(tf(b, "V")))),
 "cwx": ("quarter turns with black and white exchanged", lambda a, b: (a, inv(tf(a, "R")), inv(tf(a, "R3")), tf(a, "R2")))}
H = {0: 1, 1: 0, 2: 3, 3: 2}; VV = {0: 2, 2: 0, 1: 3, 3: 1}; X = {0: 3, 3: 0, 1: 2, 2: 1}
def method(law, k):
    h, v, x = POS[H[k]], POS[VV[k]], POS[X[k]]; row = "upper" if k > 1 else "lower"; col = "left" if k % 2 else "right"; me = POS[k]
    return {"lr": f"In the {row} row the right square is the mirror image of the left one. So the blank ({me}) is the mirror image of the {h} square: left and right exchange.",
     "ud": f"In the {col} half the lower square is the upper one turned over, top to bottom. So the blank ({me}) is the {v} square with top and bottom exchanged.",
     "four": f"The pattern is a mirror pattern about both middle lines. The blank ({me}) is the {h} square with left and right exchanged; the {v} square with top and bottom exchanged gives the same figure.",
     "cw": f"Going clockwise round the centre, every square is the one before it turned by 90° clockwise. So the blank ({me}) is the {x} square turned by 180°; the parts near the centre stay near the centre.",
     "half": f"The {POS[H[k]]} and {POS[VV[k]]} squares are half turns of each other. So the blank ({me}) is the {x} square turned by 180°.",
     "copy": f"In the {row} row both squares are the same. So the blank ({me}) is an exact copy of the {h} square.",
     "cross": f"The {h} and {v} squares, which stand slantwise opposite, are the same. So the blank ({me}) is an exact copy of the {x} square.",
     "lrx": f"In the {row} row the right square is the mirror image of the left one with black and white exchanged. Do both to the {h} square to get the blank ({me}).",
     "udx": f"In the {col} half the lower square is the upper one turned over, top to bottom, with black and white exchanged. Do both to the {v} square to get the blank ({me}).",
     "cwx": f"Going clockwise, every square turns by 90° clockwise and black and white are exchanged. After two steps the colours are back: the blank ({me}) is the {x} square turned by 180° with its own colours."}[law]
PLAN = {"E1": ("copy", nested), "E2": ("four", semis), "E3": ("four", chevrons), "E4": ("cross", zigzag), "E5": ("ud", fan),
 "M1": ("lr", arcs), "M2": ("lr", strip), "M3": ("lr", kite), "M4": ("lr", spiral), "M5": ("ud", wave), "M6": ("ud", nested), "M7": ("ud", petal), "M8": ("ud", cells), "M9": ("cw", stairs), "M10": ("cw", slants), "M11": ("cw", bars), "M12": ("cw", wave), "M13": ("cw", kite),
 "M14": ("half", chevrons), "M15": ("half", fan), "M16": ("half", cells), "M17": ("half", strip), "M18": ("four", zigzag), "M19": ("cross", arcs), "M20": ("four", stairs),
 "D1": ("lrx", petal), "D2": ("cwx", fan), "D3": ("half", spiral), "D4": ("udx", bars), "D5": ("cw", semis)}
STY = {"nested": "bent lines", "semis": "semicircle and triangle", "chevrons": "arrow lines", "zigzag": "zigzag", "fan": "fan of triangles", "arcs": "curved lines", "strip": "slanted strip", "kite": "kite", "spiral": "square spiral", "wave": "wavy line", "petal": "slanting petal", "cells": "small cells", "stairs": "staircase", "slants": "slanted lines", "bars": "bars"}
NONE = {"E3": 1, "E4": 0, "M1": 1, "M4": 0, "M6": 1, "M9": 0, "M12": 1, "M15": 0, "M17": 1, "M20": 0, "D1": 1, "D3": 0}
PYQ_SIG = {4: {"lr", "slants", "fill none", "n3"}, 15: {"cw", "petal", "fill both", "n3", "square"}, 24: {"ud", "bars", "fill none", "n3"}}
def cen(p): q = [a for s in p[2] for a in s[1]]; return sum(a for a, _ in q)/len(q), sum(b for _, b in q)/len(q)
def where(p):
    x, y = cen(p); v = "top" if y > 62 else "bottom" if y < 38 else ""; h = "left" if x < 38 else "right" if x > 62 else ""; return f"at the {v} {h}".rstrip().replace("  ", " ") if v or h else "in the middle"


def make(g, law, st, none, dc):
    need = 4 if none else 3
    for _ in range(600):
        pre = g.choice(list(OP)); a = tf(st(g), pre); b = tf(st(g), pre if g.random() < .5 else g.choice(list(OP))); k = g.randrange(4); Q = LAW[law][1](a, b); Z = Q[k]; same = law in ("four", "cw", "cwx")
        if law in ("lrx", "udx", "cwx") and len({p[1] for p in a} & {0, 1}) < 2: continue
        M = [("g", Q[H[k]], f"this is the {POS[H[k]]} square copied as it is"), ("g", Q[VV[k]], f"this is the {POS[VV[k]]} square copied as it is"), ("g", Q[X[k]], f"this is the {POS[X[k]]} square copied as it is")]
        if law.endswith("x"): M = [("s", inv(Z), "every part is in its place, but black and white are the wrong way round")]+M
        M += [("g", tf(Z, "H"), "left and right are exchanged"), ("g", tf(Z, "V"), "top and bottom are exchanged"), ("g", tf(Z, "R"), "the square was turned by 90° clockwise too far"), ("g", tf(Z, "R3"), "the square was turned by 90° anticlockwise too far"), ("g", tf(Z, "R2"), "the square was turned by 180° too far")]
        for i, p in enumerate(Z):
            n = nm(p); rest = lambda *new: Z[:i]+list(new)+Z[i+1:]
            M += ([("l", rest(), f"the {n} {'are' if n.endswith('lines') else 'is'} missing")] if st in (bars, kite, petal, strip) or i > 0 and p[0] != "grid lines" else [])+([("l", rest((p[0], 1-p[1], p[2])), f"the {n} has the wrong shade")] if p[1] in (0, 1) and p[0] != "group of cells" else [])
            for o, t in (("H", "on the wrong side (left and right exchanged)"), ("V", "at the wrong height (top and bottom exchanged)")): M.append(("l", rest(tf([p], o)[0]), f"the {n} {'are' if n.endswith('lines') else 'is'} {t}"))
        # squares that some other simple rule would give are never used as wrong options
        R = [Q[i] for i in range(4)]; ext = []; Pq = picture([el(t) for t in R]); kn = [i for i in range(4) if i != k]
        pair = {"h": H, "v": VV, "x": X}
        TT = picture([el(tf(R[i], o)) for i in range(4) for o in OP]); Tm = {(i, o): TT[i*8+j] for i in range(4) for j, o in enumerate(OP)}
        for pr in pair.values():
            s = next(i for i in kn if pr[i] != k); t = pr[s]
            for o in OP:
                if diff(Tm[s, o], Pq[t]) < 1.2: ext.append(Tm[pr[k], o])
                if diff(Tm[t, o], Pq[s]) < 1.2: ext.append(Tm[pr[k], o])
        Im = picture([el(m) for _, m, _ in M]); pz = Pq[k]
        if any(diff(Pq[i], Pq[j]) < 2 for i in kn for j in kn if i < j and not (law in ("copy", "cross"))): continue
        if not same and law not in ("copy", "cross") and min(diff(Tm[0, o], Pq[1 if law in ("ud", "half", "udx") else 2]) for o in OP) < 2: continue
        if law in ("copy", "cross") and diff(Pq[kn[0]], Pq[kn[1]]) < 1 and diff(Pq[kn[0]], Pq[kn[2]]) < 1: continue
        base = cover(Z); idx = list(range(len(M))); g.shuffle(idx); G = [i for i in idx if M[i][0] == "g"]; Lc = [i for i in idx if M[i][0] == "l"]; S = [i for i in idx if M[i][0] == "s"]; mg = {"E": 3, "M": 2, "D": 1}[dc]
        G.sort(key=lambda i: "copied" not in M[i][2] or law in ("copy", "cross")); order = S+G[:mg]+Lc+G[mg:]; pick = []
        for i in order:
            if diff(Im[i], pz) < 3.2 or any(diff(Im[i], Im[j]) < 3.2 for j in pick) or any(diff(Im[i], e) < 2 and diff(e, pz) > 1 for e in ext): continue
            if M[i][0] == "l" and cover(M[i][1]) > base+120: continue
            pick.append(i)
            if len(pick) == need: break
        if len(pick) < need: continue
        fig = [dict(id=f"q{i}", k="sub", x=50*(i % 2), y=50*(1-i//2), s=50, fig=el(Q[i])) for i in kn]+[dict(id="mid", k="prim", x=0, y=0, d=[("l", 50, 0, 50, 100, 1), ("l", 0, 50, 100, 50, 1), ("t", 50*(k % 2)+25, 50*(1-k//2)+25, 22, "?")])]
        chk = next((p for p in Z if where(p) != "in the middle" and p[1] is not None and sum(nm(q) == nm(p) for q in Z) == 1), None)
        return fig, Z, [(el(M[i][1]), M[i][2]) for i in pick], method(law, k)+(f" Quick check: the {nm(chk)} must be {where(chk)}." if chk else ""), {law, st.__name__, f"n{len(Z)}", "fill "+("both" if len({p[1] for p in Z}-{None}) > 1 else "none" if {p[1] for p in Z} == {None} else "one")} | {p[0].split()[-1] for p in Z}
    raise SystemExit(f"no clear draw for {law} {st.__name__}")
def cover(T):
    I = [255-x for x in picture([el([p]) for p in T]+[el(T)])]; return sum(float((p > 60).sum()) for p in I[:-1])-float((I[-1] > 60).sum())


def build(q):
    for tid, (law, st) in PLAN.items():
        for v in (0, 1):
            g = random.Random(f"pattern-{tid}-{v}"); nn = NONE.get(tid) == v; fig, Z, wrong, me, sig = make(g, law, st, nn, tid[0])
            q(tid, "N", f"{LAW[law][0]} · {STY[st.__name__]}", [("(X)", fig)], None if nn else el(Z), wrong, me+(" Every printed figure has a mistake. The correct quarter is:" if nn else ""), sig=sig, show=[("correct", el(Z))] if nn else None)
