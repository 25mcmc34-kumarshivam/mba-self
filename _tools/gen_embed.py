"""Topic 07 Embedded Figure: closed outlines on a 6 x 6 lattice (level, upright and 45 degree sides). F: which figure contains X. R: which outline is hidden in X. 30 outlines x 2."""
import random
NAME = "Embedded Figure"; SHORT = "embed"; KIND = "N"; SIZES = (25, 25); SHOWZ = 25; OGAP = 2; N = 6
PATTERN = "MAH-CET format, as in Q11 and Q20 of the paper: figure (X), four figures (a) to (d) and 'None of these'. Choices are printed in the paper's own order: (A) b, (B) c, (C) a, (D) d, (E) None of these."
FORMATS = "Type 1 (45 questions): find the figure that contains the outline (X). Type 2 (15 questions): find the outline that is contained in figure (X). The outline may be turned by 90° or 180°."
DIRS = {"F": "Figure (X) is hidden in one of the figures (a) to (d): all its sides are there, in the same shape and size. It may be turned, but it is not turned over. Select that figure. If it is hidden in none of them, choose 'None of these'.",
        "R": "One of the figures (a) to (d) is hidden in figure (X): all its sides are there, in the same shape and size. It may be turned, but it is not turned over. Select it. If none of them is hidden in (X), choose 'None of these'."}
SEC = {"easy": "Simple outlines, not turned, few extra lines.", "medium": "CET level: outlines of 4 to 8 sides, some turned.", "difficult": "Turned outlines among many lines; the wrong figures have one side missing or the outline turned over."}
O = {"E1": ("right triangle", "(0,0),(3,0),(0,3)"), "E2": ("triangle with two equal slanted sides", "(0,0),(4,0),(2,2)"), "E3": ("trapezium with equal slanted sides", "(0,0),(4,0),(3,1),(1,1)"), "E4": ("L-shape", "(0,0),(2,0),(2,1),(1,1),(1,3),(0,3)"), "E5": ("house shape", "(0,0),(2,0),(2,2),(1,3),(0,2)"),
 "M1": ("parallelogram", "(0,0),(2,0),(4,2),(2,2)"), "M2": ("trapezium with two right angles", "(0,0),(3,0),(1,2),(0,2)"), "M3": ("step-shaped band", "(0,0),(2,0),(2,1),(3,1),(3,2),(1,2),(1,1),(0,1)"), "M4": ("arrowhead band", "(0,0),(1,0),(3,2),(1,4),(0,4),(2,2)"), "M5": ("staircase", "(0,0),(3,0),(3,1),(2,1),(2,2),(1,2),(1,3),(0,3)"),
 "M6": ("T-shape", "(1,0),(2,0),(2,2),(3,2),(3,3),(0,3),(0,2),(1,2)"), "M7": ("thick arrow", "(0,1),(2,1),(2,0),(4,2),(2,4),(2,3),(0,3)"), "M8": ("rectangle with a cut corner", "(0,0),(3,0),(3,1),(2,2),(0,2)"), "M9": ("long six-sided figure", "(1,0),(3,0),(4,1),(3,2),(1,2),(0,1)"), "M10": ("U-shape", "(0,0),(3,0),(3,2),(2,2),(2,1),(1,1),(1,2),(0,2)"),
 "M11": ("rectangle with a V-cut on the long side", "(0,0),(4,0),(4,2),(3,2),(2,1),(1,2),(0,2)"), "M12": ("pennant with two tails", "(0,0),(4,0),(3,1),(4,2),(0,2)"), "M13": ("pistol shape", "(0,0),(1,0),(2,1),(4,1),(4,2),(0,2)"), "M14": ("half arrow", "(0,0),(1,0),(1,2),(2,2),(0,4)"), "M15": ("blade shape", "(0,0),(4,0),(4,1),(1,1)"),
 "M16": ("hook", "(0,0),(3,0),(3,3),(2,3),(2,1),(1,1)"), "M17": ("rectangle with a notch on the short side", "(0,0),(3,0),(3,2),(0,2),(1,1)"), "M18": ("slide shape", "(0,0),(3,0),(3,1),(2,1),(0,3)"), "M19": ("roof with a chimney", "(0,0),(4,0),(3,1),(3,2),(2,2)"), "M20": ("loaf shape", "(0,0),(4,0),(4,1),(3,2),(1,2),(0,1)"),
 "D1": ("tick mark", "(0,1),(1,0),(4,3),(3,3),(1,1),(0,2)"), "D2": ("boat with a sail", "(0,1),(1,0),(3,0),(4,1),(3,1),(1,3),(1,1)"), "D3": ("hammer", "(1,0),(2,0),(2,2),(3,2),(3,3),(1,3),(0,2),(1,2)"), "D4": ("crown", "(0,0),(4,0),(4,2),(3,1),(2,2),(1,1),(0,2)"), "D5": ("bent band", "(0,0),(2,0),(3,1),(4,1),(4,2),(2,2),(1,1),(0,1)")}
