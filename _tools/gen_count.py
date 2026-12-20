"""Topic 09 Figure Counting: straight-line figures; the generator counts by corner points and sorts by the number of small parts inside. 30 figure types x 2."""
import math, random
from itertools import combinations
from collections import Counter
NAME = "Figure Counting"; SHORT = "count"; KIND = "T"; SIZES = (24.5, 10); NOPYQ = 1; PYQ_SIG = {}; FRAME = False
PATTERN = "This paper has no question of this type (no pattern in this paper). Standard exam form: one figure, 'How many ... are there in the figure?', five numbers."
FORMATS = "Triangles (34), squares (10), rectangles (10), parallelograms (2) and straight lines (4) in line figures: fans, grids, stars, nested and overlapping figures."
DIRS = {"C": "Count the figures of every size, also those made of two or more parts. Squares are counted as rectangles, and rectangles as parallelograms."}
SEC = {"easy": "One formula or a short count.", "medium": "CET level: count by size, 1 part, 2 parts and so on.", "difficult": "Large grids, missing lines, or figures in slanted position."}
TOL = 1e-6
def S(*p): return [(tuple(map(float, a)), tuple(map(float, b))) for a, b in zip(p, p[1:])]
def poly(*p): return S(*p, p[0])
def mid(a, b, t=.5): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
def ring(n, r, st=90, c=(50, 50)): return [(c[0]+r*math.cos(math.radians(st-360*i/n)), c[1]+r*math.sin(math.radians(st-360*i/n))) for i in range(n)]

# ---------------- figures ----------------
TRI = ((50, 94), (6, 10), (94, 10))
def apex(n, lev): A, B, C = TRI; return poly(*TRI)+[s for i in range(1, n) for s in S(A, mid(B, C, i/n))]+[s for t in lev for s in S(mid(A, B, t), mid(A, C, t))]
def trigrid(n, drop=()):
    A, B, C = TRI; P = {(i, j): (A[0]+(B[0]-A[0])*i/n+(C[0]-B[0])*j/n, A[1]+(B[1]-A[1])*i/n) for i in range(n+1) for j in range(i+1)}; out = []
    for i, j in P:
        for k in ((i+1, j), (i+1, j+1), (i, j+1)):
            if k in P and ((i, j), k) not in drop: out += S(P[i, j], P[k])
    return out
def grid(m, n, drop=(), diag=None, xs=None, ys=None, skew=0, cells=None):   # m rows, n columns; drop = unit edges ("h"|"v", row line, column line); diag(i, j) = "/", "\\", "x" or ""
    z = min(88/(n+skew*m), 84/m); x0 = 50-z*(n+skew*m)/2; y0 = 50-z*m/2; X = xs or [z*j for j in range(n+1)]; Y = ys or [z*i for i in range(m+1)]; P = lambda i, j: (x0+X[j]+skew*Y[i], y0+Y[i]); out = []
    C = cells or [(i, j) for i in range(m) for j in range(n)]; E = set()
    for i, j in C: E |= {("h", i, j), ("h", i+1, j), ("v", i, j), ("v", i, j+1)}
    for k, i, j in sorted(E-set(drop)): out += S(P(i, j), P(i, j+1) if k == "h" else P(i+1, j))
    for i, j in C:
        d = diag(i, j) if diag else ""
        if d in ("/", "x") and d: out += S(P(i, j), P(i+1, j+1))
        if d in ("\\", "x") and d: out += S(P(i+1, j), P(i, j+1))
    return out
