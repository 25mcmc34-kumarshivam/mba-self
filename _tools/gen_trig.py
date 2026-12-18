from qengine import *
from math import sin, cos, tan, radians, sqrt, pi, isclose, asin, atan, degrees
NAME, SHORT = "Trigonometry", "trig"
PATTERN = ("No pattern in this paper: the 2024 Slot 1 QA paper asked no trigonometry question. The set follows the syllabus: "
           "standard-angle values, ratios from one given ratio, identities, complementary angles, and heights and distances "
           "(elevation, depression, shadows, ladders).")
def sr(x, u=""):
    """exact text for q·√k (k = 1, 2, 3) found from a float"""
    for k in (1, 2, 3):
        q = F(x / sqrt(k)).limit_denominator(200)
        if abs(float(q) * sqrt(k) - x) < 1e-9:
            neg = q < 0; q = abs(q); n, d = q.numerator, q.denominator
            if k == 1: s = num(q) if d == 1 else f"{n}/{d}"
            elif n == 1 and d == k: s = f"1/√{k}"
            else: s = ("" if n == 1 else str(n)) + f"√{k}" + (f"/{d}" if d > 1 else "")
            return ("−" if neg else "") + s + (f" {u}" if u else "")
    raise ValueError(x)
def S(a): return sin(radians(a))
def Co(a): return cos(radians(a))
def T(a): return tan(radians(a))
def dg(x): return f"{num(x)}°"

