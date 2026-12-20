"""Character Puzzle: 30 rules on 10 kinds of figures, two of each. All figures are drawn from q["data"]; the solver looks for rules in a large family of expressions."""
import os, re, itertools, math
from fractions import Fraction as Fr
from lrkit import Kit
NAME = "Character Puzzle"; SHORT = "char"; KIT = K = Kit(19); rng = K.rng
EASY_TEXT = "One operation."
NOTE = "<b>All questions:</b> the figures (or the rows or columns of one figure) follow the same rule. Find the character that must stand in place of the question mark."
PATTERN = ("2024 Slot 1 LR: five questions with figures: three crosses, one single cross, three L-shapes, a 4 × 4 matrix and three circles with six sectors. "
           "Triangles, squares, circles with four sectors, 3 × 3 matrices and letters in boxes follow the syllabus.")
SOLVER = "The stem and the options are read back from the final PDF; the solver gets only the characters of the figure in their places, tries several hundred rules on the complete figures, and needs exactly one option that fits a rule which works for all of them"
L_ = lambda n: chr(64+n); rev = lambda n: int(str(n)[::-1]); dg = lambda n: [int(c) for c in str(n)]
SN = {"cross": ("crosses", "top, right, bottom, left"), "L": ("L-shapes", "top, right"), "tri": ("triangles", "left corner, top corner, right corner"), "circ": ("circles", "upper left, upper right, lower right"), "spokes": ("circles", "upper three, lower three"), "sq": ("squares", "upper left, upper right, lower right, lower left")}
def item(d, concept, shape, f, draw, rule, wrongs, miss="r", show=None, ok=lambda x, r: True, stem=None, lo=1, hi=400, names=None, letters=()):
    """f(x): result for inputs x; draw(): random inputs; wrongs: (text, function) wrong rules; miss: 'r' or index of the hidden input"""
    for _ in range(4000):
        figs = []
        while len(figs) < 3:
            x = draw(); r = f(x)
            if r is None or r != int(r) or not lo <= r <= hi or not ok(x, r) or any(x[0] == g[0][0] and x[1] == g[0][1] for g in figs) or len(set(x)) < len(x)-1: continue
            figs.append((x, int(r)))
        x, r = figs[2]; data = dict(shape=shape, figs=[list(a)+[b] for a, b in figs], letters=list(letters)); pos = len(x) if miss == "r" else miss; key = data["figs"][2][pos]; data["figs"][2][pos] = None; w = []
        for t, g in wrongs:
            try:
                if miss == "r": v = g(x)
                else:
                    v = [z for z in range(1, 27 if miss in letters else 200) if g(x[:miss]+(z,)+x[miss+1:]) == r]; v = v[0] if v else None
                if v is not None and v == int(v) and 0 < v < 1500 and int(v) != key: w.append((int(v), t))
            except ZeroDivisionError: pass
        sl = [1, -1, 2, -2, 3, -3]+([10, -10] if key > 20 else []); rng.shuffle(sl); w = list(dict((a, b) for a, b in reversed(w)).items())[::-1][:3]+[(key+i, f"slip of {abs(i)} in the calculation") for i in sl if key+i > 0]
        if pos in letters and any(a > 26 for a, _ in w[:4]): w = [z for z in w if z[0] <= 26]
        opts = []
        for a, b in w:
            if a != key and a not in [o[0] for o in opts]: opts.append((a, b))
        opts = opts[:4]
        if len(opts) == 4 and not (predict(data) & {o[0] for o in opts}): break
    else: raise AssertionError(concept)
    sh = show or (lambda x, r: f"{rule}")
    L = lambda v: L_(v) if pos in letters else v; full = [(a, b) for a, b in figs]
    calc = "; ".join(sh(a, b) for a, b in full)
    K.add(d, concept, stem or STEM[shape], L(key), [(L(a), b) for a, b in opts], f"Rule: {rule}. {calc}.", "letters" if pos in letters else "numbers", data=data, img="x", width=50 if shape == "rows" and len(x) == 3 else WI[shape])
STEM = {"cross": "Three crosses are made by one rule. Which number is missing in the third cross?", "L": "Three L-shapes are made by one rule. Which number is missing in the third one?", "tri": "Three triangles are made by one rule. Which number is missing in the third triangle?", "circ": "Three circles are made by one rule. Which number is missing in the third circle?",
        "spokes": "Each circle has six digits round a number. Which number is missing in the third circle?", "sq": "Three squares are made by one rule. Which number is missing in the third square?", "rows": "Every row of the matrix follows one rule. Which number is missing?", "cols": "Every column of the matrix follows one rule. Which number is missing?", "wheel": "The numbers in the wheel follow one rule. Which number is missing?"}
