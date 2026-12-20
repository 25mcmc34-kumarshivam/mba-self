"""Direction & Distance: 30 question types, two of each. The solver walks the path read from the printed text on a complex plane."""
import re, math
from collections import Counter
from lrkit import Kit, clean, nums
NAME = "Direction & Distance"; SHORT = "dirn"; KIT = K = Kit(2); add = K.add; R = K.rule
EASY_TEXT = "One turn or one triangle."
PATTERN = ("2024 Slot 1 LR: distance and direction from the start after three or four legs (3 of 6 PYQs), final direction after turns, turns through angles. "
           "Options pair a distance with a direction, as in the paper. Shadows, changed maps, clocks and coded places follow the syllabus.")
D8 = ["North", "North-East", "East", "South-East", "South", "South-West", "West", "North-West"]; D4 = D8[::2]
VEC = {"North": (0, 1), "East": (1, 0), "South": (0, -1), "West": (-1, 0)}
def turn(d, t): return D4[(D4.index(d)+(1 if t == "right" else -1)) % 4]
def rot(d, a): return D8[(D8.index(d)+a//45) % 8]
def opp(d): return rot(d, 180)
def dirn(x, y): return ("North" if y > 0 else "South" if y < 0 else "")+("-" if x and y else "")+("East" if x > 0 else "West" if x < 0 else "")
def go(d, legs):
    x = y = 0; t = None
    for k, (tn, n) in enumerate(legs):
        if k: d = turn(d, tn)
        x += VEC[d][0]*n; y += VEC[d][1]*n
    return x, y, d
def dist(x, y): r = math.hypot(x, y); assert abs(r-round(r)) < 1e-9, (x, y); return round(r)
def net(x, y): return "Net shift: "+" and ".join([f"{abs(x)} {'East' if x > 0 else 'West'}"]*bool(x)+[f"{abs(y)} {'North' if y > 0 else 'South'}"]*bool(y))
def say(d, legs, u, p="He"):
    return f"{legs[0][1]} {u} towards the {d}"+"".join(f"{'. '+p if k == 2 else ','+(' and then' if k else '')} turns {t} and walks {n} {u}" for k, (t, n) in enumerate(legs[1:], 1))+"."
# ---------- solver: path from text
CX = {"North": 1j, "East": 1, "South": -1j, "West": -1}
for a in ("North", "South"):
    for b in ("East", "West"): CX[f"{a}-{b}"] = (CX[a]+CX[b])/math.sqrt(2)
def path(t, f=None):
    z = 0; tot = 0
    for m in re.finditer(r"(\d+)(√2)? (?:m|km) (?:towards )?(?:the )?((?:North|South)-(?:East|West)|North|South|East|West)|turns (left|right) and (?:walks|drives|runs|rides) (\d+) (?:m|km)", t):
        if m[3]: n = int(m[1])*(math.sqrt(2) if m[2] else 1); f = CX[m[3]]
        else: n = int(m[5]); f = f*(1j if m[4] == "left" else -1j)
        z += n*f; tot += n
    return z, f, tot
def nm(z):
    a = round(math.degrees(math.atan2(z.real, z.imag)), 6) % 360; return D8[int(a//45)] if a % 90 == 0 else D8[2*int(a//90)+1]
def A(z): r = abs(z); assert abs(r-round(r)) < 1e-6; return round(r)
# ---- easy
for d, t, s in (("West", ["right", "right"], "Ravi faces {}. He turns right and then right again. Which way does he face now?"), ("South", ["left", "right", "left"], "A soldier facing {} gets three orders: turn left, turn right, turn left. Which way does he face at the end?")):
    f = d
    for x in t: f = turn(f, x)
    seq = [d]
    for x in t: seq.append(turn(seq[-1], x))
    add("E", "facing after turns", s.format(d), f, [(x, "is the starting direction" if x == d else "comes from taking left for right" if x == opp(f) and len(t) % 2 else "stops one turn early" if x == seq[-2] else "is 90° off: one turn was read wrongly") for x in D4 if x != f]+[("North-East", "quarter turns from a main direction always end in a main direction")], "Turn by turn: "+" → ".join(seq)+".", "directions")
@R(r"^Ravi faces|^A soldier facing")
def _(m, o, d, data):
    t = m.string; f = CX[re.search(r"fac(?:es|ing) (\w+)", t)[1]]
    for x in re.findall(r"turns? (left|right)|then (right|left) again", t): f *= 1j if "left" in x else -1j
    return nm(f)
for a, b, d, u, s in ((18, 7, "North", "m", "Leena walks {} m towards the {}, then turns back and walks {} m. How far is she from her starting point?"), (35, 12, "East", "km", "A bus drives {} km towards the {}, then turns back and drives {} km. How far is it from the depot where it started?")):
    add("E", "there and back", s.format(a, d, b), f"{a-b} {u}", [(f"{a+b} {u}", "adds the two distances"), (f"{b} {u}", "gives the way back"), (f"{a} {u}", "ignores the way back"), (f"{a-b+1} {u}", "subtraction slip")], f"{a} − {b} = {a-b} {u}.", "distances")
@R(r"(\d+) (km|m) towards the \w+, then turns back and \w+ (\d+)")
def _(m, o, d, data): return f"{abs(int(m[1])-int(m[3]))} {m[2]}"
for x, y, dx, dy, s in ((9, 12, "East", "North", "From his tent a scout walks {} m towards the {} and then {} m towards the {}. What is the shortest distance back to the tent?"), (20, 21, "West", "South", "A boat sails {} km towards the {} and then {} km towards the {}. How far is it from the port in a straight line?")):
    r = dist(x, y); u = "m" if x == 9 else "km"; add("E", "one right triangle", s.format(x, dx, y, dy), f"{r} {u}", [(f"{x+y} {u}", "adds the two legs"), (f"{y-x} {u}", "subtracts the two legs"), (f"{r+1} {u}", "root slip"), (f"{r-2} {u}", "root slip"), (f"{y} {u}", "gives the second leg")], f"√({x}² + {y}²) = √{x*x+y*y} = {r} {u}.", "distances")
@R(r"shortest distance back to the tent|in a straight line\?$")
def _(m, o, d, data): z, _, _ = path(m.string); return f"{A(z)} "+("m" if "tent" in m.string else "km")
for d1, p, q, s in (("North-East", "the school", "the temple", "Q"), ("South-West", "the mill", "the well", "Q")):
    add("E", "direction the other way round", f"{q[0].upper()+q[1:]} is to the {d1} of {p}. In which direction is {p} from {q}?", opp(d1), [(d1, "repeats the given direction"), (rot(d1, 90), "turns only 90°"), (rot(d1, 270), "turns only 90°"), (rot(d1, 135), "turns 135° instead of 180°")], f"The opposite of {d1} is {opp(d1)}.", "directions")
@R(r"is to the ([\w-]+) of (.+?)\. In which direction is \2 from")
def _(m, o, d, data): return nm(-CX[m[1]])
for tm, sh, s in (("just after sunrise", "West", "Early in the morning, just after sunrise, a pole stands in a field. On which side of the pole does its shadow fall?"), ("just before sunset", "East", "A temple flag casts a long shadow just before sunset. Towards which direction does the shadow point?")):
    add("E", "shadow: basic", s, sh, [(opp(sh), "is the side of the sun, not of the shadow"), ("North", "near sunrise and sunset the shadow lies on the East–West line"), ("South", "near sunrise and sunset the shadow lies on the East–West line"), ("North-"+opp(sh), "mixes the side of the sun with the midday side")], f"The sun is in the {opp(sh)} {tm}; the shadow falls on the other side.", "directions")
@R(r"(sunrise, a pole stands|long shadow just before sunset)")
def _(m, o, d, data): return nm(-CX["East" if "sunrise" in m[1] else "West"])
# ---- medium
def dd(c, d, legs, s, u="m"):
    x, y, f = go(d, legs); r = dist(x, y); k = dirn(x, y); tot = sum(n for _, n in legs); lx, ly, _ = go(d, legs[:-1])
    w = [(f"{r} {u} {opp(k)}", "gives the direction of the start from the end"), (f"{r} {u} {rot(k, 90)}", "right distance, wrong direction"), (f"{r+legs[-1][1]} {u} {k}", "adds the last leg wrongly"), (f"{tot} {u} {k}", "gives the whole way walked"), (f"{legs[1][1]} {u} {k}", "uses the second leg only")]
    add("M", c, s.format(say(d, legs, u, s[:0] or PR.get(s, "He"))), f"{r} {u} {k}", w, net(x, y)+f". Distance {r} {u}, direction {k}.", "distance with direction")
PR = {"A drone is at a bus stop. It is told to fly {} Where is it now, seen from the bus stop?": "It", "A robot cleaner leaves its charging point. Its record shows {} Where is it now, seen from the charging point?": "It"}
dd("distance and direction: back on the line", "North", [("", 35), ("right", 40), ("right", 35), ("right", 15)], "A drone is at a bus stop. It is told to fly {} Where is it now, seen from the bus stop?")
dd("distance and direction: back on the line", "East", [("", 28), ("left", 16), ("left", 28), ("left", 45)], "A robot cleaner leaves its charging point. Its record shows {} Where is it now, seen from the charging point?")
@R(r"Where is it now, seen from the")
def _(m, o, d, data): z, _, _ = path(m.string); return f"{A(z)} m {nm(z)}"
def ds(c, d, legs, s, u="m", df="M", p="He"):
    x, y, f = go(d, legs); r = dist(x, y); tot = sum(n for _, n in legs)
    add(df, c, s.format(say(d, legs, u, p)), f"{r} {u}", [(f"{abs(x)+abs(y)} {u}", "adds the two net shifts"), (f"{tot} {u}", "gives the whole way walked"), (f"{abs(abs(x)-abs(y))} {u}", "subtracts the two net shifts"), (f"{r+legs[-1][1]} {u}", "adds the last leg once more"), (f"{r+2} {u}", "root slip"), (f"{r-1} {u}", "root slip")], net(x, y)+(f". √({abs(x)}² + {abs(y)}²) = {r} {u}." if x and y else f". Distance {r} {u}."), "distances")
ds("triangle after three legs", "South", [("", 22), ("left", 24), ("left", 4)], "A postman leaves the post office and walks {} What is his distance from the post office now?", "m") if math.hypot(24, 18) == 30 else None
ds("triangle after three legs", "West", [("", 20), ("right", 15), ("right", 12)], "Rekha starts from a shop and walks {} What is her distance from the shop now?", "m", p="She")
@R(r"What is (?:his|her) distance from the (post office|shop) now")
def _(m, o, d, data): return f"{A(path(m.string)[0])} m"
for d, t, s in (("East", "left right right left left", "A cyclist rides towards the {} and then turns {}. In which direction is he riding now?"), ("North", "right right left right right", "A delivery van goes {} and then turns {}. In which direction is it going now?")):
    L = t.split(); seq = [d]
    for x in L: seq.append(turn(seq[-1], x))
    f = seq[-1]; w = turn(seq[-2], "left" if L[-1] == "right" else "right")
    add("M", "facing after five turns", s.format(d, ", ".join(L[:-1])+" and "+L[-1]), f, [(x, "makes the last turn the wrong way" if x == w else "stops before the last turn" if x == seq[-2] else "is the starting direction" if x == d else "loses two turns on the way") for x in D4 if x != f]+[(rot(f, 45), "quarter turns never end in a middle direction")], "Turn by turn: "+" → ".join(seq)+".", "directions")
@R(r"(?:rides towards the|delivery van goes) (\w+) and then turns (.+?)\. In which")
def _(m, o, d, data): w = re.findall("left|right", m[2]); return nm(CX[m[1]]*1j**(w.count("left")-w.count("right")))
for d, t, s in (("South-West", [(135, 1), (90, 0), (180, 1)], "The gun of a toy tank points to the {}. It turns {}° clockwise, then {}° anticlockwise and at last {}° clockwise. Which direction is the gun pointing to at the end?"), ("North", [(45, 0), (225, 1), (90, 0)], "A radar dish points to the {}. It turns {}° anticlockwise, then {}° clockwise and then {}° anticlockwise. Which direction does it point to now?")):
    n = sum(a if c else -a for a, c in t); f = rot(d, n); add("M", "turns through angles", s.format(d, *[a for a, _ in t]), f, [(rot(d, -n), "takes clockwise for anticlockwise"), (rot(d, sum(a for a, _ in t)), "adds all the angles"), (d, "repeats the starting direction"), (rot(d, n-(t[-1][0] if t[-1][1] else -t[-1][0])), "stops before the last turn"), (rot(f, 45), "turns 45° too far"), (rot(f, -45), "turns 45° too little"), (rot(f, 90), "turns 90° too far")], f"Net turn: {abs(n)}° {'clockwise' if n > 0 else 'anticlockwise'}. {d} → {f}.", "directions")
@R(r"(?:faces|points to the) ([\w-]+)\. (?:He|It) turns (.+?)\. Which direction")
def _(m, o, d, data): z = CX[m[1]]; [z := z*complex(math.cos(math.radians(int(a))), math.sin(math.radians(int(a)))*(1 if w == "anticlockwise" else -1)) for a, w in re.findall(r"(\d+)° (\w+)", m[2])]; a = round(math.degrees(math.atan2(z.real, z.imag))/45) % 8; return D8[a]
for tm, sun, side, s in (("morning", "East", "left", "One morning after sunrise Gopal sees that his shadow falls exactly to his {}. Which direction is he facing?"), ("evening", "West", "right", "One evening before sunset Hema notices her shadow exactly to her {}. Which direction is she facing?")):
    sh = opp(sun); f = turn(sh, "right" if side == "left" else "left")
    add("M", "shadow: facing from the side", s.format(side), f, [(opp(f), f"takes the side of the sun ({sun}) for the side of the shadow"), (sh, "gives the direction of the shadow"), (sun, "gives the direction of the sun"), (rot(f, 45), "a shadow exactly at the side needs a main direction")], f"The sun is in the {sun}, so the shadow points {sh}. If {sh} is on the {side}, the person faces {f}.", "directions")
@R(r"^One (morning|evening) .+ shadow .+? to (?:his|her) (left|right)\. Which direction is s?he facing")
def _(m, o, d, data): sh = -CX["East" if m[1] == "morning" else "West"]; return [x for x in D4 if CX[x]*(1j if m[2] == "left" else -1j) == sh]
for tm, sun, p, q, side in (("morning", "East", "Anil", "Balu", "right"), ("evening", "West", "Meena", "Nalini", "left")):
    sh = opp(sun); f = turn(sh, "right" if side == "left" else "left")  # q's facing
    g = opp(f); add("M", "shadow: two persons face to face", f"One {tm} {p} and {q} stand face to face and talk. {q}'s shadow falls exactly to {q}'s {side}. Which direction is {p} facing?", g, [(f, f"gives the direction of {q}"), (sh, "gives the direction of the shadow"), (sun, "gives the direction of the sun"), (rot(g, 45), "only main directions are possible here")], f"The shadow points {sh}, on {q}'s {side}: {q} faces {f}. {p} stands opposite and faces {g}.", "directions")
@R(r"^One (morning|evening) \w+ and \w+ stand face to face.+ exactly to \w+'s (left|right)\.")
def _(m, o, d, data): sh = -CX["East" if m[1] == "morning" else "West"]; return [nm(-CX[x]) for x in D4 if CX[x]*(1j if m[2] == "left" else -1j) == sh]
def rel(c, df, cl, ask, text, extra=""):
    """cl: (a, n, dir, b): a is n km dir of b"""
    P = {cl[0][3]: (0, 0)}
    for a, n, d, b in cl: P[a] = (P[b][0]+VEC[d][0]*n, P[b][1]+VEC[d][1]*n)
    a, b = ask; x, y = P[a][0]-P[b][0], P[a][1]-P[b][1]; s = " ".join(f"{a_} is {n} km {d} of {b_}." for a_, n, d, b_ in cl)
    return s, x, y
for cl, ask in (([("Q", 8, "East", "P"), ("R", 10, "North", "Q"), ("S", 16, "West", "R"), ("T", 4, "South", "S")], ("T", "P")), ([("B", 9, "South", "A"), ("C", 7, "East", "B"), ("D", 14, "North", "C"), ("E", 5, "East", "D")], ("E", "A"))):
    s, x, y = rel("", "M", cl, ask, ""); r = dist(x, y) if abs(math.hypot(x, y)-round(math.hypot(x, y))) < 1e-9 else None
    if r is None: raise SystemExit((x, y))
    add("M", "places given one after the other", f"{s} What is the straight distance between {ask[1]} and {ask[0]}?", f"{r} km", [(f"{abs(x)+abs(y)} km", "adds the two net shifts"), (f"{sum(c[1] for c in cl)} km", "adds all the distances"), (f"{abs(abs(x)-abs(y))} km", "subtracts the two net shifts"), (f"{r+3} km", "leaves one leg out"), (f"{r-1} km", "root slip")], net(x, y)+f". √({x*x} + {y*y}) = {r} km.", "distances")
def posn(t):
    P = {}
    for a, n, d, b in re.findall(r"([A-Z]) is (\d+) k?m ([\w-]+) of ([A-Z])", t): P.setdefault(b, 0); P[a] = P[b]+int(n)*CX[d]
    return P
@R(r"What is the straight distance between ([A-Z]) and ([A-Z])\?")
def _(m, o, d, data): P = posn(m.string); return f"{A(P[m[1]]-P[m[2]])} km"
for cl, ask in (([("B", 12, "North", "A"), ("C", 9, "East", "B"), ("D", 20, "South", "C")], ("D", "A")), ([("M", 15, "West", "L"), ("N", 6, "South", "M"), ("O", 4, "East", "N"), ("P", 11, "North", "O")], ("P", "L"))):
    s, x, y = rel("", "M", cl, ask, ""); k = dirn(x, y); last = cl[-1][2]
    add("M", "direction of one place from another", f"{s} In which direction is {ask[0]} from {ask[1]}?", k, [(opp(k), f"gives the direction of {ask[1]} from {ask[0]}"), (rot(k, 90), "mixes up one of the two net shifts"), (rot(k, -90), "mixes up the other net shift"), (dirn(x, 0), "uses only the East–West shift"), (dirn(0, y), "uses only the North–South shift")], net(x, y)+f": {k}.", "directions")
@R(r"In which direction is ([A-Z]) from ([A-Z])\?")
def _(m, o, d, data): P = posn(m.string); return nm(P[m[1]]-P[m[2]])
for a, b, q in (("South-East", "North", "West"), ("North-West", "East", "South")):
    k = (D8.index(b)-D8.index(a))*45 % 360; r = rot(q, k)
    add("M", "map with changed directions", f"A map is printed in a wrong way: {a} is marked as {b}, and all the other directions are turned in the same way. How is {q} marked on this map?", r, [(rot(q, -k), "turns the wrong way round"), (opp(r), "half a turn off"), (rot(r, 45), "counts 45° too much"), (rot(r, -45), "counts 45° too little"), (q, "does not turn the direction")], f"{a} → {b} is a turn of {k}° clockwise. {q} turned by {k}° is {r}.", "directions")
@R(r"^A map is printed in a wrong way: ([\w-]+) is marked as ([\w-]+), .+ How is ([\w-]+) marked")
def _(m, o, d, data): z = CX[m[3]]*CX[m[2]]/CX[m[1]]; return D8[round(math.degrees(math.atan2(z.real, z.imag))/45) % 8]
for h, mi, d, w in ((3, 0, "North-East", "hour"), (9, 0, "South", "minute")):
    ha, ma = 30*h, 0
    if w == "hour": f = rot(d, ha); s = f"A clock lies on a table. At {h} o'clock its minute hand points to the {d}. To which direction does the hour hand point?"
    else: f = rot(d, -ha % 360); s = f"A clock is put on the floor so that at {h} o'clock the hour hand points to the {d}. To which direction does the minute hand point?"
    add("M", "clock lying on a table", s, f, [(opp(f), "turns the wrong way round"), (d, "gives the direction of the other hand"), (opp(d), "takes the two hands as opposite"), (rot(f, 45), "45° off"), (rot(f, -45), "45° off")], f"At {h} o'clock the hour hand is {ha}° clockwise from the minute hand: {'+' if w == 'hour' else '−'}{ha}° from {d} gives {f}.", "directions")
@R(r"[aA]t (\d) o'clock (?:its|the) (minute|hour) hand points to the ([\w-]+)\.")
def _(m, o, d, data): i = D8.index(m[3]); k = int(m[1])*30//45; assert int(m[1])*30 % 45 == 0; return D8[(i+k) % 8] if m[2] == "minute" else D8[(i-k) % 8]
for a, b, s, leg1, leg2 in ((0, 0, "Two friends start from the same gate. Amar walks {} m towards the East and then {} m towards the North. Bipin walks {} m towards the West and then {} m towards the North. How far apart are they now?", (30, 45), (18, 31)) if 0 else (0, 0, "Two friends start from the same gate. Amar walks {} m towards the East and then {} m towards the North. Bipin walks {} m towards the West and then {} m towards the North. How far apart are they now?", (20, 25), (28, 11)) if 0 else (0, 0, "Two friends start from the same gate. Amar walks {} m towards the East and then {} m towards the North. Bipin walks {} m towards the West and then {} m towards the North. How far apart are they now?", (14, 25), (10, 15 if 0 else 7)), (0, 0, "Two cars leave the same square. The first goes {} km towards the North and then {} km towards the East. The second goes {} km towards the South and then {} km towards the East. How far apart are they now?", (7, 19), (8, 11))):
    A1, A2 = leg1; B1, B2 = leg2; u = "m" if "Amar" in s else "km"; x, y = A1+B1, A2-B2; r = dist(x, y)
    add("M", "two persons from one point", s.format(A1, A2, B1, B2), f"{r} {u}", [(f"{x+y} {u}", "adds the two differences"), (f"{x} {u}", "uses only the first legs"), (f"{abs(A1-B1)+y} {u}", "subtracts the opposite legs"), (f"{A1+A2+B1+B2} {u}", "adds all the distances"), (f"{r+2} {u}", "root slip")], f"Opposite legs add up: {A1} + {B1} = {x}. Equal directions are subtracted: {A2} − {B2} = {y}. √({x}² + {y}²) = {r} {u}.", "distances")
@R(r"^Two (?:friends|cars) .+ How far apart are they now")
def _(m, o, d, data): s = re.split(r"\. ", m.string); return f"{A(path(s[1])[0]-path(s[2])[0])} "+("km" if "cars" in s[0] else "m")
CODE = "'A # B' means A is 4 m North of B, 'A @ B' means A is 4 m South of B, 'A $ B' means A is 3 m East of B and 'A % B' means A is 3 m West of B."
SY = {"#": (0, 4), "@": (0, -4), "$": (3, 0), "%": (-3, 0)}
def ex(e):
    t = e.split(); x = y = 0
    for s in t[1::2]: x += SY[s][0]; y += SY[s][1]
    return x, y
for e in ("P # Q $ R # S", "K % L @ M @ N"):
    x, y = ex(e); r = dist(x, y) if x*x+y*y in (25, 100, 73) and math.hypot(x, y) == int(math.hypot(x, y)) else None; k = dirn(x, y); a, b = e[0], e[-1]
    add("M", "coded places: direction", f"{CODE} If {e} is true, in which direction is {a} from {b}?", k, [(opp(k), f"gives the direction of {b} from {a}"), (rot(k, 90), "takes one sign the wrong way round"), (rot(k, -90), "takes the other sign the wrong way round"), (dirn(0, y), "leaves one sign out")], net(x, y)+f" of {b}: {k}.", "directions")
def csolve(e, t):
    C_ = {s: (int(n), d) for s, n, d in re.findall(r"'A ([#@$%]) B' means A is (\d) m (\w+) of B", t)}; s = e.split(); return sum(C_[x][0]*CX[C_[x][1]] for x in s[1::2])
@R(r"If ([A-Z](?: [#@$%] [A-Z])+) is true, in which direction is")
def _(m, o, d, data): return nm(csolve(m[1], m.string))
for f, t, s in (("South", ["left", "right", "right"], "After turning {}, Nitin is facing {}. Which direction did he face at the beginning?"), ("North-East", ["right", "right", "left"], "A drone turned {} (90° each time) and now points {}. Which direction did it point to at the start?")):
    n = t.count("right")-t.count("left"); g = rot(f, -90*n); add("M", "direction at the start", s.format(", then ".join(t), f), g, [(rot(f, 90*n), "turns forward instead of back"), (f, "repeats the last direction"), (opp(f), "half a turn off"), (rot(g, 45), "45° off"), (rot(g, -45), "45° off")], f"Net turn: {n} × 90° to the right. Go back 90° from {f}: {g}.", "directions")
@R(r"(?:After turning|A drone turned) (.+?),? (?:Nitin|\(90).+? (?:facing|points) ([\w-]+)\. Which")
def _(m, o, d, data): w = re.findall("left|right", m[1]); z = CX[m[2]]*1j**(w.count("right")-w.count("left")); return D8[round(math.degrees(math.atan2(z.real, z.imag))/45) % 8]
for d, legs, p in (("North", [("", 12), ("right", 20), ("left", 8)], "Sagar"), ("West", [("", 25), ("left", 14), ("right", 5)], "Trupti")):
    x, y, f = go(d, legs); k = dirn(-x, -y); pr = "he" if p == "Sagar" else "she"
    add("M", "direction to go straight back", f"{p} leaves home and walks {say(d, legs, 'm', pr.capitalize())} In which direction must {pr} now go to reach home by a straight way?", k, [(opp(k), "gives the direction of the last place from home"), (rot(k, 90), "mixes up one of the two shifts"), (rot(k, -90), "mixes up the other shift"), (opp(f), "only turns back on the last road")], net(x, y)+f". Home is on the other side: {k}.", "directions")
@R(r"In which direction must s?he now go to reach home")
def _(m, o, d, data): return nm(-path(m.string)[0])
for d, legs, p in (("East", [("", 16), ("right", 12)], "Wasim"), ("South", [("", 10), ("right", 24)], "Yamini")):
    x, y, f = go(d, legs); r = dist(x, y); t = sum(n for _, n in legs)
    add("M", "way saved by the straight line", f"{p} goes {legs[0][1]} m towards the {d}, then turns {legs[1][0]} and walks {legs[1][1]} m to reach the market. How many metres would a straight path save?", t-r, [(r, "gives the length of the straight path"), (t, "gives the length of the way walked"), (abs(legs[0][1]-legs[1][1]), "subtracts the two legs"), (t-r+2, "root slip"), (t-r-2, "root slip")], f"Straight: √({abs(x)}² + {abs(y)}²) = {r}. Saved: {t} − {r} = {t-r} m.")
@R(r"How many metres would a straight path save")
def _(m, o, d, data): z, _, t = path(m.string); return t-A(z)
for D, a, b, c, e in ((150, 35, 12, 25, 12), (210, 48, 20, 37, 20)):
    r = D-a-c; add("M", "cars coming towards each other", f"Two trucks are {D} km apart on a straight main road and drive towards each other. The first drives {a} km, then turns right, drives {b} km, turns left and drives another {c} km; then it turns left again and comes back to the main road. Meanwhile the second one, after a breakdown, has driven only {e+6} km along the main road. How far apart are the trucks now?", f"{D-a-c-e-6} km", [(f"{D-a-e-6} km", f"forgets the {c} km driven along the main road's direction"), (f"{D-a-c} km", "forgets the second truck"), (f"{D-a-c-e-6-b} km", f"subtracts the {b} km across the road as well"), (f"{D-a-c+e+6} km", "adds the way of the second truck"), (f"{D-a-b-c} km", "counts the way across the road and forgets the second truck")], f"Along the road the first truck has come {a} + {c} = {a+c} km, the second {e+6} km. {D} − {a+c} − {e+6} = {D-a-c-e-6} km.", "distances")
@R(r"^Two trucks are (\d+) km apart")
def _(m, o, d, data): D, a, b, c, e = nums(m.string); z = a+b*-1j+c; z += 1j*b; assert z.imag == 0; return f"{int(abs(D-e-z))} km"
ds("triangle after four legs", "North", [("", 23), ("right", 12), ("right", 8), ("left", 24)], "A jogger leaves the stadium and walks {} How far is he from the stadium at the end?")
ds("triangle after four legs", "East", [("", 30), ("right", 17), ("right", 6), ("right", 10)], "A surveyor leaves the camp and walks {} How far is he from the camp at the end?")
@R(r"How far is he from the (?:stadium|camp) at the end")
def _(m, o, d, data): return f"{A(path(m.string)[0])} m"
for d, legs, p in (("South", [("", 9), ("right", 14), ("right", 21)], "a library"), ("East", [("", 26), ("left", 13), ("left", 8), ("left", 30)], "a clinic")):
    x, y, f = go(d, legs); k = dirn(x, y); add("M", "middle direction at the end of a path", f"A courier leaves {p} and walks {say(d, legs, 'm')} In which direction from {p.replace('a ', 'the ')} is the courier now?", k, [(opp(k), "gives the direction of the start from the end"), (rot(k, 90), "takes one shift the wrong way"), (rot(k, -90), "takes the other shift the wrong way"), (f, "gives the direction of the last walk"), (rot(k, 45), "uses only one shift")], net(x, y)+f": {k}.", "directions")
@R(r"In which direction from the (?:library|clinic) is the courier")
def _(m, o, d, data): return nm(path(m.string)[0])
for d, a1, n, a2, p in (("North-West", 135, 40, 90, "Harish"), ("South", 45, 60, 180, "Pooja")):
    f1 = rot(d, a1); f2 = rot(f1, -a2); add("M", "angle, walk, angle", f"{p} faces {d}, makes a turn of {a1}° to the right and walks {n} m. Then {p} makes a turn of {a2}° to the left. Which direction is {p} facing now?", f2, [(rot(f1, a2), "makes the second turn to the right") if a2 != 180 else (f1, "forgets the second turn"), (f1, "gives the direction of the walk"), (rot(d, -a1-a2), "makes both turns to the left"), (rot(f2, 45), "45° off"), (rot(f2, -45), "45° off"), (d, "repeats the starting direction")], f"{d} + {a1}° = {f1}. Then {a2}° to the left: {f2}. The {n} m do not matter.", "directions")
@R(r"^\w+ faces ([\w-]+), makes a turn of (\d+)° to the right .+? makes a turn of (\d+)° to the left")
def _(m, o, d, data): return D8[(D8.index(m[1])+(int(m[2])-int(m[3]))//45) % 8]
for t, N, ask in (("The bank is 6 km East of the hotel. The park is 10 km West of the bank. The stadium is 3 km West of the park. The zoo is 5 km East of the stadium.", ["hotel", "bank", "park", "stadium", "zoo"], "Which place lies farthest to the West?"), ("The mill is 7 km North of the farm. The dam is 12 km South of the mill. The fort is 9 km North of the dam. The lake is 2 km South of the fort.", ["farm", "mill", "dam", "fort", "lake"], "Which place lies in the middle of the five on the North–South road?")):
    P = {}
    for a, n, d, b in re.findall(r"The (\w+) is (\d+) km (\w+) of the (\w+)", t): P.setdefault(b, 0); P[a] = P[b]+int(n)*sum(VEC[d])
    o = sorted(P, key=P.get); r = o[0] if "farthest" in ask else o[2]; ln = "West to East" if "farthest" in ask else "South to North"
    add("M", "five places on one line", f"Five places lie on one straight road. {t} {ask}", r.capitalize(), [(x.capitalize(), f"is number {o.index(x)+1} from {ln.split()[0]} to {ln.split()[-1]}") for x in N if x != r], f"From {ln}: "+", ".join(f"{x} ({P[x]:+d})" for x in o)+".", "places")
@R(r"^Five places lie on one straight road\.")
def _(m, o, d, data):
    P = {}
    for a, n, dr, b in re.findall(r"The (\w+) is (\d+) km (\w+) of the (\w+)", m.string): P.setdefault(b, 0); P[a] = P[b]+int(n)*CX[dr]
    s = sorted(P, key=lambda x: (P[x].real, P[x].imag)); return s[0] if "farthest" in m.string else s[2]
# ---- difficult
for n, d1, b, d2, c_, p in ((10, "North-East", 34, "South", 0, "Raghu"), (12, "South-West", 47, "North", 0, "Sonia")):
    x = n*(1 if "East" in d1 else -1); y = n*(1 if "North" in d1 else -1)+(b if d2 == "North" else -b); r = None
    h = math.hypot(x, y); assert h == int(h), (x, y, h); r = int(h)
    add("D", "walk in a middle direction", f"{p} walks {n}√2 m towards the {d1} and then {b} m towards the {d2}. How far is {p} from the starting point?", f"{r} m", [(f"{abs(x)+abs(y)} m", "adds the two net shifts"), (f"{b-n} m", "ignores the sideways shift"), (f"{b+n} m", "adds the two walks"), (f"{r+2} m", "root slip"), (f"{b} m", "gives the second walk")], f"{n}√2 m {d1} is {n} m {d1.split('-')[0]} and {n} m {d1.split('-')[1]}. "+net(x, y)+f". Distance {r} m.", "distances")
@R(r"√2 m towards the .+ How far is \w+ from the starting point")
def _(m, o, d, data): return f"{A(path(m.string)[0])} m"
def cho(e0, goal, opts, txt):
    x, y = ex(e0); a, b = e0[0], e0[-1]; w = []
    for e in opts: X, Y = ex(e); assert (X, Y) != (x, y); w.append((e, f"here {a} is "+" and ".join([f"{abs(X)} m {'East' if X > 0 else 'West'}"]*bool(X)+[f"{abs(Y)} m {'North' if Y > 0 else 'South'}"]*bool(Y))+f" of {b}" if X or Y else f"here {a} and {b} are at the same place"))
    add("D", "coded places: choose the expression", f"{CODE} Which of the following means that {a} is {goal} of {b}?", e0, w, f"{e0}: "+net(x, y)+f" of {b}. {txt}", "expressions")
cho("P $ Q # R $ S # T", "10 m North-East", ["P $ Q # R % S # T", "P % Q @ R % S @ T", "P $ Q @ R $ S # T", "P # Q # R $ S # T"], "√(6² + 8²) = 10 m.")
cho("G @ H % I", "5 m South-West", ["G # H % I", "G @ H $ I", "G # H $ I", "G % H % I"], "√(3² + 4²) = 5 m.")
@R(r"Which of the following means that [A-Z] is (\d+) m ([\w-]+) of [A-Z]\?")
def _(m, o, d, data): return lambda e: nm(csolve(e, m.string) or 1e-9) == m[2] and abs(abs(csolve(e, m.string))-int(m[1])) < 1e-9
for tm, sun, side, t, a, p in (("morning", "East", "right", "left", 90, "Vikas"), ("evening", "West", "left", "right", 135, "Zarina")):
    sh = opp(sun); f = turn(sh, "right" if side == "left" else "left"); g = rot(f, a if t == "right" else -a)
    add("D", "shadow, then a turn", f"One {tm} {p} finds the shadow of a pole exactly to the {side} while walking. {p} then turns {a}° to the {t}. In which direction is {p} walking now?", g, [(f, "forgets the turn"), (opp(g), "takes the side of the sun for the side of the shadow"), (rot(f, -a if t == "right" else a), "turns the other way"), (sh if sh != g else rot(g, 45), "gives the direction of the shadow"), (rot(g, 45), "45° off"), (rot(g, -45), "45° off")], f"The shadow points {sh}. On the {side}: {p} faces {f}. {a}° to the {t}: {g}.", "directions")
@R(r"^One (morning|evening) \w+ finds the shadow of a pole exactly to the (left|right) while walking\. \w+ then turns (\d+)° to the (left|right)")
def _(m, o, d, data):
    sh = D8.index("West" if m[1] == "morning" else "East"); f = [i for i in range(8) if (i+(2 if m[2] == "right" else -2)) % 8 == sh][0]; return D8[(f+(1 if m[4] == "right" else -1)*int(m[3])//45) % 8]
for st, inc, n, d, p in ((2, 2, 7, "North", "right"), (5, 5, 6, "East", "left")):
    legs = [("", st)]+[(p, st+inc*i) for i in range(1, n)]; x, y, f = go(d, legs); L = [a for _, a in legs]; h = math.hypot(x, y)
    ok = h == int(h); add("D", "spiral path", f"An ant crawls {L[0]} cm towards the {d}, turns {p}, crawls {L[1]} cm, turns {p} again, crawls {L[2]} cm, and goes on in this way: before each new stretch it turns {p}, and each stretch is {inc} cm longer. In which direction from its start is the ant after {n} stretches?", dirn(x, y), [(opp(dirn(x, y)), "gives the direction of the start from the ant"), (f, "gives the direction of the last stretch"), (rot(dirn(x, y), 90), "takes one sum with the wrong sign"), (rot(dirn(x, y), -90), "takes the other sum with the wrong sign"), (opp(f), "half a turn off")], f"Stretches: {', '.join(map(str, L))}. "+net(x, y)+f": {dirn(x, y)}.", "directions")
@R(r"^An ant crawls (\d+) cm towards the (\w+), turns (left|right), crawls (\d+) cm.+? after (\d+) stretches")
def _(m, o, d, data): a, b, n = int(m[1]), int(m[4]), int(m[5]); w = 1j if m[3] == "left" else -1j; return nm(sum((a+(b-a)*i)*CX[m[2]]*w**i for i in range(n)))
for g, d1, l1, d2, l2, u in ((40, "North", [("", 24), ("right", 10)], "North", [("", 8), ("left", 18)], "m"), (25, "South", [("", 30), ("left", 6)], "South", [("", 15), ("right", 3 if 0 else 11)], "m")):
    x1, y1, _ = go(d1, l1); x2, y2, _ = go(d2, l2); x2 += g; X, Y = x2-x1, y2-y1; h = math.hypot(X, Y); assert h == int(h), (X, Y); r = int(h)
    f = lambda d, l: f"{l[0][1]} m towards the {d}, then turns {l[1][0]} and walks {l[1][1]} m"
    add("D", "two starting points", f"House B is {g} m East of house A. Deepa leaves house A and walks {f(d1, l1)}. At the same time Firoz leaves house B and walks {f(d2, l2)}. How far apart are they now?", f"{r} m", [(f"{abs(X)+abs(Y)} m", "adds the two differences"), (f"{abs(X)} m", "uses only the East–West gap"), (f"{g} m", "gives the gap of the houses"), (f"{r+2} m", "root slip"), (f"{r+4} m", "root slip")], f"East–West gap: {abs(X)} m. North–South gap: {abs(Y)} m. Distance √({abs(X)}² + {abs(Y)}²) = {r} m.", "distances")
@R(r"^House B is (\d+) m East of house A\. (.+?)\. At the same time (.+?)\. How far apart")
def _(m, o, d, data): return f"{A(path(m[2])[0]-path(m[3])[0]-int(m[1]))} m"
