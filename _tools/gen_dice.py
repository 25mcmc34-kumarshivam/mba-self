"""Topic 10 Dice and Cube: views of a dice, nets, painted cubes and cube stacks; 30 question types x 2. The dice here is a list of six labels that is rolled (two roll moves)."""
import random
NAME = "Dice and Cube"; SHORT = "dice"; KIND = "T"; SIZES = (22, 10); NOPYQ = 1; PYQ_SIG = {}; FRAME = False
PATTERN = "This paper has no question of this type (no pattern in this paper). Standard exam form: views of a dice, an open dice (net), a painted cube or a stack of cubes, with five answers."
FORMATS = "Opposite or hidden faces from views (14), standard dice (8), open dice (12), painted cubes (16), cube stacks (10)."
DIRS = {"C": "All views of one question show the same dice. The front, the top and the right side can be seen. In a stack, every cube stands on the table or on another cube."}
SEC = {"easy": "One rule or one short count.", "medium": "CET level: two views, open dice, or one formula.", "difficult": "Turned views, folding with left and right, or uneven painting."}
U, D, F, B, R, L = range(6); POS = ["top", "bottom", "front", "back", "right", "left"]; OPP = [1, 0, 3, 2, 5, 4]
def yaw(d): return [d[U], d[D], d[L], d[R], d[F], d[B]]           # turn about the upright axis: front goes to the right side, right to the back
def roll(d): return [d[F], d[B], d[D], d[U], d[R], d[L]]          # roll away from the reader: front goes to the top, top to the back
def every(d):
    S = [list(d)]
    for x in S:
        for y in (yaw(x), roll(x)):
            if y not in S: S.append(y)
    assert len(S) == 24; return S


# ---------------- drawing ----------------
def fig(p): return [dict(id="f", k="prim", x=0, y=0, d=p)]
def cube(t, r, f, x=5, y=5, u=62, txt=27, side=.72, deep=0):
    a, b = (deep*u, deep*u) if deep else (.45*u, .4*u)
    P = [("p", [(x, y), (x+u, y), (x+u, y+u), (x, y+u)], 0, 2.2), ("p", [(x, y+u), (x+u, y+u), (x+u+a, y+u+b), (x+a, y+u+b)], 0, 2.2), ("p", [(x+u, y), (x+u+a, y+b), (x+u+a, y+u+b), (x+u, y+u)], 0, 2.2)]
    for s, cx, cy, z in ((f, x+u/2, y+u/2, txt), (t, x+(u+a)/2, y+u+b/2, txt*.72), (r, x+u+a/2, y+(u+b)/2, txt*side)):
        if s: P.append(("t", cx, cy, z*u/62, str(s)))
    return P
def view(d): return fig(cube(d[U], d[R], d[F]))
def tower(V): u = 24 if len(V) == 3 else 19; return fig([q for i, d in enumerate(V) for q in cube(d[U] if i == len(V)-1 else "", d[R], d[F], 20, 3+i*u, u, 38, .85, .8)])
def net(cells, lab):
    X = [c[0] for c in cells]; Y = [c[1] for c in cells]; w, h = max(X)-min(X)+1, max(Y)-min(Y)+1; z = min(92/w, 92/h, 25); x0, y0 = 4-min(X)*z, 50-(h/2+min(Y))*z
    return fig([q for (a, b), s in zip(cells, lab) for q in (("p", [(x0+a*z, y0+b*z), (x0+a*z+z, y0+b*z), (x0+a*z+z, y0+b*z+z), (x0+a*z, y0+b*z+z)], 0, 2.2), ("t", x0+a*z+z/2, y0+b*z+z/2, z*.55, s))])
def block(H, painted=()):   # H[r][c] heights, r = 0 in front; only the unit faces that can be seen
    n, m, t = len(H[0]), len(H), max(map(max, H)); u = min(92/(n+.45*m), 92/(t+.4*m), 30); a, b = .45*u, .4*u; x0 = 4; y0 = 50-(t*u+m*b)/2; P = []; Q = lambda c, r, h: (x0+c*u+r*a, y0+h*u+r*b); W = 1.8
    for r in reversed(range(m)):
        for c in range(n):
            k = H[r][c]; fr = H[r-1][c] if r else 0; ri = H[r][c+1] if c+1 < n else 0; assert fr <= k and ri <= k
            for h in range(fr, k): P.append(("p", [Q(c, r, h), Q(c+1, r, h), Q(c+1, r, h+1), Q(c, r, h+1)], 3 if F in painted else 0, W))
            for h in range(ri, k): P.append(("p", [Q(c+1, r, h), Q(c+1, r+1, h), Q(c+1, r+1, h+1), Q(c+1, r, h+1)], 3 if R in painted else 0, W))
            P.append(("p", [Q(c, r, k), Q(c+1, r, k), Q(c+1, r+1, k), Q(c, r+1, k)], 3 if U in painted else 0, W))
    return fig(P)


