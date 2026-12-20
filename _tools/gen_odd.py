"""Topic 03 Odd One Out: 30 rules x 2 instances. Each maker returns four figures that keep a rule, one that breaks it, and a note for each.
A draw is kept only if the separate property search (solve_odd) singles out the odd figure and no other one."""
import random
from figkit import PATHS
from gen_analogy import e, apply, to_draw
import solve_odd
NAME = "Odd One Out"; SHORT = "odd"; LAB = ["(a)", "(b)", "(c)", "(d)", "(e)"]
PATTERN = ("MAH-CET format: five figures (a) to (e), four alike in a certain way, as in Q5, Q6, Q16, Q23 and Q25 of the paper. "
           "Choices are printed in the paper's own order: (A) b, (B) c, (C) a, (D) d, (E) e.")
FORMATS = "Rotation against mirror image, order of parts, counts, position and direction of one part against another, shading rules"
ORDER = "As in the paper, the letter is not the figure letter: (A) = (b), (B) = (c), (C) = (a), (D) = (d), (E) = (e). First find the figure, then mark the letter."
EXNOTE = "Each explanation gives the rule and how the odd figure breaks it, then shows that each of the other four keeps the rule."
HOWTO = "Do one block in one sitting with a timer. Before you mark a figure, check that the other four really agree."
WHYHEAD = "The other four fit:"
DIRS = {"O": "Four of the five figures (a) to (e) are alike in a certain way. Select the figure that is different from the other four."}
SEC = {"easy": "One property decides.", "medium": "CET level: a relation between two parts, or a rotation against a mirror image.", "difficult": "A relation between three parts, a fine detail, or a rule that links shading and direction."}
WD = {"3": "triangle", "4": "diamond", "5": "pentagon", "6": "hexagon", "7": "heptagon", "sq": "square", "cir": "circle", "star": "star", "semi": "semicircle"}
DEG = ["0°", "45°", "90°", "135°", "180°", "225°", "270°", "315°"]
COR = [(26, 74), (74, 74), (74, 26), (26, 26)]
P = lambda r: (r+1) % 8        # border place that lies in direction r


def build(q):
    for tid, (concept, fn) in T.items():
        for v in (0, 1):
            rng = random.Random(f"{tid}-{v}")
            for t in range(20000):
                r = fn(rng, v)
                if r is None: continue
                good, odd, method, why = r; figs = good+[odd]; h = solve_odd.odd(figs)
                if len({repr(sorted(map(repr, solve_odd.rot_class(f)))) + repr([(d["x"], d["y"], solve_odd.canon(d, d["o"])) for d in f]) for f in figs}) == 5 and set(h) == {4}: break
            else: raise SystemExit(f"no unambiguous draw for {tid} {v}: last {h}")
            q(tid, "O", concept, [], [odd], [([g], w) for g, w in zip(good, why)], method)


def rots(k): return f"turned {DEG[k]}" if k else "the starting position"


def E1(g, v):
    N = [2, 4, 6, 8] if v == 0 else [1, 3, 5, 7]; m = g.choice([5, 7] if v == 0 else [4, 6]); w = "even" if v == 0 else "odd"
    f = lambda n: [dict(e("d", "cir", 0), k="dots", n=n, w2=3, rows=3, g=22, d=7)] if v == 0 else [dict(e("d", "cir", 30), k="bars", n=n, w2=8, g=10)]; nm = "dots" if v == 0 else "lines"
    return [f(n) for n in N], f(m), f"Four figures have an {w} number of {nm}. The odd figure has {m}.", [f"{n} {nm if n > 1 else nm[:-1]}: {w}" for n in N]


def E2(g, v):
    K = ["3", "4", "5", "6"] if v == 0 else ["sq", "3", "star", "5"]; o = "cir" if v == 0 else "semi"; f = lambda k: [e("a", k, 36, v)]
    return [f(k) for k in K], f(o), f"Four figures are made of straight lines only. The {WD[o]} has a curved outline.", [f"{WD[k]}: straight sides only" for k in K]


