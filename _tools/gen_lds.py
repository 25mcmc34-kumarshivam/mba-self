"""Data Sufficiency (reasoning). The answer code of every item is set by hand with its reasoning; the solver reads the printed
statements, lists every situation they allow and checks whether the asked value is the same in all of them."""
import re, itertools, functools
from lrkit import Kit, clean
NAME = "Data Sufficiency"; SHORT = "lds"; KIT = K = Kit(12)
EASY_TEXT = "Short facts; test each statement alone first."
NOTE = ("<b>All questions:</b> decide which statements are enough to answer the question. Directions are straight north, south, east or west unless only the direction of a place is asked; "
        "in a family question every relation is by birth or marriage inside one family.")
PATTERN = ("No pattern in this paper: 2024 Slot 1 LR did not ask Data Sufficiency. The set follows the usual CET form: a reasoning question with two statements and the five standard answers, "
           "over ranking, seating, floors, days, codes, family, directions, rows, dates, classes and statements of truth-tellers. The number form is in the Quantitative Aptitude set (Topic 18).")
SOLVER = "The solver gets only the text read back from the final PDF, turns every statement into a condition, lists all situations that fit (orders, seats, families, codes, dates) and tests if the asked value is the same in all of them; the key of each item was set separately by hand"
TIMES = {"easy": 30, "medium": 50, "difficult": 80}
FIXED = ["Statement I alone is sufficient, but Statement II alone is not", "Statement II alone is sufficient, but Statement I alone is not", "Each statement alone is sufficient",
         "Both statements together are sufficient, but neither alone is", "Both statements together are not sufficient"]
# ------------------------------------------------------------------ reader
N = r"([A-Z][a-z]*)"; NUM = dict(one=1, two=2, three=3, four=4, five=5, no=0); ORD = dict(first=1, second=2, third=3, fourth=4, fifth=5, sixth=6, last=-1)
DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(); MON = "January February March April May June July August September October November December".split()
names = lambda t: re.findall(r"[A-Z][a-z]*", t)
def split(st): return [c.strip() for c in re.split(r", and |, ", st) if c.strip()]
def rules(cl, table):
    for rx, f in table:
        m = re.fullmatch(rx, cl)
        if m: return f(*m.groups())
    raise AssertionError("cannot read: "+cl)
# --- orders: position 1 = tallest / heaviest / first / left end / top / Monday
def order_table(n, kind):
    up = dict(height="taller", weight="heavier").get(kind, "@"); dn = dict(height="shorter", weight="lighter").get(kind, "@"); T = []
    lt = lambda a, b: lambda p: p[a] < p[b]; gt = lambda a, b: lambda p: p[a] > p[b]
    at = lambda a, k: lambda p: p[a] == (k if k > 0 else n+1+k)
    T += [(f"{N} is {up} than {N}", lt), (f"{N} is {dn} than {N}", gt), (rf"[Ee]xactly (\w+) (?:of them|person|people) (?:is|are) {up} than {N}", lambda k, a: at(a, NUM[k]+1)), (f"{N} is the (?:tallest|heaviest)", lambda a: at(a, 1)), (f"{N} is the (?:shortest|lightest)", lambda a: at(a, -1))]
    T += [(f"{N} finished before {N}", lt), (f"{N} finished after {N}", gt), (f"{N} finished just before {N}", lambda a, b: lambda p: p[b]-p[a] == 1), (f"{N} finished just after {N}", lambda a, b: lambda p: p[a]-p[b] == 1), (f"{N} finished (first|last)", lambda a, k: at(a, ORD[k])),
          (rf"[Ee]xactly (\w+) runners? finished before {N}", lambda k, a: at(a, NUM[k]+1)), (rf"[Ee]xactly (\w+) runners? finished after {N}", lambda k, a: at(a, -1-NUM[k]))]
    T += [(f"{N} sits at the (left|right) end", lambda a, s: at(a, 1 if s == "left" else -1)), (f"{N} and {N} sit at the two ends", lambda a, b: lambda p: {p[a], p[b]} == {1, n}), (f"{N} sits next to {N}", lambda a, b: lambda p: abs(p[a]-p[b]) == 1)]
    T += [(f"{N} (?:lives|lies) above {N}", lt), (f"{N} (?:lives|lies) below {N}", gt), (f"{N} (?:lives|lies) just above {N}", lambda a, b: lambda p: p[b]-p[a] == 1), (f"{N} (?:lives|lies) just below {N}", lambda a, b: lambda p: p[a]-p[b] == 1),
          (rf"[Ee]xactly (\w+) (?:people live|boxes lie|box lies) above {N}", lambda k, a: at(a, NUM[k]+1)), (rf"[Ee]xactly (\w+) (?:people live|boxes lie|box lies) below {N}", lambda k, a: at(a, -1-NUM[k])), (rf"{N} lives on floor (\d)", lambda a, f: at(a, n+1-int(f))), (f"{N} is at the bottom", lambda a: at(a, -1)), (f"{N} is at the top", lambda a: at(a, 1)),
          (rf"[Ee]xactly (\w+) box lies between {N} and {N}", lambda k, a, b: lambda p: abs(p[a]-p[b]) == NUM[k]+1), (f"{N} and {N} lie above {N}", lambda a, b, c: lambda p: p[a] < p[c] > p[b]), (f"{N} and {N} lie below {N}", lambda a, b, c: lambda p: p[a] > p[c] < p[b])]
    T += [(f"{N} is before {N}", lt), (f"{N} is after {N}", gt), (f"{N} is just after {N}", lambda a, b: lambda p: p[a]-p[b] == 1), (f"{N} is on ({'|'.join(DAYS)})", lambda a, d: at(a, DAYS.index(d)+1)), (rf"[Ee]xactly (\w+) (?:classes|tests) are held before {N}", lambda k, a: at(a, NUM[k]+1))]
    return T