def box(x0, y0, x1, y1): return poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))
def cev(a, b, c=0): A, B, C = TRI; return poly(*TRI)+[s for i in range(1, a+1) for s in S(B, mid(A, C, i/(a+1)))]+[s for i in range(1, b+1) for s in S(C, mid(A, B, i/(b+1)+(.07 if c else 0)))]+[s for i in range(1, c+1) for s in S(A, mid(B, C, i/(c+1)+.1))]
def star(n, k, r=46): R = ring(n, r); return [s for i in range(n) for s in S(R[i], R[(i+k) % n])]
B0 = (8, 8, 92, 92); JACK = box(*B0)+S((8, 8), (92, 92))+S((8, 92), (92, 8)); CROSS = S((50, 8), (50, 92))+S((8, 50), (92, 50)); DIA = poly((50, 8), (92, 50), (50, 92), (8, 50))
RB = box(4, 22, 96, 78); RX = S((4, 22), (96, 78))+S((4, 78), (96, 22))
MED = S(TRI[0], mid(TRI[1], TRI[2]))+S(TRI[1], mid(TRI[0], TRI[2]))+S(TRI[2], mid(TRI[0], TRI[1])); HALF = [mid(TRI[i], TRI[(i+1) % 3]) for i in range(3)]; HALF2 = [mid(HALF[i], HALF[(i+1) % 3]) for i in range(3)]
HEX = poly(*ring(6, 46)); LONG = [s for i in range(3) for s in S(ring(6, 46)[i], ring(6, 46)[i+3])]
HOUSE = box(14, 6, 86, 56)+S((14, 56), (50, 94), (86, 56))
F = {
 "E1": ("fan triangle", "triangles", [(apex(4, []), "One level of n = {n} parts on the base: n(n + 1)/2 = {r}.", 4), (apex(5, []), "One level of n = {n} parts on the base: n(n + 1)/2 = {r}.", 5)]),
 "E2": ("square grid, small", "squares", [(grid(2, 2), "n × n grid: 1² + 2² = {r}.", 0), (grid(3, 3), "n × n grid: 1² + 2² + 3² = {r}.", 0)]),
 "E3": ("strip or small grid of rectangles", "rectangles", [(grid(1, 4), "5 upright and 2 level lines: 10 × 1 = {r} ways to choose two of each.", 0), (grid(2, 3), "4 upright and 3 level lines: 6 × 3 = {r} ways to choose two of each.", 0)]),
 "E4": ("square or rectangle with diagonals", "triangles", [(JACK, "", 0), (RB+S((4, 22), (96, 78))+S((50, 22), (50, 78)), "", 0)]),
 "E5": ("number of straight lines, simple figure", "lines", [(JACK+S((50, 8), (50, 92)), "", 0), (apex(3, [.5]), "", 0)]),
 "M1": ("fan triangle with one level line", "triangles", [(apex(3, [.55]), "Each of the 2 levels gives 3 × 4/2 = 6 triangles with the top corner: 2 × 6 = {r}.", 0), (apex(4, [.5]), "Each of the 2 levels gives 4 × 5/2 = 10 triangles with the top corner: 2 × 10 = {r}.", 0)]),
 "M2": ("fan triangle with two or more level lines", "triangles", [(apex(3, [.4, .7]), "Each of the 3 levels gives 3 × 4/2 = 6 triangles with the top corner: 3 × 6 = {r}.", 0), (apex(2, [.34, .56, .78]), "Each of the 4 levels gives 2 × 3/2 = 3 triangles with the top corner: 4 × 3 = {r}.", 0)]),
 "M3": ("triangular net", "triangles", [(trigrid(3), "Upright: 6 + 3 + 1 = 10; upside down: 3. Total {r}.", 0), (trigrid(4), "Upright: 10 + 6 + 3 + 1 = 20; upside down: 6 + 1 = 7. Total {r}.", 0)]),
 "M4": ("square with diagonals, middle lines, inner square", "triangles", [(JACK+CROSS, "", 0), (box(*B0)+CROSS+DIA, "", 0)]),
 "M5": ("squares in an oblong grid", "squares", [(grid(3, 4), "Sizes 1, 2, 3: 3 × 4 + 2 × 3 + 1 × 2 = {r}.", 0), (grid(4, 5), "Sizes 1 to 4: 4 × 5 + 3 × 4 + 2 × 3 + 1 × 2 = {r}.", 0)]),
 "M6": ("rectangles in a grid", "rectangles", [(grid(2, 4), "5 upright lines give 10 pairs, 3 level lines give 3 pairs: 10 × 3 = {r}.", 0), (grid(3, 3), "4 upright lines give 6 pairs, 4 level lines give 6 pairs: 6 × 6 = {r}.", 0)]),
 "M7": ("grid with one diagonal in each cell", "triangles", [(grid(2, 2, diag=lambda i, j: "/"), "", 0), (grid(2, 3, diag=lambda i, j: "/"), "", 0)]),
 "M8": ("row of crossed squares", "triangles", [(grid(1, 2, diag=lambda i, j: "x"), "", 0), (grid(1, 3, diag=lambda i, j: "x"), "", 0)]),
 "M9": ("five-pointed star", "triangles", [(star(5, 2), "", 0), (star(5, 2)+star(5, 1), "", 0)]),
 "M10": ("slanted grid", "parallelograms", [(grid(2, 3, skew=.45), "4 slanted lines give 6 pairs, 3 level lines give 3 pairs: 6 × 3 = {r}.", 0), (grid(3, 4, skew=.4), "5 slanted lines give 10 pairs, 4 level lines give 6 pairs: 10 × 6 = {r}.", 0)]),
 "M11": ("triangle with lines from two corners", "triangles", [(cev(1, 2), "", 0), (cev(2, 2), "", 0)]),
 "M12": ("triangle with midpoints", "triangles", [(poly(*TRI)+MED, "", 0), (poly(*TRI)+poly(*HALF)+poly(*HALF2), "Each inner triangle adds 4: 1 + 4 + 4 = {r}.", 0)]),
 "M13": ("uneven grid with a short line", "rectangles", [(box(6, 14, 94, 86)+S((30, 14), (30, 86))+S((64, 14), (64, 86))+S((30, 48), (94, 48)), "", 0), (box(6, 14, 94, 86)+S((6, 40), (94, 40))+S((6, 64), (94, 64))+S((36, 14), (36, 64))+S((70, 40), (70, 86)), "", 0)]),
 "M14": ("squares in a stepped figure", "squares", [(grid(3, 3, cells=[(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)]), "", 0), (grid(4, 4, cells=[(i, j) for i in range(4) for j in range(4) if (i, j) not in ((0, 0), (0, 3), (3, 0), (3, 3))]), "", 0)]),
 "M15": ("squares inside squares", "squares", [(box(*B0)+CROSS+DIA+box(29, 29, 71, 71), "", 0), (grid(2, 2)+[((a[0]*.5+25, a[1]*.5+25), (b[0]*.5+25, b[1]*.5+25)) for a, b in grid(2, 2)]+DIA[:0], "", 0)]),
 "M16": ("six-pointed star and hexagon", "triangles", [(star(6, 2), "", 0), (star(6, 2)+LONG[:1], "", 0)]),
 "M17": ("overlapping rectangles", "rectangles", [(box(6, 30, 66, 90)+box(34, 10, 94, 64), "", 0), (box(6, 20, 94, 56)+box(22, 8, 44, 92)+box(58, 8, 80, 92), "", 0)]),
 "M18": ("number of straight lines, crossed figure", "lines", [(star(6, 2)+HEX+LONG[:1], "", 0), (grid(2, 3, diag=lambda i, j: "/" if i == j else "\\" if j == 2 and i == 0 else ""), "", 0)]),
 "M19": ("house figure", "triangles", [(HOUSE+S((14, 6), (86, 56))+S((14, 56), (86, 6))+S((50, 94), (50, 56)), "", 0), (HOUSE+S((14, 6), (50, 56), (86, 6))+S((50, 94), (50, 6)), "", 0)]),
 "M20": ("rectangle with diagonals and cross lines", "triangles", [(RB+RX+S((50, 22), (50, 78)), "", 0), (RB+RX+poly((50, 22), (96, 50), (50, 78), (4, 50)), "", 0)]),
 "D1": ("large triangular net", "triangles", [(trigrid(5), "Upright: 15 + 10 + 6 + 3 + 1 = 35; upside down: 10 + 3 = 13. Total {r}.", 0), (trigrid(4, drop=[((3, 1), (3, 2))]), "", 0)]),
 "D2": ("grid with slanted squares", "squares", [(grid(4, 4)+[s for s in poly((50, 8+21), (71, 50), (50, 71), (29, 50))], "", 0), (grid(3, 3, diag=None)+poly(*[(50+28*a, 50+28*b) for a, b in ((-.5, -1.5), (1.5, .5-0), (.5, 1.5), (-1.5, -.5))])[:0]+poly((50, 8), (92, 50), (50, 92), (8, 50)), "", 0)]),
 "D3": ("2 × 2 grid with crossed cells", "triangles", [(grid(2, 2, diag=lambda i, j: "x"), "", 0), (grid(2, 2, diag=lambda i, j: "" if (i, j) == (1, 1) else "x"), "", 0)]),
 "D4": ("grid with missing lines", "rectangles", [(grid(3, 3, drop=[("v", 1, 1)]), "", 0), (grid(3, 4, drop=[("h", 1, 1), ("v", 2, 3)]), "", 0)]),
 "D5": ("triangle with lines from the corners", "triangles", [(cev(2, 3), "", 0), (cev(1, 1, 2), "", 0)])}

