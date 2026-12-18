from qengine import *
from math import sqrt, isclose
NAME, SHORT = "Geometry", "geometry"
PATTERN = ("No pattern in this paper: the 2024 Slot 1 QA paper asked no geometry question. The set follows the syllabus: angles and "
           "parallel lines, triangles (angle sum, exterior angle, Pythagoras, similarity, special triangles), polygons, circles "
           "(chords, tangents, angles in a semicircle) and coordinate distance.")
def deg(x): return num(x) + "°"
def cm(x): return unit(x, "cm")
def isq(n):
    r = isqrt(n); return r if r * r == n else None
def bf(cond, lo=1, hi=1000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    add = with_slips(add)
    for a in [35, 62]:
        add("E1", "Complementary angle", "angle", f"What is the complement of an angle of {a}°?", deg(90 - a),
            [(deg(180 - a), "gave the supplement"), (deg(360 - a), "subtracted from 360°"), (deg(a), "repeated the angle"), (deg(F(90 - a, 2)), "halved")],
            f"90° − {a}° = {90 - a}°.", dict(a=a))
    for a, b in [(48, 67), (55, 70)]:
        add("E2", "Third angle of a triangle", "angle", f"Two angles of a triangle are {a}° and {b}°. What is the third angle?", deg(180 - a - b),
            [(deg(360 - a - b), "used 360°"), (deg(90 - F(a + b, 2) if a + b < 180 else 1), "averaged"), (deg(a + b), "added the two angles"), (deg(180 - a), "subtracted one angle")],
            f"180° − {a}° − {b}° = {180 - a - b}°.", dict(a=a, b=b))
    for a, b in [(6, 8), (9, 12)]:
        h = isq(a * a + b * b)
        add("E3", "Hypotenuse", "length", f"The legs of a right triangle are {a} cm and {b} cm. How long is the hypotenuse?", cm(h),
            [(cm(a + b), "added the legs"), (cm(a * a + b * b), "forgot the square root"), (cm(isq(b * b - a * a) or b - a), "subtracted the squares"), (cm(F(a * b, 2)), "gave the area")],
            f"√({a}² + {b}²) = √{a * a + b * b} = {h} cm.", dict(a=a, b=b))
    for n in [6, 8]:
        add("E4", "Interior angle sum", "angle", f"What is the sum of the interior angles of a polygon with {n} sides?", deg((n - 2) * 180),
            [(deg(n * 180), "used n × 180°"), (deg((n - 2) * 90), "used 90° per triangle"), (deg(360), "gave the exterior sum"), (deg(F((n - 2) * 180, n)), "gave one interior angle")],
            f"({n} − 2) × 180° = {(n - 2) * 180}°.", dict(n=n))
    for a in [115, 128]:
        add("E5", "Vertically opposite and linear pair", "angle", f"Two straight lines cross. One of the four angles formed is {a}°. What is the angle next to it (on the same line)?", deg(180 - a),
            [(deg(a), "gave the vertically opposite angle"), (deg(360 - a), "used 360°"), (deg(90 - (a - 90)), "subtracted from 90°"), (deg(F(a, 2)), "halved")],
            f"Adjacent angles on a line add to 180° → {180 - a}°.", dict(a=a))
    # ---------------- medium ----------------
    for a, b in [(40, 75), (52, 68)]:
        add("M1", "Exterior angle", "angle", f"In triangle PQR, ∠P = {a}° and ∠Q = {b}°. Side QR is extended beyond R. What is the exterior angle at R?", deg(a + b),
            [(deg(180 - a - b), "gave the interior angle at R"), (deg(180 - a), "used one opposite angle"), (deg(360 - a - b), "used 360°"), (deg(abs(a - b)), "took the difference")],
            f"Exterior angle = sum of the two opposite interior angles = {a}° + {b}° = {a + b}°.", dict(a=a, b=b))
    for n in [9, 12]:
        add("M2", "Interior angle of a regular polygon", "angle", f"What is each interior angle of a regular polygon with {n} sides?", deg(F((n - 2) * 180, n)),
            [(deg(F(360, n)), "gave the exterior angle"), (deg((n - 2) * 180), "gave the sum"), (deg(F(n * 180, n + 2)), "swapped n and n − 2"), (deg(180 - F(180, n)), "used 180°/n")],
            f"({n} − 2) × 180°/{n} = {num(F((n - 2) * 180, n))}°.", dict(n=n))
    for ext in [24, 30]:
        add("M3", "Sides from an exterior angle", "number", f"Each exterior angle of a regular polygon is {ext}°. How many sides does it have?", num(F(360, ext)),
            [(num(F(180, ext)), "used 180°"), (num(F(360, 180 - ext)), "used the interior angle"), (num(F(360, ext) + 2), "added 2"), (num(F(360, ext) - 2), "subtracted 2")],
            f"360°/{ext}° = {num(F(360, ext))}.", dict(ext=ext))
    for a in [5, 7]:
        add("M4", "Diagonal of a square", "text", f"A square has side {a} cm. What is the length of its diagonal?", f"{a}√2 cm",
            [(f"{2 * a} cm", "doubled the side"), (f"{a * a} cm", "gave the area"), (f"{a}√3 cm", "used √3"), (f"{a * 4} cm", "gave the perimeter")],
            f"Diagonal = side × √2 = {a}√2 cm.", dict(a=a))
    for s in [6, 10]:
        add("M5", "Height of an equilateral triangle", "text", f"What is the height of an equilateral triangle of side {s} cm?", f"{num(F(s, 2))}√3 cm",
            [(f"{s}√3 cm", "forgot to halve"), (f"{num(F(s, 2))} cm", "gave half the side"), (f"{s}√2 cm", "used √2"), (f"{num(F(s * s, 4))}√3 cm", "gave the area")],
            f"h = (√3/2) × {s} = {num(F(s, 2))}√3 cm.", dict(s=s))
    for a, b, c in [(5, 12, 13), (8, 15, 17)]:
        add("M6", "Is it a right triangle?", "text", f"The sides of a triangle are {a} cm, {b} cm and {c} cm. What kind of triangle is it?", "Right-angled",
            [("Acute-angled", "compared the wrong squares"), ("Obtuse-angled", "thought the longest side was too long"), ("Equilateral", "ignored the side lengths"), ("Not a triangle", "added the wrong pair of sides")],
            f"{a}² + {b}² = {a * a + b * b} = {c}² → right-angled.", dict(s=[a, b, c]))
    for (x1, y1), (x2, y2) in [((1, 2), (7, 10)), ((-2, 3), (10, -2))]:
        d = isq((x2 - x1) ** 2 + (y2 - y1) ** 2)
        add("M7", "Distance between two points", "length", f"What is the distance between the points ({x1}, {y1}) and ({x2}, {y2})?", unit(d, "units"),
            [(unit(abs(x2 - x1) + abs(y2 - y1), "units"), "added the differences"), (unit((x2 - x1) ** 2 + (y2 - y1) ** 2, "units"), "forgot the square root"), (unit(isq(abs((x2 - x1) ** 2 - (y2 - y1) ** 2)) or abs(abs(x2 - x1) - abs(y2 - y1)), "units"), "subtracted"), (unit(F(d, 2), "units"), "halved")],
            f"√({x2 - x1}² + {y2 - y1}²) = {d}.", dict(p=[x1, y1, x2, y2]))
    for (x1, y1), (x2, y2) in [((2, 6), (8, -4)), ((-3, 5), (9, 1))]:
        add("M8", "Midpoint", "text", f"What is the midpoint of the segment joining ({x1}, {y1}) and ({x2}, {y2})?", f"({num(F(x1 + x2, 2))}, {num(F(y1 + y2, 2))})",
            [(f"({num(F(x2 - x1, 2))}, {num(F(y2 - y1, 2))})", "halved the differences"), (f"({x1 + x2}, {y1 + y2})", "forgot to halve"), (f"({num(F(y1 + y2, 2))}, {num(F(x1 + x2, 2))})", "swapped x and y"), (f"({num(F(x1 - x2, 2))}, {num(F(y1 - y2, 2))})", "subtracted")],
            f"(({x1} + {x2})/2, ({y1} + {y2})/2).", dict(p=[x1, y1, x2, y2]))
    for r, d in [(13, 5), (10, 6)]:
        half = isq(r * r - d * d)
        add("M9", "Chord length", "length", f"A chord of a circle of radius {r} cm is {d} cm from the centre. How long is the chord?", cm(2 * half),
            [(cm(half), "gave half the chord"), (cm(2 * (r - d)), "subtracted the distance"), (cm(isq(r * r + d * d) or r + d), "added the squares"), (cm(2 * r), "gave the diameter")],
            f"Half-chord = √({r}² − {d}²) = {half}; chord = {2 * half} cm.", dict(r=r, d=d))
    for r, t in [(5, 12), (8, 15)]:
        dd = isq(r * r + t * t)
        add("M10", "Tangent length", "length", f"From a point P, a tangent of length {t} cm is drawn to a circle of radius {r} cm. How far is P from the centre?", cm(dd),
            [(cm(r + t), "added the lengths"), (cm(isq(t * t - r * r) or t - r), "subtracted the squares"), (cm(t), "gave the tangent"), (cm(r * r + t * t), "forgot the square root")],
            f"The radius meets the tangent at 90°: √({r}² + {t}²) = {dd} cm.", dict(r=r, t=t))
    for a in [62, 38]:
        add("M11", "Angle in a semicircle", "angle", f"AB is a diameter of a circle and C is a point on the circle. If ∠CAB = {a}°, what is ∠CBA?", deg(90 - a),
            [(deg(180 - a), "forgot the right angle at C"), (deg(a), "assumed an isosceles triangle"), (deg(90), "gave ∠ACB"), (deg(2 * a), "used the centre-angle rule")],
            f"∠ACB = 90° (semicircle) → ∠CBA = 90° − {a}° = {90 - a}°.", dict(a=a))
    for a in [50, 72]:
        add("M12", "Angle at the centre", "angle", f"An arc of a circle subtends an angle of {a}° at a point on the remaining part of the circle. What angle does it subtend at the centre?", deg(2 * a),
            [(deg(a), "used the same angle"), (deg(F(a, 2)), "halved"), (deg(180 - a), "used the cyclic rule"), (deg(360 - 2 * a), "gave the reflex angle")],
            f"Angle at centre = 2 × {a}° = {2 * a}°.", dict(a=a))
    for a in [75, 108]:
        add("M13", "Cyclic quadrilateral", "angle", f"ABCD is a cyclic quadrilateral with ∠A = {a}°. What is ∠C?", deg(180 - a),
            [(deg(a), "assumed opposite angles are equal"), (deg(360 - a), "used 360°"), (deg(90 - a if a < 90 else a - 90), "used 90°"), (deg(2 * a), "used the centre-angle rule")],
            f"Opposite angles of a cyclic quadrilateral add to 180° → {180 - a}°.", dict(a=a))
    for a, b, k in [(6, 9, 4), (8, 12, 6)]:
        add("M14", "Similar triangles", "length", f"Triangles ABC and PQR are similar with AB = {a} cm and PQ = {b} cm. If BC = {k} cm, what is QR?", cm(F(k * b, a)),
            [(cm(F(k * a, b)), "inverted the ratio"), (cm(k + b - a), "added the difference"), (cm(k * b), "forgot to divide"), (cm(F(a * b, k)), "mixed the sides")],
            f"QR/BC = PQ/AB = {b}/{a} → QR = {k} × {b}/{a} = {num(F(k * b, a))} cm.", dict(a=a, b=b, k=k))
    for a, b in [(2, 3), (3, 5)]:
        add("M15", "Area ratio of similar triangles", "ratio", f"Two similar triangles have corresponding sides in the ratio {a} : {b}. What is the ratio of their areas?", rat(a * a, b * b),
            [(rat(a, b), "used the side ratio"), (rat(a ** 3, b ** 3), "cubed"), (rat(2 * a, 2 * b + 1), "slipped"), (rat(b * b, a * a), "inverted")],
            f"Areas are in the ratio of the squares of the sides: {a * a} : {b * b}.", dict(a=a, b=b))
    for a, b in [(3, 4), (5, 7)]:
        add("M16", "Third side range", "text", f"Two sides of a triangle are {a} cm and {b} cm. Which of these can be the third side?", cm(b),
            [(cm(a + b), "allowed the sum itself"), (cm(b - a), "allowed the difference itself"), (cm(a + b + 1), "went beyond the sum"), (cm(1 if b - a > 1 else F(1, 2)) if b - a > 1 else cm(F(1, 2)), "went below the difference")],
            f"The third side lies strictly between {b - a} and {a + b} cm; only {b} cm fits.", dict(a=a, b=b))
    for a, b in [(50, 70), (64, 46)]:
        # angle bisectors of B and C meet at I: angle BIC = 90 + A/2 ; give B, C → A
        A = 180 - a - b; v = 90 + F(A, 2)
        add("M17", "Angle between bisectors", "angle", f"In triangle ABC, ∠B = {a}° and ∠C = {b}°. The bisectors of ∠B and ∠C meet at I. What is ∠BIC?", deg(v),
            [(deg(180 - F(a + b, 2) - A), "subtracted ∠A as well"), (deg(90 - F(A, 2)), "used 90° − A/2"), (deg(A), "gave ∠A"), (deg(180 - A), "used 180° − A")],
            f"∠BIC = 180° − ({a}° + {b}°)/2 = {num(v)}°.", dict(a=a, b=b))
    for x in [36, 25]:
        # parallel lines cut by a transversal: co-interior angles (2x+?) given: angles 3x and 2x co-interior → 3x + 2x = 180
        pass
    for k1, k2 in [(3, 2), (4, 5)]:
        x = F(180, k1 + k2)
        add("M18", "Co-interior angles", "angle", f"Two parallel lines are cut by a transversal. Two co-interior angles (on the same side, between the lines) are {k1}x and {k2}x. What is the larger angle?", deg(max(k1, k2) * x),
            [(deg(min(k1, k2) * x), "gave the smaller"), (deg(x), "gave x"), (deg(max(k1, k2) * F(90, k1 + k2)), "assumed they add to 90°"), (deg(max(k1, k2) * F(360, k1 + k2)), "assumed they add to 360°")],
            f"{k1}x + {k2}x = 180° → x = {num(x)}°; larger = {num(max(k1, k2) * x)}°.", dict(k1=k1, k2=k2))
    for b, c in [(6, 8), (5, 12)]:
        h = isq(b * b + c * c)
        add("M19", "Median to the hypotenuse", "length", f"In a right triangle with legs {b} cm and {c} cm, what is the length of the median drawn to the hypotenuse?", cm(F(h, 2)),
            [(cm(h), "gave the hypotenuse"), (cm(F(b + c, 2)), "averaged the legs"), (cm(F(b * c, h)), "gave the altitude"), (cm(F(h, 3)), "used the centroid ratio")],
            f"Median to hypotenuse = half the hypotenuse = {h}/2 = {num(F(h, 2))} cm.", dict(b=b, c=c))
    for r, a in [(7, 90), (21, 60)]:
        add("M20", "Arc length", "text", f"What is the length of an arc of a circle of radius {r} cm that subtends {a}° at the centre? (Use π = 22/7.)", cm(F(a, 360) * 2 * F(22, 7) * r),
            [(cm(F(a, 360) * F(22, 7) * r * r), "gave the sector area"), (cm(2 * F(22, 7) * r), "gave the whole circumference"), (cm(F(a, 180) * 2 * F(22, 7) * r), "used 180°"), (cm(F(a, 360) * F(22, 7) * r), "forgot the 2 in 2πr")],
            f"({a}/360) × 2 × 22/7 × {r} = {num(F(a, 360) * 2 * F(22, 7) * r)} cm.", dict(r=r, a=a))
    # ---------------- difficult ----------------
    for a, b in [(15, 20), (30, 40)]:
        h = isq(a * a + b * b)
        add("D1", "Altitude to the hypotenuse", "length", f"A right triangle has legs {a} cm and {b} cm. What is the length of the altitude drawn to the hypotenuse?", cm(F(a * b, h)),
            [(cm(F(h, 2)), "gave the median"), (cm(F(a * b, 2)), "gave the area"), (cm(F(a + b, 2)), "averaged the legs"), (cm(h), "gave the hypotenuse")],
            f"Area = {a}×{b}/2 = {a * b // 2}; altitude = 2 × area/hypotenuse = {a * b}/{h} = {num(F(a * b, h))} cm.", dict(a=a, b=b))
    for r1, r2, d in [(9, 4, 13), (8, 3, 13)]:
        L = isq(d * d - (r1 - r2) ** 2)
        add("D2", "Common tangent of two circles", "length", f"Two circles of radii {r1} cm and {r2} cm have centres {d} cm apart. What is the length of a direct common tangent?", cm(L),
            [(cm(isq(d * d - (r1 + r2) ** 2) or d - r1 - r2 if d > r1 + r2 else d), "used the transverse formula"), (cm(d), "gave the centre distance"), (cm(d - r1 + r2), "subtracted one radius"), (cm(isq(d * d + (r1 - r2) ** 2) or d + r1 - r2), "added the squares")],
            f"√({d}² − ({r1} − {r2})²) = √{d * d - (r1 - r2) ** 2} = {L} cm.", dict(r1=r1, r2=r2, d=d))
    for n in [10, 12]:
        add("D3", "Diagonals of a polygon", "number", f"How many diagonals does a convex polygon with {n} sides have?", num(n * (n - 3) // 2),
            [(num(n * (n - 3)), "forgot to halve"), (num(n * (n - 1) // 2), "counted the sides too"), (num(n - 3), "counted from one vertex"), (num(n * (n - 2) // 2), "used n − 2")],
            f"n(n − 3)/2 = {n}×{n - 3}/2 = {n * (n - 3) // 2}.", dict(n=n))
    for k in [(1, 2), (2, 3)]:
        a, b = k
        # A line parallel to BC cuts AB at D with AD:DB = a:b. Area of ADE : area of trapezium DBCE
        t = F(a, a + b) ** 2
        add("D4", "Area cut by a parallel line", "ratio", f"In triangle ABC, a line DE parallel to BC meets AB at D and AC at E, with AD : DB = {a} : {b}. What is the ratio of the area of triangle ADE to the area of quadrilateral DBCE?", rat(t, 1 - t),
            [(rat(a, b), "used the side ratio"), (rat(a * a, b * b), "squared AD : DB"), (rat(t, 1), "compared with the whole triangle"), (rat(a, a + b), "used AD : AB")],
            f"AD/AB = {a}/{a + b} → area ratio {a * a} : {(a + b) ** 2}; trapezium = {(a + b) ** 2 - a * a} parts → {rat(t, 1 - t)}.", dict(a=a, b=b))
    for a, b, c in [(3, 5, 10), (2, 5, 9)]:
        add("D5", "Can the triangle exist? (trap)", "text", f"A student says the sides of a triangle are {a} cm, {b} cm and {c} cm. What is its perimeter?", "No such triangle exists",
            [(cm(a + b + c), "added without checking the triangle rule"), (cm(F(a + b + c, 2)), "gave the semi-perimeter"), (cm(2 * (a + b + c)), "doubled"), (cm(a + b), "dropped the longest side")],
            f"{a} + {b} = {a + b} is not greater than {c}, so no triangle has these sides.", dict(s=[a, b, c]))

def _d(q): p = q["p"]; return sqrt((p[2] - p[0]) ** 2 + (p[3] - p[1]) ** 2)
SOLVE = {
    "E1": lambda p: bf(lambda x: x + p["a"] == 90, 0, 90),
    "E2": lambda p: bf(lambda x: x + p["a"] + p["b"] == 180, 0, 180),
    "E3": lambda p: bf(lambda h: h * h == p["a"] ** 2 + p["b"] ** 2),
    "E4": lambda p: (p["n"] - 2) * 180,
    "E5": lambda p: bf(lambda x: x + p["a"] == 180, 0, 180),
    "M1": lambda p: bf(lambda x: (180 - x) + p["a"] + p["b"] == 180, 0, 180),
    "M2": lambda p: 180 - F(360, p["n"]),
    "M3": lambda p: bf(lambda n: n * p["ext"] == 360, 3, 100),
    "M4": lambda p: f"{p['a']}√2 cm" if isclose(sqrt(2 * p["a"] ** 2), p["a"] * sqrt(2)) else "?",
    "M5": lambda p: f"{num(F(p['s'], 2))}√3 cm" if isclose(sqrt(p["s"] ** 2 - (p["s"] / 2) ** 2), p["s"] / 2 * sqrt(3)) else "?",
    "M6": lambda p: "Right-angled" if sorted(p["s"])[0] ** 2 + sorted(p["s"])[1] ** 2 == sorted(p["s"])[2] ** 2 else "?",
    "M7": lambda p: F(round(_d(p))),
    "M8": lambda p: f"({num(F(p['p'][0] + p['p'][2], 2))}, {num(F(p['p'][1] + p['p'][3], 2))})",
    "M9": lambda p: bf(lambda c: (c / 2) ** 2 + p["d"] ** 2 == p["r"] ** 2, 1, 100),
    "M10": lambda p: bf(lambda x: x * x == p["r"] ** 2 + p["t"] ** 2, 1, 100),
    "M11": lambda p: bf(lambda x: x + p["a"] + 90 == 180, 0, 180),
    "M12": lambda p: bf(lambda x: x == 2 * p["a"], 0, 360),
    "M13": lambda p: bf(lambda x: x + p["a"] == 180, 0, 180),
    "M14": lambda p: F(p["k"] * p["b"], p["a"]),
    "M15": lambda p: (p["a"] ** 2, p["b"] ** 2),
    "M16": lambda p: cm(next(x for x in range(1, 100) if p["b"] - p["a"] < x < p["a"] + p["b"] and x == p["b"])),
    "M17": lambda p: 180 - F(p["a"], 2) - F(p["b"], 2),
    "M18": lambda p: max(p["k1"], p["k2"]) * F(180, p["k1"] + p["k2"]),
    "M19": lambda p: F(round(sqrt(p["b"] ** 2 + p["c"] ** 2)), 2),
    "M20": lambda p: F(p["a"], 360) * 2 * F(22, 7) * p["r"],
    "D1": lambda p: F(p["a"] * p["b"], round(sqrt(p["a"] ** 2 + p["b"] ** 2))),
    "D2": lambda p: bf(lambda L: L * L + (p["r1"] - p["r2"]) ** 2 == p["d"] ** 2, 1, 100),
    "D3": lambda p: sum(1 for i in range(p["n"]) for j in range(i + 1, p["n"]) if (j - i) % p["n"] not in (1, p["n"] - 1)),
    "D4": lambda p: (lambda t: (t, 1 - t))(F(p["a"], p["a"] + p["b"]) ** 2),
    "D5": lambda p: "No such triangle exists" if sorted(p["s"])[0] + sorted(p["s"])[1] <= sorted(p["s"])[2] else "?",
}