# ---------------- nets ----------------
CROSS = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)]; ROWA = [(0, 1), (1, 1), (2, 1), (3, 1), (0, 0), (2, 2)]; ROWB = [(0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (2, 2)]; ROWC = [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (0, 0)]
TEE = [(0, 2), (1, 2), (2, 2), (1, 1), (1, 0), (1, -1)]; ROWD = [(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (1, 0)]
STAIR = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)]; TWO = [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)]; S3 = [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (2, 2)]; S4 = [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2)]
def fold(cells, lab):   # roll an empty cube over the net; the side that comes down takes the label. The print is outside, so left and right change at the end
    at = {cells[0]: list(range(6))}; got = {}; todo = [cells[0]]; by = dict(zip(cells, lab))
    east = lambda s: [s[L], s[R], s[F], s[B], s[U], s[D]]; north = lambda s: [s[F], s[B], s[D], s[U], s[R], s[L]]
    west = lambda s: east(east(east(s))); south = lambda s: north(north(north(s)))
    while todo:
        c = todo.pop(); got[at[c][D]] = by[c]
        for (dx, dy), f in (((1, 0), east), ((-1, 0), west), ((0, 1), north), ((0, -1), south)):
            n = (c[0]+dx, c[1]+dy)
            if n in by and n not in at: at[n] = f(at[c]); todo.append(n)
    assert len(got) == 6; d = [got[i] for i in range(6)]; return d[:4]+[d[L], d[R]]


AF, N6 = list("ABCDEF"), list("123456"); NOT7 = " Opposite faces need not add up to 7."
def rnd(tid, v): return random.Random(f"dice-{tid}-{v}")
def pair(d): return {d[i]: d[OPP[i]] for i in range(6)}
def seen(d): return {d[U], d[R], d[F]}
def clock(d, x): s = [d[U], d[R], d[F]]; i = s.index(x); return s[(i+1) % 3], s[(i+2) % 3]     # top, right, front is clockwise round the corner
def die(g, S):
    while True:
        d = S[:]; g.shuffle(d)
        if not (S == N6 and any(int(a)+int(b) == 7 for a, b in pair(d).items())): return d
def stemv(vs): return [(f"View {i+1}" if len(vs) > 1 else "", view(d)) for i, d in enumerate(vs)]
def adj(x, views, ans, S):
    out = []
    for s in S:
        if s in (x, ans): continue
        k = next((i+1 for i, w in enumerate(views) if {x, s} <= seen(w)), 0); out.append((s, f"{s} touches {x}"+(f": both are seen in view {k}" if k else "; it is one of the four faces round it")))
    return out