# ---------------- counting by corner points ----------------
def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def key(p): return (round(p[0], 3)+0., round(p[1], 3)+0.)
def on(p, s): (a, b) = s; return abs(cross(a, b, p)) < .02*math.dist(a, b) and -1e-3 <= ((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/math.dist(a, b)**2 <= 1+1e-3
def meet(s, t):
    (a, b), (c, d) = s, t; D = (b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0])
    if abs(D) < 1e-7*math.dist(a, b)*math.dist(c, d)+1e-9: return None
    u = ((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/D; p = (a[0]+u*(b[0]-a[0]), a[1]+u*(b[1]-a[1])); return p if on(p, s) and on(p, t) else None
def analyse(L):
    V = []
    def add(p):
        for q in V:
            if math.dist(p, q) < .05: return q
        V.append(p); return p
    for s in L: add(s[0]); add(s[1])
    for s, t in combinations(L, 2):
        p = meet(s, t)
        if p: add(p)
    adj = {i: set() for i in range(len(V))}
    for s in L:
        I = sorted((i for i, p in enumerate(V) if on(p, s)), key=lambda i: math.dist(s[0], V[i]))
        for a, b in zip(I, I[1:]): adj[a].add(b); adj[b].add(a)
    J = {}                                               # j reachable from i in a straight line
    for i in adj:
        for n in adj[i]:
            a, b = i, n; J.setdefault(i, {})[b] = 1
            while True:
                nx = [c for c in adj[b] if c != a and abs(cross(V[a], V[b], V[c])) < .02*math.dist(V[a], V[b])*1 and (V[b][0]-V[a][0])*(V[c][0]-V[b][0])+(V[b][1]-V[a][1])*(V[c][1]-V[b][1]) > 0]
                if not nx: break
                a, b = b, nx[0]; J[i][b] = 1
    # small parts (faces): walk round every part, keep a point just inside
    ang = lambda i, j: math.atan2(V[j][1]-V[i][1], V[j][0]-V[i][0]); seen = set(); parts = []
    for i in adj:
        for j in adj[i]:
            if (i, j) in seen: continue
            cyc = []; a, b = i, j
            while (a, b) not in seen:
                seen.add((a, b)); cyc.append(a); o = ang(b, a); c = max(adj[b], key=lambda c: ((ang(b, c)-o-1e-9) % (2*math.pi), 0) if c != a or len(adj[b]) == 1 else (-1, 0)); a, b = b, c
            P = [V[k] for k in cyc]; A = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(P, P[1:]+P[:1]))/2
            if A > .5: m = mid(V[i], V[j]); d = math.dist(V[i], V[j]); parts.append((m[0]-(V[j][1]-V[i][1])/d*.3, m[1]+(V[j][0]-V[i][0])/d*.3))
    return V, J, parts
def inside(p, Q): s = [cross(a, b, p) for a, b in zip(Q, Q[1:]+Q[:1])]; return all(x > 0 for x in s) or all(x < 0 for x in s)
def count(L, what):
    V, J, parts = analyse(L); out = []
    if what == "lines":
        done = set(); d = Counter()
        for i in J:
            for j in J[i]:
                if len([1 for k in J[i] if abs(cross(V[i], V[j], V[k])) < .05*math.dist(V[i], V[j])]) and not any(k != i and abs(cross(V[i], V[j], V[k])) < .02*math.dist(V[i], V[j])*2 and j in J[k] and i in J[k] and (V[k][0]-V[i][0])*(V[j][0]-V[i][0])+(V[k][1]-V[i][1])*(V[j][1]-V[i][1]) < 0 for k in J) and not any(i in J and k in J[j] and abs(cross(V[i], V[j], V[k])) < .04*math.dist(V[i], V[j]) and (V[k][0]-V[j][0])*(V[j][0]-V[i][0])+(V[k][1]-V[j][1])*(V[j][1]-V[i][1]) > 0 for k in J[j]):
                    if frozenset((i, j)) not in done: done.add(frozenset((i, j))); dx, dy = abs(V[i][0]-V[j][0]), abs(V[i][1]-V[j][1]); d["level" if dy < .01 else "upright" if dx < .01 else "slanted"] += 1
        return len(done), d, sum(len(x) for x in [set(frozenset((i, j)) for i in J for j in J[i])])
    if what == "triangles":
        for i in J:
            for j in J[i]:
                for k in J[i]:
                    if i < j < k and k in J[j] and abs(cross(V[i], V[j], V[k])) > 1: out.append([V[i], V[j], V[k]])
    else:
        S4 = set()
        for p in J:
            for q in J[p]:
                for r in J[p]:
                    if q >= r or abs(cross(V[p], V[q], V[r])) < 1: continue
                    a, b = math.dist(V[p], V[q]), math.dist(V[p], V[r]); dot = (V[q][0]-V[p][0])*(V[r][0]-V[p][0])+(V[q][1]-V[p][1])*(V[r][1]-V[p][1])
                    if what != "parallelograms" and abs(dot) > .003*a*b or what == "squares" and abs(a-b) > .1: continue
                    s = (V[q][0]+V[r][0]-V[p][0], V[q][1]+V[r][1]-V[p][1]); t = next((i for i in J if math.dist(V[i], s) < .06), None)
                    if t is not None and t in J[q] and t in J[r]: S4.add(frozenset((p, q, r, t)))
        for s in S4: P = [V[i] for i in s]; c = (sum(p[0] for p in P)/4, sum(p[1] for p in P)/4); out.append(sorted(P, key=lambda p: math.atan2(p[1]-c[1], p[0]-c[0])))
    size = Counter(sum(inside(p, Q) for p in parts) for Q in out); return len(out), dict(sorted(size.items())), len(parts)


def errors(n, d, extra, what, g):
    one = what[:-1]; out = []
    if what == "lines":
        for k, c in d.items(): out.append((n-c, f"the {k} line{'s were' if c > 1 else ' was'} left out"))
        out += [(n-1, "one line was missed"), (n+1, "a line that goes on after a crossing was counted as two"), (n+2, "two lines that go on after a crossing were counted twice"), (n+3, "three lines that go on after a crossing were counted twice")]
    else:
        K = list(d); big = K[-1]; pt = lambda k: f"{k} part{'s' if k > 1 else ''}"
        out.append((d[K[0]], f"only the {what} made of {pt(K[0])} were counted"))
        if d[big] == 1: out.append((n-1, f"the largest {one} was forgotten"))
        mids = [(n-d[k], f"the {what} made of {pt(k)} were forgotten") for k in K[1:] if not (k == big and d[k] == 1)]; plus = [(n+d[k], f"the {what} made of {pt(k)} were counted twice") for k in K[1:]]; g.shuffle(mids); g.shuffle(plus); out += mids[:2]+plus[:2]
        if len(K) > 2: out.append((d[K[0]]+d[K[1]], f"only the {what} made of {pt(K[0])} and {pt(K[1])} were counted"))
        if extra != n: out.append((extra, "the small parts were counted, whatever their shape"))
        out += [(n+1, f"one {one} was counted twice"), (n-1, f"one {one} was missed"), (n+2, f"two {what} were counted twice"), (n-2, f"two {what} were missed")]
    u = {}; [u.setdefault(v, w) for v, w in out if v > 0 and v != n]; return list(u.items())


def build(q):
    for tid, (name, what, two) in F.items():
        for v, (L, f, par) in enumerate(two):
            g = random.Random(f"count-{tid}-{v}"); n, d, extra = count(L, what); E = errors(n, d, extra, what, g); head = E[:3]; rest = E[3:]; pick = (head+rest)[:4] if v else (E[:2]+E[2:][::1])[:4]
            if f: r = f.format(r=n, n=par); assert str(n) in r
            if what == "lines": me = "A line that goes straight on through a crossing is one line. By direction: "+", ".join(f"{k}: {c}" for k, c in d.items())+f". Total {n}."
            else: me = (f"{r} Check by" if f else "Count by")+" the number of small parts: "+", ".join(f"{k} part{'s' if k > 1 else ''}: {c}" for k, c in d.items())+f". Total {n}."
            txt = "What is the least number of straight lines needed to draw the figure?" if what == "lines" else f"How many {what} are there in the figure?"
            q(tid, "C", name, [("", [dict(id="f", k="prim", x=0, y=0, d=[("l", *a, *b, 2.4) for a, b in L])])], str(n), [(str(a), w) for a, w in pick], me, text=txt, data=what)
