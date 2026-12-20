"""Topic 08 Figure Matrix: 3 x 3 grid with one blank, five answer figures. Every cell is a small record of attributes; each attribute follows one rule along rows or columns. 30 rules x 2."""
import random
from scenes import picture, diff
from figkit import PATHS
NAME = "Figure Matrix"; SHORT = "matrix"; KIND = "F"; SIZES = (32, 11.5); OGAP = 3; SHOWZ = 13; NOPYQ = 1; PYQ_SIG = {}
PATTERN = "This paper has no question of this type (no pattern in this paper). The set uses the paper's own style: one problem figure, five answer figures, and the choices printed in the paper's order: (A) 2, (B) 3, (C) 1, (D) 4, (E) 5."
FORMATS = "A 3 × 3 square of figures with one blank. Rules: same three in each row, steps in number, turn or place, adding, removing, and lines or cells joined or cancelled."
DIRS = {"F": "The figures in the square (X) follow a rule along the rows or the columns. Select the figure from 1 to 5 that should come in place of the question mark."}
SEC = {"easy": "One or two simple rules.", "medium": "CET level: two rules, or one rule that joins two figures.", "difficult": "Three rules together, or a joining rule that works down the columns."}
NM = {"cir": "circle", "sq": "square", "tri": "triangle", "star": "star", "pent": "pentagon", "dia": "diamond", "hex": "hexagon", "plus": "plus sign", "cross": "cross"}; COL = {0: "white", 1: "black", 3: "grey"}
E = lambda i, k, s, f=0, x=50, y=50, **z: dict(id=i, k=k, s=s, f=f, x=x, y=y, **z)
SEG = [("l", -30, 30, 30, 30), ("l", 30, 30, 30, -30), ("l", 30, -30, -30, -30), ("l", -30, -30, -30, 30), ("l", -30, 30, 30, -30), ("l", -30, -30, 30, 30), ("l", 0, 30, 0, -30), ("l", -30, 0, 30, 0)]
SEGN = ["top side", "right side", "bottom side", "left side", "falling slanted line", "rising slanted line", "upright middle line", "level middle line"]