def views(emit):
    TYPES = (("E5", "two views with two common faces"), ("M1", "two views, common face in the same place"), ("M2", "two views, common face in different places"), ("M3", "three views"), ("M18", "bottom face of a view"), ("M19", "pair of opposite faces"), ("D2", "back or left face of a view"))
    for v in (0, 1):
        S = [AF, N6][v]; more = NOT7 if v else ""; w1 = "number" if v else "letter"; head = f"The six faces carry {S[0]} to {S[-1]}.{more} "
        for tid, name in TYPES:
            g = rnd(tid, v); d = die(g, S); E = every(d); p = pair(d); slot = lambda w, x: [w[U], w[R], w[F]].index(x)
            if tid == "M3":
                x = g.choice(S)
                while True:
                    vs = g.sample([w for w in E if x in seen(w)], 2)+[g.choice([w for w in E if x not in seen(w)])]; s = seen(vs[0]) | seen(vs[1])
                    if len(s) == 5: break
                ans = p[x]; g.shuffle(vs)
                emit(tid, name, stemv(vs), ans, adj(x, vs, ans, S), f"Two views show {x}. The faces seen next to it there are {', '.join(sorted(s-{x}))}: these are its four neighbours. The only one left is {ans}.", f"{head}Which {w1} is on the face opposite to {x}?"); continue
            while True:
                a, b = g.sample(E, 2); c = seen(a) & seen(b)
                if tid == "E5":
                    if len(c) == 2: break
                elif len(c) == 1:
                    x, = c; same = slot(a, x) == slot(b, x)
                    if tid in ("M18", "M19") or same == (tid == "M1"): break
            vs = [a, b]
            if tid == "E5":
                x, = seen(a)-c; ans = p[x]
                emit(tid, name, stemv(vs), ans, adj(x, vs, ans, S), f"{' and '.join(sorted(c))} are seen in both views. Only two faces touch both of them, {x} in one view and {ans} in the other, and these two lie on opposite sides.", f"{head}Which {w1} is opposite to {x}?"); continue
            a1, a2 = clock(a, x); b1, b2 = clock(b, x); left, = set(S)-seen(a)-seen(b); assert p[a1] == b1 and p[a2] == b2 and p[x] == left
            rule = f"Common face: {x}. Go clockwise round the corner from {x}: view 1 gives {x}, {a1}, {a2}; view 2 gives {x}, {b1}, {b2}. So {a1} is opposite {b1}, {a2} is opposite {b2}, and {x} is opposite the unseen {left}."
            if tid in ("M1", "M2"):
                y = [x, a1][v] if tid == "M1" else [a2, x][v]; ans = p[y]
                emit(tid, name, stemv(vs), ans, adj(y, vs, ans, S), rule, head+(f"Which {w1} is opposite to {y}?" if tid == "M1" else f"If {y} is at the bottom, which {w1} is on the top?"))
            elif tid in ("M18", "D2"):
                w = 1 if tid == "D2" else 0; place = D if tid == "M18" else [B, L][v]; W = vs[w]; ans = W[place]; o = W[OPP[place]]
                wr = [(W[i], f"{W[i]} is the {POS[i]} face of view {w+1}"+(", so it can be seen" if i in (U, R, F) else f", opposite to {W[OPP[i]]}")) for i in range(6) if i not in (place, OPP[place])]
                emit(tid, name, stemv(vs), ans, wr, rule+f" The {POS[place]} face of view {w+1} is opposite its {POS[OPP[place]]} face, {o}: it is {ans}.", f"{head}Which {w1} is on the {POS[place]} face in view {w+1}?")
            else:
                nm = lambda s, t: " and ".join(sorted((s, t))); P2 = [(a1, b1), (a2, b2), (x, left)][g.randrange(3)]; wr = []
                for k, w in enumerate(vs, 1): s = sorted(seen(w)); wr += [(nm(*t), f"both are seen in view {k}, so they touch") for t in ((s[0], s[1]), (s[0], s[2]), (s[1], s[2]))]
                g.shuffle(wr); emit(tid, name, stemv(vs), nm(*P2), wr[:4], rule, f"{head}Which two {w1}s are on opposite faces?")