WI = {"cross": 112, "L": 100, "tri": 126, "circ": 100, "spokes": 112, "sq": 126, "rows": 38, "cols": 38, "wheel": 40}
# ---------------- solver: family of expressions
def fam2():
    b = {"a+b": lambda a, b: a+b, "a-b": lambda a, b: a-b, "b-a": lambda a, b: b-a, "ab": lambda a, b: a*b, "a/b": lambda a, b: Fr(a, b), "b/a": lambda a, b: Fr(b, a), "a²+b": lambda a, b: a*a+b, "a+b²": lambda a, b: a+b*b, "a²-b": lambda a, b: a*a-b, "b²-a": lambda a, b: b*b-a, "a²+b²": lambda a, b: a*a+b*b, "a²-b²": lambda a, b: a*a-b*b, "ra+b": lambda a, b: rev(a)+b, "a+rb": lambda a, b: a+rev(b), "ra+rb": lambda a, b: rev(a)+rev(b), "ds": lambda a, b: sum(dg(a))*sum(dg(b)), "(a+b)²": lambda a, b: (a+b)**2}
    for p in range(2, 6): b[f"{p}a+b"] = lambda a, b, p=p: p*a+b; b[f"{p}a-b"] = lambda a, b, p=p: p*a-b; b[f"a+{p}b"] = lambda a, b, p=p: a+p*b; b[f"{p}b-a"] = lambda a, b, p=p: p*b-a
    r = []
    for g in b.values():
        r += [g]+[lambda a, b, g=g, k=k: g(a, b)*k for k in range(2, 6)]+[lambda a, b, g=g, k=k: Fr(g(a, b))/k for k in range(2, 6)]+[lambda a, b, g=g, c=c: g(a, b)+c for c in range(-5, 6) if c]
    return r
def fam3():
    r = []
    for p in itertools.permutations(range(3)):
        for g in (lambda a, b, c: a+b+c, lambda a, b, c: a+b-c, lambda a, b, c: a*b+c, lambda a, b, c: a*b-c, lambda a, b, c: (a+b)*c, lambda a, b, c: (a-b)*c, lambda a, b, c: a*b*c, lambda a, b, c: a*a+b*b+c*c, lambda a, b, c: (a+b)**2-c, lambda a, b, c: (a+b)**2+c, lambda a, b, c: Fr(a*b, c), lambda a, b, c: Fr(a+b, c), lambda a, b, c: a*a+b-c, lambda a, b, c: a*a+b*c, lambda a, b, c: a*b-2*c, lambda a, b, c: a*b+2*c):
            r += [lambda *x, g=g, p=p: g(*(x[i] for i in p))]+[lambda *x, g=g, p=p, k=k: Fr(g(*(x[i] for i in p)))/k for k in (2, 3, 4, 10)]+[lambda *x, g=g, p=p: 2*g(*(x[i] for i in p))]
    return r
def fam4():
    r = []
    for p in itertools.permutations(range(4)):
        for g in (lambda a, b, c, d: a+b+c+d, lambda a, b, c, d: a*b+c*d, lambda a, b, c, d: a*b-c*d, lambda a, b, c, d: (a+b)*(c+d), lambda a, b, c, d: (a-b)*(c-d), lambda a, b, c, d: (a+b)*(c-d), lambda a, b, c, d: a+b-c-d, lambda a, b, c, d: a*a+b*b-c*d, lambda a, b, c, d: a*b-c-d, lambda a, b, c, d: a*b+c+d, lambda a, b, c, d: a+b+c-d, lambda a, b, c, d: a*a+b*b-c*c-d*d, lambda a, b, c, d: a*a+b*b+c*c+d*d):
            r += [lambda *x, g=g, p=p: g(*(x[i] for i in p))]+[lambda *x, g=g, p=p, k=k: Fr(g(*(x[i] for i in p)))/k for k in (2, 3, 4)]
    r.append(lambda *x: math.isqrt(sum(x)) if math.isqrt(sum(x))**2 == sum(x) else None)
    return r