def E3(g, v):
    k, m = (("arrow", "cir"), ("key", "sq"))[v]; R = g.sample(range(8), 5); f = lambda r, d: [e("a", k, 20, 1, o=r), e("m", m, 9, 1, P(r+d))]; a, b = (("head", "tail") if v == 0 else ("ring end", "toothed end"))
    return [f(r, 0) for r in R[:4]], f(R[4], 4), f"In four figures the marker lies in front of the {a} of the {k}. In the odd figure it lies at the {b}.", [f"marker in front of the {a}"]*4


def E4(g, v):
    K = g.sample(["3", "4", "5", "6", "cir", "sq", "star"], 5); o = g.choice([k for k in K if k != K[4]])
    f = (lambda a, b: [e("o", a, 42), e("i", b, 14, 1)]) if v == 0 else (lambda a, b: [e("o", a, 19, 0, x=27), e("i", b, 19, 1, x=73)])
    return [f(k, k) for k in K[:4]], f(K[4], o), f"In four figures the {'inner and the outer' if v == 0 else 'white and the black'} shape are the same. In the odd figure they are a {WD[o]} and a {WD[K[4]]}.", [f"{WD[k]} and {WD[k]}" for k in K[:4]]


def E5(g, v):
    n, m, c = ((2, 3, 1), (3, 4, 3))[v]
    f = lambda S: [e("w", "wheel", 42)]+[e("pqrs"[i], "sector", 42, c, o=s) for i, s in enumerate(S)]
    G = [sorted(g.sample(range(8), n)) for _ in range(4)]; col = "black" if c == 1 else "grey"
    return [f(s) for s in G], f(sorted(g.sample(range(8), m))), f"Four wheels have {n} {col} parts. The odd one has {m}.", [f"{n} {col} parts"]*4


def M1(g, v):
    k, s, c = (("flag", 36, 0), ("ell", 34, 1))[v]; R = g.sample(range(8), 4); b = g.randrange(8); f = lambda r, m: apply([e("a", k, s, c)], ([("fx",)] if m else [])+[("rot", r)]); nm = {"flag": "flag", "ell": "L-shape"}[k]
    return [f(r, 0) for r in R], f(b, 1), f"Four figures are turned positions of one {nm}. The odd figure is its mirror image: no turn can bring it to the others.", [f"{nm} {rots(r)}" for r in R]


def M2(g, v):
    k, m, c = (("F", "cir", 1), ("key", "sq", 0))[v]; p = g.choice([0, 2, 4, 6]); b = [e("a", k, 24, c), e("m", m, 10, 1-c if v else 1, p)]; R = [0, 2, 4, 6]; t = g.choice(R); nm = "letter F" if v == 0 else "key"
    return [apply(b, [("rot", r)]) for r in R], apply(b, [("fx",), ("rot", t)]), f"Four figures are turned positions of the same figure, marker included. The odd figure is a mirror image: the {nm} is reversed.", [rots(r) for r in R]


