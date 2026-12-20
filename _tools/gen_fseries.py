"""Topic 01 Figure Series: 30 rules x 2 instances. S(i) gives figure i; the answer is S(n). Each wrong figure changes named parts of the answer."""
from figkit import PERIOD
NAME = "Figure Series"; SHORT = "fseries"
PATTERN = ("MAH-CET format: four or five problem figures and five answer figures. Choices are printed in the paper's own order: (A) 2, (B) 3, (C) 1, (D) 4, (E) 5. "
           "Medium questions follow two elements at once, as in Q8, Q12, Q14 and Q17 of the paper.")
ANG = {1: "45°", 2: "90°", 3: "135°", 4: "180°"}
WD = {"sq": "square", "cir": "circle", "tri": "triangle", "dia": "diamond", "hex": "hexagon", "star": "star", "plus": "plus sign", "semi": "semicircle", "cross": "cross"}
SH = {0: "white", 1: "black", 2: "lined"}


def way(d): return "clockwise" if d > 0 else "anticlockwise"
def turn(d): return f"{ANG[abs(d)]} {way(d)}"
def places(d): return f"{abs(d)} place{'s' if abs(d) > 1 else ''} {way(d)}"


def build(q):
    easy(q); medium1(q); medium2(q); difficult(q)


def easy(q):
    for k, d, r0 in [("arrow", 3, 1), ("pin", -1, 6)]:
        S = lambda i, k=k, d=d, r0=r0: [dict(id="a", k=k, s=34, r=(r0+d*i) % 8)]; L = r0+3*d
        q("E1", "one element turns by a fixed angle", 4, S, f"The {k} turns {turn(d)} at every step. Turn figure D once more by the same angle.",
          [({("a", "r"): L % 8}, "repeats figure D; no turn was made"), ({("a", "r"): (L-d) % 8}, f"turned {way(-d)} instead of {way(d)}"),
           ({("a", "r"): (L+2*d) % 8}, "turned two steps instead of one"), ({("a", "r"): (L+(1 if d == 3 else 4)) % 8}, f"turned by a wrong angle ({'45°' if d == 3 else '180°'})")])
    for k, d, p0, ck in [("cir", -2, 0, "plus"), ("sq", 3, 1, "cross")]:
        S = lambda i, k=k, d=d, p0=p0, ck=ck: [dict(id="c", k=ck, s=9), dict(id="m", k=k, f=1, s=12, path="sq8", p=(p0+d*i) % 8)]; L = p0+3*d; nm = {"cir": "dot", "sq": "black square"}[k]
        q("E2", "marker moves round the border by a fixed step", 4, S, f"Number the corners and mid-sides 1 to 8. The {nm} moves {places(d)} each time (one place = half a side).",
          [({("m", "p"): L % 8}, "repeats figure D"), ({("m", "p"): (L-d) % 8}, f"moved {way(-d)}"), ({("m", "p"): (L+d-1) % 8}, "counted one place wrong"),
           ({("m", "p"): (L+d+1) % 8}, "counted one place wrong on the other side")])
    for n0, d in [(3, 1), (8, -1)]:
        S = lambda i, n0=n0, d=d: [dict(id="g", k="poly", s=38, n=n0+d*i), dict(id="c", k="cir", f=1, s=6)]; a = n0+4*d
        q("E3", "number of sides changes by one", 4, S, f"The sides are {', '.join(str(n0+d*i) for i in range(4))}, so the next figure has {a} sides. The dot stays.",
          [({("g", "n"): a-d}, f"still {a-d} sides, as in figure D"), ({("g", "n"): a+d}, f"{a+d} sides: two steps at once"),
           ({("c", "f"): 0}, "right number of sides, but the dot became white"), ({("g", "n"): a-2*d}, f"{a-2*d} sides: goes back to figure C")])
    S = lambda i: [dict(id="g", k="dots", n=1+2*i, w2=3, rows=4, g=20)]
    q("E4", "count rises or falls by two", 4, S, "Count the dots: 1, 3, 5, 7. Each step adds 2, so the answer has 9.",
      [({("g", "n"): x}, f"{x} dots: {y}") for x, y in [(8, "added 1 instead of 2"), (10, "added 3 instead of 2"), (7, "repeats figure D"), (11, "added 4, two steps at once")]])
    S = lambda i: [dict(id="g", k="bars", n=9-2*i, s=26, w2=9, g=9)]
    q("E4", "count rises or falls by two", 4, S, "Count the lines: 9, 7, 5, 3. Each step removes 2, so the answer has 1.",
      [({("g", "n"): x}, f"{x} lines: {y}") for x, y in [(2, "removed 1 instead of 2"), (3, "repeats figure D"), (4, "added 1 line"), (5, "repeats figure C")]])
    for d, p0, f in [(3, 0, 1), (-2, 3, 2)]:
        S = lambda i, d=d, p0=p0, f=f: [dict(id="w", k="wheel", s=40), dict(id="b", k="sector", s=40, w=(p0+d*i) % 8, f=f)]; L = p0+3*d
        q("E5", "shaded sector moves round a wheel", 4, S, f"The {SH[f]} part moves {places(d)} at each step (each part is one eighth of the circle).",
          [({("b", "w"): L % 8}, "repeats figure D"), ({("b", "w"): (L-d) % 8}, f"moved {way(-d)}"), ({("b", "w"): (L+d+1) % 8}, "moved by a wrong number of parts"),
           ({("b", "f"): 3-f}, "right place, but the shading was changed")])