def fam6():
    J = lambda t: int("".join(map(str, t))); r = []
    for ua in (1, -1):
        for lb in (1, -1):
            u = lambda x, ua=ua: J(x[:3][::ua]); l = lambda x, lb=lb: J(x[3:][::lb])
            for k in range(1, 12): r += [lambda *x, u=u, l=l, k=k: Fr(abs(u(x)-l(x)), k), lambda *x, u=u, l=l, k=k: Fr(u(x)+l(x), k)]
    s = lambda t: sum(t); m = lambda t: t[0]*t[1]*t[2]
    r += [lambda *x: s(x[:3])*s(x[3:]), lambda *x: s(x), lambda *x: abs(m(x[:3])-m(x[3:])), lambda *x: m(x[:3])+m(x[3:]), lambda *x: s(v*v for v in x), lambda *x: abs(s(v*v for v in x[:3])-s(v*v for v in x[3:])), lambda *x: x[0]*x[5]+x[1]*x[4]+x[2]*x[3], lambda *x: x[0]*x[3]+x[1]*x[4]+x[2]*x[5], lambda *x: 2*s(x), lambda *x: 3*s(x)]
    return r
FAM = {2: fam2(), 3: fam3(), 4: fam4(), 6: fam6()}
def wheel_rules():
    r = [lambda p, q, k=k, c=c: p*k+c == q for k in (1, 2, 3, 4) for c in range(-9, 13)]+[lambda p, q: q == p*p, lambda p, q: q == p*p+1, lambda p, q: q == p*p-1, lambda p, q: q == p**3, lambda p, q: q == rev(p), lambda p, q: q == p*(p+1), lambda p, q: q == p**3-1, lambda p, q: q == p**3+1]; return r