def render(lay, a):
    if lay == "one": return [E("s", a["k"], (16, 25, 35)[a.get("s", 1)], a.get("f", 0), r=a.get("r", 0))]
    if lay == "inner": return [E("o", a["k"], 40, a.get("f", 0)), E("i", a["k2"], 14, a.get("f2", 0))]
    if lay == "dots":
        n = a["n"]; P = {1: [(50, 50)], 2: [(32, 50), (68, 50)], 3: [(50, 70), (30, 34), (70, 34)], 4: [(32, 68), (68, 68), (32, 32), (68, 32)], 5: [(28, 72), (72, 72), (50, 50), (28, 28), (72, 28)], 6: [(30, 78), (30, 50), (30, 22), (70, 78), (70, 50), (70, 22)], 7: [(22, 78), (50, 78), (78, 78), (50, 50), (22, 22), (50, 22), (78, 22)], 8: [(22, 78), (50, 78), (78, 78), (22, 50), (78, 50), (22, 22), (50, 22), (78, 22)]}[n]
        return [E(f"d{i}", a["k"], 11, a.get("f", 0), x, y) for i, (x, y) in enumerate(P)]
    if lay == "lines": return [dict(id="l", k="prim", x=50, y=50, d=[(*SEG[i], 3.4) for i in sorted(a["L"])])]+([E("c", a["k"], 9, 1, 88, 88)] if "k" in a else [])
    if lay == "cells":
        z = 24; d = [("p", [(-36+z*(i % 3), 36-z*(i//3)), (-12+z*(i % 3), 36-z*(i//3)), (-12+z*(i % 3), 12-z*(i//3)), (-36+z*(i % 3), 12-z*(i//3))], 1 if i in a["L"] else 0, 1.6) for i in range(9)]; return [dict(id="l", k="prim", x=50, y=50, d=d)]
    if lay == "arrow": return [E("a", "arrow", 24, r=a["r"])]+([dict(id="p", k="cir", s=9, f=a.get("f", 1), path="sq8", p=a["p"])] if "p" in a else [])
    if lay == "hands": return [E("o", "ring", 42), E("h", "hand", 36, r=a["r"]), E("c", "handc", 30, r=a["r2"])]+([E("m", "sq", 8, a["f"], 88, 12)] if "f" in a else [])
    if lay == "sides": return [E("o", "poly", 42, n=a["n"]), E("d", "dots", 10, n=a["m"], w2=a["m"] if a["m"] < 4 else 2, g=15, d=4.8)]
    if lay == "bars": return [dict(id="b", k="prim", x=50, y=50, d=[("l", -34+14*i, 38, -34+14*i, -4, 3.6) for i in range(a["n"])]+[("l", -36, -16-11*i, 36, -16-11*i, 3.6) for i in range(a["m"])])]
    if lay == "flag": return [E("a", "flag", 27, a.get("f", 1), r=a["r"])]+([E("m", a["k"], 9, 0, 88, 12)] if "k" in a else [])
    if lay == "petals": return [E("p", "petals", 42, n=a["n"])]
SH = ["cir", "sq", "tri", "star", "pent", "hex"]; RSH = ["flag", "ell", "rtri", "semi"]
POOL = {"k": SH, "k2": SH, "f": [0, 1, 3], "f2": [0, 1, 3], "s": [0, 1, 2]}
LABEL = {"k": "shape", "k2": "inner shape", "f": "shade", "f2": "shade of the inner shape", "s": "size", "r": "direction", "r2": "ring-ended hand", "n": "number", "m": "number", "p": "place of the dot", "L": "lines"}
NAMES = {"dots": {"n": "number of shapes"}, "sides": {"n": "number of sides", "m": "number of dots"}, "bars": {"n": "number of upright lines", "m": "number of level lines"}, "petals": {"n": "number of black petals"}, "cells": {"L": "black cells"}, "arrow": {"r": "direction of the arrow", "f": "shade of the dot"}, "hands": {"r": "arrow hand", "f": "shade of the small square"}, "flag": {"r": "direction of the flag", "k": "shape in the corner"}, "inner": {"k": "outer shape"}, "lines": {"k": "shape in the corner"}, "one": {"r": "direction"}}
LIM_N = {"dots": (1, 8), "sides": (3, 8), "bars": (1, 6), "petals": (0, 7)}; LIM_M = {"sides": (1, 6), "bars": (1, 3)}
def lab(lay, t): return NAMES.get(lay, {}).get(t) or LABEL[t]
def say(t, v): return NM.get(v, v) if t in ("k", "k2") else COL[v] if t in ("f", "f2") else ("small", "middle-sized", "large")[v] if t == "s" else str(v)


def grid(g, lay, t, rule, easy=False):
    """3 x 3 values of one attribute, with the rule in words."""
    col = rule.startswith("c_"); r = rule[2:] if col else rule; G = None; W = "column" if col else "row"; way = "from top to bottom" if col else "from left to right"; nm = lab(lay, t)
    if r == "const": v = g.sample(POOL[t], 3); G = [[v[i]]*3 for i in range(3)]; tx = f"The {nm} is the same in each {W}."
    elif r == "latin":
        v = g.sample(POOL[t], 3) if t in POOL else g.sample([1, 2, 3], 3); d = g.choice([1, 2]); G = [[v[(i*d+j) % 3] for j in range(3)] for i in range(3)]; pl = {"f": "shades", "f2": "shades of the inner shape", "m": "numbers", "k2": "inner shapes"}.get(t) or {"shape in the corner": "corner shapes"}.get(nm, nm+"s"); tx = f"Each row and each column has the {pl} {', '.join(say(t, x) for x in v[:2])} and {say(t, v[2])} once."
    elif r == "step":
        if t in ("r", "r2", "p"):
            d = g.choice([1, 2, -1, -2] if easy else [1, 2, 3, -1, -2, -3]); s = g.sample(range(8), 3); G = [[(s[i]+j*d) % 8 for j in range(3)] for i in range(3)]; u = abs(d)
            tx = f"The dot moves {u} place{'s' if u > 1 else ''} {'clockwise' if d > 0 else 'anticlockwise'} at each step {way} (corners and middles of the sides are the places)." if t == "p" else f"The {dict(one='figure', arrow='arrow', flag='flag').get(lay, nm)} turns by {45*u}° {'clockwise' if d > 0 else 'anticlockwise'} at each step {way}."
        else:
            lo, hi = (LIM_N if t == "n" else LIM_M)[lay]; d = g.choice([x for x in (1, 1, 2, -1, -2) if lo <= hi-2*abs(x)]); s = [g.choice([x for x in range(lo, hi+1) if lo <= x+2*d <= hi]) for _ in range(3)]
            if len(set(s)) < 2: return None
            G = [[s[i]+j*d for j in range(3)] for i in range(3)]; tx = f"The {nm} {'grows' if d > 0 else 'falls'} by {abs(d)} at each step {way}."
    elif r in ("sum", "diff"):
        lo, hi = LIM_N[lay]; G = []
        for _ in range(3):
            a, b = g.randint(1, 5), g.randint(1, 5)
            if r == "diff": a = a+b
            c = a+b if r == "sum" else a-b
            if not all(max(lo, 1) <= x <= hi for x in (a, b, c)) or a == b: return None
            G.append([a, b, c])
        tx = f"In each {W}, the {nm} in the third figure = first {'+' if r == 'sum' else '−'} second."
    else:
        N = 8 if lay == "lines" else 9; G = []
        for _ in range(3):
            a, b = set(g.sample(range(N), g.randint(3, 4))), set(g.sample(range(N), g.randint(2, 4)))
            if r == "minus": b = set(g.sample(sorted(a), 2)); a |= set(g.sample(range(N), 2))
            c = {"union": a | b, "xor": a ^ b, "and": a & b, "minus": a-b}[r]
            if not 2 <= len(c) < N-1 or r != "minus" and not 1 <= len(a & b) <= 3 or c in (a, b): return None
            G.append([frozenset(x) for x in (a, b, c)])
        w = "lines" if lay == "lines" else "black cells"; tx = {"union": f"In each {W}, the third figure has all the {w} of the first two together.", "xor": f"In each {W}, put the first two figures on top of each other: {w} that are in both disappear, the others stay.", "and": f"In each {W}, the third figure keeps only the {w} that are in both of the first two.", "minus": f"In each {W}, the third figure is the first one without the {w} of the second."}[r]
    if col: G = [[G[j][i] for j in range(3)] for i in range(3)]
    return G, tx
PLAN = {"E1": ("one", dict(k="latin", f="const")), "E2": ("dots", dict(n="step", k="const")), "E3": ("one", dict(k="const", s="c_const")), "E4": ("flag", dict(r="step")), "E5": ("inner", dict(k="const", k2="c_const")),
 "M1": ("one", dict(k="latin", f="latin")), "M2": ("inner", dict(k="latin", k2="latin")), "M3": ("lines", dict(L="union")), "M4": ("lines", dict(L="xor")), "M5": ("cells", dict(L="minus")), "M6": ("cells", dict(L="xor")), "M7": ("dots", dict(n="sum", k="const")), "M8": ("dots", dict(n="diff", f="const", k="c_const")),
 "M9": ("arrow", dict(r="step", p="step")), "M10": ("hands", dict(r="step", r2="step")), "M11": ("sides", dict(n="c_step", m="step")), "M12": ("bars", dict(n="sum", m="latin")), "M13": ("flag", dict(r="step", k="latin")), "M14": ("inner", dict(k="latin", k2="const", f2="latin")), "M15": ("lines", dict(L="and")), "M16": ("cells", dict(L="union")),
 "M17": ("petals", dict(n="sum")), "M18": ("one", dict(k="latin", r="step", f="latin")), "M19": ("dots", dict(n="step", f="latin", k="c_const")), "M20": ("hands", dict(r="step", r2="step", f="latin")),
 "D1": ("cells", dict(L="c_xor")), "D2": ("inner", dict(k="latin", k2="latin", f2="latin")), "D3": ("arrow", dict(r="step", p="step", f="latin")), "D4": ("dots", dict(n="c_diff", k="latin", f="const")), "D5": ("lines", dict(L="c_xor", k="latin"))}
LN = {"one": "single shape", "dots": "groups of shapes", "flag": "flag", "inner": "shape in a shape", "lines": "line figures", "cells": "black cells", "arrow": "arrow and dot", "hands": "two hands", "sides": "polygon with dots", "bars": "upright and level lines", "petals": "petals"}
RN = {"latin": "same three in each row", "const": "same along a line", "step": "steps", "sum": "adding", "diff": "subtracting", "union": "joining", "xor": "common parts disappear", "and": "common parts stay", "minus": "taking away"}
POOL3 = {"M18": ["ell", "rtri", "semi", "flag"]}


def solve_attr(G, t, wrap):   # G: 3 x 3 with one None. All simple rules that fit the two full lines -> predicted values
    out = set(); st = isinstance(next(v for r in G for v in r if v is not None), frozenset); num = t in ("n", "m", "r", "r2", "p", "s")
    for M in (G, [list(c) for c in zip(*G)]):
        b = next(i for i in range(3) if None in M[i]); j = M[b].index(None); full = [M[i] for i in range(3) if i != b]; kn = [v for v in M[b] if v is not None]
        if all(len(set(r)) == 1 for r in full) and kn[0] == kn[1]: out.add(kn[0])
        if set(full[0]) == set(full[1]) and len(set(full[0])) == 3 and len(set(kn)) == 2 and set(kn) < set(full[0]): out |= set(full[0])-set(kn)
        if num:
            md = (lambda x: x % 8) if wrap else (lambda x: x); d = [md(r[1]-r[0]) for r in full]; ap = [md(r[2]-r[1]) == x for r, x in zip(full, d)]
            if all(ap) and d != [0, 0]:
                if d[0] == d[1]:
                    i = next(i for i in range(3) if i != j); c = [md(M[b][i]+(q-i)*d[0]) for q in range(3)]
                    if all(M[b][q] in (None, c[q]) for q in range(3)): out.add(c[j])
                elif j == 2: out.add(md(2*M[b][1]-M[b][0]))
            if j == 2 and not wrap and t != "s":
                for f in (lambda a, c: a+c, lambda a, c: a-c, lambda a, c: c-a):
                    if all(f(r[0], r[1]) == r[2] for r in full): out.add(f(*M[b][:2]))
        if st and j == 2:
            for f in (lambda a, c: a | c, lambda a, c: a ^ c, lambda a, c: a & c, lambda a, c: a-c, lambda a, c: c-a):
                if all(f(r[0], r[1]) == r[2] for r in full): out.add(f(*M[b][:2]))
    return out


def errors(g, lay, t, rule, G, i, j, v):
    """Wrong values of one attribute with the mistake that gives them."""
    nm = lab(lay, t); L = []; left = G[i][j-1] if j else None; up = G[i-1][j] if i else None; r = rule.replace("c_", "")
    if t == "L":
        a, b = (G[0][j], G[1][j]) if rule[:2] == "c_" else (G[i][0], G[i][1]); w = "lines" if lay == "lines" else "black cells"; one = "line" if lay == "lines" else "black cell"
        for f, tx in ((a | b, f"all {w} were joined, also those that should go" if r != "union" else ""), (a & b, f"only the common {w} were kept" if r != "and" else ""), (a ^ b, f"the common {w} were removed, but the rule keeps them" if r != "xor" else ""), (a-b, f"only the {w} of the first figure that are not in the second were taken" if r != "minus" else ""), (b-a, f"only the {w} of the second figure that are not in the first were taken"), (b, "the second figure was copied"), (a, "the first figure was copied")):
            if tx and f: L.append((frozenset(f), tx))
        for x in sorted(v): L.append((v-{x}, f"the {SEGN[x]} is missing" if lay == "lines" else f"the {one} in row {x//3+1}, column {x % 3+1} is missing"))
        for x in sorted(set(range(8 if lay == "lines" else 9))-v): L.append((v | {x}, f"the {SEGN[x]} should not be there" if lay == "lines" else f"the cell in row {x//3+1}, column {x % 3+1} should not be black"))
        h = L[:7]; q = L[7:]; g.shuffle(h); g.shuffle(q); return h[:3]+q+h[3:]
    if left is not None and left != v: L.append((left, f"the {nm} was copied from the figure to the left"))
    if up is not None and up != v: L.append((up, f"the {nm} was copied from the figure above"))
    if t in ("r", "r2"):
        for d in range(1, 8): L.append(((v+d) % 8, f"the {nm} is {45*min(d, 8-d)}° too far {'clockwise' if d <= 4 else 'anticlockwise'}" if d != 4 else f"the {nm} points the opposite way"))
    elif t == "p":
        for d in range(1, 8): L.append(((v+d) % 8, f"the dot is {min(d, 8-d)} place{'s' if min(d, 8-d) > 1 else ''} too far {'clockwise' if d <= 4 else 'anticlockwise'}"))
    elif t in ("n", "m"):
        lo, hi = (LIM_N if t == "n" else LIM_M)[lay]
        for d in (1, -1, 2, -2, 3): L.append((v+d, f"the {nm} is {v+d} instead of {v}")) if max(lo, 1) <= v+d <= hi else None
    else:
        for x in {q for row in G for q in row}-{v}: L.append((x, f"the {nm} is wrong: {say(t, x)} instead of {say(t, v)}"))
        if t in ("k", "k2"): L += [(x, f"the {nm} {say(t, x)} is not in the pattern at all") for x in g.sample([x for x in POOL[t] if x not in {q for row in G for q in row}], 1)]
    h = L[:2]; q = L[2:]; g.shuffle(q); return h+q


def build(q):
    for tid, (lay, rules) in PLAN.items():
        for v in (0, 1):
            g = random.Random(f"matrix-{tid}-{v}"); pk = POOL["k"]
            if tid in POOL3: POOL["k"] = POOL3[tid]; NM.update(ell="L-shape", rtri="right triangle", semi="semicircle", flag="flag")
            for att in range(3000):
                T = {t: grid(g, lay, t, r, tid[0] == "E") for t, r in rules.items()}
                if any(x is None for x in T.values()): continue
                C = [[{t: T[t][0][i][j] for t in T} for j in range(3)] for i in range(3)]
                if tid == "M14":
                    for row in C:
                        for c in row: c["f"] = 0
                if len({str(sorted(map(str, c.items()))) for row in C for c in row}) < 6: continue
                if lay in ("inner",) and any(c["k"] == c["k2"] for row in C for c in row) and g.random() < .9: continue
                if lay == "hands" and any(c["r"] == c["r2"] for row in C for c in row): continue
                if "r" in rules and lay == "one" and any(c["k"] == "semi" and 0 for row in C for c in row): continue
                bi, bj = (2, 2) if tid[0] == "E" or g.random() < .5 else (g.randrange(3), g.randrange(3)); Z = C[bi][bj]; pred = {}
                for t in rules: M = [[None if (i, j) == (bi, bj) else T[t][0][i][j] for j in range(3)] for i in range(3)]; pred[t] = solve_attr(M, t, t in ("r", "r2", "p"))
                if any(pred[t] != {Z[t]} for t in rules): continue
                er = {t: errors(g, lay, t, rules[t], T[t][0], bi, bj, Z[t]) for t in rules}; cand = []
                ts = list(rules)
                for t in ts: cand.append([({**Z, t: x}, why) for x, why in er[t]])
                mix = [x for tup in zip(*[c+[None]*(12-len(c)) for c in [c[:12] for c in cand]]) for x in tup if x]      # one mistake, attributes in turn
                if len(ts) > 1:
                    two = [({**Z, ts[0]: a, ts[1]: b}, f"{w1}, and {w2}") for a, w1 in er[ts[0]][:2] for b, w2 in er[ts[1]][:1]]; mix = mix[:3]+two[:1]+mix[3:]
                im = picture([render(lay, Z)]+[render(lay, a) for a, _ in mix]); pick = []
                for n, (a, why) in enumerate(mix, 1):
                    if diff(im[0], im[n]) > 2.2 and all(diff(im[n], im[m]) > 2.2 for m, _, _ in pick): pick.append((n, a, why))
                    if len(pick) == 4: break
                if len(pick) < 4: continue
                break
            else: raise SystemExit(f"no grid for {tid}")
            POOL["k"] = pk; z = 100/3
            fig = [dict(id=f"c{i}{j}", k="sub", x=j*z, y=(2-i)*z, s=z, fig=render(lay, C[i][j])) for i in range(3) for j in range(3) if (i, j) != (bi, bj)]+[dict(id="g", k="prim", x=0, y=0, d=[("l", z*i, 0, z*i, 100, .7) for i in (1, 2)]+[("l", 0, z*i, 100, z*i, .7) for i in (1, 2)]+[("t", (bj+.5)*z, (2.5-bi)*z, 17, "?")])]
            need = [f"{lab(lay, t)} = {say(t, Z[t])}" for t in rules if t not in ("L", "r", "r2", "p")]
            me = " ".join(f"<b>{lab(lay, t).capitalize()}:</b> {T[t][1]}" if len(rules) > 1 else T[t][1] for t in rules)+(f" So the blank needs: {', '.join(need)}." if need else "")+f" The blank is in row {bi+1}, column {bj+1}."
            concept = LN[lay]+" · "+", ".join(dict.fromkeys(RN[r.replace("c_", "")]+(" down the columns" if r[:2] == "c_" and r != "c_const" else "") for r in rules.values()))
            if len(rules) > 1: concept += f" ({len(rules)} rules)"
            data = dict(lay=lay, blank=(bi, bj), cells=[[None if (i, j) == (bi, bj) else {t: (sorted(x) if t == "L" else x) for t, x in C[i][j].items()} for j in range(3)] for i in range(3)])
            q(tid, "F", concept, [("(X)", fig)], render(lay, Z), [(render(lay, a), why) for _, a, why in pick], me, data=data)
