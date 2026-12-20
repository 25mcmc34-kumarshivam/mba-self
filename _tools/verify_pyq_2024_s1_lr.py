"""Re-solve the 75 Logical Reasoning PYQs (2024 Slot 1) with code and compare with the official key.
method 'code'  = rule, search or enumeration;  'facts' = word meaning entered by hand, then decided by code."""
import json, os, re, datetime, sys
from itertools import permutations, product
from pyq_2024_s1_lr import Q, KEY
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "MBA CET 2024 Slot 1 Logical Reasoning (1)", "_work")
os.makedirs(OUT, exist_ok=True)
O = {q["n"]: q["opts"] for q in Q}; A = {}; M = {}
def put(n, val, method="code"):
    """val = option text, or a list of every option the solver accepts"""
    vals = val if isinstance(val, list) else [val]
    hit = [i for i, o in enumerate(O[n]) if any(str(v).lower() == re.sub(r"\^\{\w+\}|%| meters| kms", "", o).lower() or str(v).lower() == o.lower() for v in vals)]
    A[n] = "".join("ABCDE"[i] for i in hit); M[n] = method
L = lambda c: ord(c.upper()) - 64
ch = lambda k: chr((k-1) % 26 + 65)

# series
put(1, [v for v in range(200) if len({b-a for a, b in zip([13,24,35,46,57], [24,35,46,57,68])}) == 1 and [32,43,v,65,76] == [32+11*i for i in range(5)]])
put(28, [v for v in range(2, 2000) if [11, v, 1001, 10001] == [10**k+1 for k in (1,2,3,4)]])
t = ["ejo", "tyd", "ins", "xch"]; st = {(L(b[i])-L(a[i])) % 26 for a, b in zip(t, t[1:]) for i in range(3)}; assert len(st) == 1
put(42, "".join(ch(L(c)+st.copy().pop()) for c in t[-1]).lower())
def fill(p, o): it = iter(o); return "".join(next(it) if c == "_" else c for c in p.replace(" ", ""))
put(16, [o for o in O[16] if (lambda s: any(len(s) % k == 0 and s == s[:k]*(len(s)//k) for k in range(2, 7)))(fill("c_bbb__abbbb_abbb_", o))])
def blocks(s):
    b = [s[i:i+4] for i in range(0, len(s), 4)]
    full = [x for x in b if len(x) == 4]; dbl = [x[0] for x in full] + [b[-1][0]]       # the doubled letter goes c, b, a, c, b ...
    return all(x[0] == x[1] and len(set(x)) == 3 for x in full) and all(dbl[i] == dbl[i-3] for i in range(3, len(dbl)))
put(44, [o for o in O[44] if blocks(fill("ccbab_caa_bccc_a_", o))])
# coding
mp = {}
for a, b in (("GOLD", "HOME"), ("COME", "DONE"), ("CORD", "DOSE")):
    for x, y in zip(a, b): assert mp.setdefault(x, y) == y and y == (x if x in "AEIOU" else ch(L(x)+1))
put(2, "".join(x if x in "AEIOU" else ch(L(x)+1) for x in "SONS"))
d = {}
for a, b in (("DELHI", "73541"), ("CALCUTTA", "82589662")):
    for x, y in zip(a, b): assert d.setdefault(x, y) == y
put(19, "".join(d[c] for c in "CALICUT"))
put(35, {"sand": "air", "air": "plateau", "plateau": "well", "well": "island", "island": "sky"}["well"])
put(40, {"rain": "water", "water": "road", "road": "cloud", "cloud": "sky", "sky": "sea", "sea": "path"}["sky"])
sw = lambda s: "".join(s[i+1]+s[i] for i in range(0, len(s), 2)); assert sw("BLEACH") == "LBAEHC"
put(53, [o for o in O[53] if sw(o) == "NBOLZKMH"])
# analogy
put(5, [v for v in range(200) if v == 2*36-6]); assert 2*18-6 == 30
put(9, [(r-1)**3 for r in range(2, 9) if r*r == 16]); assert (3-1)**3 == 8
opp = lambda s: "".join(ch(27-L(c)) for c in s); assert opp("DWH") == "WDS"; put(24, opp("FUL"))
put(7, "Poetry", "facts"); put(8, "Plankton", "facts")
# odd one out
def odd(items, f):
    v = [f(x) for x in items]; r = [x for x, y in zip(items, v) if v.count(y) == 1]; assert len(set(v)) == 2 and len(r) == 1, v; return r[0]
steps = lambda s: tuple(L(b)-L(a) for a, b in zip(s, s[1:]))
put(23, odd(O[23], steps)); put(29, odd(O[29], steps))
sq = {i*i for i in range(60)}; put(48, odd(O[48], lambda s: int(s)+1 in sq or int(s)-1 in sq))
put(45, odd(O[45], lambda w: w in {"Mew", "Howl", "Bark", "Grunt"}), "facts"); put(55, odd(O[55], lambda w: w in {"Calf", "Cub", "Piglet", "Duckling"}), "facts")
# dictionary
for n, k in ((12, 1), (17, 4), (32, 2), (43, 2), (47, 2)): put(n, sorted(O[n], key=str.lower)[k])
# directions (x east, y north)
def walk(face, *mv):
    x = y = 0; dr = [(0,1),(1,0),(0,-1),(-1,0)]; f = "NESW".index(face)
    for turn, dist in mv: f = (f + {"": 0, "L": -1, "R": 1}[turn]) % 4; x += dr[f][0]*dist; y += dr[f][1]*dist
    return x, y, "NESW"[f]
def say(x, y):
    assert x == 0 or y == 0
    return f"{abs(x+y)} meters " + (("East" if x > 0 else "West") if x else ("North" if y > 0 else "South"))
put(4, say(*walk("S", ("", 20), ("L", 30), ("L", 20), ("L", 40))[:2])); put(21, say(*walk("S", ("", 25), ("L", 20), ("L", 25), ("R", 15))[:2]))
x, y, f = walk("W", ("", 15), ("L", 20)); assert f == "S"; x += 25; put(20, f"{int(((x)**2+(y+20)**2)**.5)} kms")      # East, then left = North
put(46, {"N": "North", "E": "East", "S": "South", "W": "West"}[walk("N", ("", 1), ("R", 1), ("L", 1), ("L", 1))[2]])
put(57, {0: "North", 90: "East", 180: "South", 270: "West", 315: "North-west"}[(315+90-135) % 360])
# order and ranking, number sequences
put(11, [n for n in range(17, 60) if (n-10+1)-6-1 == 8]); put(26, f"{42-(26-8)+1}")
s = [int(c) for c in "824517284842282698454832843183"]; put(14, sum(s[i] == 8 and s[i] % s[i-1] == 0 and s[i] % s[i+1] == 0 for i in range(1, len(s)-1)))
s = [int(c) for c in "123456789246897531987654321"]; put(41, s[len(s)//2-3])
put(49, (datetime.date(2001, 1, 3)).strftime("%A")); assert datetime.date(2000, 12, 3).strftime("%A") == "Sunday"
put(34, [v for v in range(1, 113) if v + 13*v == 112]); put(51, [n for n in range(2, 60, 2) if 4*n + 2*(n//2) == 70])
# characters
f = lambda t, l, r, b: t*r+l*b; assert f(5, 6, 15, 3) == 93 and f(18, 4, 1, 8) == 50; put(13, f(7, 9, 5, 6))
put(37, [v for v in range(30) if 5+3 == 8 and 8+4 == v and v+1 == 13])
assert 2*84/12 == 14 and 2*81/9 == 18; put(38, int(2*88/11))
R = [[5,9,8,7],[8,6,9,10],[7,13,0,19],[5,7,8,9]]; assert all(R[0][c]+R[1][c]+R[2][c] == 4*R[3][c] for c in (0, 1, 3)); put(50, 4*R[3][2]-R[0][2]-R[1][2])
g = lambda a, b: abs(a-b); assert g(915, 364) == 551 and g(543, 789) == 246; put(54, g(863, 241))
# syllogisms: every possible world (each region of the Venn diagram empty or not); all named groups are non-empty
def syl(k, st, c1, c2):
    regs = [r for r in product((0, 1), repeat=k) if any(r)]; a1 = a2 = e = True; n = 0
    for w in range(1, 1 << len(regs)):
        W = [regs[i] for i in range(len(regs)) if w >> i & 1]
        if not all(any(r[j] for r in W) for j in range(k)) or not all(x(W) for x in st): continue
        n += 1; p, q_ = c1(W), c2(W); a1 &= p; a2 &= q_; e &= p or q_
    assert n; return "5" if a1 and a2 else "1" if a1 else "2" if a2 else "3" if e else "4"
def al(*a): *s_, t_ = a; return lambda W: all(r[t_] for r in W if all(r[i] for i in s_))
def no(*a): return lambda W: not any(all(r[i] for i in a) for r in W)
def so(*a): return lambda W: any(all(r[i] for i in a) for r in W)
put(10, syl(3, [so(0, 1), al(1, 2)], al(2, 1), so(0, 2)))          # men, educated, small families
put(25, syl(3, [al(0, 1), no(1, 2)], no(0, 2), no(2, 1)))          # windows, doors, walls
put(27, syl(3, [no(0, 1), al(0, 2)], no(1, 2), no(2, 1)))          # gentlemen, poor, rich
put(33, syl(4, [so(0, 1), al(0, 1, 2), no(2, 3)], no(1, 3), no(0, 3)))   # young, scientists, open-minded, superstitious
put(39, syl(3, [no(0, 1), al(1, 2)], no(2, 0), so(2, 0)))          # magazines, caps, cameras
# Venn choice: relation of each pair ('in' first inside second, 'has' the reverse, 'sep', 'cut') -> diagram
DIA = {("in", "in", "in"): "(a)", ("in", "in", "sep"): "(b)", ("cut", "in", "in"): "(c)", ("cut", "cut", "sep"): "(d)", ("in", "sep", "sep"): "(e)"}
def venn(*rel): return DIA[tuple(sorted("in" if r == "has" else r for r in rel))]
put(3, venn("has", "has", "sep"), "facts"); put(22, venn("has", "has", "cut"), "facts"); put(31, venn("sep", "in", "sep"), "facts")
put(36, venn("sep", "in", "in"), "facts"); put(52, venn("sep", "in", "in"), "facts")
# blood relations: small family trees, then the relation is computed
class Fam:
    def __init__(s, sex, par, wed): s.sex, s.par, s.wed = sex, par, {**wed, **{b: a for a, b in wed.items()}}
    def kids(s, p): return {c for c, ps in s.par.items() if p in ps}
    def rel(s, a, b):
        """a is b's ..."""
        m = s.sex[a] == "m"; P_ = lambda x: set(s.par.get(x, ())); sib = lambda x: {z for p in P_(x) for z in s.kids(p)} - {x}
        if s.wed.get(a) == b: return "Husband" if m else "Wife"
        if a in P_(b): return "Father" if m else "Mother"
        if b in P_(a): return "Son" if m else "Daughter"
        if a in sib(b): return "Brother" if m else "Sister"
        if b in {g for p in P_(a) for g in P_(p)}: return "Grandson" if m else "Granddaughter"
        if a in {g for p in P_(b) for g in P_(p)}: return "Grandfather" if m else "Grandmother"
        if s.wed.get(b) and a in P_(s.wed[b]): return "Father-in-law" if m else "Mother-in-law"
        if any(b in sib(p) or any(b in {c for u in sib(q_) for c in s.kids(u)} for q_ in P_(p)) for p in P_(a)): return "Nephew" if m else "Niece"
        return "?"
put(6, Fam(dict(Y="m", s="m", g="m", X="m"), dict(s=["Y"], g=["s"], X=["s"]), {}).rel("X", "Y"))
put(15, Fam(dict(mo="f", Arun="m", son="m", girl="f"), dict(Arun=["mo"], son=["Arun"]), dict(son="girl")).rel("Arun", "girl"))
put(18, Fam(dict(gf="m", fa="m", un="m", cz="m", girl="f", man="m"), dict(fa=["gf"], un=["gf"], man=["fa"], cz=["un"], girl=["cz"]), {}).rel("girl", "man"))
put(30, Fam(dict(gm="f", fa="m", lady="f", br="m", girl="f"), dict(fa=["gm"], br=["fa", "lady"], girl=["fa", "lady"]), dict(fa="lady")).rel("lady", "girl"))
put(56, Fam(dict(fa="m", woman="f", man="m"), dict(woman=["fa"]), dict(woman="man")).rel("man", "woman"))
# set 58-62
W = [p for p in permutations("MNPQRS") if p.index("M") < min(p.index("N"), p.index("R")) and p.index("N") < p.index("Q") and p[2] == "P"]
bf = lambda p, a, b: p.index(a) < p.index(b)
put(58, [o for o in O[58] if not any(p[3] == o for p in W)])
put(59, [o for o in O[59] if all(bf(p, o.split()[2], o.strip(".").split()[4]) for p in W)])
w = [p for p in W if p.index("Q")+1 == p.index("R") and p.index("Q")-1 == p.index("S")]; put(60, [["first", "second", "third", "fourth", "fifth", "sixth"][i] for i in {p.index("Q") for p in w}])
put(61, [o for o in O[61] if tuple(o.split(",")) in W]); put(62, list({p[1] for p in W if p[0] == "S"}))
# set 63-67: every sex and job assignment
sol = []
for doc in "PQRSU":
    if doc in "RU" or doc in "PQ": continue                    # mother of R and U; P and Q are the other couple
    for sx in product("mf", repeat=6):
        s = dict(zip("PQRSTU", sx))
        if s[doc] != "f" or s["T"] != "m" or s["P"] == s["Q"]: continue
        for jobs in permutations(("housewife", "student", "engineer")):
            j = {"T": "teacher", "Q": "lawyer", doc: "doctor", **dict(zip("PRU", jobs))}
            ladies = [x for x in ("P", "Q", "T", doc) if s[x] == "f"]
            if sum(j[x] == "housewife" for x in ladies) != 1 or s[next(x for x in j if j[x] == "engineer")] != "m": continue
            for child in ("T", doc):                           # P's child links the couples
                sons = [child] if s[child] == "m" else []
                if len(sons) != 1 or sum(s[x] == "m" for x in "RU") != 1: continue
                other = doc if child == "T" else "T"
                sol.append((Fam(s, {child: ["P", "Q"], "R": ["T", doc], "U": ["T", doc]}, {"P": "Q", "T": doc}), s, j, doc))
assert sol
one = lambda v: (lambda z: z.pop() if len(z) == 1 else " or ".join(sorted(z)))(set(v))
put(63, one(F.rel("P", "R") for F, *_ in sol)); put(64, one(F.rel("R", "U") for F, *_ in sol)); put(65, one(x[3] for x in sol))
put(66, "She is a " + one(next(j[x] for x in "RU" if s[x] == "f") for _, s, j, _d in sol)); put(67, one(next(x for x in j if j[x] == "housewife") for _, s, j, _d in sol))
# set 68-72: rows facing each other, or both facing the same way
sol = []
for p in permutations("ABCDEF"):
    at = {c: (i//3, i % 3) for i, c in enumerate(p)}
    for face in ((1, -1), (-1, 1), (1, 1), (-1, -1)):         # +1: left hand is the lower seat number
        lf = lambda a, b, k: at[a][0] == at[b][0] and at[b][1]-at[a][1] == k*face[at[b][0]]
        nb = lambda a, b: at[a][0] == at[b][0] and abs(at[a][1]-at[b][1]) == 1
        dg = lambda a, b: at[a][0] != at[b][0] and {at[a][1], at[b][1]} == {0, 2}
        if at["E"][1] == 1 and lf("D", "F", 2) and nb("C", "E") and dg("C", "D") and nb("B", "F"): sol.append((p, at, nb, dg))
def allw(f): return all(f(*[None][:0], at=at, nb=(lambda a, b, at=at: at[a][0] == at[b][0] and abs(at[a][1]-at[b][1]) == 1),
                          dg=(lambda a, b, at=at: at[a][0] != at[b][0] and {at[a][1], at[b][1]} == {0, 2})) for _, at, _n, _g in sol)
assert sol
put(68, [o for o in O[68] if allw(lambda at, nb, dg: len({at[c][0] for c in o}) == 1)])
put(69, [o for o in O[69] if allw(lambda at, nb, dg: dg(o[0], o[-1]))])
put(70, [o for o in "ABCE" if allw(lambda at, nb, dg: nb(o, "D") and nb(o, "F"))])
put(71, [o for o in O[71] if allw(lambda at, nb, dg: {c for c in "ABCF" if nb(c, "E")} == set(re.findall(r"\b[A-F]\b", o)))])
put(72, [o for o in O[72] if allw(lambda at, nb, dg: at[o[0]][0] == at[o[-1]][0])])
# set 73-75
v = dict(P=42, C=47, M=50, PC=12, PM=15, CM=13, PCM=11); pc = lambda z: f"{100*z/500:g}"
put(73, pc(sum(v.values()))); put(74, pc(sum(x for k, x in v.items() if len(k) == 2))); put(75, pc(sum(x for k, x in v.items() if "M" in k)))

rows = [dict(n=n, ok=A.get(n) == KEY[n-1], mine=A.get(n), key=KEY[n-1], method=M.get(n)) for n in range(1, 76)]
json.dump(rows, open(os.path.join(OUT, "pyq_verify.json"), "w"), indent=0)
print(sum(r["ok"] for r in rows), "of 75 match;", sum(r["method"] == "facts" for r in rows), "need word knowledge"); print([r for r in rows if not r["ok"]])
# do the explanation pages (49-56) fit this key?
import pymupdf
t = "".join(p.get_text() for p in list(pymupdf.open(os.path.join(OUT, "..", "..", "MBA CET 2024 Slot 1 Logical Reasoning (1).pdf")))[48:])
e = dict((int(a), b) for a, b in re.findall(r"Q\.(\d+)\s*\nAnswer: Option ([A-E])", t)); print("explanation letters equal to the key:", sum(KEY[n-1] == b for n, b in e.items()), "of", len(e))