RTID = {"E4", "E5", "M1", "M3", "M6", "M8", "M10", "M13", "M4", "M16", "M18", "M5", "M20", "D3", "D5"}   # the second question is of type R
NONE = {"E2": 1, "E4": 0, "M2": 1, "M5": 0, "M7": 1, "M9": 0, "M12": 1, "M13": 1, "M15": 0, "M18": 1, "D2": 1, "D4": 0}
PYQ_SIG = {11: {"R", "sides 8", "slanted 4", "inward 3", "unturned", "o:zigzag strip"}, 20: {"F", "sides 4", "slanted 2", "inward 1", "turned", "o:dart"}}
DD = [(1, 0), (0, 1), (1, 1), (1, -1)]


def sgn(v): return (v > 0)-(v < 0)
def unit(a, b):   # unit edges of one side, each as (left/lower point, direction)
    dx, dy = b[0]-a[0], b[1]-a[1]; n = max(abs(dx), abs(dy)); assert dx == 0 or dy == 0 or abs(dx) == abs(dy), (a, b); d = (sgn(dx), sgn(dy)); out = set()
    for i in range(n): p = (a[0]+i*d[0], a[1]+i*d[1]); out.add((p, d) if d in DD else ((p[0]+d[0], p[1]+d[1]), (-d[0], -d[1])))
    return out
def sides(P): return list(zip(P, P[1:]+P[:1]))
def edges(P): return set().union(*(unit(a, b) for a, b in sides(P)))
def norm(P): mx, my = min(p[0] for p in P), min(p[1] for p in P); return [(p[0]-mx, p[1]-my) for p in P]
def rot(P, r):
    for _ in range(r % 4): P = [(y, -x) for x, y in P]
    return norm(P)
def mir(P): return norm([(-x, y) for x, y in P])
def move(P, dx, dy): return [(x+dx, y+dy) for x, y in P]
def ext(P): return max(p[0] for p in P), max(p[1] for p in P)
def key(P): return min(tuple(sorted(edges(rot(P, r)))) for r in range(4))
def chiral(P): return key(P) != key(mir(P))
def places(P):
    for r in range(4):
        Q = rot(P, r); w, h = ext(Q)
        for i in range(N+1-w):
            for j in range(N+1-h): yield r, move(Q, i, j)
def found(P, E): return [(r, Q) for r, Q in places(P) if edges(Q) <= E]
BORDER = edges([(0, 0), (N, 0), (N, N), (0, N)])
def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def simple(P):
    n = len(P)
    if len(set(P)) < n: return False
    E = [unit(a, b) for a, b in sides(P)]
    if len(set().union(*E)) < sum(map(len, E)): return False
    pts = [p for a, b in sides(P) for p in pts_on(a, b)[:-1]]
    if len(set(pts)) < len(pts): return False
    diag = {}                                        # two diagonals of one cell cross
    for p, d in edges(P):
        if d[0] and d[1]:
            c = (p[0], min(p[1], p[1]+d[1]))
            if c in diag: return False
            diag[c] = 1
    return all(cross(P[i-1], P[i], P[(i+1) % n]) != 0 for i in range(n))
def pts_on(a, b): n = max(abs(b[0]-a[0]), abs(b[1]-a[1])); return [(a[0]+i*sgn(b[0]-a[0]), a[1]+i*sgn(b[1]-a[1])) for i in range(n+1)]
def variants(P):
    if len(P) == 3: return var1(P)
    A = var1(P); u = {key(Q): Q for Q in A}; [u.setdefault(key(R), R) for Q in A for R in var1(Q) if key(R) != key(P)]; return list(u.values())