def build(add):
    for f, a, v in [("sin", 30, F(1, 2)), ("tan", 45, F(1))]:
        add("E1", "Standard value", "text", f"What is the value of {f} {a}°?", sr(float(v)),
            [(sr(sqrt(3) / 2), "used the cos 30° value") if f == "sin" else (sr(sqrt(3)), "used tan 60°"), (sr(1 / sqrt(2)), "used the 45° value") if f == "sin" else (sr(1 / sqrt(3)), "used tan 30°"), ("0", "used the 0° value"), (sr(2), "inverted") if f == "sin" else (sr(1 / sqrt(2)), "used sin 45°"), (sr(sqrt(3)), "used tan 60°") if f == "sin" else ("2", "doubled")],
            f"{f} {a}° = {sr(float(v))}.", dict(f=f, a=a))
    for a in [37, 52]:
        add("E2", "Pythagorean identity", "text", f"What is sin² {a}° + cos² {a}°?", "1",
            ["0", "subtracted"] and [("0", "subtracted the terms"), ("2", "added the squares as 1 each"), (sr(1 / sqrt(2)), "used the 45° value"), (f"sin {2 * a}°", "used a double-angle form")],
            "sin²θ + cos²θ = 1 for every θ.", dict(a=a))
    for a in [40, 25]:
        add("E3", "Complementary angles", "text", f"What is sin {a}° ÷ cos {90 - a}°?", "1",
            [("0", "subtracted"), (f"tan {a}°", "divided as tan"), ("2", "added"), (f"sin {a}° cos {a}°", "multiplied")],
            f"cos {90 - a}° = sin {a}°, so the ratio is 1.", dict(a=a))
    for a, r in [(60, "π/3"), (135, "3π/4")]:
        wr = {"π/3": [("π/6", "divided by 360"), ("2π/3", "doubled"), ("π/4", "used 45°"), ("3π", "multiplied by π/60")], "3π/4": [("3π/2", "doubled"), ("π/4", "used the reference angle"), ("5π/4", "added π/2"), ("2π/3", "used 120°")]}[r]
        add("E4", "Degrees to radians", "text", f"Express {a}° in radians.", r, wr, f"{a} × π/180 = {r}.", dict(a=a))
    for s_, c_ in [((3, 5), (4, 5)), ((5, 13), (12, 13))]:
        add("E5", "tan from sin and cos", "fraction", f"If sin θ = {s_[0]}/{s_[1]} and cos θ = {c_[0]}/{c_[1]}, what is tan θ?", fr(F(s_[0], c_[0])),
            [(fr(F(c_[0], s_[0])), "gave cot θ"), (fr(F(s_[0] * c_[0], s_[1] ** 2)), "multiplied"), (fr(F(s_[1], c_[0])), "used the hypotenuse"), (fr(F(s_[0] + c_[0], s_[1])), "added")],
            f"tan θ = sin θ/cos θ = {s_[0]}/{c_[0]}.", dict(s=list(s_), c=list(c_)))
    # ---------------- medium ----------------
    for kind in ["plus", "minus"]:
        v = 1.0 if kind == "plus" else 0.5
        st = "sin 30° cos 60° + cos 30° sin 60°" if kind == "plus" else "sin 60° cos 30° − cos 60° sin 30°"
        add("M1", "Sum and difference values", "text", f"Evaluate {st}.", sr(v),
            [(sr(0.5), "used the 30° value"), (sr(sqrt(3) / 2), "used the 60° value"), ("0", "thought the terms cancel"), ("2", "added 1 + 1")] if kind == "plus" else [("1", "added instead of subtracting"), (sr(sqrt(3) / 2), "used the 60° value"), ("0", "thought the terms cancel"), (sr(1 / sqrt(2)), "used the 45° value")],
            f"It is sin({'30° + 60°' if kind == 'plus' else '60° − 30°'}) = {sr(v)}.", dict(kind=kind))
    for a, h in [(3, 5), (5, 13)]:
        o = isqrt(h * h - a * a)
        add("M2", "cos from sin", "fraction", f"θ is acute and sin θ = {a}/{h}. What is cos θ?", fr(F(o, h)),
            [(fr(F(h - a, h)), "subtracted the numerators"), (fr(F(a, o)), "gave tan θ"), (fr(F(h, o)), "gave sec θ"), (fr(1 - F(a, h)), "used 1 − sin θ"), (fr(F(a, h)), "repeated sin θ"), (fr(F(o, a)), "gave cot θ")],
            f"cos θ = √(1 − {a * a}/{h * h}) = {o}/{h}.", dict(a=a, h=h))
    for o, a in [(3, 4), (5, 12)]:
        h = isqrt(o * o + a * a)
        add("M3", "sin from tan", "fraction", f"θ is acute and tan θ = {o}/{a}. What is sin θ?", fr(F(o, h)),
            [(fr(F(a, h)), "gave cos θ"), (fr(F(o, a + o)), "used the sum of sides"), (fr(F(h, o)), "gave cosec θ"), (fr(F(o, a)), "repeated tan θ")],
            f"Hypotenuse = √({o}² + {a}²) = {h}; sin θ = {o}/{h}.", dict(o=o, a=a))
    for kind in ["2sc", "c2s2"]:
        v = sqrt(3) / 2 if kind == "2sc" else 0.5
        st = "2 sin 30° cos 30°" if kind == "2sc" else "cos² 30° − sin² 30°"
        add("M4", "Double-angle values", "text", f"What is {st}?", sr(v),
            [(sr(0.5), "used sin 30°"), ("1", "used the identity sin² + cos²"), (sr(sqrt(3)), "forgot to halve"), (sr(sqrt(3) / 4), "did not double")] if kind == "2sc" else [(sr(sqrt(3) / 2), "used sin 60°"), ("1", "added instead of subtracting"), ("0", "thought they cancel"), (sr(0.25), "squared the 30° value")],
            f"It is {'sin 60°' if kind == '2sc' else 'cos 60°'} = {sr(v)}.", dict(kind=kind))
    for ang, d in [(30, 30), (60, 20)]:
        h = d * T(ang)
        add("M5", "Height from elevation", "text", f"From a point {d} m from the foot of a tower, the angle of elevation of its top is {ang}°. How tall is the tower?", sr(h, "m"),
            [(sr(d / T(ang), "m"), "used cot instead of tan"), (sr(d * S(ang), "m"), "used sin"), (sr(d * Co(ang), "m"), "used cos"), (sr(d, "m"), "assumed 45°")],
            f"h = {d} × tan {ang}° = {sr(h, 'm')}.", dict(ang=ang, d=d))
    for ang, h in [(45, 25), (60, 18)]:
        sh = h / T(ang)
        add("M6", "Length of a shadow", "text", f"A pole {h} m tall casts a shadow when the sun's elevation is {ang}°. How long is the shadow?", sr(sh, "m"),
            [(sr(h * T(ang), "m"), "used tan instead of cot"), (sr(h / S(ang), "m"), "gave the sun-ray length"), (sr(2 * h, "m"), "doubled"), (sr(h * Co(ang), "m"), "used cos"), (sr(h / 2, "m"), "halved"), (sr(h * sqrt(3), "m"), "used tan 60° the wrong way")],
            f"shadow = {h} ÷ tan {ang}° = {sr(sh, 'm')}.", dict(ang=ang, h=h))
    for L, ask in [(10, "height"), (12, "foot")]:
        v = L * S(60) if ask == "height" else L * Co(60)
        q = "How high up the wall does it reach?" if ask == "height" else "How far is its foot from the wall?"
        add("M7", "Ladder against a wall", "text", f"A {L} m ladder leans against a wall, making 60° with the ground. {q}", sr(v, "m"),
            [(sr(L * Co(60), "m"), "used cos for the height") if ask == "height" else (sr(L * S(60), "m"), "used sin for the base"), (sr(L, "m"), "gave the ladder length"), (sr(L * T(60), "m"), "used tan"), (sr(L / 2 + 1, "m"), "slipped") if ask == "height" else (sr(2 * L, "m"), "divided by cos")],
            f"{'height = L sin 60°' if ask == 'height' else 'base = L cos 60°'} = {sr(v, 'm')}.", dict(L=L, ask=ask))
    for o, a in [(5, 12), (8, 15)]:
        h = isqrt(o * o + a * a)
        add("M8", "sec from tan", "fraction", f"θ is acute and tan θ = {o}/{a}. What is sec θ?", fr(F(h, a)),
            [(fr(F(h, o)), "gave cosec θ"), (fr(F(a, h)), "gave cos θ"), (fr(1 + F(o, a)), "used 1 + tan θ"), (fr(F(o + a, a)), "added the sides"), (fr(F(o, h)), "gave sin θ"), (fr(F(a, o)), "gave cot θ")],
            f"sec²θ = 1 + tan²θ = {h * h}/{a * a} → sec θ = {h}/{a}.", dict(o=o, a=a))
    for kind in ["sum", "tan"]:
        v = 45 if kind == "sum" else 60
        st = "sin θ + cos θ = √2" if kind == "sum" else "√3 tan θ = 3"
        add("M9", "Angle from an equation", "angle", f"θ is acute and {st}. What is θ?", dg(v),
            [(dg(30), "used the 30° values"), (dg(60), "used the 60° values") if v != 60 else (dg(45), "took tan θ = 1"), (dg(90), "assumed the maximum"), (dg(v + 15), "slipped by 15°"), (dg(v - 15), "slipped back 15°"), (dg(2 * v), "doubled the angle"), (dg(0), "took the minimum")],
            f"{'sin 45° + cos 45° = 2/√2 = √2' if kind == 'sum' else 'tan θ = 3/√3 = √3'} → θ = {v}°.", dict(kind=kind))
    for kind in ["cs", "cc"]:
        v = 4 if kind == "cs" else 2
        st = "cosec 30° + sec 60°" if kind == "cs" else "cot 45° + cosec 90°"
        add("M10", "Reciprocal ratios", "number", f"Find the value of {st}.", num(v),
            [(num(1), "used sin 30° + cos 60°") if kind == "cs" else (num(1), "took cosec 90° as 0"), (num(v / 2), "halved"), (num(v + 1), "slipped by 1"), ("2 + 2/√3" if kind == "cs" else "1 + √2", "used sec 30° for sec 60°" if kind == "cs" else "used cosec 45°"), ("0", "took cot 45° as 0"), (num(2 * v), "doubled each term")],
            f"{'2 + 2' if kind == 'cs' else '1 + 1'} = {v}.", dict(kind=kind))
    for kind in ["t", "sc"]:
        v = 3.0 if kind == "t" else sqrt(3)
        st = "tan 60° ÷ tan 30°" if kind == "t" else "sin 60° ÷ cos 60°"
        add("M11", "Ratio of standard values", "text", f"Simplify {st} using standard values.", sr(v),
            [("1", "assumed equal values"), (sr(1 / 3), "inverted") if kind == "t" else (sr(1 / sqrt(3)), "inverted"), (sr(sqrt(3)), "used one value") if kind == "t" else ("3", "squared"), ("2", "doubled")],
            f"{'√3 ÷ (1/√3) = 3' if kind == 't' else 'tan 60° = √3'}.", dict(kind=kind))
    for walk in [20, 40]:
        h = walk * sqrt(3) / 2
        add("M12", "Two angles of elevation", "text", f"The angle of elevation of a tower's top is 30° from a point P. After walking {walk} m towards the tower it becomes 60°. How tall is the tower?", sr(h, "m"),
            [(sr(walk * sqrt(3), "m"), "forgot to halve"), (sr(walk / 2, "m"), "used sin 30°"), (sr(walk, "m"), "took the walk as the height"), (sr(walk * sqrt(3) / 3, "m"), "used tan 30°")],
            f"h cot 30° − h cot 60° = {walk} → h(√3 − 1/√3) = {walk} → h = {sr(h, 'm')}.", dict(walk=walk))
    for f in ["cos(90° − θ)", "sin(90° − θ)"]:
        v = 30 if f.startswith("cos") else 60
        add("M13", "Co-function equation", "angle", f"θ is acute and {f} = 1/2. What is θ?", dg(v),
            [(dg(90 - v), "used the other ratio"), (dg(45), "used 45°"), (dg(90), "assumed the maximum"), (dg(v + 90), "added 90°")],
            f"{'cos(90° − θ) = sin θ' if v == 30 else 'sin(90° − θ) = cos θ'} = 1/2 → θ = {v}°.", dict(f=f))
    for kind in ["s", "t"]:
        v = F(5, 4) if kind == "s" else F(4)
        st = "sin² 60° + cos² 45°" if kind == "s" else "tan² 60° + cot² 45°"
        add("M14", "Sum of squares of values", "fraction", f"Evaluate {st}.", fr(v),
            [("1", "used the identity wrongly"), (fr(F(3, 2)), "used sin 60° = √3/2 without squaring") if kind == "s" else (fr(F(2)), "took tan² 60° as 1"), (fr(v + 1), "slipped by 1"), (fr(F(1, 2)), "dropped a term") if kind == "s" else (fr(F(10, 3)), "used tan 30°")],
            f"{'3/4 + 1/2 = 5/4' if kind == 's' else '3 + 1 = 4'}.", dict(kind=kind))
    for ang, h in [(30, 60), (45, 50)]:
        L = h / S(ang)
        add("M15", "Kite string", "text", f"A kite flies {h} m above the ground. Its string is straight and makes {ang}° with the ground. How long is the string?", sr(L, "m"),
            [(sr(h * S(ang), "m"), "multiplied by sin"), (sr(h / T(ang), "m"), "gave the horizontal distance"), (sr(h, "m"), "gave the height"), (sr(h / Co(ang), "m"), "used cos"), (sr(2 * h, "m"), "doubled"), (sr(h / 2, "m"), "halved")],
            f"L = {h} ÷ sin {ang}° = {sr(L, 'm')}.", dict(ang=ang, h=h))
    for kind in ["s", "c"]:
        v = 0.5 if kind == "s" else 0.0
        st = "1 − 2 sin² 30°" if kind == "s" else "2 cos² 45° − 1"
        add("M16", "Double-angle form", "text", f"What is {st}?", sr(v) if v else "0",
            [("0", "took sin 30° as 1/√2") if kind == "s" else ("1", "dropped the −1"), ("1", "dropped the squared term") if kind == "s" else (sr(0.5), "used cos 45° = 1/2"), (sr(0.75), "used sin² 30° = 1/8") if kind == "s" else ("√2 − 1", "did not square"), (sr(-0.5), "flipped the sign")],
            f"{'cos 60° = 1/2' if kind == 's' else 'cos 90° = 0'}.", dict(kind=kind))
    for c_n, c_d in [(5, 4), (13, 5)]:
        o = isqrt(c_n * c_n - c_d * c_d)
        add("M17", "cot from cosec", "fraction", f"θ is acute and cosec θ = {c_n}/{c_d}. What is cot θ?", fr(F(o, c_d)),
            [(fr(F(c_d, o)), "gave tan θ"), (fr(F(c_d, c_n)), "gave sin θ"), (fr(F(c_n, o)), "gave sec θ"), (fr(F(c_n - c_d, c_d)), "subtracted")],
            f"cot²θ = cosec²θ − 1 = {o * o}/{c_d * c_d} → cot θ = {o}/{c_d}.", dict(n=c_n, d=c_d))
    for a, b in [(3, 4), (5, 12)]:
        add("M18", "Maximum of a sin θ + b cos θ", "number", f"What is the greatest value of {a} sin θ + {b} cos θ?", num(isqrt(a * a + b * b)),
            [(num(a + b), "added the coefficients"), (num(max(a, b)), "took the larger coefficient"), (num(a * a + b * b), "forgot the square root"), (num(abs(b - a)), "subtracted")],
            f"Maximum = √({a}² + {b}²) = {isqrt(a * a + b * b)}.", dict(a=a, b=b))
    for ang, h in [(45, 50), (30, 30)]:
        d = h / T(ang)
        add("M19", "Angle of depression", "text", f"From the top of a {h} m cliff, a boat is seen at an angle of depression of {ang}°. How far is the boat from the foot of the cliff?", sr(d, "m"),
            [(sr(h * T(ang), "m"), "used tan instead of cot"), (sr(h / S(ang), "m"), "gave the line-of-sight distance"), (sr(2 * h, "m"), "doubled"), (sr(h * Co(ang), "m"), "used cos"), (sr(h / 2, "m"), "halved"), (sr(3 * h, "m"), "tripled")],
            f"d = {h} ÷ tan {ang}° = {sr(d, 'm')}.", dict(ang=ang, h=h))
    for f, a in [("sin", 150), ("cos", 120)]:
        v = S(a) if f == "sin" else Co(a)
        add("M20", "Angles beyond 90°", "text", f"What is {f} {a}°?", sr(v),
            [(sr(-v), "got the sign wrong"), (sr(sqrt(3) / 2), "used the wrong reference ratio") if f == "sin" else (sr(-sqrt(3) / 2), "used sin instead of cos"), ("0", "used 90°"), ("1", "assumed the maximum")],
            f"{f} {a}° = {'sin 30°' if f == 'sin' else '−cos 60°'} = {sr(v)}.", dict(f=f, a=a))
    # ---------------- difficult ----------------
    for kind in ["s", "t"]:
        st, ask = ("sin θ + cosec θ = 2", "sin⁵θ + cosec⁵θ") if kind == "s" else ("tan θ + cot θ = 2", "tan³θ + cot³θ")
        add("D1", "Hidden value from x + 1/x = 2", "number", f"If {st}, what is {ask}?", "2",
            [("32", "raised 2 to the power"), ("10", "multiplied 2 by the power") if kind == "s" else ("8", "cubed 2"), ("1", "took one term"), ("0", "subtracted")],
            f"x + 1/x = 2 forces x = 1, so the value is 1 + 1 = 2.", dict(kind=kind))
    for h_root in [30, 15]:
        h = h_root * sqrt(3); dist = h / T(30) + h / T(60)
        add("D2", "Observers on both sides", "text", f"A tower is {h_root}√3 m tall. Two people on opposite sides of it see its top at 30° and 60°. How far apart are they?", sr(dist, "m"),
            [(sr(h / T(30) - h / T(60), "m"), "put them on the same side"), (sr(h / T(30), "m"), "counted one person"), (sr(h * (T(30) + T(60)), "m"), "used tan instead of cot"), (sr(h / T(60), "m"), "counted the nearer person"), (sr(2 * dist, "m"), "doubled"), (sr(dist / 2, "m"), "halved")],
            f"{sr(h / T(30), 'm')} + {sr(h / T(60), 'm')} = {sr(dist, 'm')}.", dict(h=h_root))
    for kind in ["sin", "cos"]:
        v = 60 if kind == "sin" else 30
        st = "sin(A + B) = 1 and sin(A − B) = 1/2" if kind == "sin" else "cos(A + B) = 1/2 and cos(A − B) = 1"
        add("D3", "Two equations in A and B", "angle", f"A and B are acute with A ≥ B, and {st}. What is A?", dg(v),
            [(dg(90 - v if kind == "sin" else 60), "gave B" if kind == "sin" else "gave A + B"), (dg(90 if kind == "sin" else 0), "gave A + B" if kind == "sin" else "gave A − B"), (dg(45), "split 90° equally") if kind == "sin" else (dg(15), "halved B"), (dg(v + 15), "slipped by 15°")],
            f"{'A + B = 90°, A − B = 30° → A = 60°' if kind == 'sin' else 'A + B = 60°, A − B = 0° → A = 30°'}.", dict(kind=kind))
    for k in [3, 5]:
        add("D4", "Eliminate θ", "number", f"If x = {k} sec θ and y = {k} tan θ, what is x² − y²?", num(k * k),
            [(num(k), "forgot to square k"), ("1", "dropped k²"), (num(2 * k * k), "added instead of subtracting"), ("0", "thought they cancel")],
            f"x² − y² = {k * k}(sec²θ − tan²θ) = {k * k}.", dict(k=k))
    for f, v in [("sin", "4/3"), ("cos", "3/2")]:
        add("D5", "Impossible ratio (trap)", "text", f"For which acute angle θ is {f} θ = {v}?", "No such angle exists",
            [(dg(degrees(atan(F(4, 3)))) if False else dg(53), "used the 3-4-5 triangle") if f == "sin" else (dg(60), "used cos 60°"), (dg(30), "used the 30° value"), (dg(90), "assumed the largest angle"), (dg(45), "guessed 45°")],
            f"{f} θ lies between −1 and 1, and {v} > 1, so no angle works.", dict(f=f, v=v))

