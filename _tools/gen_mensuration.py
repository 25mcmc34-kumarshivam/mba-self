from qengine import *
NAME, SHORT = "Mensuration", "mensuration"
PATTERN = ("No pattern in this paper: the 2024 Slot 1 QA paper asked no mensuration question. The set follows the syllabus: "
           "perimeter and area of rectangles, squares, triangles, circles, paths and sectors; volume and surface area of cubes, "
           "cuboids, cylinders, cones and spheres; melting and recasting; percentage change in area.")
PI = F(22, 7)
def sq(x, u="cm"): return f"{num(x)} {u}²"
def cu(x, u="cm"): return f"{num(x)} {u}³"
def cm(x): return unit(x, "cm")
def bf(cond, lo=1, hi=2000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    add = with_slips(add)
    for l, b in [(12, 8), (15, 9)]:
        add("E1", "Rectangle area and perimeter", "area", f"A rectangle is {l} cm long and {b} cm wide. What is its area?", sq(l * b),
            [(sq(2 * (l + b)), "gave the perimeter"), (sq(l + b), "added the sides"), (sq(l * l), "squared the length"), (sq(F(l * b, 2)), "halved as for a triangle")],
            f"{l} × {b} = {l * b} cm².", dict(l=l, b=b))
    for r in [7, 14]:
        add("E2", "Circumference", "length", f"What is the circumference of a circle of radius {r} cm? (Use π = 22/7.)", cm(2 * PI * r),
            [(cm(PI * r), "forgot the 2"), (cm(PI * r * r), "gave the area"), (cm(2 * PI * r * 2), "used the diameter as the radius"), (cm(4 * PI * r), "doubled twice")],
            f"2 × 22/7 × {r} = {num(2 * PI * r)} cm.", dict(r=r))
    for a in [5, 9]:
        add("E3", "Volume of a cube", "volume", f"What is the volume of a cube of edge {a} cm?", cu(a ** 3),
            [(cu(6 * a * a), "gave the surface area"), (cu(a * a), "squared"), (cu(3 * a), "multiplied by 3"), (cu(12 * a), "gave the total edge length")],
            f"{a}³ = {a ** 3} cm³.", dict(a=a))
    for b, h in [(10, 6), (14, 9)]:
        add("E4", "Area of a triangle", "area", f"A triangle has base {b} cm and height {h} cm. What is its area?", sq(F(b * h, 2)),
            [(sq(b * h), "forgot to halve"), (sq(b + h), "added"), (sq(F(b + h, 2)), "averaged"), (sq(F(b * h, 3)), "divided by 3")],
            f"½ × {b} × {h} = {num(F(b * h, 2))} cm².", dict(b=b, h=h))
    for p in [36, 52]:
        add("E5", "Square from its perimeter", "area", f"The perimeter of a square is {p} cm. What is its area?", sq(F(p, 4) ** 2),
            [(sq(p * p), "squared the perimeter"), (sq(F(p, 4)), "gave the side"), (sq(F(p, 2) ** 2), "used half the perimeter as the side"), (sq(F(p * p, 4)), "divided only once")],
            f"Side = {p}/4 = {num(F(p, 4))}; area = {num(F(p, 4) ** 2)} cm².", dict(p=p))
    # ---------------- medium ----------------
    for r in [7, 21]:
        add("M1", "Area of a circle", "area", f"What is the area of a circle of diameter {2 * r} cm? (Use π = 22/7.)", sq(PI * r * r),
            [(sq(PI * (2 * r) ** 2), "used the diameter as the radius"), (sq(2 * PI * r), "gave the circumference"), (sq(PI * r), "forgot to square"), (sq(PI * r * r * 2), "doubled")],
            f"r = {r}; 22/7 × {r}² = {num(PI * r * r)} cm².", dict(r=r))
    for l, b, h in [(10, 6, 4), (12, 8, 5)]:
        add("M2", "Total surface area of a cuboid", "area", f"A cuboid measures {l} cm × {b} cm × {h} cm. What is its total surface area?", sq(2 * (l * b + b * h + h * l)),
            [(sq(l * b * h), "gave the volume"), (sq(l * b + b * h + h * l), "forgot the 2"), (sq(2 * h * (l + b)), "gave the four walls only"), (sq(4 * (l + b + h)), "gave the edge length")],
            f"2({l}×{b} + {b}×{h} + {h}×{l}) = {2 * (l * b + b * h + h * l)} cm².", dict(l=l, b=b, h=h))
    for r, h in [(7, 10), (14, 5)]:
        add("M3", "Volume of a cylinder", "volume", f"What is the volume of a cylinder of radius {r} cm and height {h} cm? (Use π = 22/7.)", cu(PI * r * r * h),
            [(cu(2 * PI * r * h), "gave the curved surface"), (cu(F(1, 3) * PI * r * r * h), "used the cone formula"), (cu(PI * r * h), "forgot to square r"), (cu(PI * (2 * r) ** 2 * h), "used the diameter")],
            f"22/7 × {r}² × {h} = {num(PI * r * r * h)} cm³.", dict(r=r, h=h))
    for r, h in [(7, 12), (21, 4)]:
        add("M4", "Curved surface of a cylinder", "area", f"A cylinder has radius {r} cm and height {h} cm. What is its curved surface area? (Use π = 22/7.)", sq(2 * PI * r * h),
            [(sq(2 * PI * r * (r + h)), "gave the total surface"), (sq(PI * r * r * h), "gave the volume"), (sq(PI * r * h), "forgot the 2"), (sq(2 * PI * r * r), "gave the two ends")],
            f"2 × 22/7 × {r} × {h} = {num(2 * PI * r * h)} cm².", dict(r=r, h=h))
    for r, h in [(7, 9), (21, 10)]:
        add("M5", "Volume of a cone", "volume", f"Find the volume of a cone with base radius {r} cm and height {h} cm. (Use π = 22/7.)", cu(F(1, 3) * PI * r * r * h),
            [(cu(PI * r * r * h), "used the cylinder formula"), (cu(F(1, 2) * PI * r * r * h), "used ½"), (cu(F(1, 3) * PI * r * h), "forgot to square r"), (cu(F(2, 3) * PI * r * r * h), "used ⅔")],
            f"⅓ × 22/7 × {r}² × {h} = {num(F(1, 3) * PI * r * r * h)} cm³.", dict(r=r, h=h))
    for r, h in [(6, 8), (5, 12)]:
        l = isqrt(r * r + h * h)
        add("M6", "Slant height and curved surface of a cone", "text", f"A cone has radius {r} cm and height {h} cm. What is its curved surface area, in terms of π?", f"{r * l}π cm²",
            [(f"{r * h}π cm²", "used the height for the slant"), (f"{r * (r + l)}π cm²", "gave the total surface"), (f"{2 * r * l}π cm²", "used 2πrl"), (f"{r * r * h // 3 if r * r * h % 3 == 0 else r * r * h}π cm²", "gave the volume")],
            f"l = √({r}² + {h}²) = {l}; CSA = πrl = {r * l}π cm².", dict(r=r, h=h))
    for r in [3, 6]:
        add("M7", "Volume of a sphere", "text", f"What is the volume of a sphere of radius {r} cm, in terms of π?", f"{num(F(4, 3) * r ** 3)}π cm³",
            [(f"{4 * r * r}π cm³", "gave the surface area"), (f"{num(F(2, 3) * r ** 3)}π cm³", "gave a hemisphere"), (f"{4 * r ** 3}π cm³", "forgot the ⅓"), (f"{num(F(4, 3) * r * r)}π cm³", "used r²")],
            f"(4/3)π × {r}³ = {num(F(4, 3) * r ** 3)}π cm³.", dict(r=r))
    for r in [7, 14]:
        add("M8", "Surface area of a sphere", "area", f"Find the surface area of a sphere of radius {r} cm. (Use π = 22/7.)", sq(4 * PI * r * r),
            [(sq(PI * r * r), "used the circle area"), (sq(2 * PI * r * r), "gave the curved hemisphere"), (sq(3 * PI * r * r), "gave the whole hemisphere"), (sq(F(4, 3) * PI * r ** 3), "gave the volume")],
            f"4 × 22/7 × {r}² = {num(4 * PI * r * r)} cm².", dict(r=r))
    for l, b, w in [(20, 15, 2), (30, 20, 2)]:
        add("M9", "Path around a garden", "area", f"A rectangular garden {l} m × {b} m has a path {w} m wide all round it, outside. What is the area of the path?", sq((l + 2 * w) * (b + 2 * w) - l * b, "m"),
            [(sq((l + w) * (b + w) - l * b, "m"), "added the width once"), (sq((l + 2 * w) * (b + 2 * w), "m"), "gave the outer area"), (sq(2 * w * (l + b), "m"), "missed the corners"), (sq(l * b - (l - 2 * w) * (b - 2 * w), "m"), "put the path inside")],
            f"({l + 2 * w} × {b + 2 * w}) − ({l} × {b}) = {(l + 2 * w) * (b + 2 * w) - l * b} m².", dict(l=l, b=b, w=w))
    for p in [10, 20]:
        v = (1 + F(p, 100)) ** 2 - 1
        add("M10", "Area change when sides grow", "percent", f"Each side of a square is increased by {p}%. By what percent does its area increase?", pct(v * 100),
            [(pct(p), "used the side change"), (pct(2 * p), "doubled without the square term"), (pct(p * p), "squared the percent"), (pct(v * 50), "halved")],
            f"(1 + {p}/100)² − 1 = {num(v * 100)}%.", dict(p=p))
    for a, n in [(4, 2), (6, 3)]:
        add("M11", "Small cubes from a big cube", "number", f"A cube of edge {a * n} cm is cut into cubes of edge {a} cm. How many small cubes are formed?", num(n ** 3),
            [(num(n), "divided the edges"), (num(n * n), "divided the faces"), (num(6 * n * n), "used the surface"), (num(n ** 3 + 1), "added one")],
            f"({a * n}/{a})³ = {n}³ = {n ** 3}.", dict(a=a, n=n))
    for R, r in [(6, 3), (12, 4)]:
        add("M12", "Melt and recast spheres", "number", f"A metal sphere of radius {R} cm is melted and recast into spheres of radius {r} cm. How many are made?", num((R // r) ** 3),
            [(num(R // r), "divided the radii"), (num((R // r) ** 2), "compared the surfaces"), (num(F(R, r) ** 3 * 2), "doubled"), (num((R - r) ** 2), "subtracted")],
            f"(R/r)³ = ({R}/{r})³ = {(R // r) ** 3}.", dict(R=R, r=r))
    for a, b, c in [(13, 14, 15), (5, 12, 13)]:
        s = F(a + b + c, 2); A = isqrt(int(s * (s - a) * (s - b) * (s - c)))
        add("M13", "Heron's formula", "area", f"Find the area of a triangle with sides {a} cm, {b} cm and {c} cm.", sq(A),
            [(sq(a + b + c), "gave the perimeter"), (sq(int(s * (s - a) * (s - b) * (s - c))), "forgot the square root"), (sq(F(a * b, 2) if (a, b) != (5, 12) else F(b * c, 2)), "used two sides as base and height"), (sq(A * 2), "doubled")],
            f"s = {num(s)}; √({num(s)}×{num(s - a)}×{num(s - b)}×{num(s - c)}) = {A} cm².", dict(s=[a, b, c]))
    for d1, d2 in [(16, 12), (24, 10)]:
        add("M14", "Area of a rhombus", "area", f"The diagonals of a rhombus are {d1} cm and {d2} cm. What is its area?", sq(F(d1 * d2, 2)),
            [(sq(d1 * d2), "forgot to halve"), (sq(F(d1 + d2, 2)), "averaged"), (sq(4 * isqrt((d1 // 2) ** 2 + (d2 // 2) ** 2)), "gave the perimeter"), (sq(F(d1 * d2, 4)), "divided by 4")],
            f"½ × {d1} × {d2} = {num(F(d1 * d2, 2))} cm².", dict(d1=d1, d2=d2))
    for a, b, h in [(10, 16, 6), (12, 20, 7)]:
        add("M15", "Area of a trapezium", "area", f"A trapezium has parallel sides {a} cm and {b} cm, and they are {h} cm apart. What is its area?", sq(F((a + b) * h, 2)),
            [(sq((a + b) * h), "forgot to halve"), (sq(F(a * b, 2)), "multiplied the sides"), (sq(a * h), "used one side"), (sq(F(a + b, 2) + h), "added the height")],
            f"½ × ({a} + {b}) × {h} = {num(F((a + b) * h, 2))} cm².", dict(a=a, b=b, h=h))
    for r, a in [(7, 90), (21, 120)]:
        add("M16", "Area of a sector", "area", f"What is the area of a sector of radius {r} cm with angle {a}°? (Use π = 22/7.)", sq(F(a, 360) * PI * r * r),
            [(sq(F(a, 360) * 2 * PI * r), "gave the arc length"), (sq(PI * r * r), "gave the whole circle"), (sq(F(a, 180) * PI * r * r), "used 180°"), (sq(F(360 - a, 360) * PI * r * r), "gave the other sector")],
            f"({a}/360) × 22/7 × {r}² = {num(F(a, 360) * PI * r * r)} cm².", dict(r=r, a=a))
    for d, rev in [(70, 100), (140, 50)]:
        dist = PI * d * rev / 100
        add("M17", "Wheel revolutions", "length", f"A wheel of diameter {d} cm makes {rev} revolutions. How far does it travel, in metres? (Use π = 22/7.)", unit(dist, "m"),
            [(unit(PI * d * rev * 2 / 100, "m"), "used the diameter as the radius"), (unit(PI * F(d, 2) * rev / 100, "m"), "used πr"), (unit(PI * d * rev, "m"), "did not convert cm to m"), (unit(PI * F(d, 2) ** 2 * rev / 100, "m"), "used the area")],
            f"Circumference = 22/7 × {d} = {num(PI * d)} cm; × {rev} = {num(PI * d * rev)} cm = {num(dist)} m.", dict(d=d, rev=rev))
    for l, b, h in [(8, 5, 3), (10, 6, 4)]:
        add("M18", "Four walls of a room", "area", f"A room is {l} m long, {b} m wide and {h} m high. What is the area of its four walls?", sq(2 * h * (l + b), "m"),
            [(sq(2 * (l * b + b * h + h * l), "m"), "included floor and ceiling"), (sq(h * (l + b), "m"), "counted two walls"), (sq(l * b * h, "m"), "gave the volume"), (sq(2 * h * (l + b) + l * b, "m"), "added the floor")],
            f"2 × {h} × ({l} + {b}) = {2 * h * (l + b)} m².", dict(l=l, b=b, h=h))
    for l, b, h, V in [(20, 15, 2, None), (12, 10, 3, None)]:
        litres = l * b * h * 1000
        add("M19", "Tank capacity in litres", "number", f"A tank is {l} m × {b} m × {h} m. How many litres does it hold when full? (1 m³ = 1,000 litres.)", unit(litres, "litres"),
            [(unit(l * b * h, "litres"), "did not convert m³"), (unit(l * b * h * 100, "litres"), "used 100 litres per m³"), (unit(2 * (l * b + b * h + h * l) * 1000, "litres"), "used the surface area"), (unit(l * b * h * 10000, "litres"), "used 10,000")],
            f"{l * b * h} m³ × 1,000 = {num(litres)} litres.", dict(l=l, b=b, h=h))
    for a in [8, 12]:
        add("M20", "Cube diagonal", "text", f"What is the length of the longest diagonal of a cube of edge {a} cm?", f"{a}√3 cm",
            [(f"{a}√2 cm", "gave the face diagonal"), (f"{3 * a} cm", "added three edges"), (f"{a * a}√3 cm", "squared the edge"), (f"{2 * a} cm", "doubled")],
            f"Space diagonal = edge × √3 = {a}√3 cm.", dict(a=a))
    # ---------------- difficult ----------------
    for r, h_cone in [(6, 8), (3, 4)]:
        # cone of same radius melted into a sphere? cylinder of radius r and height H is melted into cones of radius r and height h_cone
        H = 3 * h_cone
        n = (r * r * H * 3) // (r * r * h_cone)
        add("D1", "Cylinder recast into cones (trap)", "number", f"A metal cylinder of radius {r} cm and height {H} cm is melted and cast into cones of the same radius and height {h_cone} cm. How many cones are made?", num(n),
            [(num(F(H, h_cone)), "forgot the ⅓ in the cone volume"), (num(F(H, 3 * h_cone)), "put the ⅓ on the wrong side"), (num(n * 2), "doubled"), (num(n - 1), "slipped by 1")],
            f"πr²×{H} ÷ (⅓πr²×{h_cone}) = 3 × {H}/{h_cone} = {n}.", dict(r=r, H=H, h=h_cone))
    for p in [10, 20]:
        v = (1 + F(p, 100)) * (1 - F(p, 100)) - 1
        add("D2", "Length up, breadth down (trap)", "percent", f"The length of a rectangle is increased by {p}% and its breadth is decreased by {p}%. What is the change in its area?", f"{pct(-v * 100)} decrease",
            [("No change", "assumed the changes cancel"), (f"{pct(-v * 100)} increase", "got the sign wrong"), (f"{pct(2 * p)} decrease", "added the changes"), (f"{pct(p)} decrease", "used one change")],
            f"(1 + {p}/100)(1 − {p}/100) = 1 − {num(F(p * p, 10000))} → {num(-v * 100)}% decrease.", dict(p=p))
    for R, r in [(14, 7), (21, 14)]:
        add("D3", "Ring between two circles", "area", f"Two concentric circles have radii {R} cm and {r} cm. What is the area of the ring between them? (Use π = 22/7.)", sq(PI * (R * R - r * r)),
            [(sq(PI * (R - r) ** 2), "squared the difference of radii"), (sq(2 * PI * (R - r)), "subtracted the circumferences"), (sq(PI * R * R), "gave the outer circle"), (sq(PI * (R * R + r * r)), "added the areas")],
            f"22/7 × ({R}² − {r}²) = {num(PI * (R * R - r * r))} cm².", dict(R=R, r=r))
    for r, h in [(7, 14), (14, 21)]:
        # water in a cylinder; a sphere of radius r dropped in? rise: sphere radius s into cylinder radius r; rise = (4/3 s³)/r²
        s = r // 1 if False else None
    for R, s in [(6, 3), (12, 6)]:
        rise = F(4, 3) * s ** 3 / (R * R)
        add("D4", "Rise in water level", "length", f"A sphere of radius {s} cm is dropped into a cylindrical jar of radius {R} cm partly filled with water. By how much does the water rise?", cm(rise),
            [(cm(F(4, 3) * s ** 3 / R), "divided by r instead of r²"), (cm(F(s * s, R)), "compared areas"), (cm(4 * s ** 3 / (R * R)), "forgot the ⅓"), (cm(2 * rise), "doubled")],
            f"Rise = (4/3)πs³ ÷ πR² = (4/3)×{s ** 3}/{R * R} = {num(rise)} cm.", dict(R=R, s=s))
    for k in [2, 3]:
        add("D5", "Doubling the radius of a sphere", "text", f"If the radius of a sphere is multiplied by {k}, by what factor does its volume increase?", f"{k ** 3} times",
            [(f"{k} times", "scaled linearly"), (f"{k * k} times", "scaled like area"), (f"{2 * k} times", "doubled the factor"), (f"{k ** 3 - 1} times", "gave the increase, not the factor")],
            f"Volume ∝ r³ → {k}³ = {k ** 3} times.", dict(k=k))

SOLVE = {
    "E1": lambda p: sum(1 for i in range(p["l"]) for j in range(p["b"])),
    "E2": lambda p: PI * 2 * p["r"],
    "E3": lambda p: sum(1 for i in range(p["a"]) for j in range(p["a"]) for k in range(p["a"])),
    "E4": lambda p: F(p["b"] * p["h"], 2),
    "E5": lambda p: (p["p"] // 4) ** 2 if p["p"] % 4 == 0 else None,
    "M1": lambda p: PI * F(2 * p["r"], 2) ** 2,
    "M2": lambda p: sum(2 * x * y for x, y in [(p["l"], p["b"]), (p["b"], p["h"]), (p["h"], p["l"])]),
    "M3": lambda p: PI * p["r"] ** 2 * p["h"],
    "M4": lambda p: PI * 2 * p["r"] * p["h"],
    "M5": lambda p: PI * p["r"] ** 2 * p["h"] / 3,
    "M6": lambda p: f"{p['r'] * bf(lambda l: l * l == p['r'] ** 2 + p['h'] ** 2, 1, 100)}π cm²",
    "M7": lambda p: f"{num(F(4 * p['r'] ** 3, 3))}π cm³",
    "M8": lambda p: 4 * PI * p["r"] ** 2,
    "M9": lambda p: sum(1 for i in range(p["l"] + 2 * p["w"]) for j in range(p["b"] + 2 * p["w"]) if not (p["w"] <= i < p["w"] + p["l"] and p["w"] <= j < p["w"] + p["b"])),
    "M10": lambda p: ((100 + p["p"]) ** 2 - 100 ** 2) / F(100),
    "M11": lambda p: sum(1 for i in range(0, p["a"] * p["n"], p["a"]) for j in range(0, p["a"] * p["n"], p["a"]) for k in range(0, p["a"] * p["n"], p["a"])),
    "M12": lambda p: bf(lambda n: n * p["r"] ** 3 == p["R"] ** 3, 1, 1000),
    "M13": lambda p: bf(lambda A: 16 * A * A == (lambda a, b, c: (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c))(*p["s"]), 1, 1000),
    "M14": lambda p: 4 * F(p["d1"] * p["d2"], 8),
    "M15": lambda p: F(p["a"] * p["h"], 2) + F(p["b"] * p["h"], 2),
    "M16": lambda p: PI * p["r"] ** 2 * p["a"] / 360,
    "M17": lambda p: PI * p["d"] * p["rev"] / 100,
    "M18": lambda p: 2 * p["l"] * p["h"] + 2 * p["b"] * p["h"],
    "M19": lambda p: p["l"] * p["b"] * p["h"] * 1000,
    "M20": lambda p: f"{p['a']}√3 cm" if (p["a"] ** 2 + p["a"] ** 2 + p["a"] ** 2) == 3 * p["a"] ** 2 else "?",
    "D1": lambda p: bf(lambda n: n * p["r"] ** 2 * p["h"] == 3 * p["r"] ** 2 * p["H"], 1, 1000),
    "D2": lambda p: f"{pct(100 - (100 + p['p']) * (100 - p['p']) / F(100))} decrease",
    "D3": lambda p: PI * p["R"] ** 2 - PI * p["r"] ** 2,
    "D4": lambda p: (F(4, 3) * PI * p["s"] ** 3) / (PI * p["R"] ** 2),
    "D5": lambda p: f"{(F(4, 3) * (p['k'] * 5) ** 3) / (F(4, 3) * 5 ** 3)} times",
}