def standard(emit):
    std = ["1", "6", "2", "5", "3", "4"]; tot = lambda ds, i: sum(int(d[i]) for d in ds)
    for v in (0, 1):
        g = rnd("E1", v); d = g.choice(every(std)); i = [F, U][v]; x = d[i]; ans = d[OPP[i]]
        emit("E1", "standard dice, one view", stemv([d]), ans, [(s, f"{s} is on the {POS[d.index(s)]} face, next to {x}; {s} + {x} is not 7") for s in N6 if s not in (x, ans)], f"7 − {x} = {ans}.", "On this dice opposite faces add up to 7. "+(f"Which number is opposite to {x}?" if v == 0 else "Which number is on the bottom face?"))
        g = rnd("M17", v); a, b = (F, U) if v else (U, F)
        while True:
            ds = [g.choice(every(std)) for _ in range(3)]; s = tot(ds, a); n = 21-s; E = [s, tot(ds, R), 21-tot(ds, R), tot(ds, b)]
            if len({n, *E}) == 5: break
        o = POS[OPP[a]]
        emit("M17", "three standard dice", [(f"Dice {i+1}", view(d)) for i, d in enumerate(ds)], n, list(zip(E, (f"the {POS[a]} faces were added", "the right faces were added", "the left faces were added", f"the {POS[b]} faces were added"))), f"Each {o} face is 7 − {POS[a]}: "+" + ".join(f"(7 − {d[a]})" for d in ds)+f" = {n}.", f"On each of the three dice opposite faces add up to 7. What is the sum of the numbers on the three {o} faces?")
        g = rnd("M20", v); k = v+1
        while True:
            ds = [g.choice(every(std)) for _ in range(k)]; s = sum(tot(ds, i) for i in (U, R, F)); n = 21*k-s
            if abs(n-s) > 2: break
        emit("M20", "sum of the hidden faces", [(f"Dice {i+1}" if k > 1 else "", view(d)) for i, d in enumerate(ds)], n, [(s, "the visible faces were added"), (21*k, "all faces were added"), (n-1, "adding mistake of 1 in the visible sum"), (n+1, "adding mistake of 1 in the visible sum"), (n+2, "adding mistake of 2 in the visible sum")],
             f"All six faces add up to 3 × 7 = 21{' on each dice, 42 together' if k > 1 else ''}. The visible faces add up to {s}: {21*k} − {s} = {n}.", "Opposite faces add up to 7. What is the sum of the numbers on "+("the three faces that cannot be seen?" if k == 1 else "all the faces of the two dice that cannot be seen?"))
        g = rnd("D1", v); k = 3+v; ds = [g.choice(every(std)) for _ in range(k)]; t = int(ds[-1][U]); n = 7*k-t; s = tot(ds, F)+tot(ds, R)
        emit("D1", "tower of standard dice", [("", tower(ds))], n, [(7*k, f"the top number {t} was not taken away"), (7*(k-1)-t, f"only {k-1} dice were used"), (21*k-s-t, "the back and left faces were added too"), (7*k-(7-t), "the bottom of the top dice was taken away, not its top"), (n+7, "one dice too many was used")],
             f"Top and bottom of each dice add up to 7, for {k} dice {7*k}. Only the top {t} can be seen: {7*k} − {t} = {n}.", f"{['Three', 'Four'][v]} dice stand on each other. On each, opposite faces add up to 7. What is the sum of the numbers on all level faces (tops and bottoms) that cannot be seen?")


def nets(emit):
    rule = "In an open dice two faces are opposite if exactly one face lies between them in a straight row, or if they are the two ends of a Z of four faces. The last two faces left over are opposite too."
    for tid, name, two in (("E2", "open dice, long row", (CROSS, ROWD)), ("M4", "open dice, other row forms", (TEE, ROWA)), ("M5", "open dice, stair forms", (STAIR, TWO)), ("M6", "open dice, pair of opposite faces", (S3, ROWB)), ("M7", "open dice, sum of the faces round one face", (ROWC, S4)), ("D3", "open dice folded, left and right", (S3, ROWB))):
        for v in (0, 1):
            g = rnd(tid, v); cells = two[v]; S = N6 if tid == "M7" or v and tid in ("M4", "M5") else AF; w1 = "number" if S == N6 else "letter"; more = NOT7 if S == N6 else ""
            while True:
                lab = S[:]; g.shuffle(lab); d = fold(cells, lab); p = pair(d)
                if S == AF or all(int(a)+int(b) != 7 for a, b in p.items()): break
            st = [("", net(cells, lab))]; at = dict(zip(lab, cells)); touch = lambda a, b: abs(at[a][0]-at[b][0])+abs(at[a][1]-at[b][1]) == 1; mid = lambda a, b: ((at[a][0]+at[b][0])/2, (at[a][1]+at[b][1])/2)
            row = lambda a, b: abs(at[a][0]-at[b][0])+abs(at[a][1]-at[b][1]) == 2 and 0 in (at[a][0]-at[b][0], at[a][1]-at[b][1]) and mid(a, b) in cells
            prs = sorted(tuple(sorted(t)) for t in ((d[U], d[D]), (d[F], d[B]), (d[R], d[L]))); me = f"{rule} Pairs: {', '.join(f'{a}–{b}' for a, b in prs)}."
            if tid in ("E2", "M4", "M5"):
                C = [s for s in S if row(s, p[s]) == (tid != "M5")]; x = g.choice(C); ans = p[x]
                emit(tid, name, st, ans, [(s, f"{s} touches {x}"+(" already in the open dice" if touch(s, x) else " when the dice is closed")) for s in S if s not in (x, ans)], me, f"The figure shows an open dice.{more} Which {w1} is opposite to {x} when it is closed?")
            elif tid == "M6":
                nm = lambda s: f"{s[0]} and {s[1]}"; al = [(s, t) for s in S for t in S if s < t and p[s] != t]; g.shuffle(al); al.sort(key=lambda t: -touch(*t))
                emit(tid, name, st, nm(g.choice(prs)), [(nm(t), "they touch already in the open dice" if touch(*t) else "they touch when the dice is closed") for t in al[:2]+al[-2:]], me, "The figure shows an open dice. Which two letters are on opposite faces when it is closed?")
            elif tid == "M7":
                while True:
                    x = g.choice(S); o = p[x]; n = 21-int(x)-int(o); nb = sum(int(s) for s in S if s != x and touch(s, x))
                    if nb != n: break
                emit(tid, name, st, n, [(nb, f"only the faces that touch {x} in the open dice were added"), (21-int(x), f"the opposite face {o} was also added"), (14, "the rule of 7 was used, but this dice does not follow it"), (21, "all six faces were added"), (21-int(o), f"{x} was also added")], f"The opposite face of {x} is {o}. The other four faces touch {x}: 21 − {x} − {o} = {n}.", f"The figure shows an open dice with the numbers 1 to 6.{NOT7} When it is closed, what is the sum of the four numbers on the faces that touch {x}?")
            else:
                h = g.choice(every(d)); tgt = [R, L][v]; ans = h[tgt]; lr = sorted((h[R], h[L]))
                emit(tid, name, st, ans, [(h[OPP[tgt]], f"left and right were changed: it is on the {POS[OPP[tgt]]} side"), (h[D], f"it is opposite to {h[U]}, so it is at the bottom"), (h[B], f"it is opposite to {h[F]}, so it is at the back"), ("Cannot be found", "two touching faces fix the place of all the others")],
                     f"Pairs: {', '.join(f'{a}–{b}' for a, b in prs)}. So {h[D]} is at the bottom and {h[B]} at the back; {lr[0]} and {lr[1]} are left and right. Fold with the letters outside, turn {h[U]} to the top and {h[F]} to the front: {h[R]} comes to the right and {h[L]} to the left.", f"The open dice is closed with the letters on the outside. {h[U]} is on the top and {h[F]} is in front, facing you. Which letter is on the {POS[tgt]} side?")