def _ang(eq):
    return next(a for a in range(1, 90) if eq(a))
SOLVE = {
    "E1": lambda p: sr(sin(radians(p["a"])) if p["f"] == "sin" else tan(radians(p["a"]))),
    "E2": lambda p: sr(sin(radians(p["a"])) ** 2 + cos(radians(p["a"])) ** 2),
    "E3": lambda p: sr(sin(radians(p["a"])) / cos(radians(90 - p["a"]))),
    "E4": lambda p: {F(1, 3): "π/3", F(3, 4): "3π/4"}[F(p["a"], 180)],
    "E5": lambda p: F(p["s"][0], p["s"][1]) / F(p["c"][0], p["c"][1]),
    "M1": lambda p: sr(sin(radians(30)) * cos(radians(60)) + cos(radians(30)) * sin(radians(60)) if p["kind"] == "plus" else sin(radians(60)) * cos(radians(30)) - cos(radians(60)) * sin(radians(30))),
    "M2": lambda p: F(cos(asin(p["a"] / p["h"]))).limit_denominator(100),
    "M3": lambda p: F(sin(atan(p["o"] / p["a"]))).limit_denominator(100),
    "M4": lambda p: sr(2 * sin(radians(30)) * cos(radians(30)) if p["kind"] == "2sc" else cos(radians(30)) ** 2 - sin(radians(30)) ** 2),
    "M5": lambda p: sr(p["d"] * tan(radians(p["ang"])), "m"),
    "M6": lambda p: sr(p["h"] / tan(radians(p["ang"])), "m"),
    "M7": lambda p: sr(p["L"] * (sin(radians(60)) if p["ask"] == "height" else cos(radians(60))), "m"),
    "M8": lambda p: F(1 / cos(atan(p["o"] / p["a"]))).limit_denominator(100),
    "M9": lambda p: _ang(lambda a: isclose(sin(radians(a)) + cos(radians(a)), sqrt(2))) if p["kind"] == "sum" else _ang(lambda a: isclose(sqrt(3) * tan(radians(a)), 3)),
    "M10": lambda p: round(1 / sin(radians(30)) + 1 / cos(radians(60))) if p["kind"] == "cs" else round(1 / tan(radians(45)) + 1 / sin(radians(90))),
    "M11": lambda p: sr(tan(radians(60)) / tan(radians(30)) if p["kind"] == "t" else sin(radians(60)) / cos(radians(60))),
    "M12": lambda p: sr(p["walk"] / (1 / tan(radians(30)) - 1 / tan(radians(60))), "m"),
    "M13": lambda p: _ang(lambda a: isclose(cos(radians(90 - a)) if p["f"].startswith("cos") else sin(radians(90 - a)), 0.5)),
    "M14": lambda p: F(sin(radians(60)) ** 2 + cos(radians(45)) ** 2 if p["kind"] == "s" else tan(radians(60)) ** 2 + (1 / tan(radians(45))) ** 2).limit_denominator(100),
    "M15": lambda p: sr(p["h"] / sin(radians(p["ang"])), "m"),
    "M16": lambda p: sr(1 - 2 * sin(radians(30)) ** 2) if p["kind"] == "s" else ("0" if abs(2 * cos(radians(45)) ** 2 - 1) < 1e-12 else "?"),
    "M17": lambda p: F(1 / tan(asin(p["d"] / p["n"]))).limit_denominator(100),
    "M18": lambda p: round(max(p["a"] * sin(radians(t / 10)) + p["b"] * cos(radians(t / 10)) for t in range(0, 3600))),
    "M19": lambda p: sr(p["h"] / tan(radians(p["ang"])), "m"),
    "M20": lambda p: sr(sin(radians(p["a"])) if p["f"] == "sin" else cos(radians(p["a"]))),
    "D1": lambda p: (lambda x: round(x ** 5 + x ** -5 if p["kind"] == "s" else x ** 3 + x ** -3))(next(x / 1000 for x in range(1, 5000) if isclose(x / 1000 + 1000 / x, 2))),
    "D2": lambda p: sr(p["h"] * sqrt(3) / tan(radians(30)) + p["h"] * sqrt(3) / tan(radians(60)), "m"),
    "D3": lambda p: next(A for A in range(0, 91) for B in range(0, A + 1) if (isclose(sin(radians(A + B)), 1) and isclose(sin(radians(A - B)), 0.5) if p["kind"] == "sin" else isclose(cos(radians(A + B)), 0.5) and isclose(cos(radians(A - B)), 1))),
    "D4": lambda p: round((p["k"] / cos(0.7)) ** 2 - (p["k"] * tan(0.7)) ** 2),
    "D5": lambda p: "No such angle exists" if not any(isclose((sin if p["f"] == "sin" else cos)(radians(a / 10)), float(F(p["v"]))) for a in range(0, 901)) else "?",
}
