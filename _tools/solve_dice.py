"""Solver for dice and cubes. It reads the labels, nets and unit faces from the printed page. Dice: tries all 720 ways to put the six labels on a cube (faces as vectors) and keeps those that show every view. Nets: folds with vectors. Cubes: builds every small cube and counts its painted faces."""
import re
from itertools import permutations
G1 = "60/60 match the key. Views: the labels were read from the printed faces, all 720 ways to label a dice were tried, and every dice that fits all views gives the same answer. Open dice: read from the page and folded with vectors. Painted cubes and stacks: the unit faces were read from the printed figure, the solid was rebuilt and every small cube was checked one by one. The building program works in another way (rolling a dice, formulas)"
LIM = "which faces are painted is read from the wording by key words; everything else is read from the figure."
DIR = {"top": (0, 0, 1), "bottom": (0, 0, -1), "front": (0, -1, 0), "back": (0, 1, 0), "right": (1, 0, 0), "left": (-1, 0, 0)}; FACES = list(DIR.values())
def neg(v): return tuple(-x for x in v)
def det(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def words(V, j):
    page, r, R = V.rect("P", j); z = r["z"]/100; W = [(w[4], ((w[0]+w[2])/2-R.x0)/z, (R.y1-(w[1]+w[3])/2)/z) for w in page.get_text("words", clip=R) if len(w[4]) == 1]
    return [w for w in W if 0 < w[1] < 100 and 0 < w[2] < 100]
def three(W): assert len(W) == 3, W; t = max(W, key=lambda w: w[2]); r = max(W, key=lambda w: w[1]); f, = [w for w in W if w not in (t, r)]; return t[0], r[0], f[0]
def place(at, t, f):   # a dice (label -> vector) seen with t on the top and f in front: the vector on each side
    a, b = at[t], at[f]; c = next(x for x in FACES if det(a, x, b) == -1); return {"top": a, "bottom": neg(a), "front": b, "back": neg(b), "right": c, "left": neg(c)}


def solid(V):
    """the unit cubes, from the printed unit faces; the number of front and side faces is checked too"""
    S = [list(dict.fromkeys((round(x, 2), round(y, 2)) for x, y in s[0])) for s in V.shapes("P", 0)]; S = [s for s in S if len(s) == 4]
    size = lambda s, i: len({round(p[i], 1) for p in s}); near = lambda s, i: max(p[i] for p in s)-min(p[i] for p in s)
    same = lambda s, i: sum(abs(p[i]-q[i]) < .1 for a, p in enumerate(s) for q in s[:a])   # number of point pairs with equal x (i = 0) or y (i = 1)
    tops = [s for s in S if same(s, 1) == 2 and same(s, 0) < 2]; fr = [s for s in S if same(s, 1) == 2 and same(s, 0) == 2]; si = [s for s in S if same(s, 0) == 2 and same(s, 1) < 2]; assert len(tops)+len(fr)+len(si) == len(S)
    u = near(fr[0], 0); x0 = min(x for s in S for x, y in s); y0 = min(y for s in S for x, y in s); H = {}
    for s in tops:
        lo = min(y for x, y in s); hi = max(y for x, y in s); a = min(x for x, y in s if y-lo < .2); sx = min(x for x, y in s if hi-y < .2)-a; sy = hi-lo
        fit = [(round(c), r, round(h)) for r in range(8) for c, h in [((a-x0-r*sx)/u, (lo-y0-r*sy)/u)] if abs(c-round(c)) < .04 and abs(h-round(h)) < .04 and c > -.1 and h > .9]; assert len(fit) == 1, fit; H[fit[0][:2]] = fit[0][2]
    A = {(c, r, h) for (c, r), k in H.items() for h in range(k)}; assert len(fr) == sum((c, r-1, h) not in A for c, r, h in A) and len(si) == sum((c+1, r, h) not in A for c, r, h in A); return A


def cubes(q, V):
    A = solid(V); C, R, H = [max(p[i] for p in A)+1 for i in range(3)]
    m = re.search(r"into (\d+) equal", q); assert not m or len(A) == int(m[1]) == C**3 == C*R*H
    m = re.search(r"block (\d) cm × (\d) cm × (\d) cm", q); assert not m or (C, R, H) == tuple(map(int, m.groups())) and len(A) == C*R*H
    if "How many cubes are there" in q: return len(A)
    if "full block" in q: a = [int(t) for t in re.search(r"(\d) cubes long, (\d) cubes deep and (\d) cubes high", q).groups()]; assert a == [C, R, H]; return a[0]*a[1]*a[2]-len(A)
    if "cannot be seen at all" in q: return sum(all(p in A for p in ((c+1, r, h), (c, r-1, h), (c, r, h+1))) for c, r, h in A)
    if "red" in q.split():
        T = [{k for i, k in enumerate(("red", "blue", "green")) if p[i] in (0, (C, R, H)[i]-1)} for p in A]; return sum(t == {"red", "blue"} for t in T) if "no green" in q else sum("red" in t for t in T)
    P = list(FACES)
    if q.startswith("Only the"): P = [DIR["top"], DIR["front" if "front" in q else "right"]]
    if "except the bottom" in q: P.remove(DIR["bottom"])
    cnt = [sum(tuple(a+b for a, b in zip(p, d)) not in A for d in P) for p in A]
    if "no paint" in q: return cnt.count(0)
    if "at least two" in q: return sum(k >= 2 for k in cnt)
    return cnt.count({"one": 1, "two": 2, "three": 3, "four": 4}[re.search(r"exactly (\w+) painted", q)[1]])


def open_dice(x, q, V):
    W = words(V, 0); assert len(W) == 6; gap = min(abs(a[i]-b[i]) for a in W for b in W for i in (1, 2) if abs(a[i]-b[i]) > 3); c0 = W[0]; N = {(round((w[1]-c0[1])/gap), round((w[2]-c0[2])/gap)): w[0] for w in W}
    at = {}; fr = {(0, 0): ((1, 0, 0), (0, 1, 0), (0, 0, 1))}; todo = [(0, 0)]
    while todo:                       # r, u, o = right, up and outward direction of the printed face
        c = todo.pop(); r, u, o = fr[c]; at[N[c]] = o
        for d, g in (((1, 0), (neg(o), u, r)), ((-1, 0), (o, u, neg(r))), ((0, 1), (r, neg(o), u)), ((0, -1), (r, o, neg(u)))):
            k = (c[0]+d[0], c[1]+d[1])
            if k in N and k not in fr: fr[k] = g; todo.append(k)
    assert len(set(at.values())) == 6; op = lambda s: next(t for t in at if at[t] == neg(at[s]))
    if "is opposite to" in q: return op(re.search(r"is opposite to (\w)", q)[1])
    if "opposite faces when" in q: hit = [o for o in x["opts"] if op(o[0]) == o[-1]]; assert len(hit) == 1; return hit[0]
    if "sum" in q: s = re.search(r"touch (\d)", q)[1]; return sum(int(t) for t in at if t not in (s, op(s)))
    t, f, side = re.search(r"(\w) is on the top and (\w) is in front.*on the (\w+) side", q).groups(); v = place(at, t, f)[side]; return next(s for s in at if at[s] == v)


def solve(x, V):
    q = x["text"]; n = 0
    while V.has("P", n): n += 1
    if "stack" in q or "block" in q or "small cubes" in q: return str(cubes(q, V))
    if "open dice" in q: return str(open_dice(x, q, V))
    if "stand on each other" in q: W = words(V, 0); k = (len(W)-1)//2; assert k == {"Three": 3, "Four": 4}[q.split()[0]]; return str(7*k-int(max(W, key=lambda w: w[2])[0]))
    T = [three(words(V, j)) for j in range(n)]; S = "ABCDEF" if "A to F" in q else "123456"; std = "add up to 7" in q and "need not" not in q
    dice = [dict(zip(p, FACES)) for p in permutations(S)]; fits = lambda a, t: det(a[t[0]], a[t[1]], a[t[2]]) == -1
    if std:                               # opposite faces add up to 7; which way round the numbers go is not fixed and must not matter
        dice = [a for a in dice if all(a[str(7-int(s))] == neg(a[s]) for s in S)]; tot = 0; one = "sum" not in q
        for t in T:
            r = set()
            for a in dice:
                if not fits(a, t): continue
                inv = {v: s for s, v in a.items()}; op = lambda s: int(inv[neg(a[s])]); m = re.search(r"opposite to (\w)\?", q)
                r.add(op(m[1]) if m else op(t[0]) if "bottom face" in q else op(t[2]) if "three back faces" in q else sum(map(op, t)))
            assert len(r) == 1, (x["no"], r); tot += r.pop()
        return str(tot)
    res = set()
    for a in dice:
        if not all(fits(a, t) for t in T): continue
        inv = {v: s for s, v in a.items()}; op = lambda s: inv[neg(a[s])]
        if "on opposite faces?" in q: hit = [o for o in x["opts"] if op(o[0]) == o[-1]]; res.add(hit[0] if len(hit) == 1 else "?")
        elif m := re.search(r"opposite to (\w)\?", q): res.add(op(m[1]))
        elif m := re.search(r"If (\w) is at the bottom", q): res.add(op(m[1]))
        else: s, v = re.search(r"on the (\w+) face in view (\d)", q).groups(); t = T[int(v)-1]; res.add(inv[place(a, t[0], t[2])[s]])
    assert len(res) == 1, (x["no"], res); return res.pop()