def predict(data):
    """all values that a rule of the family gives for the hidden place"""
    out = set(); F = data["figs"]; done, last = F[:-1], F[-1]
    if data["shape"] == "wheel":
        w = F[0]; n = len(w); h = w.index(None); opp = [(i, i+n//2) for i in range(n//2)]; nxt = [(i, (i+1)) for i in range(n-1)]
        for prs in (opp, nxt, [(b, a) for a, b in opp]):
            for g in wheel_rules():
                if all(g(w[a], w[b]) for a, b in prs if h not in (a, b)): out |= {v for v in range(1, 700) if all(g(v if a == h else w[a], v if b == h else w[b]) for a, b in prs if h in (a, b))}
        return out
    h = last.index(None); k = len(last)-1; cand = set(range(1, 27)) if h in data["letters"] else range(1, 400)
    for g in FAM[k]:
        try:
            if any(g(*f[:-1]) != f[-1] for f in done): continue
            if h == k: out.add(g(*last[:-1]))
            else: out |= {v for v in cand if g(*[v if y is None else y for y in last[:-1]]) == last[-1]}
        except (ZeroDivisionError, ValueError, TypeError): continue
    for op in (sum, math.prod):          # the same total in every row / column
        t = {op(f) for f in done}
        if len(t) == 1:
            t = t.pop(); p = op([v for v in last if v is not None])
            if op is sum: out.add(t-p)
            elif t % p == 0: out.add(t//p)
    return {int(v) for v in out if v is not None and v == int(v)}
# ---------------- the questions
R = lambda a, b: rng.randint(a, b); two = lambda *a, **k: item(*a, **k)
# easy
for m in ("r", 1): item("E", "matrix rows: sum", "rows", lambda x: x[0]+x[1], lambda: (R(12, 48), R(11, 39)), "first + second = third", [("takes the difference", lambda x: abs(x[0]-x[1])), ("adds only one digit", lambda x: x[0]+x[1]//10)], m, lambda x, r: f"{x[0]} + {x[1]} = {r}")
for m in ("r", 0): item("E", "matrix columns: product", "cols", lambda x: x[0]*x[1], lambda: (R(3, 12), R(4, 15)), "first × second = third", [("adds instead of multiplying", lambda x: x[0]+x[1])], m, lambda x, r: f"{x[0]} × {x[1]} = {r}")
for m in ("r", 2): item("E", "triangles: sum of the corners", "tri", lambda x: sum(x), lambda: (R(3, 20), R(3, 20), R(3, 20)), "inside = sum of the three corners", [("leaves out the top corner", lambda x: x[0]+x[2]), ("leaves out the right corner", lambda x: x[0]+x[1])], m, lambda x, r: f"{x[0]} + {x[1]} + {x[2]} = {r}")
for m in ("r", 3): item("E", "crosses: sum of the arms", "cross", lambda x: sum(x), lambda: tuple(R(2, 15) for _ in range(4)), "centre = sum of the four arms", [("leaves out the left arm", lambda x: sum(x[:3])), ("leaves out the top arm", lambda x: sum(x[1:]))], m, lambda x, r: " + ".join(map(str, x))+f" = {r}")
for m in ("r", 0): item("E", "L-shapes: difference", "L", lambda x: x[0]-x[1], lambda: (R(35, 90), R(8, 30)), "corner = top − right", [("adds instead of subtracting", lambda x: x[0]+x[1]), ("subtracts digit by digit without borrowing", lambda x: x[0]-x[1]+10)], m, lambda x, r: f"{x[0]} − {x[1]} = {r}")
# medium
for m in ("r", 0): item("M", "crosses: products of opposite arms, sum", "cross", lambda x: x[0]*x[2]+x[1]*x[3], lambda: tuple(R(2, 12) for _ in range(4)), "centre = top × bottom + left × right", [("multiplies neighbours", lambda x: x[0]*x[1]+x[2]*x[3]), ("takes the difference of the products", lambda x: abs(x[0]*x[2]-x[1]*x[3])), ("adds all four arms", lambda x: sum(x))], m, lambda x, r: f"{x[0]} × {x[2]} + {x[3]} × {x[1]} = {r}")
for m in ("r", 2): item("M", "crosses: products of opposite arms, difference", "cross", lambda x: x[0]*x[2]-x[1]*x[3], lambda: (R(7, 15), R(2, 8), R(7, 13), R(2, 8)), "centre = top × bottom − left × right", [("adds the products", lambda x: x[0]*x[2]+x[1]*x[3]), ("multiplies neighbours", lambda x: x[0]*x[1]-x[2]*x[3]), ("subtracts the side arms singly", lambda x: x[0]*x[2]-x[1]-x[3])], m, lambda x, r: f"{x[0]} × {x[2]} − {x[3]} × {x[1]} = {r}")
for m in ("r", 1): item("M", "crosses: half of the sum", "cross", lambda x: Fr(sum(x), 2), lambda: tuple(R(5, 24) for _ in range(4)), "centre = sum of the four arms ÷ 2", [("does not divide", lambda x: sum(x)), ("divides by 4", lambda x: Fr(sum(x), 4)), ("adds top and bottom only", lambda x: x[0]+x[2])], m, lambda x, r: f"({' + '.join(map(str, x))}) ÷ 2 = {r}")
for m in ("r", 0): item("M", "L-shapes: multiple and difference", "L", lambda x: 3*x[0]-x[1], lambda: (R(9, 30), R(4, 25)), "corner = 3 × top − right", [("takes 2 × top − right", lambda x: 2*x[0]-x[1]), ("adds the right number", lambda x: 3*x[0]+x[1]), ("multiplies the right number", lambda x: 3*x[1]-x[0])], m, lambda x, r: f"3 × {x[0]} − {x[1]} = {r}")
for m in ("r", 1): item("M", "L-shapes: square and difference", "L", lambda x: x[0]**2-x[1], lambda: (R(6, 15), R(5, 30)), "corner = top² − right", [("adds the right number", lambda x: x[0]**2+x[1]), ("doubles the top number", lambda x: 2*x[0]-x[1]), ("forgets the right number", lambda x: x[0]**2)], m, lambda x, r: f"{x[0]}² − {x[1]} = {r}")
for m in ("r", 2): item("M", "triangles: product and sum", "tri", lambda x: x[0]*x[2]+x[1], lambda: (R(3, 14), R(5, 25), R(3, 14)), "inside = left × right + top", [("subtracts the top number", lambda x: x[0]*x[2]-x[1]), ("multiplies left and top", lambda x: x[0]*x[1]+x[2]), ("adds all corners", lambda x: sum(x))], m, lambda x, r: f"{x[0]} × {x[2]} + {x[1]} = {r}")
for m in ("r", 1): item("M", "triangles: sum times a number", "tri", lambda x: (x[0]+x[2])*x[1], lambda: (R(3, 14), R(3, 9), R(3, 14)), "inside = (left + right) × top", [("multiplies only the right number", lambda x: x[0]+x[2]*x[1]), ("takes the difference of left and right", lambda x: abs(x[0]-x[2])*x[1]), ("multiplies left and right", lambda x: x[0]*x[2]+x[1])], m, lambda x, r: f"({x[0]} + {x[2]}) × {x[1]} = {r}")
for m in ("r", 0): item("M", "triangles: sum of squares", "tri", lambda x: sum(v*v for v in x), lambda: (R(2, 10), R(2, 10), R(2, 10)), "inside = sum of the squares of the corners", [("adds the corners", lambda x: sum(x)), ("squares only two corners", lambda x: x[0]**2+x[1]**2+x[2]), ("multiplies the corners", lambda x: x[0]*x[1]*x[2])], m, lambda x, r: " + ".join(f"{v}²" for v in x)+f" = {r}")
for m in ("r", 1): item("M", "circles with four sectors: equal products", "circ", lambda x: Fr(x[0]*x[2], x[1]), lambda: (R(4, 18), R(3, 12), R(4, 18)), "the products of opposite sectors are equal", [("adds opposite sectors", lambda x: x[0]+x[2]-x[1]), ("multiplies neighbours", lambda x: Fr(x[0]*x[1], x[2])), ("takes the next sectors", lambda x: Fr(x[1]*x[2], x[0]))], m, lambda x, r: f"{x[0]} × {x[2]} = {x[1]} × {r}", ok=lambda x, r: r not in x)
for m in ("r", "r"): item("M", "circles with six sectors: digit sums", "spokes", lambda x: sum(x[:3])*sum(x[3:]), lambda: tuple(R(1, 9) for _ in range(6)), "centre = sum of the upper digits × sum of the lower digits", [("adds all six digits", lambda x: sum(x)), ("multiplies the sums of left and right halves", lambda x: (x[0]+x[3])*(x[2]+x[5])), ("adds the two sums twice", lambda x: 2*sum(x))], m, lambda x, r: f"({x[0]} + {x[1]} + {x[2]}) × ({x[3]} + {x[4]} + {x[5]}) = {r}")
for m in ("r", 1): item("M", "matrix rows: square and sum", "rows", lambda x: x[0]**2+x[1], lambda: (R(4, 14), R(5, 40)), "first² + second = third", [("doubles the first number", lambda x: 2*x[0]+x[1]), ("subtracts the second number", lambda x: x[0]**2-x[1]), ("multiplies the two numbers", lambda x: x[0]*x[1])], m, lambda x, r: f"{x[0]}² + {x[1]} = {r}")
for m in ("r", 0): item("M", "matrix columns: third part of the sum", "cols", lambda x: Fr(x[0]+x[1], 3), lambda: (R(9, 60), R(9, 60)), "(first + second) ÷ 3 = third", [("divides by 2", lambda x: Fr(x[0]+x[1], 2)), ("takes the difference", lambda x: Fr(abs(x[0]-x[1]), 3)), ("does not divide", lambda x: x[0]+x[1])], m, lambda x, r: f"({x[0]} + {x[1]}) ÷ 3 = {r}")
for T_, m in ((360, "r"), (240, 1)): item("M", "matrix rows: the same product", "rows", lambda x, T_=T_: Fr(T_, x[0]*x[1]), lambda: (R(2, 20), R(2, 20)), f"the product of every row is {T_}", [("makes the sums equal", lambda x: None), ("multiplies only two numbers", lambda x, T_=T_: Fr(T_, x[0]))], m, lambda x, r: f"{x[0]} × {x[1]} × {r} = {T_}", ok=lambda x, r: r > 1 and r not in x)
for m in ("r", 2): item("M", "matrix with four numbers in a row", "rows", lambda x: x[0]*x[1]-x[2], lambda: (R(3, 12), R(3, 12), R(4, 30)), "first × second − third = fourth", [("adds the third number", lambda x: x[0]*x[1]+x[2]), ("adds the first two numbers", lambda x: x[0]+x[1]+x[2]), ("multiplies the first and the third", lambda x: abs(x[0]*x[2]-x[1]))], m, lambda x, r: f"{x[0]} × {x[1]} − {x[2]} = {r}")
for m in ("r", 0): item("M", "matrix with four numbers in a column", "cols", lambda x: x[0]+x[1]-x[2], lambda: (R(8, 40), R(8, 40), R(5, 40)), "first + second = third + fourth", [("adds all three numbers", lambda x: sum(x)), ("adds the first and the third", lambda x: x[0]+x[2]-x[1]), ("takes the mean", lambda x: Fr(sum(x), 3))], m, lambda x, r: f"{x[0]} + {x[1]} = {x[2]} + {r}")
for m in ("r", 1): item("M", "squares: product of differences", "sq", lambda x: (x[0]-x[2])*(x[1]-x[3]), lambda: (R(10, 25), R(10, 25), R(2, 9), R(2, 9)), "centre = (upper left − lower right) × (upper right − lower left)", [("adds the two differences", lambda x: x[0]-x[2]+x[1]-x[3]), ("takes the differences along the sides", lambda x: abs(x[0]-x[1])*abs(x[2]-x[3])), ("adds all corners", lambda x: sum(x))], m, lambda x, r: f"({x[0]} − {x[2]}) × ({x[1]} − {x[3]}) = {r}")
for m in ("r", 3): item("M", "squares: root of the sum", "sq", lambda x: math.isqrt(sum(x)) if math.isqrt(sum(x))**2 == sum(x) else None, lambda: tuple(R(5, 60) for _ in range(4)), "centre = square root of the sum of the corners", [("takes a quarter of the sum", lambda x: Fr(sum(x), 4)), ("takes half of the sum", lambda x: Fr(sum(x), 2)), ("leaves out one corner", lambda x: sum(x[:3]))], m, lambda x, r: f"{' + '.join(map(str, x))} = {r}²", lo=7)
LS = "Letters stand for their places in the alphabet. Every row follows one rule. Which letter is missing?"; LN = "Letters stand for their places in the alphabet. Every row follows one rule. Which number is missing?"
for m in ("r", 1): item("M", "letters and numbers: places multiplied", "rows", lambda x: x[0]*x[1], lambda: (R(2, 16), R(2, 16)), "place of the first letter × place of the second letter", [("adds the places", lambda x: x[0]+x[1]), ("takes the next place", lambda x: x[0]*(x[1]+1))], m, lambda x, r: f"{L_(x[0])} = {x[0]}, {L_(x[1])} = {x[1]}: {x[0]} × {x[1]} = {r}", stem=LN if m == "r" else LS, letters=(0, 1))
def wheel(d, concept, w, h, rule, wr, calc, stem=None):
    key = w[h]; dt = list(w); dt[h] = None; data = dict(shape="wheel", figs=[dt], letters=[]); P = predict(data); assert key in P, (concept, P); wr = [(a, b) for a, b in wr if a != key]+[(key+i, f"slip of {abs(i)}") for i in (1, -1, 2)]
    wr = [z for z in wr if z[0] not in P]; K.add(d, concept, stem or STEM["wheel"], key, wr, f"Rule: {rule}. {calc}.", data=data, img="x", width=WI["wheel"])
wheel("M", "wheel: clockwise step", [3, 7, 15, 31, 63, 127, 255, 511], 5, "clockwise, every number is twice the one before it plus 1", [(126, "doubles and forgets the 1"), (95, "adds 32 once more"), (128, "adds 2 instead of 1"), (159, "takes the mean of the neighbours")], "63 × 2 + 1 = 127, 127 × 2 + 1 = 255")
wheel("M", "wheel: clockwise step", [4, 7, 13, 25, 49, 97, 193, 385], 4, "clockwise, every number is twice the one before it less 1", [(50, "doubles and forgets the 1"), (51, "adds 1 instead of taking it away"), (37, "adds 12 again"), (61, "takes the mean of the neighbours")], "25 × 2 − 1 = 49, 49 × 2 − 1 = 97")
wheel("M", "wheel: opposite sectors", [7, 9, 12, 5, 50, 82, 145, 26], 6, "opposite sectors: lower number = upper number² + 1", [(144, "forgets to add 1"), (143, "takes 1 away"), (146, "adds 2"), (24, "doubles instead of squaring"), (113, "takes the mean of the neighbours")], "7² + 1 = 50, 9² + 1 = 82, 12² + 1 = 145, 5² + 1 = 26")
wheel("M", "wheel: opposite sectors", [4, 6, 3, 5, 64, 216, 27, 125], 1, "opposite sectors: one number is the cube of the other", [(36, "squares instead of finding the cube root"), (72, "divides 216 by 3"), (8, "wrong cube root"), (14, "takes a square root")], "4³ = 64, 6³ = 216, 3³ = 27, 5³ = 125")
# difficult
for m in ("r", 1): item("D", "crosses: squares and a product", "cross", lambda x: x[0]**2+x[2]**2-x[1]*x[3], lambda: (R(4, 13), R(2, 11), R(4, 13), R(2, 11)), "centre = top² + bottom² − left × right", [("adds the product", lambda x: x[0]**2+x[2]**2+x[1]*x[3]), ("multiplies top and bottom", lambda x: x[0]*x[2]-x[1]*x[3]), ("squares the side arms", lambda x: abs(x[1]**2+x[3]**2-x[0]*x[2])), ("forgets the side arms", lambda x: x[0]**2+x[2]**2)], m, lambda x, r: f"{x[0]}² + {x[2]}² − {x[3]} × {x[1]} = {r}")
for m in ("r", 0): item("D", "triangles: square of a sum", "tri", lambda x: (x[0]+x[2])**2-x[1], lambda: (R(2, 9), R(5, 40), R(2, 9)), "inside = (left + right)² − top", [("adds the top number", lambda x: (x[0]+x[2])**2+x[1]), ("squares singly", lambda x: x[0]**2+x[2]**2-x[1]), ("multiplies left and right", lambda x: x[0]*x[2]+x[1])], m, lambda x, r: f"({x[0]} + {x[2]})² − {x[1]} = {r}")
for m in ("r", "r"): item("D", "circles with six sectors: numbers of three digits", "spokes", lambda x: Fr(abs(int("%d%d%d" % x[:3])-int("%d%d%d" % x[3:])), 3), lambda: tuple(R(1, 9) for _ in range(6)), "read the upper and the lower digits as numbers; centre = difference ÷ 3", [("does not divide", lambda x: abs(int("%d%d%d" % x[:3])-int("%d%d%d" % x[3:]))), ("divides by 2", lambda x: Fr(abs(int("%d%d%d" % x[:3])-int("%d%d%d" % x[3:])), 2)), ("multiplies the digit sums", lambda x: sum(x[:3])*sum(x[3:])), ("reads the lower digits from right to left", lambda x: Fr(abs(int("%d%d%d" % x[:3])-int("%d%d%d" % x[3:][::-1])), 3))], m, lambda x, r: (lambda a, b: f"({max(a, b)} − {min(a, b)}) ÷ 3 = {r}")(int("%d%d%d" % x[:3]), int("%d%d%d" % x[3:])), lo=20)
for m in ("r", 1): item("D", "matrix rows: digits turned round", "rows", lambda x: rev(x[0])+x[1], lambda: (R(1, 8)*10+R(1, 8), R(11, 49)), "turn the digits of the first number round and add the second", [("adds without turning the digits round", lambda x: x[0]+x[1]), ("turns the second number round as well", lambda x: rev(x[0])+rev(x[1])), ("turns only the second number round", lambda x: x[0]+rev(x[1]))], m, lambda x, r: f"{x[0]} → {rev(x[0])}, {rev(x[0])} + {x[1]} = {r}", ok=lambda x, r: x[0] != rev(x[0]) and x[1] % 10)
LC = "Letters stand for their places in the alphabet. Every column follows one rule. Which number is missing?"
for m in ("r", 1): item("D", "letters and numbers: two operations", "cols", lambda x: (x[0]**2+x[1]), lambda: (R(3, 14), R(3, 25)), "place of the upper letter squared + place of the lower letter", [("multiplies the places", lambda x: x[0]*x[1]), ("adds the places", lambda x: x[0]+x[1]), ("squares the lower letter", lambda x: x[1]**2+x[0]), ("forgets the lower letter", lambda x: x[0]**2)], m, lambda x, r: f"{L_(x[0])} = {x[0]}, {L_(x[1])} = {x[1]}: {x[0]}² + {x[1]} = {r}", stem=LC if m == "r" else LC.replace("Which number", "Which letter"), letters=(0, 1))
@K.rule(r".")
def _(m, o, d, data):
    h = data["figs"][-1].index(None); P = predict(data)
    if data["shape"] != "wheel" and h in data["letters"]: P = {L_(v) for v in P if 0 < v < 27}
    return [x for x in o.values() if x in {str(v) for v in P}]
SKEL_BY_RULE = True
def core(s): return s
# ---------------- figures
def draw(W, order):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle, Polygon, Wedge
    for q in order:
        D = q["data"]; sh = D["shape"]; F = D["figs"]; q["img"] = f"c{q['no']:02d}.png"
        tx = lambda i, v: "?" if v is None else (L_(v) if i in D["letters"] else str(v))
        def T(ax, x, y, s, fs=15): ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold" if s == "?" else "normal", family="DejaVu Sans")
        if sh in ("rows", "cols"):
            n, m = len(F), len(F[0]); r_, c_ = (n, m) if sh == "rows" else (m, n); fig, ax = plt.subplots(figsize=(c_*.75, r_*.6))
            for i, f in enumerate(F):
                for j, v in enumerate(f): a, b = (i, j) if sh == "rows" else (j, i); ax.add_patch(Rectangle((b, -a-1), 1, 1, fill=False, lw=1.3)); T(ax, b+.5, -a-.5, tx(j, v))
            ax.set_xlim(-.04, c_+.04); ax.set_ylim(-r_-.04, .04); ax.axis("off")
        else:
            k = len(F); fig, axs = plt.subplots(1, k, figsize=((2.9 if sh in ("tri", "sq") else 2.35)*k, {"L": 1.6, "tri": 1.95}.get(sh, 2.35))); axs = [axs] if k == 1 else axs
            for ax, f in zip(axs, F):
                wd_ = 2.05 if sh in ("tri", "sq") else 1.62; ax.set_xlim(-wd_, wd_); ax.set_ylim(*{"L": (-1.1, 1.1), "tri": (-1.25, 1.5)}.get(sh, (-1.62, 1.62))); ax.set_aspect("equal"); ax.axis("off"); B = lambda x, y, s=1.0: ax.add_patch(Rectangle((x-s/2, y-s/2), s, s, fill=False, lw=1.3)); t = [tx(i, v) for i, v in enumerate(f)]
                if sh == "cross":
                    for (x, y), v in zip([(0, 1), (1, 0), (0, -1), (-1, 0), (0, 0)], t): B(x, y); T(ax, x, y, v)
                elif sh == "L":
                    for (x, y), v in zip([(-.5, .5), (.5, -.5), (-.5, -.5)], t): B(x, y); T(ax, x, y, v)
                elif sh == "tri":
                    ax.add_patch(Polygon([(-1, -.8), (0, .95), (1, -.8)], fill=False, lw=1.3))
                    for (x, y), v in zip([(-1.3, -.95), (0, 1.25), (1.3, -.95), (0, -.25)], t): T(ax, x, y, v)
                elif sh == "sq":
                    B(0, 0, 1.9)
                    for (x, y), v in zip([(-1.28, 1.25), (1.28, 1.25), (1.28, -1.25), (-1.28, -1.25), (0, 0)], t): T(ax, x, y, v)
                elif sh == "circ":
                    ax.add_patch(Circle((0, 0), 1.35, fill=False, lw=1.3)); ax.plot([-1.35, 1.35], [0, 0], "k", lw=1.3); ax.plot([0, 0], [-1.35, 1.35], "k", lw=1.3)
                    for (x, y), v in zip([(-.58, .55), (.58, .55), (.58, -.55), (-.58, -.55)], t): T(ax, x, y, v)
                elif sh == "spokes":
                    ax.add_patch(Circle((0, 0), 1.5, fill=False, lw=1.3)); ax.add_patch(Circle((0, 0), .58, fill=False, lw=1.3))
                    for a in range(0, 360, 60): ax.plot([.58*math.cos(math.radians(a)), 1.5*math.cos(math.radians(a))], [.58*math.sin(math.radians(a)), 1.5*math.sin(math.radians(a))], "k", lw=1.3)
                    for a, v in zip((150, 90, 30, 210, 270, 330), t): T(ax, 1.04*math.cos(math.radians(a)), 1.04*math.sin(math.radians(a)), v)
                    T(ax, 0, 0, t[6], 14)
                elif sh == "wheel":
                    n = len(t); ax.add_patch(Circle((0, 0), 1.58, fill=False, lw=1.3))
                    for i, v in enumerate(t):
                        a = math.radians(90-360/n*(i+.5)); e = math.radians(90-360/n*i); ax.plot([0, 1.58*math.cos(e)], [0, 1.58*math.sin(e)], "k", lw=1.2); T(ax, 1.08*math.cos(a), 1.08*math.sin(a), v, 13)
        fig.subplots_adjust(0, 0, 1, 1, wspace=.02); fig.savefig(os.path.join(W, q["img"]), dpi=170); plt.close(fig)