def var1(P):   # the same kind of outline with other side lengths
    n = len(P); out = []
    for i in range(n):
        for m in range(1, n-1):
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                Q = list(P)
                for k in range(m): t = (i+k) % n; Q[t] = (P[t][0]+d[0], P[t][1]+d[1])
                if any(a == b or not (a[0] == b[0] or a[1] == b[1] or abs(a[0]-b[0]) == abs(a[1]-b[1])) for a, b in sides(Q)): continue
                if [(sgn(b[0]-a[0]), sgn(b[1]-a[1])) for a, b in sides(Q)] != [(sgn(b[0]-a[0]), sgn(b[1]-a[1])) for a, b in sides(P)]: continue   # same corners, other lengths
                Q = norm(Q)
                if simple(Q) and max(ext(Q)) <= 5 and key(Q) != key(P): out.append(Q)
    if n == 3: k = max(abs(b[0]-a[0]) for a, b in sides(P)); out += [norm([(x*m//k, y*m//k) for x, y in norm(P)]) for m in range(2, 6) if m != k and all(x*m % k == 0 and y*m % k == 0 for x, y in norm(P))]
    u = {}; [u.setdefault(key(Q), Q) for Q in out]; return list(u.values())

def inside(p): return 0 <= p[0] <= N and 0 <= p[1] <= N
def host(g, P, forbid, total):
    """A figure with many lines: outer square + outline P + its sides made longer + extra lines. forbid = unit edges that must stay away."""
    E = BORDER | edges(P); E -= forbid; order = sides(P); g.shuffle(order)
    def nodes(): return {q for p, d in E for q in (p, (p[0]+d[0], p[1]+d[1]))}
    def ray(p, d, stop):
        path = []; q = p
        while True:
            n = (q[0]+d[0], q[1]+d[1]); ed = (q, d) if d in DD else (n, (-d[0], -d[1]))
            if not inside(n) or ed in E: break
            if ed in forbid: return []
            path.append(ed); q = n
            if n in stop and g.random() < .55: break
        return path if q in stop else []
    for a, b in order:
        d = (sgn(b[0]-a[0]), sgn(b[1]-a[1]))
        for p, dd in ((b, d), (a, (-d[0], -d[1]))):
            if g.random() < .5 and len(E)-len(BORDER) < total: E |= set(ray(p, dd, nodes()))
    for _ in range(400):
        if len(E)-len(BORDER) >= total: break
        nd = nodes(); p = g.choice(sorted(nd)); d = g.choice([(1, 0), (-1, 0), (0, 1), (0, -1)]+[(1, 1), (-1, -1), (1, -1), (-1, 1)]*2); E |= set(ray(p, d, nd))
    # no free ends inside: every inner point with lines has at least two
    return E
def free_ends(E):
    c = {}
    for p, d in E:
        for q in (p, (p[0]+d[0], p[1]+d[1])): c[q] = c.get(q, 0)+1
    return sum(v == 1 for v in c.values())
K = 14; M0 = 8
def segs(E):   # unit edges joined to long lines
    E = set(E); out = []
    for d in DD:
        S = {p for p, dd in E if dd == d}
        for p in sorted(S):
            if (p[0]-d[0], p[1]-d[1]) in S: continue
            q = p
            while q in S: q = (q[0]+d[0], q[1]+d[1])
            out.append((p, q))
    return out
def draw(E, w=2.6, bold=None, off=(0, 0)):
    f = lambda p: (M0+K*p[0]+off[0], M0+K*p[1]+off[1]); d = [("l", *f(a), *f(b), w) for a, b in segs(E)]+([("l", *f(a), *f(b), 6.5) for a, b in segs(bold)]+[("c", *f(a), .4, 1) for a, _ in segs(bold)] if bold else []); return [dict(id="h", k="prim", x=0, y=0, d=d)]
def outline(P): w, h = ext(P); return draw(edges(P), 3.2, off=((N-w)*K/2, (N-h)*K/2))
TURN = {0: "It is not turned.", 1: "It is turned by 90° clockwise.", 2: "It is turned by 180°.", 3: "It is turned by 90° anticlockwise."}
def inward(P): n = len(P); s = sum(a[0]*b[1]-b[0]*a[1] for a, b in sides(P)); return sum(cross(P[i-1], P[i], P[(i+1) % n])*s < 0 for i in range(n))
def feature(P):
    sl = sum(a[0] != b[0] and a[1] != b[1] for a, b in sides(P)); k = inward(P); t = f"The outline has {len(P)} sides, {sl or 'none'} of them slanted"
    return t+(f", and {k} corner{'s' if k > 1 else ''} pointing inwards: look for {'one of these' if k > 1 else 'this'} first." if k else ": start from the longest side and follow the corners in order.")


def build(q):
    for tid, (name, s) in O.items():
        P0 = norm(list(eval("["+s+"]"))); assert simple(P0), tid
        seen = set()
        for v in (0, 1):
            g = random.Random(f"embed-{tid}-{v}"); loose = g.random() < .25; R = v == 1 and tid in RTID; nn = NONE.get(tid) == v; dc = tid[0]; total = {"E": (17, 21), "M": (25, 31), "D": (32, 37)}[dc]
            for att in range(3000):
                P = rot(P0 if g.random() < .5 else mir(P0), g.randrange(4)); tr = 0 if dc == "E" else g.choice([0, 0, 1, 2, 3]) if dc == "M" else g.choice([1, 1, 2, 3])
                if edges(P) and frozenset(edges(P)) in seen: continue
                def put(A, gap=False, turn=None):
                    for _ in range(60):
                        Q = rot(A, g.randrange(4) if turn is None else turn); w, h = ext(Q); Q = move(Q, g.randint(0, N-w), g.randint(0, N-h)); fb = set()
                        if gap: a, b = g.choice(sides(Q)); u = sorted(unit(a, b)-BORDER); fb = set(u if len(u) < 3 else g.sample(u, 2))
                        if gap and not fb: continue
                        E = host(g, Q, fb, g.randint(*total))
                        if not gap and g.random() < .5:   # a loose end also in good figures, so that loose ends give nothing away
                            p = g.choice(sorted({z for z, _ in E if 0 < z[0] < N and 0 < z[1] < N})); d = g.choice(DD); E |= {((p[0]+i*d[0], p[1]+i*d[1]), d) for i in range(g.choice([1, 2])) if inside((p[0]+(i+1)*d[0], p[1]+(i+1)*d[1]))}
                        if free_ends(E) > 1 or len(E)-len(BORDER) < total[0]: continue
                        return E, Q
                    return None
                need = 4 if nn else 3
                if not R:
                    good = put(P, turn=tr)
                    if not good or len({frozenset(edges(Q)) for _, Q in found(P, good[0])}) > (1 if dc != "E" else 3) or not nn and (free_ends(good[0]) > 0) != loose: continue
                    wr = [("gap", P, f"the outline is nearly there, but one side is broken or missing")]*2+([("mir", mir(P), "only the outline turned over (mirror image) is there")] if chiral(P) else [])+[("var", V, "a similar outline is there, but its sides have other lengths") for V in (lambda L: g.sample(L, min(2, len(L))))([V for V in variants(P) if key(V) != key(mir(P))])]
                    head = wr[:1]+[w for w in wr if w[0] == "mir"]; rest = [w for w in wr[1:] if w[0] != "mir"]; g.shuffle(rest); pick = (head+rest+wr[:1]*2)[:need]; W = []
                    for kd, A, why in pick:
                        for _ in range(60):
                            h = put(A, gap=kd == "gap")
                            if h and not found(P, h[0]) and all(len(h[0] ^ z) > 12 for z in [good[0]]+[w[0] for w in W]): W.append((h[0], why)); break
                    if len(W) < need: continue
                    seen.add(frozenset(edges(P))); stem, ans, wrong = outline(P), draw(good[0]), [(draw(E), why) for E, why in W]
                    me = feature(P)+(" In every figure at least one side does not fit, also after turning the outline by 90° and 180°." if nn else f" The bold lines show it in the figure. {TURN[tr]}"); show = None if nn else [("(X)", stem), ("found", draw(good[0], 1.4, bold=edges(good[1])))]
                else:
                    good = put(P, turn=tr)
                    if not good or len({frozenset(edges(Q)) for _, Q in found(P, good[0])}) > (1 if dc != "E" else 3): continue
                    E = good[0]; bad = [(mir(P), "this is the hidden outline turned over (its mirror image)")] if chiral(P) else []
                    L = [(V, "nearly the hidden outline, but some sides are longer or shorter; this size is not in (X)") for V in variants(P) if key(V) != key(mir(P))]; g.shuffle(L); bad += L; W = []
                    if nn: U = P; P = None
                    for A, why in bad:
                        if not found(A, E) and all(key(A) != key(B) for B, _ in W): W.append((A, why if not nn or "nearly" not in why else why.replace("the hidden outline", "a hidden outline"))); 
                        if len(W) == need: break
                    if len(W) < need: continue
                    stem, ans, wrong = draw(E), None if nn else outline(P), [(outline(A), why) for A, why in W]; P = P or U
                    me = (feature(P) if not nn else "Try each outline in all four positions: at least one of its sides is always missing in (X).")+(" The outline that is really there is shown in bold; all four figures differ from it." if nn else f" The bold lines show it in figure (X). {TURN[tr]}"); show = [("in (X)", draw(E, 1.4, bold=edges(good[1])))]
                break
            else: raise SystemExit(f"no figure for {tid} {v}")
            sl = sum(a[0] != b[0] and a[1] != b[1] for a, b in sides(P))
            q(tid, "R" if R else "F", name, [("(X)", stem)], None if nn else ans, wrong, me, sig={"R" if R else "F", f"sides {len(P)}", f"slanted {sl}", f"inward {inward(P)}", "turned" if tr else "unturned", "o:"+name}, show=show)