def orders(ns): return [dict(zip(ns, p)) for p in itertools.permutations(range(1, len(ns)+1))]
who = lambda p, k: next(a for a in p if p[a] == k)
def circle(ns): return [dict(zip(ns, (0,)+p)) for p in itertools.permutations(range(1, len(ns)))]
CIRC = [(f"{N} sits just to the (right|left) of {N}", lambda a, s, b: lambda p: (p[a]-p[b]) % len(p) == (1 if s == "right" else len(p)-1)), (f"{N} sits second to the (right|left) of {N}", lambda a, s, b: lambda p: (p[a]-p[b]) % len(p) == (2 if s == "right" else len(p)-2)),
        (f"{N} sits opposite {N}", lambda a, b: lambda p: (p[a]-p[b]) % len(p) == len(p)//2), (f"{N} sits next to {N}", lambda a, b: lambda p: (p[a]-p[b]) % len(p) in (1, len(p)-1))]
# --- family: places in one big family tree (father, mother, sex, partner)
TREE = {}
def person(i, sex, f=None, m=None): TREE[i] = dict(sex=sex, f=f, m=m, sp=None)
def couple(a, b): TREE[a]["sp"], TREE[b]["sp"] = b, a
for i, s in (("g1", "m"), ("g2", "f"), ("h1", "m"), ("h2", "f")): person(i, s)
couple("g1", "g2"); couple("h1", "h2")
for i, s in (("a1", "m"), ("a2", "m"), ("a3", "f"), ("a4", "f")): person(i, s, "g1", "g2")
for i, s in (("b1", "f"), ("b2", "m"), ("b3", "f")): person(i, s, "h1", "h2")
person("c2", "f"); person("c3", "m"); couple("a1", "b1"); couple("a2", "c2"); couple("c3", "a3")
for fa, mo in (("a1", "b1"), ("a2", "c2"), ("c3", "a3")):
    for k, s in enumerate("mmff"): person(f"{fa}k{k}", s, fa, mo)
P = TREE; male = lambda x: P[x]["sex"] == "m"
par = lambda x, y: x in (P[y]["f"], P[y]["m"]); sib = lambda x, y: x != y and P[x]["f"] and P[x]["f"] == P[y]["f"]; sps = lambda x, y: P[x]["sp"] == y
def related(x, y):
    g = lambda a, b: a if male(x) else b
    if sps(x, y): return g("husband", "wife")
    if par(x, y): return g("father", "mother")
    if par(y, x): return g("son", "daughter")
    if sib(x, y): return g("brother", "sister")
    ps = [z for z in (P[y]["f"], P[y]["m"]) if z]; px = [z for z in (P[x]["f"], P[x]["m"]) if z]
    if any(par(x, z) for z in ps): return g("grandfather", "grandmother")
    if any(par(y, z) for z in px): return g("grandson", "granddaughter")
    if any(sib(x, z) for z in ps) or (P[x]["sp"] and any(sib(P[x]["sp"], z) for z in ps)): return g("uncle", "aunt")
    if any(sib(y, z) for z in px) or (P[y]["sp"] and any(sib(P[y]["sp"], z) for z in px)): return g("nephew", "niece")
    if any(sib(a, b) for a in px for b in ps): return "cousin"
    s = P[y]["sp"]
    if s and par(x, s): return g("father-in-law", "mother-in-law")
    if s and sib(x, s) or (P[x]["sp"] and sib(P[x]["sp"], y)): return g("brother-in-law", "sister-in-law")
    if P[x]["sp"] and par(y, P[x]["sp"]): return g("son-in-law", "daughter-in-law")
    return "other relative"
REL = {(x, y): related(x, y) for x in P for y in P if x != y}
def family(ns, conds):
    """conds: (names, test) ; builds the cases person by person"""
    out = [{}]
    for i, a in enumerate(ns):
        seen = set(ns[:i+1]); use = [c for c in conds if a in c[0] and set(c[0]) <= seen]
        out = [q for m in out for x in P if x not in m.values() for q in [dict(m, **{a: x})] if all(t(q) for _, t in use)]
    return out
FAM = [(rf"{N} is the (father|mother|son|daughter|brother|sister|husband|wife) of {N}", lambda a, r, b: ((a, b), lambda m: REL[m[a], m[b]] == r)), (f"{N} is a (man|woman)", lambda a, s: ((a,), lambda m: male(m[a]) == (s == "man")))]
# --- places
VEC = dict(north=(0, 1), south=(0, -1), east=(1, 0), west=(-1, 0))
def way(d):
    x, y = d; a = "north" if y > 0 else "south" if y < 0 else ""; b = "east" if x > 0 else "west" if x < 0 else ""; return "-".join(z for z in (a, b) if z) or "same place"
def places(ns, conds, R=9):
    G = [(x, y) for x in range(-R, R+1) for y in range(-R, R+1)]; out = [{ns[0]: (0, 0)}]
    for i, a in enumerate(ns[1:], 1):
        seen = set(ns[:i+1]); use = [c for c in conds if a in c[0] and set(c[0]) <= seen]
        out = [q for m in out for g in G if g not in m.values() for q in [dict(m, **{a: g})] if all(t(q) for _, t in use)]
    return out
def rel_dir(a, k, d, b):
    v = VEC[d]
    def t(m):
        x, y = m[a][0]-m[b][0], m[a][1]-m[b][1]
        if k: return (x, y) == (v[0]*int(k), v[1]*int(k))
        return x*v[0]+y*v[1] > 0 and x*v[1]-y*v[0] == 0
    return (a, b), t
DIRT = [(rf"{N} is (?:(\d+) km )?(?:straight )?(north|south|east|west) of {N}", rel_dir), (rf"{N} is (\d+) km away from {N}", lambda a, k, b: ((a, b), lambda m: (m[a][0]-m[b][0])**2+(m[a][1]-m[b][1])**2 == int(k)**2))]
# --- facing: 0 north, 1 east, 2 south, 3 west; model (start, turn)
FD = ["north", "east", "south", "west"]
FACE = [(rf"at the start {N} faced (\w+)", lambda a, d: lambda m: m[0] == FD.index(d)), (rf"since then {N} has turned right once and left twice", lambda a: lambda m: m[1] == 3), (rf"in the early morning the shadow of {N} falls straight in front", lambda a: lambda m: (m[0]+m[1]) % 4 == 3),
        (rf"after one more turn to the (right|left) {N} will face (\w+)", lambda s, a, d: lambda m: (m[0]+m[1]+(1 if s == "right" else 3)) % 4 == FD.index(d))]
# --- row of children (size, place of a, place of b)
def rowt(a, b):
    ix = {a: 1, b: 2}
    return [(rf"{N} is (\d+)(?:st|nd|rd|th) from the (left|right) end", lambda x, k, s: lambda m: (m[ix[x]] if s == "left" else m[0]+1-m[ix[x]]) == int(k)), (rf"(\d+) children stand between {N} and {N}", lambda k, x, y: lambda m: abs(m[1]-m[2]) == int(k)+1), (rf"{N} stands to the left of {N}", lambda x, y: lambda m: m[ix[x]] < m[ix[y]])]
# --- weekday (day of 1 January, leap)
def dow(m, d, mon): L = [31, 28+m[1], 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; return DAYS[(m[0]+sum(L[:MON.index(mon)])+d-1) % 7]
CAL = [(rf"(\d+) ({'|'.join(MON)}) of that year was a (\w+)", lambda d, mo, w: lambda m: dow(m, int(d), mo) == w), (r"the year was a leap year", lambda: lambda m: m[1] == 1), (r"the year was not a leap year", lambda: lambda m: m[1] == 0)]
DATE = [(r"it is after the (\d+)\w\w", lambda k: lambda d: d > int(k)), (r"it is before the (\d+)\w\w", lambda k: lambda d: d < int(k)), (r"it is an (odd|even) date", lambda p: lambda d: d % 2 == (p == "odd")), (r"it is a multiple of (\d+)", lambda k: lambda d: d % int(k) == 0)]
# --- codes
def codes(words, conds, cs):
    pool = sorted(cs)+["(new)"]; return [m for p in itertools.permutations(pool, len(words)) for m in [dict(zip(words, p))] if all(c(m) for c in conds)]
CODE = [(r"'([a-z ]+)' is written as '([a-z ]+)'", lambda a, b: lambda m: {m[x] for x in a.split()} == set(b.split()))]
# --- classes: a case = set of filled regions
one = lambda w: w.rstrip("s")
def classes(ws, conds):
    R = range(1, 2**len(ws)); return [f for k in range(1, 2**len(R)) for f in [[r for j, r in enumerate(R) if k >> j & 1]] if all(any(r >> i & 1 for r in f) for i in range(len(ws))) and all(c(f) for c in conds)]
def classt(ws):
    b = lambda w: 1 << [one(x) for x in ws].index(one(w))
    return [(r"[Aa]ll (\w+) are (\w+)", lambda x, y: lambda f: all(r & b(y) for r in f if r & b(x))), (r"[Ss]ome (\w+) are (\w+)", lambda x, y: lambda f: any(r & b(y) and r & b(x) for r in f)), (r"[Nn]o (\w+) is an? (\w+)", lambda x, y: lambda f: not any(r & b(y) and r & b(x) for r in f))]
INEQ = [(r"([A-Z]) ([>≥<≤=]) ([A-Z])", lambda a, s, b: lambda m: {">": m[a] > m[b], "≥": m[a] >= m[b], "<": m[a] < m[b], "≤": m[a] <= m[b], "=": m[a] == m[b]}[s])]
JOB = [(rf"{N} is the (\w+)", lambda a, j: lambda m: m[a] == j), (rf"{N} is not the (\w+)", lambda a, j: lambda m: m[a] != j), (rf"{N} is the (\w+) or the (\w+)", lambda a, i, j: lambda m: m[a] in (i, j)), (rf"{N} plays (\w+)", lambda a, j: lambda m: m[a] == j), (rf"{N} plays (\w+) or (\w+)", lambda a, i, j: lambda m: m[a] in (i, j)), (rf"{N} does not play (\w+)", lambda a, j: lambda m: m[a] != j)]
TEAM = [(f"if {N} is in the team then {N} is in the team", lambda a, b: lambda t: a not in t or b in t), (f"{N} and {N} are not both in the team", lambda a, b: lambda t: not (a in t and b in t)), (f"{N} is in the team", lambda a: lambda t: a in t), (f"{N} is not in the team", lambda a: lambda t: a not in t)]
TRUTH = [(f"{N} says that {N} (did not take|took) it", lambda a, b, s: lambda m: m[1][a] == ((m[0] == b) == (s == "took"))), (f"{N} lies", lambda a: lambda m: not m[1][a]), (f"{N} tells the truth", lambda a: lambda m: m[1][a]), (r"exactly (\w+) of them tells? the truth", lambda k: lambda m: sum(m[1].values()) == NUM[k])]
def low(c): return c if re.match(r"[A-Z][a-z]* |'", c) and not re.match(r"(It|At|If|In|After|Since|The|All|Some|No|Exactly) ", c) else c[0].lower()+c[1:]
def values(stem, sts):
    """all answers the statements allow"""
    cl = [low(c) for s in sts for c in split(s)]; q = stem; R = lambda t: [rules(c, t) for c in cl]; fit = lambda M, cs, f: {f(m) for m in M if all(c(m) for c in cs)}
    def g(rx): return re.search(rx, q)
    m = g(r"^(.+?) sit round a table facing the centre\. Who sits (opposite|just to the left of|just to the right of) (\w+)\?")
    if m: ns = names(m[1]); ns = [x for x in ns if len(x) == 1]; s = dict(opposite=len(ns)//2).get(m[2], 1 if "right" in m[2] else len(ns)-1); return fit(circle(ns), R(CIRC), lambda p: next(a for a in p if (p[a]-p[m[3]]) % len(ns) == s))
    m = g(r"^(.+?) (have different heights|have different weights|ran a race without a tie|sit in a row facing north|live on the \w+ floors of a house, one on each floor|are stacked one on another|are held from Monday to Friday, one a day)(?:\. Floor 1 is the lowest)?\. (.+)\?")
    if m:
        ns = [x for x in names(m[1]) if x not in ("Four", "Five", "Six", "Boxes", "Tests", "Classes")]; n = len(ns); kind = "height" if "height" in m[2] else "weight" if "weight" in m[2] else "o"; a = m[3]; C = R(order_table(n, kind)); f = None
        for rx, fn in [(r"Who is the (?:tallest|heaviest)|Who lives on the top floor", lambda: lambda p: who(p, 1)), (r"Who is the shortest|Who finished last|Who sits at the right end", lambda: lambda p: who(p, n)), (r"Who is the (\w+) tallest", lambda k: lambda p: who(p, ORD[k])), (r"Who finished (\w+)", lambda k: lambda p: who(p, ORD[k])), (r"In which place did (\w+) finish", lambda x: lambda p: str(p[x])),
                       (r"Who sits in the middle", lambda: lambda p: who(p, (n+1)//2)), (r"On which floor does (\w+) live", lambda x: lambda p: f"floor {n+1-p[x]}"), (r"On which day is (\w+)", lambda x: lambda p: DAYS[p[x]-1]), (r"How many boxes lie above (\w+)", lambda x: lambda p: str(p[x]-1))]:
            h = re.fullmatch(rx, a)
            if h: f = fn(*h.groups()); break
        assert f, a; return fit(orders(ns), C, f)
    m = g(r"^How is (\w+) related to (\w+)\?|^Is (\w+) a (man|woman)\?|^Is (\w+) the (\w+) of (\w+)\?")
    if m:
        C = R(FAM); ns = []; todo = [x for c in C for x in c[0]]; first = [x for x in (m[1], m[2], m[3], m[5], m[7]) if x]
        ns = [first[0]]
        while len(ns) < len(set(todo+first)):         # next person who is linked to one already placed
            ns.append(next((x for c in C for x in c[0] if x not in ns and set(c[0]) & set(ns)), next((x for x in todo+first if x not in ns), None)))
        M = family(ns, C)
        if m[1]: return {REL[k[m[1]], k[m[2]]] for k in M}
        if m[3]: return {"yes" if male(k[m[3]]) == (m[4] == "man") else "no" for k in M}
        return {"yes" if REL[k[m[5]], k[m[7]]] == m[6] else "no" for k in M}
    m = g(r"^In which direction is (\w+) from (\w+)\?|^What is the straight distance between (\w+) and (\w+)\?")
    if m:
        C = R(DIRT); a, b = (m[1], m[2]) if m[1] else (m[3], m[4]); ns = [a]+[x for x in dict.fromkeys([y for c in C for y in c[0]]+[b]) if x != a]; M = places(ns, C); d = lambda k: (k[a][0]-k[b][0], k[a][1]-k[b][1])
        return {way(d(k)) if m[1] else round((d(k)[0]**2+d(k)[1]**2)**.5, 3) for k in M}
    if g(r"^Which direction does (\w+) face now\?"): return fit(itertools.product(range(4), range(4)), R(FACE), lambda m: FD[sum(m) % 4])
    m = g(r"^How many children stand in the row of (\w+) and (\w+)\?|^In a row of (\d+) children, how many stand between (\w+) and (\w+)\?")
    if m:
        a, b = (m[1], m[2]) if m[1] else (m[4], m[5]); C = R(rowt(a, b)); M = ((n, i, j) for n in ([int(m[3])] if m[3] else range(2, 46)) for i in range(1, n+1) for j in range(1, n+1) if i != j)
        return fit(M, C, (lambda t: t[0]) if m[1] else (lambda t: abs(t[1]-t[2])-1))
    m = g(r"^On which weekday was (\d+) (\w+) of a certain year\?")
    if m: return fit(itertools.product(range(7), range(2)), R(CAL), lambda t: dow(t, int(m[1]), m[2]))
    m = g(r"^On which date in (\w+) ")
    if m: return fit(range(1, {"June": 30}.get(m[1], 31)+1), R(DATE), lambda d: str(d))
    m = g(r"What is the code for '(\w+)'\?")
    if m:
        ws = sorted({m[1]}|{w for s in sts for c in split(s) for w in re.match(r"'([a-z ]+)'", c)[1].split()}); cs = {w for s in ALL[0] for c in split(s) for w in re.search(r"'([a-z ]+)'$", c)[1].split()}
        return {k[m[1]] for k in codes(ws, R(CODE), cs)}
    m = g(r"^Is at least one (\w+) an? (\w+)\?")
    if m:
        ws = sorted({one(m[1]), one(m[2])}|{one(w) for s in sts for c in split(s) for w in re.findall(r"\w+", c) if w.lower() not in "all some no are is a an not".split()}); i, j = ws.index(one(m[1])), ws.index(one(m[2]))
        return {"yes" if any(r >> i & 1 and r >> j & 1 for r in f) else "no" for f in classes(ws, R(classt(ws)))}
    m = g(r"^Is ([A-Z]) greater than ([A-Z])\?")
    if m: ns = sorted({m[1], m[2]}|{x for c in cl for x in re.findall(r"[A-Z]", c)}); return fit((dict(zip(ns, v)) for v in itertools.product(range(1, 6), repeat=len(ns))), R(INEQ), lambda k: "yes" if k[m[1]] > k[m[2]] else "no")
    m = g(r"^([^.]+?) (?:are|play) (.+?), one each\. Who (?:is the|plays) (\w+)\?")
    if m: ns = names(m[1]); js = [w for w in re.findall(r"[a-z]+", m[2]) if w not in ("a", "an", "and")]; assert len(ns) == len(js); return fit((dict(zip(ns, p)) for p in itertools.permutations(js)), R(JOB), lambda k: next(a for a in k if k[a] == m[3]))
    m = g(r"^A team of three is chosen from (.+?)\. Is (\w+) in the team\?")
    if m: return fit(itertools.combinations(names(m[1]), 3), R(TEAM), lambda t: "yes" if m[2] in t else "no")
    m = g(r"^Exactly one of (.+?) took the (\w+)\.")
    if m: ns = names(m[1]); return fit(((c, dict(zip(ns, b))) for c in ns for b in itertools.product((False, True), repeat=3)), R(TRUTH), lambda k: k[0])
    raise AssertionError("no reader: "+q)
ALL = [None]
@functools.lru_cache(None)
def judge(q, s1, s2):
    ALL[0] = (s1, s2); a, b, ab = (values(q, t) for t in ((s1,), (s2,), (s1, s2))); assert ab, "statements contradict each other"
    x, y, z = len(a) == 1, len(b) == 1, len(ab) == 1
    return (2 if x and y else 0 if x else 1 if y else 3 if z else 4), a, b, ab
@K.rule(r"^(.+\?) Statement I: (.+?)\. Statement II: (.+?)\.$")
def _(m, o, d, x): return FIXED[judge(*m.groups())[0]]
# ------------------------------------------------------------------ items
def show(v):
    v = sorted(map(str, v), key=lambda s: (len(s), s)); v = [x[:-2] if x.endswith(".0") else x for x in v]
    return v[0] if len(v) == 1 else f"{v[0]} or {v[1]}" if len(v) == 2 else f"{v[0]}, {v[1]} and other answers"
def ds(d, concept, q, s1, s2, key, why):
    k, a, b, ab = judge(q, s1, s2)
    if k != key-1: K.ERR.append(f"key {key} but solver {k+1}: {q} I: {s1} II: {s2} {show(a)} / {show(b)} / {show(ab)}")
    fx = lambda n, v: f"{n} alone already gives {show(v)}" if len(v) == 1 else f"{n} alone still allows {show(v)}"
    I, II = fx("Statement I", a), fx("Statement II", b); T = f"together they give {show(ab)}" if len(ab) == 1 else f"even together they allow {show(ab)}"
    ok1, ok2 = len(a) == 1, len(b) == 1
    R = [I if not ok1 else II, II if not ok2 else I, I if not ok1 else II, (I if ok1 else II if ok2 else T), (I if ok1 else II if ok2 else T)]
    K.add(d, concept, f"{q}<br/>Statement I: {s1}.<br/>Statement II: {s2}.", FIXED[k], [(FIXED[i], R[i]) for i in range(5) if i != k], f"{why} {I}; {II[0].lower()+II[1:] if 0 else II}; {T}." if not (ok1 or ok2) else f"{why} {I}; {II}.", "fixed answers")
W = "In a code every word has its own code word, and the code words may stand in any order. What is the code for '{}'?"
L3 = "Each of them either lies or tells the truth. Who took it?"
# easy
ds("E", "ranking of a few", "P, Q and R have different heights. Who is the tallest?", "P is taller than Q, and P is taller than R", "Q is taller than R", 1, "In I, P is above both others. II says nothing about P.")
ds("E", "ranking of a few", "A, B, C and D have different heights. Who is the shortest?", "B is taller than A", "Exactly three of them are taller than D", 2, "With three of four above D, D is the last.")
ds("E", "direction from one fact", "In which direction is K from L?", "L is 5 km east of K", "K is 5 km away from L", 1, "L is east of K, so K is west of L. A distance gives no direction.")
ds("E", "direction from one fact", "In which direction is S from T?", "S is straight north of M", "M is straight north of T", 4, "The link between S and T is M, which needs both statements.")
ds("E", "parent or child", "How is A related to B?", "B is the son of A", "A is a woman", 4, "I: A is a parent. II: A is a woman. Together: mother.")
ds("E", "parent or child", "How is M related to N?", "N is the brother of M", "M is the sister of N", 2, "I does not tell if M is a man or a woman. II says it directly.")
ds("E", "three persons, three jobs", "A, B and C are a doctor, a teacher and a pilot, one each. Who is the pilot?", "A is the doctor", "B is the teacher", 4, "Two jobs are taken only when both statements are used; C is left.")
ds("E", "three persons, three jobs", "J, K and L are a singer, a painter and a writer, one each. Who is the writer?", "J is the writer", "K is the singer, and L is the painter", 3, "II leaves only one job for J.")
ds("E", "date from limits", "On which date in July is the birthday of Meera?", "It is after the 14th, and it is before the 16th", "It is an odd date", 1, "Only the 15th lies between the 14th and the 16th.")
ds("E", "date from limits", "On which date in March does the school fair begin?", "It is before the 20th", "It is an even date", 5, "All even dates from 2 to 18 stay possible.")
# medium
ds("M", "ranking of five", "P, Q, R, S and T have different heights. Who is the second tallest?", "P is taller than Q, and exactly one person is taller than P", "T is the tallest, and R is taller than S", 1, "Exactly one person above P means that P is second.")
ds("M", "ranking of five", "V, W, X, Y and Z have different weights. Who is the heaviest?", "V is heavier than W, and X is heavier than Y", "Z is lighter than Y, and W is heavier than X", 4, "Together: V > W > X > Y > Z.")
ds("M", "places in a race", "A, B, C and D ran a race without a tie. Who finished last?", "A finished before B, and C finished before B", "D finished after B, B finished after C, and C finished after A", 2, "II gives the full order A, C, B, D. In I nothing is known about D.")
ds("M", "places in a race", "K, L, M, N and O ran a race without a tie. In which place did M finish?", "Exactly two runners finished before M", "Exactly two runners finished after M", 3, "Two of the five before M, or two after M: both mean place 3.")
ds("M", "row of five", "A, B, C, D and E sit in a row facing north. Who sits in the middle?", "A and B sit at the two ends", "C sits next to A, and D sits next to B", 4, "With A and B at the ends, C and D take the seats beside them; E is in the middle.")
ds("M", "row of five", "P, Q, R, S and T sit in a row facing north. Who sits at the right end?", "P sits at the left end", "Q sits next to T", 5, "Four people are still possible for the right end.")
ds("M", "round table of six", "A, B, C, D, E and F sit round a table facing the centre. Who sits opposite A?", "B sits just to the right of A, and C sits second to the right of B", "D sits next to E", 1, "C is three seats from A in a ring of six, so C is opposite A.")
ds("M", "round table of six", "J, K, L, M, N and O sit round a table facing the centre. Who sits opposite L?", "J sits just to the left of L, and K sits just to the right of L", "M sits opposite J, and N sits opposite K", 2, "II uses up two opposite pairs; L and O form the third pair.")
ds("M", "floors of a house", "A, B, C and D live on the four floors of a house, one on each floor. Who lives on the top floor?", "B lives just above C, and C lives above A", "D lives below A", 4, "I leaves two places for D, the top or lower down. Together the order from the top is B, C, A, D.")
ds("M", "floors of a house", "P, Q, R, S and T live on the five floors of a house, one on each floor. Floor 1 is the lowest. On which floor does P live?", "Exactly two people live above P", "Q lives just below P, and Q lives on floor 2", 3, "Two floors above P means floor 3; one floor above floor 2 is also floor 3.")
ds("M", "days of the week", "Tests of English, Hindi, Maths, Science and Art are held from Monday to Friday, one a day. On which day is Maths?", "Maths is just after Hindi, and Hindi is on Tuesday", "Art is on Monday, and Science is on Friday", 1, "The day after Tuesday is Wednesday.")
ds("M", "days of the week", "Classes of Music, Dance, Drama, Yoga and Chess are held from Monday to Friday, one a day. On which day is Dance?", "Dance is after Yoga", "Exactly three classes are held before Dance", 2, "Three classes before Dance: it is the fourth day.")
ds("M", "code with two sentences", W.format("rain"), "'rain falls now' is written as 'ka mi su'", "'heavy rain today' is written as 'mi te ro'", 4, "'rain' is the only common word and 'mi' the only common code word.")
ds("M", "code with two sentences", W.format("book"), "'new book here' is written as 'lo fa ne'", "'new pen there' is written as 'ne gi do'", 5, "'new' is 'ne'; 'book' and 'here' share 'lo' and 'fa'.")
ds("M", "code with short sentences", W.format("sun"), "'red sun' is written as 'pe ko', and 'red moon' is written as 'ko da'", "'sun or moon' is written as 'da pe vu'", 1, "In I, 'red' is the common word and 'ko' the common code word, so 'sun' is 'pe'.")
ds("M", "code with short sentences", W.format("milk"), "'hot milk' is written as 'ru ba', and 'hot tea' is written as 'ba wo'", "'cold milk' is written as 'si ru', and 'cold tea' is written as 'si wo'", 3, "In I 'hot' is 'ba', in II 'cold' is 'si'; each time 'ru' is left.")
ds("M", "relation over a third person", "How is P related to Q?", "P is the brother of R, and R is the mother of Q", "Q is the son of R, and P is a man", 1, "The brother of the mother is the uncle. II does not connect P with the others.")
ds("M", "relation over a third person", "How is X related to Y?", "Z is the father of X, and Z is the brother of Y", "Y is a man", 5, "X is a child of the brother of Y; whether X is a man or a woman stays open.")
ds("M", "man or woman", "Is K a woman?", "K is the wife of M", "K is the mother of N", 3, "'Wife' and 'mother' are both said of a woman.")
ds("M", "man or woman", "Is T a man?", "S is the sister of T", "T is the husband of U", 2, "Having a sister says nothing about T; a husband is a man.")
ds("M", "distance of two places", "What is the straight distance between A and C?", "B is 3 km north of A", "C is 4 km east of B", 4, "Right angle at B with sides 3 and 4, so AC = 5 km.")
ds("M", "distance of two places", "What is the straight distance between P and R?", "Q is 6 km east of P, and R is 8 km north of Q", "R is straight north of Q, and P is 6 km west of Q", 1, "I gives a right angle at Q with sides 6 and 8, so PR = 10 km. II does not give QR.")
ds("M", "facing direction", "Which direction does Ravi face now?", "At the start Ravi faced north", "Since then Ravi has turned right once and left twice", 4, "All turns together are one left turn; from north this is west.")
ds("M", "facing direction", "Which direction does Sana face now?", "In the early morning the shadow of Sana falls straight in front", "After one more turn to the right Sana will face north", 3, "The morning sun is in the east, so a shadow falls to the west. One left turn back from north is also west.")
ds("M", "size of a row", "How many children stand in the row of Asha and Bina?", "Asha is 8th from the left end, and Asha is 15th from the right end", "Bina is 10th from the left end", 1, "One child counted from both ends: 8 + 15 − 1 = 22.")
ds("M", "size of a row", "How many children stand in the row of Kiran and Lata?", "Kiran is 9th from the left end, and Lata is 12th from the right end", "3 children stand between Kiran and Lata", 5, "Kiran may be left of Lata (9 + 3 + 12 = 24) or right of Lata (9 + 12 − 3 − 2 = 16).")
ds("M", "children between two", "In a row of 30 children, how many stand between Dev and Esha?", "Dev stands to the left of Esha, and Esha is 21st from the left end", "Dev is 7th from the left end, and Esha is 10th from the right end", 2, "Esha is 30 − 10 + 1 = 21st from the left, so 21 − 7 − 1 = 13 are between them.")
ds("M", "children between two", "In a row of 40 children, how many stand between Farhan and Gita?", "Farhan is 12th from the left end", "Gita is 12th from the right end", 4, "12 + 12 = 24 places are used, so 40 − 24 = 16 are between them.")
ds("M", "weekday of a date", "On which weekday was 15 August of a certain year?", "1 August of that year was a Tuesday", "The year was a leap year", 1, "The 15th is 14 days after the 1st, so it has the same weekday.")
ds("M", "weekday of a date", "On which weekday was 1 March of a certain year?", "1 January of that year was a Monday", "The year was not a leap year", 4, "The number of days in February matters: 31 + 28 = 59 days, 3 days over full weeks, so Thursday.")
ds("M", "weekday over the end of a month", "On which weekday was 26 January of a certain year?", "5 January of that year was a Friday", "1 February of that year was a Thursday", 3, "I: 21 days later. II: 6 days earlier.")
ds("M", "weekday over the end of a month", "On which weekday was 10 April of a certain year?", "10 January of that year was a Sunday", "1 February of that year was a Monday", 5, "II follows from I, so it adds nothing, and the length of February stays unknown.")
ds("M", "date from two memories", "On which date in May is the birthday of Neha?", "It is after the 10th, and it is before the 15th", "It is after the 13th, and it is before the 18th", 4, "I: 11 to 14. II: 14 to 17. Only the 14th is in both.")
ds("M", "date from two memories", "On which date in June does the camp start?", "It is a multiple of 9, and it is after the 20th", "It is an odd date", 1, "June has 30 days, so 27 is the only multiple of 9 after the 20th.")
ds("M", "classes of things", "Is at least one pen a pencil?", "All pens are books, and all pencils are books", "Some books are pens", 5, "Pens and pencils may meet inside the books or stay apart.")
ds("M", "classes of things", "Is at least one cup a plate?", "Some cups are bowls, and all bowls are plates", "All plates are cups", 3, "I: the cups that are bowls are also plates. II: every plate is a cup.")
ds("M", "signs between letters", "Is P greater than S?", "P > Q, and Q ≥ S", "S < R, and P > R", 3, "I: P > Q ≥ S. II: P > R > S.")
ds("M", "signs between letters", "Is K greater than N?", "K ≥ L, and L > M", "M < N", 5, "K and N are both greater than M, but nothing compares them.")
ds("M", "four persons, four roles", "A, B, C and D are a doctor, a teacher, a pilot and a singer, one each. Who is the singer?", "A is not the singer, and B is not the singer", "C is the pilot or the singer, D is the pilot or the singer, and D is not the singer", 2, "II: D is the pilot, so C is the singer. I leaves C and D.")
ds("M", "four persons, four roles", "E, F, G and H play cricket, hockey, chess and tennis, one each. Who plays chess?", "E plays cricket or hockey, and F plays cricket or hockey", "E does not play hockey", 5, "E and F take cricket and hockey; chess and tennis stay open between G and H.")
# difficult
ds("D", "choosing a team", "A team of three is chosen from A, B, C, D and E. Is B in the team?", "If A is in the team then B is in the team", "C is not in the team, and D is not in the team", 2, "Without C and D only A, B and E are left for three places. In I a team such as C, D, E stays possible.")
ds("D", "choosing a team", "A team of three is chosen from P, Q, R, S and T. Is T in the team?", "P and Q are not both in the team", "If R is in the team then S is in the team", 5, "Q, S, T and P, R, S both obey all conditions.")
ds("D", "who tells the truth", "Exactly one of A, B and C took the key. "+L3, "A says that B took it, and A lies", "A says that B took it, B says that A took it, C says that B did not take it, and exactly two of them tell the truth", 2, "Test each person in II: if A took it, B and C are right (two); if B, only A; if C, only C.")
ds("D", "who tells the truth", "Exactly one of P, Q and R took the ring. "+L3, "P says that P did not take it, P tells the truth, Q says that R took it, and Q lies", "P says that Q took it, R says that Q took it, Q says that Q did not take it, and exactly two of them tell the truth", 3, "I removes P and R. In II two are right only if Q took it.")
ds("D", "family of four or five", "How is A related to B?", "B is the daughter of C, C is the brother of A, and A is the husband of D", "A is the son of E, E is the mother of C, and C is the father of B", 3, "Both times A is a man and C, a parent of B, is the brother of A: uncle.")
ds("D", "family of four or five", "Is R the mother of S?", "T is the father of S, and R is a woman", "S is the sister of U, U is the son of R, and R is the wife of T", 2, "II: S and U have the same parents, and R is the mother of U. In I, R need not be the wife of T.")
ds("D", "round table with a gap", "A, B, C, D, E and F sit round a table facing the centre. Who sits just to the left of A?", "B sits opposite A, and C sits just to the right of B", "E sits second to the left of B", 5, "B, C and E get fixed seats; D and F can still be exchanged, and one of them is at the left of A.")
ds("D", "round table with a gap", "P, Q, R, S, T and U sit round a table facing the centre. Who sits opposite P?", "S sits opposite U", "S sits second to the right of P, T sits second to the left of P, and Q sits next to S, and Q sits next to T", 2, "S and T sit two places from P on both sides; the only seat next to both of them is the one opposite P.")
ds("D", "stack or order of six", "Boxes A, B, C, D, E and F are stacked one on another. How many boxes lie above C?", "A and F lie above C, B lies below C, and D and E lie below C", "B lies just below C, D is at the bottom, and exactly one box lies between B and D", 3, "II from the bottom: D, one box, B, C; so C is fourth from the bottom and two boxes are above it.")
ds("D", "stack or order of six", "A, B, C, D, E and F ran a race without a tie. Who finished third?", "A finished just before B, and C finished just before D", "E finished first, and F finished last", 5, "E, A, B, C, D, F and E, C, D, A, B, F both fit.")