def painted(emit):
    cut = lambda n: f"is cut into {n**3} equal small cubes"; ALL = "A cube is painted on all faces and then "
    def paint(tid, name, dims, ans, wr, me, text, faces=(U, R, F)): a, b, c = dims; emit(tid, name, [("", block([[c]*a for _ in range(b)], faces))], ans, wr, me, text)
    paint("E3", "painted cube, basic counts", (3, 3, 3), 12, [(8, "these are the corner cubes, with 3 painted faces"), (6, "these are the middle cubes of the faces, with 1 painted face"), (36, "the corner cubes were counted on every edge"), (20, "the 8 corner cubes were added")], "12 edges × (3 − 2) = 12.", ALL+cut(3)+". How many small cubes have exactly two painted faces?")
    paint("E3", "painted cube, basic counts", (4, 4, 4), 8, [(24, "these are the cubes with 2 painted faces"), (4, "only the top corners were counted"), (6, "the faces were counted, not the corners"), (12, "the edges were counted, not the corners")], "Only corner cubes have three painted faces, and a cube has 8 corners.", ALL+cut(4)+". How many small cubes have exactly three painted faces?")
    for n in (5, 6):
        k = n-2; paint("M8", "painted cube, one painted face", (n,)*3, 6*k*k, [(6*n*n, "all small squares of the faces were counted, edges too"), (12*k, "these are the cubes with two painted faces"), (k**3, "these are the cubes with no paint"), (k*k, "only one face of the cube was used")], f"On each face the middle part has ({n} − 2)² = {k*k} cubes: 6 × {k*k} = {6*k*k}.", ALL+cut(n)+". How many small cubes have exactly one painted face?")
    for n in (4, 5):
        k = n-2; paint("M9", "painted cube, two or more painted faces", (n,)*3, 12*k+8, [(12*k, "the 8 corner cubes were left out"), (12*n, "every corner cube was counted three times"), (n**3-k**3, "all cubes with paint were counted"), (8, "only the corner cubes were counted")], f"Two faces: 12 × ({n} − 2) = {12*k}; three faces: 8. Together {12*k+8}.", ALL+cut(n)+". How many small cubes have at least two painted faces?")
    for n in (5, 6):
        k = n-2; paint("M10", "painted cube, cubes without paint", (n,)*3, k**3, [((n-1)**3, "only one layer was taken away in each direction, not two"), (n**3-k**3, "these are the cubes with paint"), (6*k*k, "these are the cubes with one painted face"), (k*k, "only one inner layer was counted")], f"Without the outer layer a cube of side {n} − 2 = {k} is left: {k}³ = {k**3}.", ALL+cut(n)+". How many small cubes have no paint at all?")
    three = "Two opposite faces of a cube are painted red, two other opposite faces blue and the last two green. The cube "
    paint("M11", "cube painted in three colours", (5, 5, 5), 12, [(20, "the corner cubes were included; they also have green"), (36, "all edges were used, not only those where red meets blue"), (8, "the corner cubes were counted; they have all three colours"), (6, "only two of the four edges were used")], "Red meets blue along 4 edges. Without the corner cubes each has 5 − 2 = 3: 4 × 3 = 12.", three+cut(5)+". How many small cubes have red and blue paint but no green?")
    paint("M11", "cube painted in three colours", (4, 4, 4), 32, [(8, "only the cubes with red and no other colour were counted"), (16, "only one red face was used"), (56, "all cubes with paint were counted"), (96, "the squares of all six faces were counted")], "The two red faces are full layers of 4 × 4 = 16 cubes that do not meet: 2 × 16 = 32.", three+cut(4)+". How many small cubes have some red paint?")
    paint("M12", "two touching faces painted", (4, 4, 4), 36, [(32, "the common edge was taken away twice"), (28, "these are the cubes with paint"), (48, "only one painted face was taken away"), (8, "all six faces were treated as painted")], "The painted layers have 16 + 16 − 4 = 28 cubes, because 4 belong to both. 64 − 28 = 36.", "Only the top and the front of a cube are painted. The cube "+cut(4)+". How many small cubes have no paint?", (U, F))
    paint("M12", "two touching faces painted", (5, 5, 5), 40, [(50, "the cubes of the common edge were counted on both faces"), (45, "the common edge was included once; its cubes have two painted faces"), (54, "all six faces were treated as painted"), (20, "only one painted face was used")], "Each painted face has 25 cubes, 5 of them on the common edge with two painted faces: 2 × (25 − 5) = 40.", "Only the top and the right side of a cube are painted. The cube "+cut(5)+". How many small cubes have exactly one painted face?", (U, R))
    paint("M13", "painted block that is not a cube", (5, 4, 3), 24, [(48, "the corner cubes were not taken away from the edges"), (22, "these are the cubes with one painted face"), (32, "the 8 corner cubes were added"), (6, "these are the cubes without paint")], "Edges without corners: 4 × (3 + 2 + 1) = 24.", "A block 5 cm × 4 cm × 3 cm is painted on all faces and cut into cubes of side 1 cm. How many small cubes have exactly two painted faces?")
    paint("M13", "painted block that is not a cube", (6, 4, 3), 8, [(30, "only one layer was taken away in each direction, not two"), (64, "these are the cubes with paint"), (28, "these are the cubes with one painted face"), (24, "only the top and bottom layers were taken away")], "Take one layer from every side: (6 − 2) × (4 − 2) × (3 − 2) = 8.", "A block 6 cm × 4 cm × 3 cm is painted on all faces and cut into cubes of side 1 cm. How many small cubes have no paint?")
    five = "A cube stands on a table. All its faces except the bottom are painted. It "
    paint("D4", "five faces painted", (4, 4, 4), 12, [(8, "the bottom was treated as painted too"), (27, "only one side layer was taken away in each direction"), (18, "only one layer was taken away from left to right"), (52, "these are the cubes with paint")], "Left and right, front and back lose a layer each: 4 − 2 = 2. From top to bottom only the top layer goes: 4 − 1 = 3. So 2 × 2 × 3 = 12.", five+cut(4)+". How many small cubes have no paint?")
    paint("D4", "five faces painted", (5, 5, 5), 28, [(36, "the bottom was treated as painted too"), (24, "the four bottom corner cubes were left out; they have two painted faces"), (32, "the top corner cubes, with three painted faces, were included"), (12, "only the top edges were used")], "Top edges: 4 × 3 = 12. Upright edges without the top corner: 4 × 4 = 16; their lowest cube has only two painted faces. Together 28.", five+cut(5)+". How many small cubes have exactly two painted faces?")