def medium1(q):
    for k, d, r0, mk, e, p0 in [("arrow", 2, 1, "cir", -1, 2), ("pin", -3, 0, "sq", 2, 1)]:
        S = lambda i, k=k, d=d, r0=r0, mk=mk, e=e, p0=p0: [dict(id="a", k=k, s=22, r=(r0+d*i) % 8), dict(id="m", k=mk, f=1, s=10, path="sq8", p=(p0+e*i) % 8)]; A = r0+4*d; M = p0+4*e
        nm = {"cir": "dot", "sq": "black square"}[mk]
        q("M1", "centre turns one way, marker moves the other way", 4, S, f"The {k} turns {turn(d)}; the {nm} moves {places(e)}.",
          [({("a", "r"): (A-d) % 8}, f"the {k} was not turned"), ({("m", "p"): (M-e) % 8}, f"the {nm} was not moved"), ({("m", "p"): (M-2*e) % 8}, f"the {nm} moved {way(-e)}"),
           ({("a", "r"): (A+4) % 8}, f"the {k} points the opposite way")])
    for O, I in [(["sq", "cir", "tri"], ["star", "plus"]), (["dia", "hex", "cir"], ["semi", "cross"])]:
        S = lambda i, O=O, I=I: [dict(id="o", k=O[i % 3], s=42), dict(id="c", k=I[i % 2], s=11, f=1)]; o, c = O[2], I[1]
        q("M2", "outer shape in a cycle of 3, inner symbol in a cycle of 2", 5, S,
          f"Outer shapes repeat {', '.join(WD[x] for x in O)}; the sixth figure has the {WD[o]}. Inner symbols alternate {WD[I[0]]}, {WD[I[1]]}; the sixth has the {WD[c]}.",
          [({("c", "k"): I[0]}, f"inner symbol should be the {WD[c]}"), ({("o", "k"): O[0]}, f"outer shape should be the {WD[o]}"), ({("o", "k"): O[1]}, "repeats the outer shape of figure E"),
           ({("o", "k"): O[0], ("c", "k"): I[0]}, "both parts are those of figure A")])
    for I, d in [([("cir", 1), ("tri", 0), ("plus", 1)], 1), ([("sq", 2), ("star", 1), ("dia", 0)], -1)]:
        S = lambda i, I=I, d=d: [dict(id="abc"[j], k=k, f=f, s=13, path="col3", p=(j+d*i) % 3) for j, (k, f) in enumerate(I)]
        an = [(j+d*5) % 3 for j in range(3)]; P = lambda o: {("abc"[j], "p"): o[j] for j in range(3)}; w, u = ("down", "up") if d > 0 else ("up", "down")
        q("M3", "stacked symbols shift by one place", 5, S,
          f"All three symbols move {w} one place; the {'lowest goes to the top' if d > 0 else 'top one goes to the bottom'}. Figure F therefore has the same order as figure C.",
          [(P([(j+d*4) % 3 for j in range(3)]), "repeats figure E"), (P([(j+d*3) % 3 for j in range(3)]), f"moved {u} instead of {w}"),
           (P([an[0], an[2], an[1]]), "only one symbol is in its right place; the other two are exchanged"), (P([an[1], an[0], an[2]]), "two of the symbols are exchanged")])
    for a0, k, b0, e in [(3, "dots", 5, -1), (2, "bars", 1, 1)]:
        S = lambda i, a0=a0, k=k, b0=b0, e=e: [dict(id="o", k="open", s=43, n=a0+i), dict(id="d", k=k, n=b0+e*i, s=13, w2=3 if k == "dots" else 5, rows=2, g=15 if k == "dots" else 9, d=5)]
        A, B = a0+4, b0+4*e; nm = "dot" if k == "dots" else "line"
        q("M4", "outer outline grows while the inner count changes", 4, S, f"The outline gains one side ({a0} to {a0+3}, so next {A}); the inside {'loses' if e < 0 else 'gains'} one {nm} (next {B}).",
          [({("d", "n"): B-e}, f"the number of {nm}s is that of figure D"), ({("o", "n"): A-1}, "no side was added to the outline"), ({("o", "n"): A+1}, "two sides were added"),
           ({("d", "n"): B-2*e, ("o", "n"): A-1}, f"the outline is that of figure D and the {nm}s are those of figure C")])
    for v in (0, 1):
        if v == 0:
            st = [0, 4, 0, 4]; S = lambda i: [dict(id="abcd"[j], k="tri", s=11, x=14+24*j, y=50, f=1, r=(st[j]+(4 if i > j else 0)) % 8) for j in range(4)]
            T = lambda L: {("abcd"[j], "r"): (st[j]+(4 if j in L else 0)) % 8 for j in range(4)}; nm, act, o = "triangle", "turned over", "from left to right"
        else:
            s2 = [1, 0, 0, 1]; S = lambda i: [dict(id="abcd"[j], k="cir", s=10, x=50, y=14+24*j, f=s2[j] ^ (1 if i > j else 0)) for j in range(4)]
            T = lambda L: {("abcd"[j], "f"): s2[j] ^ (1 if j in L else 0) for j in range(4)}; nm, act, o = "circle", "changed in colour", "from bottom to top"
        q("M5", "one part changes at each step, in order", 4, S, f"One {nm} is {act} at each step, {o}. Three are done; the fourth changes now.",
          [(T([0, 1, 2]), f"repeats figure D; no {nm} was {act}"), (T([0, 1, 3]), f"the fourth {nm} is right but the third was changed back"), (T([1, 2]), f"the first {nm} was changed back instead"),
           (T([0, 1]), "goes back to figure C")])
    for d, r0, e, t0 in [(3, 0, -1, 3), (-2, 7, 1, 2)]:
        S = lambda i, d=d, r0=r0, e=e, t0=t0: [dict(id="o", k="ring", s=43), dict(id="h", k="hand", s=39, r=(r0+d*i) % 8), dict(id="c", k="handc", s=27, r=(t0+e*i) % 8)]; A, B = r0+4*d, t0+4*e
        assert all((r0+d*i) % 8 != (t0+e*i) % 8 for i in range(5)), ("M6", d)
        q("M6", "two hands turn at different speeds", 4, S, f"The arrow hand turns {turn(d)}; the ring-ended hand turns {turn(e)}.",
          [({("h", "r"): (A-d) % 8}, "the arrow hand was not turned"), ({("c", "r"): (B-e) % 8}, "the ring-ended hand was not turned"), ({("c", "r"): (B-2*e) % 8}, f"the ring-ended hand turned {way(-e)}"),
           ({("h", "r"): (A-d+e) % 8}, "the arrow hand was turned by the angle of the other hand")])
    for v in (0, 1):
        if v == 0: S = lambda i: [dict(id="c", k="sq", s=17), dict(id="m", k="cir", f=1, s=11, path="sq8", p=(i*(i+1)//2) % 8)]; a, key, w = 2, ("m", "p"), "The dot moves 1, 2, 3 places clockwise, so now 4 places."
        else: S = lambda i: [dict(id="m", k="flag", f=1, s=33, r=(-(i*(i+1)//2)) % 8)]; a, key, w = -10, ("m", "r"), "The flag turns 45°, 90°, 135° anticlockwise, so now 180°."
        sg = 1 if v == 0 else -1; L = a-4*sg
        q("M7", "the step itself grows", 4, S, w,
          [({key: (L+3*sg) % 8}, f"repeats the last step ({'3 places' if v == 0 else '135°'}) instead of a larger one"), ({key: L % 8}, "repeats figure D"),
           ({key: (L+sg) % 8}, f"starts again with the first step ({'1 place' if v == 0 else '45°'})"), ({key: (L+5*sg) % 8}, "the step grew by two instead of one")])
    for v, (a1, a2) in enumerate([(1, 2), (3, 1)]):
        cum = [0, a1, a1+a2, 2*a1+a2, 2*a1+2*a2, 3*a1+2*a2]
        if v == 0: S = lambda i, cum=cum: [dict(id="m", k="flag", f=0, s=33, r=cum[i] % 8)]; key = ("m", "r"); t = "The flag turns 45° and 90° clockwise in turn (45°, 90°, 45°, 90°), so the next turn is 45°."
        else: S = lambda i, cum=cum: [dict(id="c", k="dia", s=15), dict(id="m", k="tri", f=1, s=13, path="sq8", p=cum[i] % 8)]; key = ("m", "p"); t = "The black triangle moves 3 places and 1 place clockwise in turn (3, 1, 3, 1), so the next move is 3 places."
        L = cum[4]
        q("M8", "two different steps alternate", 5, S, t, [({key: (L+a2) % 8}, "repeats the last step instead of the other one"), ({key: L % 8}, "repeats figure E"), ({key: (L-a1) % 8}, "went anticlockwise"),
                                                       ({key: (L+a1+a2) % 8}, "made both steps at once")])
    for b0, d, c0, e, kk in [(0, 2, 8, -1, "sq"), (7, -1, 0, 2, "tri")]:
        S = lambda i, b0=b0, d=d, c0=c0, e=e, kk=kk: [dict(id="g", k="grid"), dict(id="b", k=kk, f=1, s=11, path="g9", p=(b0+d*i) % 9), dict(id="c", k="cir", f=0, s=10, path="g9", p=(c0+e*i) % 9)]
        A, B = (b0+4*d) % 9, (c0+4*e) % 9; assert all((b0+d*i) % 9 != (c0+e*i) % 9 for i in range(5)), ("M9", d); nm = "black "+WD[kk]
        t = lambda d: f"{abs(d)} cell{'s' if abs(d) > 1 else ''} {'forward' if d > 0 else 'backward'}"
        q("M9", "two symbols move through a 3 × 3 grid", 4, S, f"Read the cells row by row. The {nm} moves {t(d)}; the white circle moves {t(e)}.",
          [({("b", "p"): (A-d) % 9}, f"the {nm} was not moved"), ({("c", "p"): (B-e) % 9}, "the circle was not moved"), ({("c", "p"): (B+e) % 9}, "the circle was moved two steps"),
           ({("b", "p"): B, ("c", "p"): A}, "the two symbols are exchanged")])
    for d, p0, K, ch, e in [(-1, 3, ("tri", "cir"), "F", 2), (3, 0, ("sq", "plus"), "R", -2)]:
        S = lambda i, d=d, p0=p0, K=K, ch=ch, e=e: [dict(id="l", k="letter", ch=ch, s=19, r=(e*i) % 8), dict(id="m", k=K[i % 2], f=1, s=11, path="sq8", p=(p0+d*i) % 8)]; P, R = p0+5*d, 5*e
        q("M10", "marker moves and changes shape while a letter turns", 5, S, f"The marker moves {places(d)} and alternates {WD[K[0]]}, {WD[K[1]]}. The letter {ch} turns {turn(e)}.",
          [({("m", "k"): K[0]}, f"the marker should be a {WD[K[1]]}"), ({("l", "r"): (R-e) % 8}, "the letter was not turned"), ({("l", "r"): (R+4) % 8}, f"the letter was turned {way(-e)}"),
           ({("m", "p"): (P-2*d) % 8}, f"the marker moved {way(-d)}")])


def medium2(q):
    for v, (n0, d) in enumerate([(1, 1), (7, -1)]):
        C = [("cir", 0), ("cir", 1)] if v == 0 else [("sq", 1), ("tri", 1)]
        S = lambda i, n0=n0, d=d, C=C: [dict(id="p", k="petals", s=44, n=n0+d*i), dict(id="c", k=C[i % 2][0], f=C[i % 2][1], s=10)]; a = n0+5*d; ck, cw = (("c", "f"), 0) if v == 0 else (("c", "k"), "sq")
        q("M11", "petals are filled one by one while the centre alternates", 5, S,
          f"Black petals: {', '.join(str(n0+d*i) for i in range(5))}, so {a} next. The centre alternates {'white, black' if v == 0 else 'square, triangle'}; the sixth is {'black' if v == 0 else 'a triangle'}.",
          [({ck: cw}, "the centre is that of figure E"), ({("p", "n"): a-d}, f"{a-d} black petals, as in figure E"), ({("p", "n"): a+d}, f"{a+d} black petals: two steps at once"), ({("p", "n"): a-d, ck: cw}, "repeats figure E")])
    for a, b, P, k, e, r0 in [(("cir", 1), ("sq", 0), (0, 2), "arrow", 1, 0), (("star", 1), ("cir", 0), (1, 3), "flag", -2, 1)]:
        S = lambda i, a=a, b=b, P=P, k=k, e=e, r0=r0: [dict(id="a", k=a[0], f=a[1], s=11, path="sq4", p=P[i % 2]), dict(id="b", k=b[0], f=b[1], s=11, path="sq4", p=P[(i+1) % 2]), dict(id="c", k=k, s=20, r=(r0+e*i) % 8, f=1)]
        R = r0+5*e; sw = {("a", "p"): P[0], ("b", "p"): P[1]}
        q("M12", "corner symbols change places while the centre turns", 5, S, f"The two corner symbols change places each time. The {k} turns {turn(e)}.",
          [(sw, "the corner symbols did not change places"), ({("c", "r"): (R-e) % 8}, f"the {k} was not turned"), ({("c", "r"): (R-2*e) % 8}, f"the {k} was turned {way(-e)}"), ({**sw, ("c", "r"): (R-e) % 8}, "repeats figure E")])
    for K, d in [(("sq", "cir", "tri"), 1), (("dia", "pent", "cir"), -1)]:
        S = lambda i, K=K, d=d: [dict(id="lmn"[j], k=K[(j-d*i) % 3], s=(45, 17, 7)[j], f=(0, 0, 1)[j]) for j in range(3)]
        P = lambda o, K=K: {("lmn"[j], "k"): K[o[j]] for j in range(3)}; A = [(j-d*5) % 3 for j in range(3)]
        q("M13", "nested shapes move one layer", 5, S,
          f"Each shape moves one layer {'inwards and the innermost comes outside' if d > 0 else 'outwards and the outermost goes to the centre'}. The innermost is always black. The order repeats after three figures, so the sixth is like the third.",
          [(P([(j-d*4) % 3 for j in range(3)]), "repeats figure E"), (P([0, 1, 2]), f"moved {'outwards' if d > 0 else 'inwards'}"), (P([A[0], A[2], A[1]]), "outer shape is right, the two inner ones are exchanged"),
           (P([A[1], A[0], A[2]]), "the two larger shapes are exchanged")])
    for n0, d, r0, e in [(1, 1, 0, 1), (5, -1, 2, -3)]:
        S = lambda i, n0=n0, d=d, r0=r0, e=e: [dict(id="a", k="arrow", s=38, n=n0+d*i, r=(r0+e*i) % 8)]; A, R = n0+4*d, r0+4*e
        q("M14", "arrow turns and its tail strokes change in number", 4, S, f"The arrow turns {turn(e)} and {'gains' if d > 0 else 'loses'} one tail stroke at each step; {A} stroke{'s' if A > 1 else ''} next.",
          [({("a", "n"): A-d}, "the strokes are those of figure D"), ({("a", "r"): (R-e) % 8}, "the arrow was not turned"), ({("a", "r"): (R-2*e) % 8}, f"the arrow was turned {way(-e)}"), ({("a", "n"): A-2*d}, "the strokes are those of figure C")])
    for b0, d, h0, e in [(0, 1, 7, -2), (0, -3, 2, 1)]:
        S = lambda i, b0=b0, d=d, h0=h0, e=e: [dict(id="w", k="wheel", s=42), dict(id="b", k="sector", s=42, w=(b0+d*i) % 8, f=1), dict(id="h", k="sector", s=42, w=(h0+e*i) % 8, f=2)]; A, B = b0+4*d, h0+4*e
        assert all((b0+d*i) % 8 != (h0+e*i) % 8 for i in range(5)), ("M15", d)
        q("M15", "two shaded sectors move at different speeds", 4, S, f"The black part moves {places(d)}, the lined part {places(e)}.",
          [({("b", "w"): B % 8, ("h", "w"): A % 8}, "black and lined parts are exchanged"), ({("h", "w"): (B-e) % 8}, "the lined part was not moved"), ({("b", "w"): (A-d) % 8}, "the black part was not moved"),
           ({("h", "w"): (B-2*e) % 8}, f"the lined part moved {way(-e)}")])
    S = lambda i: [dict(id="l", k="lines", s=14, x=26, n=1+i), dict(id="r", k="dots", w2=1, rows=5, g=15, d=5, x=74, n=5-i)]
    q("M16", "two counts change by different rules", 4, S, "Lines on the left: 1, 2, 3, 4, then 5. Dots on the right: 5, 4, 3, 2, then 1.",
      [({("r", "n"): 2}, "the dots are those of figure D"), ({("l", "n"): 4}, "the lines are those of figure D"), ({("l", "n"): 3}, "a line was removed instead of added"), ({("l", "n"): 4, ("r", "n"): 3}, "the lines did not change and a dot was added")])
    S = lambda i: [dict(id="l", k="rowof", sub="tri", s=8, f=1, y=72, n=1+i, g=18), dict(id="r", k="rowof", sub="sq", s=8, f=0, y=28, n=(4, 2)[i % 2], g=18)]
    q("M16", "two counts change by different rules", 4, S, "Triangles: 1, 2, 3, 4, then 5. Squares alternate 4, 2, 4, 2, so the next has 4.",
      [({("r", "n"): 2}, "the squares are those of figure D"), ({("l", "n"): 4}, "the triangles are those of figure D"), ({("r", "n"): 3}, "3 squares never appear in the series"), ({("l", "n"): 4, ("r", "n"): 2}, "repeats figure D")])
    bo = [0, 1, 2, 1, 0, 1]
    for v in (0, 1):
        if v == 0: S = lambda i: [dict(id="s", k="semi", f=1, s=24, y=66, r=4*(i % 2)), dict(id="d", k="cir", f=0, s=10, path="row3", p=bo[i])]; a = ("left", "centre", "right"); nm = "white circle"
        else: S = lambda i: [dict(id="s", k="semi", f=2, s=24, x=64, r=2 if i % 2 == 0 else 6), dict(id="d", k="sq", f=1, s=11, path="side3", p=bo[i])]; a = ("top", "middle", "bottom"); nm = "black square"
        rr = S(4)[0]["r"]
        q("M17", "one part turns over while another goes to and fro", 5, S, f"The semicircle turns over each time. The {nm} goes {a[0]}, {a[1]}, {a[2]}, {a[1]}, {a[0]}, so {a[1]} next.",
          [({("s", "r"): rr}, "the semicircle was not turned over"), ({("d", "p"): 0}, f"the {nm} did not move"), ({("d", "p"): 2}, f"the {nm} jumped to the {a[2]}"),
           ({("s", "r"): rr, ("d", "p"): 2}, f"the semicircle was not turned over and the {nm} is at the {a[2]}")])
    for k, d, r0, F in [("flag", -2, 1, (0, 2, 1)), ("semi", 1, 0, (1, 0, 2))]:
        S = lambda i, k=k, d=d, r0=r0, F=F: [dict(id="m", k=k, s=34, r=(r0+d*i) % 8, f=F[i % 3])]; R = r0+5*d; nm = {"flag": "flag", "semi": "semicircle"}[k]
        q("M18", "turning shape with shading in a cycle of 3", 5, S, f"The {nm} turns {turn(d)}. Its shading repeats {', '.join(SH[x] for x in F)}; the sixth is {SH[F[2]]}.",
          [({("m", "f"): F[1]}, f"shading of figure E; it should be {SH[F[2]]}"), ({("m", "r"): (R-d) % 8}, f"the {nm} was not turned"), ({("m", "f"): F[0]}, f"one step too far in the shading order ({SH[F[0]]})"),
           ({("m", "r"): (R-2*d) % 8}, f"the {nm} was turned {way(-d)}")])
    for v, ch in enumerate("FJ"):
        seq = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0), (1, 0)] if v == 0 else [(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (0, 1)]
        S = lambda i, ch=ch, seq=seq: [dict(id="l", k="letter", ch=ch, s=40, fx=seq[i][0], fy=seq[i][1], r=0)]; t = ("left-right", "top-bottom") if v == 0 else ("top-bottom", "left-right"); a = seq[5]
        W = [({("l", "fx"): x, ("l", "fy"): y}, w) for (x, y), w in [((0, 0), "repeats figure E"), ((1, 1), "both flips were made at once (a half turn)"), ((1-a[0], 1-a[1]), f"flipped {t[1]} instead of {t[0]}")]]
        q("M19", "the two flips alternate", 5, S, f"The figure is flipped {t[0]}, then {t[1]}, and so on. The fifth change is a {t[0]} flip of figure E.", W+[({("l", "r"): 2}, "the right flip, but the figure was also turned 90°")])
    for d, r0, K in [(1, 0, ("cir", "sq")), (-3, 2, ("cir", "tri"))]:
        S = lambda i, d=d, r0=r0, K=K: [dict(id="m", k="dumb", s=30, r=(r0+d*i) % 8, e1=K[i % 2], e2=K[(i+1) % 2])]; R = r0+5*d; ex = {("m", "e1"): K[0], ("m", "e2"): K[1]}
        q("M20", "rod turns and its end shapes change places", 5, S, f"The rod turns {turn(d)}, and the black dot and the white {WD[K[1]]} change ends each time.",
          [(ex, "the end shapes did not change places"), ({("m", "r"): (R-d) % 8}, "the rod was not turned"), ({**ex, ("m", "r"): (R-d) % 8}, "repeats figure E"), ({("m", "r"): (R+2) % 8}, "the rod was turned by a wrong angle")])


def difficult(q):
    for k, d, mk, path, e, p0, O in [("arrow", 3, "cir", "sq4", -1, 2, ("cir", "dia", "sq")), ("pin", -3, "sq", "sq8", 3, 0, ("hex", "sq", "cir"))]:
        S = lambda i, k=k, d=d, mk=mk, path=path, e=e, p0=p0, O=O: [dict(id="o", k=O[i % 3], s=27), dict(id="a", k=k, s=14, r=(d*i) % 8), dict(id="m", k=mk, f=1, s=9, path=path, p=(p0+e*i) % PERIOD[path])]
        m = PERIOD[path]; R, M = 5*d, p0+5*e; un = f"one corner {way(e)}" if path == "sq4" else places(e); nm = {"cir": "dot", "sq": "black square"}[mk]
        q("D1", "three elements, three rules", 5, S, f"The {k} turns {turn(d)}; the {nm} moves {un}; the frame repeats {', '.join(WD[x] for x in O)} (next {WD[O[2]]}).",
          [({("o", "k"): O[0]}, f"the frame should be the {WD[O[2]]}"), ({("a", "r"): (R-2*d) % 8}, f"the {k} was turned {way(-d)}"), ({("m", "p"): (M-2*e) % m}, f"the {nm} moved {way(-e)}"),
           ({("a", "r"): (R-d) % 8, ("m", "p"): (M-e) % m}, f"only the frame was changed; the {k} and the {nm} are those of figure E")])
    tr = [i*(i+1)//2 for i in range(6)]
    S = lambda i: [dict(id="g", k="flag", s=21, r=tr[i] % 8, f=i % 2), dict(id="m", k="cir", f=1, s=8, path="sq8", p=(1-i) % 8)]
    q("D2", "growing step with alternating shading and a third element", 5, S, "The flag turns 45°, 90°, 135°, 180° clockwise, so now 225°. Its shading alternates white, black. The dot moves 1 place anticlockwise.",
      [({("g", "r"): 14 % 8}, "the flag repeated the last turn (180°) instead of a larger one"), ({("g", "f"): 0}, "the shading of the flag did not change"), ({("m", "p"): 5}, "the dot was not moved"), ({("g", "r"): 11 % 8}, "the flag started again with the first turn (45°)")])
    S = lambda i: [dict(id="g", k="semi", s=13, path="sq8", p=tr[i] % 8, f=1-i % 2), dict(id="m", k="arrow", s=19, r=(-2*i) % 8)]
    q("D2", "growing step with alternating shading and a third element", 5, S, "The semicircle moves 1, 2, 3, 4 places clockwise, so now 5. Its shading alternates black, white. The arrow turns 90° anticlockwise.",
      [({("g", "p"): 14 % 8}, "the semicircle repeated the last step (4 places) instead of a larger one"), ({("g", "f"): 1}, "the shading of the semicircle did not change"), ({("m", "r"): 0}, "the arrow was not turned"), ({("g", "p"): 11 % 8}, "the semicircle started again with the first step (1 place)")])
    for K, d, pos, fv in [(("tri", "sq", "cir"), 1, 1, 1), (("star", "dia", "sq"), -1, 0, 2)]:
        S = lambda i, K=K, d=d, pos=pos, fv=fv: [dict(id="abc"[j], k=K[j], s=13, path="col3", p=(j+d*i) % 3, f=fv if (j+d*i) % 3 == pos else 0) for j in range(3)]
        mk = lambda P, sh, fv=fv: {**{("abc"[j], "p"): P[j] for j in range(3)}, **{("abc"[j], "f"): fv if j == sh else 0 for j in range(3)}}
        A, E, G = ([(j+t*d) % 3 for j in range(3)] for t in (5, 4, 3)); w = ("top", "middle", "lowest")[pos]
        q("D3", "shading belongs to the place, not to the symbol", 5, S, f"The symbols move {'down' if d > 0 else 'up'} one place each time. The {w} place is always {SH[fv]}, whichever symbol is there.",
          [(mk(A, E.index(pos)), "the order is right, but the shading travelled with the symbol"), (mk(E, E.index(pos)), "repeats figure E"), (mk(G, G.index(pos)), f"the symbols moved {'up' if d > 0 else 'down'}"),
           (mk(A, [j for j in range(3) if j not in (A.index(pos), E.index(pos))][0]), f"the order is right, but the wrong place is {SH[fv]}")])
    for v in (0, 1):
        if v == 0: S = lambda i: [dict(id="m", k="cir", f=1, s=9, path="sq8", p=(2+tr[i]) % 8), dict(id="g", k="poly", s=21, n=7-i, f=(0, 2)[i % 2])]; sg, n, b, nm, t = 1, 3, 2, "dot", "The dot moves 1, 2, 3 places clockwise, so now 4. The polygon loses one side: 7, 6, 5, 4, then 3. White and lined alternate, so white."
        else: S = lambda i: [dict(id="m", k="tri", f=1, s=11, path="sq8", p=(4-tr[i]) % 8), dict(id="g", k="poly", s=21, n=3+i, f=1-i % 2)]; sg, n, b, nm, t = -1, 7, 4, "small triangle", "The small triangle moves 1, 2, 3 places anticlockwise, so now 4. The polygon gains one side: 3, 4, 5, 6, then 7. Black and white alternate, so black."
        L = b+sg*6
        q("D4", "growing move, changing sides and alternating shading", 4, S, t, [({("m", "p"): (L+3*sg) % 8}, f"the {nm} repeated the last step (3 places)"), ({("g", "f"): S(3)[1]["f"]}, "the shading did not change"),
          ({("g", "n"): n+sg}, "the polygon has the number of sides of figure D"), ({("m", "p"): (L+3*sg) % 8, ("g", "n"): n+sg}, f"the {nm} repeated the last step and the polygon did not change")])
    for k, a1, a2, N, F in [("flag", 1, 2, (1, 2, 3), (0, 0, 1, 1, 0, 0)), ("semi", -1, -3, (4, 2, 3), (1, 1, 2, 2, 1, 1))]:
        cum = [0, a1, a1+a2, 2*a1+a2, 2*a1+2*a2, 3*a1+2*a2]; R = cum[5]; nm = {"flag": "flag", "semi": "semicircle"}[k]
        S = lambda i, k=k, cum=cum, N=N, F=F: [dict(id="g", k=k, s=24, y=62, r=cum[i] % 8, f=F[i]), dict(id="n", k="dots", w2=4, rows=1, g=18, d=5, y=14, n=N[i % 3])]
        q("D5", "alternating turns, a cycle of 3 and shading in pairs", 5, S,
          f"The {nm} turns {ANG[abs(a1)]} and {ANG[abs(a2)]} {way(a1)} in turn, so {ANG[abs(a1)]} now. Dots repeat {', '.join(map(str, N))}, so {N[2]}. The shading changes after every two figures, so it stays {SH[F[5]]}.",
          [({("g", "r"): (cum[4]+a2) % 8}, f"the {nm} repeated the last turn ({ANG[abs(a2)]})"), ({("g", "f"): F[2]}, "the shading was changed one figure too early"), ({("n", "n"): N[0]}, "the cycle of dots was started again too early"),
           ({("n", "n"): N[1], ("g", "r"): cum[4] % 8}, "repeats figure E")])


# rule signatures of the paper's own series questions, for the similarity gate: kinds of element + rule on each
PYQ_SIG = {8: {"k:triangle chain", "r:one part changes in turn"}, 12: {"k:wheel", "k:dots", "n:falls by one", "n:rises by one"},
           14: {"k:open box", "k:arrow", "p:fixed step", "k:period 2", "k:period 3"}, 17: {"k:arrow", "k:letter", "fx:period 2", "r:period 3", "p:period 4", "r:period 4"},
           18: {"k:outer shape", "k:symbol", "k:period 3", "k:all new"}}