def M3(g, v):
    N = g.sample([3, 4, 5, 6, 7], 4); n = g.choice([4, 5, 6]); m = n+g.choice([-1, 1]); nm = "dots" if v == 0 else "lines"
    f = lambda a, b: [e("o", str(a), 45), dict(e("d", "cir", 0), k="dots", n=b, w2=3, rows=(b+2)//3, g=12, d=4)] if v == 0 else [e("o", str(a), 45), dict(e("d", "cir", 9), k="bars", n=b, w2=b, g=6)]
    return [f(a, a) for a in N], f(n, m), f"In four figures the number of {nm} equals the number of sides. The odd figure has {n} sides and {m} {nm}.", [f"{a} sides, {a} {nm}" for a in N]


def M4(g, v):
    if v == 0: A = [4, 5, 6, 7]; f = lambda a, b: [e("o", str(a), 45), e("i", str(b), 18, 1)]; G = [(a, a-1) for a in A]; n = g.choice([5, 6]); o = (n, n+g.choice([0, 1])); t = "the inner shape has one side less than the outer one"; u = ("outer", "inner")
    else: A = [3, 4, 5]; f = lambda a, b: [e("o", str(a), 21, x=27), e("i", str(b), 21, 1, x=73)]; G = [(3, 5), (4, 6), (5, 7), (6, 8)]; o = g.choice([(4, 5), (5, 6), (3, 6), (4, 7)]); t = "the black shape has two sides more than the white one"; u = ("white", "black")
    return [f(*x) for x in G], f(*o), f"In four figures {t}. In the odd figure the {u[0]} shape has {o[0]} sides and the {u[1]} one {o[1]}.", [f"{u[0]} {a}, {u[1]} {b} sides" for a, b in G]


def M5(g, v):
    d, b = ((2, 3), (3, 2))[v]; R = g.sample(range(8), 5); sg = [g.choice([1, -1]) for _ in R]; f = lambda r, a: [e("o", "ring", 43), e("h", "hand", 39, o=r), e("c", "handc", 27, o=(r+a) % 8)]
    return [f(r, s*d) for r, s in zip(R[:4], sg)], f(R[4], sg[4]*b), f"In four figures the two hands make an angle of {DEG[d]}. In the odd figure the angle is {DEG[b]}.", [f"angle {DEG[d]}"]*4


def M6(g, v):
    k, m, d = (("arrow", "sq", 1), ("pin", "cir", 3))[v]; R = g.sample(range(8), 5); f = lambda r, a: [e("a", k, 19, 1, o=r), e("m", m, 9, 1, P(r+a))]; w = "half a side" if v == 0 else "one and a half sides"
    return [f(r, d) for r in R[:4]], f(R[4], -d), f"Go round the border from the {'arrow head' if v == 0 else 'head of the pin'}. In four figures the marker is {w} ahead clockwise; in the odd figure it is {w} ahead anticlockwise.", ["marker on the clockwise side"]*4


def M7(g, v):
    d = (2, 3)[v]; R = g.sample(range(8), 5); f = lambda r, a: [e("w", "wheel", 42), e("b", "sector", 42, 1, o=r), e("g", "sector", 42, 3, o=(r+a) % 8)]
    return [f(r, d) for r in R[:4]], f(R[4], -d), f"In four wheels you reach the grey part by going {d} parts clockwise from the black part. In the odd one you must go {d} parts anticlockwise.", [f"black to grey: {d} parts clockwise"]*4


def M8(g, v):
    n, m = ((3, 4), (4, 3))[v]; R = g.sample(range(8), 5); f = lambda r, a: [e("a", "arrow", 38, n=a, o=r)]
    return [f(r, n) for r in R[:4]], f(R[4], m), f"Four arrows have {n} tail strokes. The odd one has {m}. The direction does not matter.", [f"{n} strokes"]*4


def M9(g, v):
    K = (["sq", "6", "star"], ["4", "star", "6"])[v]; L = [(50, 80), (50, 50), (50, 20)] if v == 0 else [(20, 50), (50, 50), (80, 50)]
    f = lambda o, b: [e("abc"[j], o[j], 13, int(j == b), x=L[j][0], y=L[j][1]) for j in range(3)]; C = g.sample([(i, b) for i in range(3) for b in range(3)], 4); S = lambda i: K[i:]+K[:i]; h = g.randrange(3); bk = g.randrange(3); od = (S(h)[::-1])
    w = "Read from top to bottom" if v == 0 else "Read from left to right"
    return [f(S(i), b) for i, b in C], f(od, bk), f"{w} and start again from the first: four figures have the order {', '.join(WD[k] for k in K)}. In the odd figure the order is reversed. The black shape is only a distraction.", [", ".join(WD[k] for k in S(i)) for i, b in C]


def M10(g, v):
    k, c = (("cir", 1), ("star", 1))[v]; d, b = ((4, 2), (2, 3))[v]; R = g.sample(range(8), 5); N = g.sample(["3", "4", "5", "6", "sq"], 5); f = lambda r, a, n: [e("c", n, 17, 0), e("p", k, 10, c, r), e("q", k, 10, c, (r+a) % 8)]
    if v == 0: t, u = "the two dots are exactly opposite each other", "they are not opposite"
    else: t, u = "the two stars are one full side apart along the border", "they are one and a half sides apart"
    return [f(r, d, n) for r, n in zip(R[:4], N)], f(R[4], b, N[4]), f"In four figures {t}. In the odd figure {u}. The centre shape is only a distraction.", [("dots opposite" if v == 0 else "one side apart")]*4


def M11(g, v):
    K = ([("sq", 1), ("star", 0), ("6", 0), ("4", 1)], [("cir", 1), ("sq", 0), ("star", 1), ("semi", 0)])[v]; f = lambda S: [e("pqrs"[i], k, 11, c, 2*i) for i, (k, c) in enumerate(S)]; S = lambda i: K[i:]+K[:i]; h = S(g.randrange(4)); i = g.randrange(4); j = (i+1) % 4; h[i], h[j] = h[j], h[i]
    return [f(S(i)) for i in range(4)], f(h), f"Read the corners clockwise. In four figures the order is {', '.join(WD[k] for k, _ in K)}. In the odd figure two neighbours have changed places.", [f"same order, starting at the top left with the {WD[S(i)[0][0]]}" for i in range(4)]


def M12(g, v):
    R = g.sample(range(8), 5); k, d, a, b = (("semi", 4, "flat side", "curved side"), ("cup", 0, "open side", "closed side"))[v]; f = lambda r, x: [e("a", k, 21, 0 if v else 1, o=r), e("m", "cir", 9, 1-v if v == 0 else 1, P(r+x))]
    return [f(r, d) for r in R[:4]], f(R[4], d+4), f"In four figures the dot lies on the {a} of the {'semicircle' if v == 0 else 'open box'}. In the odd figure it lies on the {b}.", [f"dot on the {a}"]*4


def two_counts(a, b): return [dict(e("d", "cir", 0, y=72), k="dots", n=a, w2=4, rows=2, g=19, d=6), dict(e("l", "cir", 15, y=24), k="bars", n=b, w2=b, g=10)]


def M13(g, v):
    t = (7, 8)[v]; A = ([2, 3, 4, 5], [2, 3, 5, 6])[v]; a = g.choice([3, 4, 5]); b = t-a+g.choice([-1, 1]); f = two_counts
    return [f(x, t-x) for x in A], f(a, b), f"In four figures dots and lines together make {t}. The odd figure has {a} dots and {b} lines, together {a+b}.", [f"{x} + {t-x} = {t}" for x in A]


def M14(g, v):
    if v == 0: A = [1, 2, 3, 4]; G = [(2*x, x) for x in A]; o = g.choice([(5, 3), (3, 2), (7, 4), (5, 2)]); t = "there are twice as many dots as lines"
    else: A = [1, 2, 3, 4]; G = [(x, 2*x) for x in A]; o = g.choice([(2, 3), (3, 5), (4, 7), (3, 7)]); t = "there are twice as many lines as dots"
    return [two_counts(*x) for x in G], two_counts(*o), f"In four figures {t}. The odd figure has {o[0]} dots and {o[1]} lines.", [f"{a} dot{'s' if a > 1 else ''}, {b} line{'s' if b > 1 else ''}" for a, b in G]


def M15(g, v):
    f = lambda a, b: [dict(e("p", "cir", 45), k="petals", n=a), e("c", str(b), 15, 1)]
    if v == 0: G = [(x, x) for x in (3, 4, 5, 6)]; x = g.choice([4, 5]); o = (x, x+g.choice([-1, 1])); t = "the number of black petals equals the number of sides of the centre shape"
    else: G = [(9-x, x) for x in (3, 4, 5, 6)]; x = g.choice([4, 5]); o = (9-x+g.choice([-1, 1]), x); t = "black petals and sides of the centre shape together make 9"
    return [f(*x) for x in G], f(*o), f"In four figures {t}. The odd figure has {o[0]} black petals and {o[1]} sides.", [f"{a} petals, {b} sides" for a, b in G]


def M16(g, v):
    K = ["3", "4", "5", "cir", "sq", "star"]; n = (3, 4)[v]; L = [(50, 74), (26, 28), (74, 28)] if v == 0 else COR
    def fig(same):
        S = g.sample(K, n)
        if same: i, j = g.sample(range(n), 2); S[j] = S[i]
        b = g.randrange(n); return [e("pqrs"[i], k, 16, int(i == b), x=L[i][0], y=L[i][1]) for i, k in enumerate(S)], S
    G = [fig(True) for _ in range(4)]; o, S = fig(False); dup = lambda S: next(WD[k] for k in S if S.count(k) == 2)
    return [x for x, _ in G], o, f"In four figures exactly two of the {'three' if n == 3 else 'four'} shapes are the same (colour does not matter). In the odd figure all shapes are different.", [f"two shapes are the same: {dup(s)}" for _, s in G]


def M17(g, v):
    K = ["3", "4", "5", "6", "cir", "sq"]; f = lambda S: [e("a", S[0], 45), e("b", S[1], 24 if S[1] == "3" else 19), e("c", S[2], 8, 1)]
    def s(same):
        a, b, c = g.sample(K, 3); return ([a, b, a] if v == 0 else [a, b, b]) if same else [a, b, c]
    G = [s(True) for _ in range(4)]; o = s(False); t = "the innermost shape is the same as the outermost one" if v == 0 else "the two inner shapes are the same"
    if len({x[0] for x in G}) < 4: return None
    return [f(x) for x in G], f(o), f"In four figures {t}. In the odd figure they are a {WD[o[2]]} and a {WD[o[0] if v == 0 else o[1]]}.", [f"both are a {WD[x[2]]}" for x in G]


def M18(g, v):
    L = [(20, 50), (50, 50), (80, 50)] if v == 0 else [(50, 80), (50, 50), (50, 20)]; best = max if v == 0 else min
    def fig(ok):
        S = g.sample([3, 4, 5, 6, 7], 3); i = S.index(best(S)) if ok else g.choice([j for j in range(3) if S[j] != best(S)]); return [e("pqr"[j], str(n), 12, int(j == i), x=L[j][0], y=L[j][1]) for j, n in enumerate(S)], S, S[i]
    G = [fig(True) for _ in range(4)]; o, S, b = fig(False); w = "most" if v == 0 else "fewest"
    return [x[0] for x in G], o, f"In four figures the black shape is the one with the {w} sides. In the odd figure the black shape has {b} sides, but another one has {best(S)}.", [f"black: {b_} sides; the others have {' and '.join(str(n) for n in s if n != b_)}" for _, s, b_ in G]


def M19(g, v):
    d, b = ((4, 0), (2, 1))[v]; R = g.sample(range(8), 5); f = lambda r, a: [e("a", "arrow", 19, o=r, x=27), e("b", "arrow", 19, o=(r+a) % 8, x=73)]
    t, u = (("point in opposite directions", "point in the same direction") if v == 0 else ("are at right angles; the right one is 90° further clockwise", "differ by only 45°"))
    return [f(r, d) for r in R[:4]], f(R[4], b), f"In four figures the two arrows {t}. In the odd figure they {u}.", [("opposite directions" if v == 0 else "right angle")]*4


def M20(g, v):
    k, c = (("flag", 1), ("rtri", 0))[v]; R = g.sample([0, 2, 4, 6] if v else range(8), 4); r5 = g.randrange(8) if not v else g.choice([0, 2, 4, 6]); A, B = (dict(x=26), dict(x=74)) if v == 0 else (dict(y=74), dict(y=26))
    def f(r, ok):
        a = e("a", k, 18, c, o=r, **A); b = e("b", k, 18, c, o=r, **B)
        if ok: b = apply([b], [("lfx" if v == 0 else "lfy", "b")])[0]
        return [a, b]
    s = "left and right" if v == 0 else "upper and lower"
    return [f(r, 1) for r in R], f(r5, 0), f"In four figures the {s} parts are mirror images of each other. In the odd figure both parts are the same; nothing is reflected.", ["the parts are mirror images"]*4


def D1(g, v):
    k = ("flag", "ell")[v]; p = g.choice([0, 2, 4, 6]); b = [e("a", k, 22, v), e("m", "cir", 10, 1, p), e("n", "sq", 10, 1 if v == 0 else 0, (p+2) % 8)]; R = [0, 2, 4, 6]; t = g.choice(R); bad = [("xp", "m", "n")] if v == 0 else [("lrot", "a", 4)]
    u = "the dot and the square have changed places" if v == 0 else "the border symbols are right, but the L-shape in the centre is turned by 180°"
    return [apply(b, [("rot", r)]) for r in R], apply(b, bad+[("rot", t)]), f"Four figures are turned positions of the same figure with all three parts. In the odd figure {u}.", [rots(r) for r in R]


def D2(g, v):
    d = (3, 1)[v]; R = g.sample(range(8), 5); K = g.sample(["cir", "6", "sq", "5", "7"], 5); f = lambda r, a, k: [e("o", k, 46), e("h", "hand", 30, o=r), e("c", "handc", 24, o=(r+a) % 8)]
    return [f(r, d, k) for r, k in zip(R[:4], K)], f(R[4], -d, K[4]), f"In four figures the ring-ended hand is {DEG[d]} clockwise from the arrow hand. In the odd figure it is {DEG[d]} anticlockwise. The angle is the same, and the frame is only a distraction.", [f"{DEG[d]} clockwise"]*4


def D3(g, v):
    f = lambda a, b, c: [e("a", str(a), 20, x=27, y=70), e("b", str(b), 20, 1, x=73, y=70), dict(e("d", "cir", 0, y=20), k="dots", n=c, w2=c, rows=1, g=16, d=5.5)]
    if v == 0: C = [(a, b, a-b) for a in range(4, 8) for b in range(3, 7) if a > b]; t = "sides of the white shape minus sides of the black shape = number of dots"; bad = lambda a, b: a-b+g.choice([-1, 1]); w = lambda a, b, c: f"{a} − {b} = {c}"
    else: C = [(a, b, a+b-6) for a in range(3, 6) for b in range(4, 7) if 1 <= a+b-6 <= 5]; t = "sides of both shapes minus 6 = number of dots (so all three counts are linked)"; return D3b(g)
    G = g.sample(C, 4); a, b, _ = g.choice(C); c = bad(a, b)
    if c < 1: return None
    return [f(*x) for x in G], f(a, b, c), f"In four figures: {t}. In the odd figure {a} − {b} = {a-b}, but there {'is' if c == 1 else 'are'} {c} dot{'s' if c > 1 else ''}.", [w(*x) for x in G]


def D3b(g):
    f = lambda a, b, c: [e("a", str(a), 23, y=70), dict(e("b", "cir", 0, x=25, y=22), k="dots", n=b, w2=2, rows=2, g=15, d=5.5), dict(e("c", "cir", 12, x=72, y=22), k="bars", n=c, w2=c, g=9)]
    C = [(a, b, a-b) for a in range(3, 8) for b in range(1, 5) if 1 <= a-b <= 4]; G = g.sample(C, 4); a, b, c = g.choice(C); c += g.choice([-1, 1])
    if not 1 <= c <= 5 or len({x[0] for x in G}) < 3: return None
    return [f(*x) for x in G], f(a, b, c), f"In four figures dots plus lines = number of sides of the shape above. In the odd figure {b} + {c} = {b+c}, but the shape has {a} sides.", [f"{y} + {z} = {x} sides" for x, y, z in G]


def D4(g, v):
    p, o = (("132", "312"), ("2131", "2311"))[v]; R = g.sample(range(8), 5); f = lambda r, s: [dict(e("a", "cir", 40, o=r), k="rungs", ch=s)]; NM = {"1": "short", "2": "middle", "3": "long"}; rd = lambda s: ", ".join(NM[c] for c in s)
    return [f(r, p) for r in R[:4]], f(R[4], o), f"Read the cross-bars from the black dot. In four figures the order is {rd(p)}. In the odd figure it is {rd(o)}. The direction of the rod does not matter.", [f"{rd(p)}; rod {rots(r)}" for r in R[:4]]


def D5(g, v):
    if v == 0:
        S, L = g.sample([0, 2, 4, 6], 3), g.sample([1, 3, 5, 7], 3); odd_straight = g.random() < .5; f = lambda r, c: [e("a", "flag", 36, c, o=r)]
        G = [(r, 1) for r in S[:2]]+[(r, 0) for r in L[:2]]; o = (S[2], 0) if odd_straight else (L[2], 1); wd = lambda r: "upright or level" if r % 2 == 0 else "slanting"
        return [f(*x) for x in G], f(*o), f"Flags with an upright or level pole are black; flags with a slanting pole are white. The odd figure is {wd(o[0])} but {'black' if o[1] else 'white'}.", [f"pole {wd(r)}, flag {'black' if c else 'white'}" for r, c in G]
    f = lambda r, c, p: [e("a", "arrow", 20, o=r), e("m", "cir", 10, c, p)]; R = [0, 2, 4, 6]; r5 = g.choice(R); ps = [g.choice([0, 2, 4, 6]) for _ in range(5)]; cl = lambda r: int(r % 4 == 0); w = lambda r: "vertical" if r % 4 == 0 else "level"
    return [f(r, cl(r), p) for r, p in zip(R, ps)], f(r5, 1-cl(r5), ps[4]), f"When the arrow is vertical, the circle is black; when the arrow is level, the circle is white. In the odd figure the arrow is {w(r5)} but the circle is {'white' if cl(r5) else 'black'}.", [f"arrow {w(r)}, circle {'black' if cl(r) else 'white'}" for r in R]


T = {"E1": ("even and odd counts", E1), "E2": ("straight and curved outlines", E2), "E3": ("marker in front of one end", E3), "E4": ("two equal shapes", E4), "E5": ("number of shaded parts", E5),
     "M1": ("turned figures and one mirror image", M1), "M2": ("turned figures with a marker and one mirror image", M2), "M3": ("sides and count inside are equal", M3), "M4": ("fixed difference between two numbers of sides", M4), "M5": ("angle between two hands", M5),
     "M6": ("marker on the clockwise side of a pointer", M6), "M7": ("order of two shaded parts in a wheel", M7), "M8": ("number of strokes on turned arrows", M8), "M9": ("cyclic order of three shapes", M9), "M10": ("distance of two equal border symbols", M10),
     "M11": ("clockwise order of four corner symbols", M11), "M12": ("which side of a shape faces the dot", M12), "M13": ("two counts with a fixed total", M13), "M14": ("one count is double the other", M14), "M15": ("black petals and sides of the centre", M15),
     "M16": ("exactly two shapes are the same", M16), "M17": ("two of three nested shapes are the same", M17), "M18": ("black shape has the most or the fewest sides", M18), "M19": ("directions of two arrows", M19), "M20": ("two parts are mirror images", M20),
     "D1": ("turned figure of three parts with one part wrong", D1), "D2": ("same angle, opposite sense, changing frame", D2), "D3": ("three linked counts", D3), "D4": ("order of cross-bars on a turned rod", D4), "D5": ("shading depends on direction", D5)}

# what decides the paper's own questions, for the similarity gate: parts + deciding property
PYQ_SIG = {5: {"k:rod", "k:arrow", "k:bars", "slant of one bar"}, 6: {"k:pinwheel", "k:hub", "whole:same up to a turn", "shade of hub"}, 16: {"k:comb", "k:arrow", "k:pin", "order of teeth", "whole:same up to a turn"},
           23: {"k:arcs", "k:cup", "facing of one part"}, 25: {"k:ring", "k:cap", "whole:same up to a turn"}}
def kinds(F): return {"k:"+d["k"] for d in F}