STACKS = [("E4", 0, [[1, 1], [2, 1]]), ("E4", 1, [[2, 1, 1], [2, 2, 1]]), ("M14", 0, [[2, 1, 1], [3, 2, 1], [3, 3, 2]]), ("M14", 1, [[3, 2, 1, 1], [3, 3, 2, 1], [4, 3, 3, 2]]), ("M15", 0, [[1, 1, 1], [2, 2, 1], [3, 2, 1]]), ("M15", 1, [[2, 1, 1, 1], [3, 2, 2, 1]]),
          ("M16", 0, [[2, 2, 1], [3, 3, 2], [3, 3, 3]]), ("M16", 1, [[3, 2, 1], [4, 3, 2], [4, 4, 3]]), ("D5", 0, [[1, 1, 1], [2, 2, 1]]), ("D5", 1, [[2, 1, 1], [3, 1, 1]])]   # heights by row, front row first
def stacks(emit):
    for tid, v, H in STACKS:
        m, c = len(H), len(H[0]); t = max(map(max, H)); A = {(i, r, h) for r in range(m) for i in range(c) for h in range(H[r][i])}; n = len(A); has = lambda *p: p in A; f = c*m*t
        vis = sum(not has(i, r, h+1) or not has(i, r-1, h) or not has(i+1, r, h) for i, r, h in A); hid = n-vis; lay = "From the bottom: "+" + ".join(str(sum(x[2] == h for x in A)) for h in range(t))+f" = {n}"; st = [("", block(H))]
        if tid in ("E4", "M14"): emit(tid, "cubes in a small stack" if tid == "E4" else "cubes in a larger stack", st, n, [(vis, "only the cubes that can be seen were counted"), (c*m, "only the lowest layer was counted"), (f, "the stack was treated as a full block"), (n-1, "one hidden cube was missed"), (n+1, "one cube was counted twice"), (n+2, "two cubes were counted twice")], lay+".", "How many cubes are there in the stack?")
        elif tid == "M15": emit(tid, "cubes needed for a full block", st, f-n, [(n, "these are the cubes that are already there"), (f, "this is the whole block"), (f-vis, "the hidden cubes were treated as missing"), (f-n-1, "one missing place was not counted"), (f-n+1, "one missing place was counted twice")], f"Full block: {c} × {m} × {t} = {f}. {lay}. Missing: {f} − {n} = {f-n}.", f"How many cubes must be added to make a full block {c} cubes long, {m} cubes deep and {t} cubes high?")
        elif tid == "M16": emit(tid, "cubes that cannot be seen", st, hid, [(vis, "these are the cubes that can be seen"), (n, "all cubes were counted"), (hid-1, "one hidden cube was missed"), (hid+1, "one cube with only a small part in sight was counted as hidden")], f"{lay}. Cubes with at least one face in sight: {vis}. Hidden: {n} − {vis} = {hid}.", "How many cubes in the stack cannot be seen at all in the figure?")
        else:
            fc = lambda q: 6-sum(has(q[0]+a, q[1]+b, q[2]+d) for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
            k = [3, 4][v]; C = {j: sum(fc(q) == j for q in A) for j in range(7)}; bot = sum(fc(q)-(q[2] == 0) == k for q in A)
            emit(tid, "painted stack", st, C[k], [(bot or -1, "the bottom was not counted as painted"), (n, "all cubes were counted")]+[(C[j] or -1, f"these are the cubes with {w} painted faces") for j, w in ((4, "four"), (3, "three"), (2, "two")) if j != k]+[(C[k]+1, "one cube was counted twice"), (C[k]-1, "one cube was missed"), (C[k]+2, "two cubes were counted twice")],
                 f"{lay} cubes. Painted faces of a cube = 6 − number of cubes that touch it. Cubes by painted faces: "+", ".join(f"{j} faces: {x}" for j, x in C.items() if x)+".", f"The stack is glued together and its whole outside, also the bottom, is painted. Then it is taken apart. How many cubes have exactly {['three', 'four'][v]} painted faces?")


def build(q):
    def emit(tid, name, stem, ans, wrong, me, text):
        u = {}
        for v, w in wrong:
            if str(v) != str(ans) and not str(v).startswith("-") and str(v) not in u: u[str(v)] = w
        assert len(u) >= 4, (tid, ans, u); q(tid, "C", name, stem, str(ans), list(u.items())[:4], me, text=text, size=(28, 10) if tid == "D1" else None)
    for f in (views, standard, nets, painted, stacks): f(emit)
