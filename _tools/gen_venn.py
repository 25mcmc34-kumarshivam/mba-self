"""Logical Venn-Diagram: choose the diagram, read regions, numbers in two and three sets."""
import os, re
from itertools import permutations
from lrkit import Kit, clean
import vdraw as V
from vdraw import C, R, T
NAME = "Logical Venn-Diagram"; SHORT = "venn"; KIT = K = Kit(21); add = K.add
EASY_TEXT = "Ask for each pair: inside, separate or overlapping?"
PATTERN = ("2024 Slot 1 LR: 'choose the diagram for three classes' (5 of the 8 PYQs) with diagram letters printed out of order, and a three-circle figure with numbers and percentages (3 PYQs). "
           "Regions of mixed shapes and word problems on two and three sets come from the syllabus.")
SOLVER = ("Word problems are solved from the printed text. For 'choose the diagram' the regions of every drawn diagram are found by testing points of the stored drawing and compared with example members of the three classes (entered by hand). "
          "For the number figures the solver uses the stored region values that are printed in the figure")
# ---------------- choose the diagram
DIA = {"one inside the other, three levels": [C(0, 0, 1), C(0, 0, .65), C(0, 0, .3)], "two separate circles inside a big one": [C(0, 0, 1), C(-.45, 0, .35), C(.45, 0, .35)], "two overlapping circles inside a big one": [C(0, 0, 1), C(-.25, 0, .45), C(.25, 0, .45)],
       "one circle cut by two circles that do not meet": [C(0, 0, .6), C(-.8, 0, .42), C(.8, 0, .42)], "one circle inside another, and a third one apart": [C(-.45, 0, .6), C(-.45, 0, .3), C(.7, 0, .4)], "three circles apart from each other": [C(-.6, -.35, .42), C(.6, -.35, .42), C(0, .65, .42)],
       "three circles that all overlap each other": [C(-.35, -.25, .6), C(.35, -.25, .6), C(0, .35, .6)], "a circle inside another, and a third one cutting both": [C(-.3, 0, .72), C(-.1, 0, .36), C(.55, 0, .6)],
       "a circle inside another, and a third one cutting only the bigger one": [C(-.2, 0, .75), C(-.5, 0, .33), C(.65, 0, .42)], "two overlapping circles, and a third one apart": [C(-.65, 0, .45), C(-.15, 0, .45), C(.75, 0, .35)], "two overlapping circles with a small one in the common part": [C(-.35, 0, .7), C(.35, 0, .7), C(0, 0, .2)]}
DN = list(DIA); PATN = {d: V.patterns(s) for d, s in DIA.items()}
def fits(mem, sh):
    """do the example members fill exactly the regions of the drawing (for some order of the classes)?"""
    pats = V.patterns(sh); return any({frozenset(p[i] for i in m) for m in mem} == pats for p in permutations(range(3)))
def cls(d, names, mem, why, theme):
    mem = [frozenset(m) for m in mem]; right = [x for x in DN if fits(mem, DIA[x])]; assert len(right) == 1, (names, right)
    others = [x for x in DN if x != right[0]]; K.rng.shuffle(others); st = [right[0]]+others[:4]; K.rng.shuffle(st); L = dict(zip("abcde", st)); key = next(l for l in L if L[l] == right[0])
    nm = names.split(", ")
    def bad(x):
        p = PATN[x]; n3 = any(len(q) == 3 for q in p); m3 = any(len(m) == 3 for m in mem)
        return f"shows {x}" + ("; but something belongs to all three classes" if m3 and not n3 else "; but nothing belongs to all three classes" if n3 and not m3 else "; that does not match the pairs")
    add(d, "diagram: "+theme, f"Choose the Venn diagram which best illustrates the three given classes: <b>{names}</b>.", f"({key})", [(f"({l})", bad(L[l])) for l in L if l != key], f"{why} Diagram: {right[0]}.", "diagram letters",
        data=dict(classes=names, members=[sorted(m) for m in mem], strip=[DIA[x] for x in st]), img="?", width=120)
def c(d, names, mem, why, theme): cls(d, names, [[int(x) for x in m] for m in mem.split()], why, theme)
c("E", "Sparrows, Birds, Animals", "012 12 2", "All sparrows are birds and all birds are animals.", "birds")
c("E", "Carrots, Potatoes, Vegetables", "02 12 2", "Carrots and potatoes are two different kinds of vegetables.", "vegetables")
c("E", "Squares, Quadrilaterals, Polygons", "012 12 2", "A square is a quadrilateral, and a quadrilateral is a polygon.", "shapes")
c("E", "Buses, Mangoes, Shirts", "0 1 2", "No two of these classes have a common member.", "things")
c("E", "Gold, Silver, Metals", "02 12 2", "Gold and silver are two different metals.", "metals")
c("E", "Lions, Mammals, Parrots", "01 1 2", "Lions are mammals; parrots are birds, so they stay outside.", "lions")
c("M", "Mothers, Women, Doctors", "01 1 012 12 2", "All mothers are women. Doctors can be mothers, other women or men.", "family and job")
c("M", "Multiples of 4, Multiples of 2, Multiples of 3", "01 1 012 12 2", "4 is in both 'multiples of 4' and 'multiples of 2'; 2 only in the second; 12 in all three; 6 in the last two; 3 only in the last.", "multiples 1")
c("M", "Teachers, Singers, Women", "0 1 2 01 02 12 012", "Each pair can have common members, and a woman can be both a teacher and a singer.", "jobs")
c("M", "Boys, Students, Girls", "0 01 1 12 2", "Some boys and some girls are students; Other boys, girls and students (grown-ups) are outside. No boy is a girl.", "students")
c("M", "Lakes, Blue things, Ties", "0 01 1 12 2", "Some lakes and some ties are blue. No lake is a tie.", "colours")
c("M", "Rectangles, Rhombuses, Quadrilaterals", "02 12 012 2", "Both are quadrilaterals, and a square is both a rectangle and a rhombus.", "rectangles")
c("M", "Vegetarians, Swimmers, Human beings", "02 12 012 2", "Both groups are human beings, and some vegetarians can swim.", "people")
c("M", "Multiples of 20, Multiples of 2, Multiples of 5", "012 12 1 2", "A multiple of 20 is a multiple of 2 and of 5. 10 is in the last two classes but not in the first.", "multiples 2")
c("M", "Women who are pilots and mothers, Women, Pilots", "012 12 1 2", "The first class lies in the common part of women and pilots, but does not fill it.", "pilots")
c("M", "Men, Pilots, Triangles", "0 01 1 2", "Some men are pilots; a triangle is neither.", "men")
c("M", "Writers, Husbands, Tables", "0 01 1 2", "Some husbands are writers; tables are things.", "writers")
c("M", "Women, Wives, Unmarried persons", "0 01 02 2", "All wives are women. Some women are unmarried, but no wife is.", "wives")
c("M", "Even numbers, Multiples of 4, Prime numbers", "0 01 02 2", "Multiples of 4 are even. The only even prime is 2, and it is not a multiple of 4.", "even")
c("M", "Residents of Pune, Residents of Maharashtra, Residents of India", "012 12 2", "Pune is in Maharashtra and Maharashtra is in India.", "places")
@K.rule(r"^Choose the Venn diagram which best illustrates the three given classes: (.+)\.")
def _(m, o, d, data): assert m[1] == data["classes"]; return [f"({l})" for l, sh in zip("abcde", data["strip"]) if fits([frozenset(x) for x in data["members"]], [tuple(tuple(p) if isinstance(p, list) else p for p in s) for s in sh])]
# ---------------- regions of mixed shapes
SH1 = [T((-1.35, -.42), (1.15, -.42), (-.1, 1.35)), C(-.5, -.3, .8), R(-.3, -1.25, 1.35, .3)]; N1 = ["women", "lawyers", "doctors"]
P1 = [frozenset(p) for p in ([0], [1], [2], [0, 1], [0, 2], [1, 2], [0, 1, 2])]; assert set(P1) == V.patterns(SH1), V.patterns(SH1)
num = dict(zip(P1, [5, 1, 7, 3, 6, 2, 4]))
K.fset("R", "In the figure the triangle stands for women, the circle for lawyers and the square-cornered box for doctors. Each region has a number. Study the figure and answer the questions.", chart="regions.png", width=78)
def want(t, names):
    """'women who are lawyers but not doctors' -> regions"""
    m = re.fullmatch(r"(\w+) who are neither (\w+) nor (\w+)", t)
    if m: inn, out = [m[1]], [m[2], m[3]]
    else:
        m = re.fullmatch(r"(\w+) who are (\w+) but not (\w+)", t)
        if m: inn, out = [m[1], m[2]], [m[3]]
        else: m = re.fullmatch(r"(\w+) who are both (\w+) and (\w+)", t); inn, out = list(m.groups()), []
    return frozenset(names.index(x) for x in inn)
def reg(t, note):
    w = want(t, N1); a = num[w]; nm = lambda p: " and ".join(N1[i] for i in sorted(p)) + ("" if len(p) == 3 else " only")
    add("M", "regions: "+t, f"Which number represents the {t}?", a, [(num[p], f"this region is for {nm(p)}") for p in sorted(P1, key=lambda p: len(p ^ w)) if p != w], note, set="R", data=dict(num=[[sorted(p), v] for p, v in num.items()]))
reg("women who are lawyers but not doctors", "Inside the triangle and the circle, outside the box.")
reg("doctors who are neither women nor lawyers", "Inside the box only.")
reg("women who are both lawyers and doctors", "Inside all three shapes.")
reg("lawyers who are doctors but not women", "Inside the circle and the box, outside the triangle.")
reg("women who are neither lawyers nor doctors", "Inside the triangle only.")
@K.rule(r"^Which number represents the (.+)\?")
def _(m, o, d, data): w = want(m[1], N1); return [v for p, v in data["num"] if frozenset(p) == w]
# ---------------- numbers in three circles
SH3 = [C(0, .42, .8), C(-.5, -.42, .8), C(.5, -.42, .8)]
P3 = [frozenset(p) for p in ([0], [1], [2], [0, 1], [0, 2], [1, 2], [0, 1, 2])]
def ph(t, n):
    """phrase about three things -> test on a region"""
    t = t.strip(); I = lambda x: n.index(x)
    for rx, f in ((r"all three \w+", lambda m: lambda p: len(p) == 3), (r"exactly (one|two) \w+", lambda m: lambda p: len(p) == ("one", "two").index(m[1])+1), (r"at least two \w+", lambda m: lambda p: len(p) >= 2), (r"at least one \w+", lambda m: lambda p: len(p) >= 1), (r"none of the three \w+", lambda m: lambda p: not p),
                  (r"only (\w+)", lambda m: lambda p: p == {I(m[1])}), (r"(\w+) and (\w+) but not (\w+)", lambda m: lambda p: p == {I(m[1]), I(m[2])}), (r"(\w+) or (\w+) or both", lambda m: lambda p: bool(p & {I(m[1]), I(m[2])})), (r"(\w+) and (\w+)", lambda m: lambda p: p >= {I(m[1]), I(m[2])}), (r"(\w+) but not (\w+)", lambda m: lambda p: I(m[1]) in p and I(m[2]) not in p), (r"(\w+)", lambda m: lambda p: I(m[1]) in p)):
        m = re.fullmatch(rx, t)
        if m: return f(m)
    raise AssertionError(t)
def cnt(t, n, v, N): return sum(x for p, x in v.items() if ph(t, n)(p)) + ((N-sum(v.values())) if ph(t, n)(frozenset()) else 0)
def three(sid, names, verb, N, nums, title, d="M"):
    v = dict(zip(P3, nums)); K.fset(sid, title, d, chart=f"{sid}.png", width=82); return v, dict(names=names, N=N, v=[[sorted(p), x] for p, x in v.items()], sid=sid)
G = ["cricket", "hockey", "tennis"]
v2, d2 = three("G", G, "play", 250, [48, 36, 41, 17, 13, 19, 11], "The figure shows how many of the 250 students of a college play cricket, hockey and tennis. Study the figure and answer the questions.")
g = lambda t: cnt(t, G, v2, 250)
add("M", "three circles: at least two", "How many students play at least two games?", g("at least two games"), [(g("exactly two games"), "leaves out the students who play all three"), (g("all three games"), "counts all three only"), (g("exactly one game"), "counts those with one game"), (g("at least one game"), "counts everybody who plays")], "17 + 13 + 19 + 11 = 60.", set="G", data=d2)
add("M", "three circles: none", "How many students play none of the three games?", g("none of the three games"), [(250-g("exactly one game")-g("exactly two games"), "forgets to take away the 11 in the middle"), (250-g("exactly one game"), "takes away only the students with one game"), (g("at least one game"), "gives the students who play"), (250-48-36-41-11, "takes away the outer numbers and the middle only")], "All numbers in the circles add up to 185, and 250 − 185 = 65.", set="G", data=d2)
add("M", "three circles: two but not the third", "How many students play cricket and tennis but not hockey?", g("cricket and tennis but not hockey"), [(g("cricket and tennis"), "includes the 11 who also play hockey"), (g("cricket and hockey but not tennis"), "reads the part between cricket and hockey"), (g("hockey and tennis but not cricket"), "reads the part between hockey and tennis"), (g("only tennis"), "reads tennis alone")], "The part common to cricket and tennis, outside hockey: 13.", set="G", data=d2)
add("M", "three circles: one whole circle", "How many students play hockey?", g("hockey"), [(g("only hockey"), "counts hockey alone"), (36+17+19, "forgets the middle part"), (g("hockey")+11, "counts the middle part twice"), (g("cricket"), "adds the cricket circle")], "36 + 17 + 19 + 11 = 83.", set="G", data=d2)
add("M", "three circles: difference", "How many more students play only cricket than only hockey?", 48-36, [(48-41, "compares cricket with tennis"), (g("cricket")-g("hockey"), "compares the whole circles"), (41-36, "compares tennis with hockey"), (48+36, "adds instead of subtracting")], "48 − 36 = 12.", set="G", data=d2)
def read(data): return {frozenset(p): x for p, x in data["v"]}
@K.rule(r"^How many more students play (.+) than (.+)\?")
def _(m, o, d, data): f = lambda t: cnt(t, data["names"], read(data), data["N"]); return f(m[1])-f(m[2])
@K.rule(r"^How many students play (.+)\?$")
def _(m, o, d, data): assert str(data["N"]) in d; return cnt(m[1], data["names"], read(data), data["N"])
F3 = ["Hindi", "Marathi", "English"]
v3, d3 = three("N", F3, "read", 400, [72, 58, 46, 34, 22, 26, 18], "The figure shows how many of the 400 families of a housing society read a Hindi, a Marathi and an English newspaper. Study the figure and answer the questions.", "D")
h = lambda t: cnt(t, F3, v3, 400); pc = lambda x: f"{100*x/400:g}%"
add("D", "three circles: percentage of a whole circle", "What percentage of the families read Marathi?", pc(h("Marathi")), [(pc(h("only Marathi")), "uses Marathi alone"), (pc(h("Marathi")-18), "forgets the middle part"), (pc(h("Marathi")+18), "counts the middle part twice"), (pc(h("Hindi")), "uses the Hindi circle")], "58 + 34 + 26 + 18 = 136, and 136 ÷ 400 = 34%.", "percentages", set="N", data=d3)
add("D", "three circles: percentage with none", "What percentage of the families read none of the three papers?", pc(h("none of the three papers")), [(pc(h("at least one paper")), "gives the families that read a paper"), (pc(h("none of the three papers")+18), "leaves the middle part out of the sum"), (pc(h("exactly one paper")), "gives the families with one paper"), (pc(h("exactly two papers")), "gives the families with two papers")], "The circles hold 276 families. 400 − 276 = 124, and 124 ÷ 400 = 31%.", "percentages", set="N", data=d3)
add("D", "three circles: ratio", "What is the ratio of the families that read exactly two papers to the families that read exactly one paper?", "41 : 88", [("88 : 41", "turns the ratio round"), ("25 : 44", "adds the middle part to 'exactly two'"), ("41 : 97", "adds the middle part to 'exactly one'"), ("9 : 41", "compares all three with exactly two")], "Exactly two: 34 + 22 + 26 = 82. Exactly one: 72 + 58 + 46 = 176. 82 : 176 = 41 : 88.", "ratios", set="N", data=d3)
add("D", "three circles: either of two", "How many families read Hindi or English or both?", h("Hindi or English or both"), [(h("Hindi")+h("English"), "counts the families with both papers twice"), (h("Hindi or English or both")-18, "forgets the middle part"), (h("only Hindi")+h("only English"), "adds the outer numbers only"), (h("at least one paper"), "counts the Marathi-only families too")], "All circles without the Marathi-only part: 276 − 58 = 218.", set="N", data=d3)
add("D", "three circles: percentage of a part", "What percentage of the families that read Hindi do not read English?", f"{100*106/146:.1f}%", [(f"{100*72/146:.1f}%", "uses Hindi alone and forgets Hindi with Marathi"), (f"{100*40/146:.1f}%", "gives those who do read English"), (pc(106), "divides by all 400 families"), (f"{100*124/146:.1f}%", "leaves only the part with two papers out")], "Hindi readers: 72 + 34 + 22 + 18 = 146. Without English: 72 + 34 = 106. 106 ÷ 146 = 72.6%.", "percentages", set="N", data=d3)
@K.rule(r"^What percentage of the families that read (\w+) do not read (\w+)\?")
def _(m, o, d, data): f = lambda t: cnt(t, data["names"], read(data), data["N"]); return f"{100*f(m[1]+' but not '+m[2])/f(m[1]):.1f}%"
@K.rule(r"^What percentage of the families read (.+)\?")
def _(m, o, d, data): return f"{100*cnt(m[1], data['names'], read(data), data['N'])/data['N']:g}%"
@K.rule(r"^What is the ratio of the families that read (.+) to the families that read (.+)\?")
def _(m, o, d, data):
    from math import gcd; a, b = (cnt(t, data["names"], read(data), data["N"]) for t in m.groups()); return f"{a//gcd(a, b)} : {b//gcd(a, b)}"
@K.rule(r"^How many families read (.+)\?$")
def _(m, o, d, data): return cnt(m[1], data["names"], read(data), data["N"])
# ---------------- word problems
def ints(s): return [int(x) for x in re.findall(r"\d+", s)]
for N, a, b, c_, s, x, y in ((80, 46, 33, 15, "guests at a party", "tea", "coffee"), (120, 72, 54, 26, "tourists", "mangoes", "grapes")):
    u = a+b-c_
    add("E", "two sets: neither", f"Out of {N} {s}, {a} like {x}, {b} like {y} and {c_} like both. How many of them like neither?", N-u, [(u, "gives those who like at least one"), (N-a, f"takes only the {x} group away"), (N-b, f"takes only the {y} group away"), (c_, "gives those who like both"), (N-c_, "takes only the 'both' group away")], f"At least one: {a} + {b} − {c_} = {u}. Neither: {N} − {u} = {N-u}.")
@K.rule(r"^Out of (\d+) .+?, (\d+) like .+?, (\d+) like .+? and (\d+) like both\. How many of them like neither\?")
def _(m, o, d, data): N, a, b, c_ = map(int, m.groups()); return sum(1 for i in range(N) if not i < a and not a-c_ <= i < a-c_+b)
for N, a, b, s, x, y in ((60, 42, 35, "members of a club", "chess", "carrom"), (95, 58, 64, "children at a camp", "football", "kabaddi")):
    add("E", "two sets: both", f"Each of the {N} {s} plays {x} or {y} or both. If {a} play {x} and {b} play {y}, how many play both?", a+b-N, [(N-(a+b-N), "gives those who play exactly one"), (N-a, f"gives those who play only {y}"), (N-b, f"gives those who play only {x}"), (abs(a-b), "subtracts the two groups"), (a+b-N+1, "slip by one")], f"{a} + {b} − {N} = {a+b-N} are counted twice, so they play both.")
@K.rule(r"^Each of the (\d+) .+ plays .+ or both\. If (\d+) play .+ and (\d+) play .+, how many play both\?")
def _(m, o, d, data): N, a, b = map(int, m.groups()); return [k for k in range(N) if (a-k)+(b-k)+k == N]
for a, b, c_, x, y in ((34, 28, 12, "Mathematics", "English"), (45, 40, 25, "Physics", "Chemistry")):
    f = a+b-c_; add("M", "fail percentages: passed in both", f"In an examination {a}% of the candidates failed in {x}, {b}% failed in {y} and {c_}% failed in both. What percentage passed in both subjects?", f"{100-f}%", [(f"{f}%", "gives those who failed in at least one"), (f"{100-a-b}%" if a+b < 100 else None, "does not add the 'both' group back"), (f"{100-c_}%", "takes away only those who failed in both"), (f"{100-a}%", f"gives those who passed in {x}"), (f"{100-b}%", f"gives those who passed in {y}")], f"Failed in at least one: {a} + {b} − {c_} = {f}%. Passed in both: {100-f}%.", "percentages")
@K.rule(r"^In an examination (\d+)% .+?, (\d+)% .+? and (\d+)% failed in both\. What percentage passed")
def _(m, o, d, data): a, b, c_ = map(int, m.groups()); return f"{100-(a-c_)-(b-c_)-c_}%"
for a, b, c_, n, x, y in ((70, 65, 27-12, 0, "History", "Civics"), (80, 72, 60, 0, "Biology", "Geography")):
    if x == "History": a, b, c_ = 70, 65, 55
    T_ = {"History": 300, "Biology": 250}[x]; p = 100-(a+b-c_); z = T_*p//100; assert z*100 == T_*p
    add("M", "percentages: total from 'failed in both'", f"In a test {a}% of the students passed in {x}, {b}% passed in {y} and {c_}% passed in both. If {z} students failed in both subjects, how many students took the test?", T_, [(z*100//c_, "takes the failed students as the 'passed in both' group"), (z*100//(100-a), f"uses those who failed in {x}"), (z*100//(100-b), f"uses those who failed in {y}"), (T_-z, "gives those who passed in at least one"), (T_+z, "adds the failed students again")], f"Passed in at least one: {a} + {b} − {c_} = {100-p}%. So {p}% failed in both: {z} ÷ {p}% = {T_}.")
@K.rule(r"^In a test (\d+)% .+?, (\d+)% .+? and (\d+)% passed in both\. If (\d+) students failed in both")
def _(m, o, d, data): a, b, c_, z = map(int, m.groups()); return [N for N in range(20, 2001) if N*(100-a-b+c_) == 100*z]
for N, a, b, c_, s in ((0, 64, 53, 21, "a magazine and a newspaper"), (0, 87, 76, 38, "a car and a scooter")):
    x, y = s.split(" and "); r = "buy" if "magazine" in s else "own"
    add("M", "two sets: exactly one", f"In a colony {a} families {r} {x}, {b} families {r} {y} and {c_} families {r} both. How many families {r} exactly one of the two?", a+b-2*c_, [(a+b-c_, "gives 'at least one': the 'both' group is taken away only once"), (a+b, "adds without taking the 'both' group away"), (a-c_, "counts only the first group"), (b-c_, "counts only the second group")], f"({a} − {c_}) + ({b} − {c_}) = {a-c_} + {b-c_} = {a+b-2*c_}.")
@K.rule(r"^In a colony (\d+) families .+?, (\d+) families .+? and (\d+) families \w+ both\. How many families \w+ exactly one")
def _(m, o, d, data): a, b, c_ = map(int, m.groups()); A, B = set(range(a)), set(range(a-c_, a-c_+b)); return len(A ^ B)
for N, (a, b, c_), (ab, bc, ca), t, s in ((200, (90, 75, 60), (32, 24, 21), 12, "dance, music and painting"), (150, (68, 57, 49), (25, 18, 20), 9, "yoga, swimming and cycling")):
    x, y, z = re.split(r", | and ", s); u = a+b+c_-ab-bc-ca+t
    add("M", "three sets: none", f"Of {N} students, {a} learn {x}, {b} learn {y} and {c_} learn {z}; {ab} learn {x} and {y}, {bc} learn {y} and {z}, {ca} learn {z} and {x}, and {t} learn all three. How many learn none of them?", N-u, [(u, "gives those who learn at least one"), (N-u+t, "forgets to add the 'all three' group"), (N-u-t, "adds the 'all three' group twice"), (N-u+2*t, "subtracts the 'all three' group")], f"At least one: {a} + {b} + {c_} − {ab} − {bc} − {ca} + {t} = {u}. None: {N} − {u} = {N-u}.")
@K.rule(r"^Of (\d+) students, (\d+) learn \w+, (\d+) learn \w+ and (\d+) learn \w+; (\d+) learn .+?, (\d+) learn .+?, (\d+) learn .+?, and (\d+) learn all three\. How many learn none")
def _(m, o, d, data):
    N, a, b, c_, ab, bc, ca, t = map(int, m.groups()); r = [t, ab-t, bc-t, ca-t]; r += [a-t-r[1]-r[3], b-t-r[1]-r[2], c_-t-r[2]-r[3]]; assert min(r) >= 0; return N-sum(r)
for k, both, only2, s, x, y in ((2, 18, 25, "employees", "a laptop", "a tablet"), (3, 14, 23, "farmers", "wheat", "cotton")):
    N = k*both+both+only2; w = {2: "twice", 3: "three times"}[k]; v_ = "use" if k == 2 else "grow"
    add("M", "two sets: one part is a multiple of another", f"All of the {N} {s} of a group {v_} {x} or {y} or both. The number who {v_} only {x} is {w} the number who {v_} both, and {only2} {v_} only {y}. How many {v_} {x}?", (k+1)*both, [(k*both, f"gives only {x}"), (both, "gives the 'both' group"), (both+only2, f"gives those who {v_} {y}"), (N-both, "takes the 'both' group away from all")], f"{N} − {only2} = {N-only2} = {k}b + b, so b = {both}. {x[0].upper()+x[1:]}: {k*both} + {both} = {(k+1)*both}.")
@K.rule(r"^All of the (\d+) .+ is (twice|three times) the number who \w+ both, and (\d+) \w+ only")
def _(m, o, d, data): N, q = int(m[1]), int(m[3]); k = {"twice": 2, "three times": 3}[m[2]]; return [k*b+b for b in range(1, N) if k*b+b+q == N]
for N, a, b, c_, t, s in ((100, 58, 52, 43, 15, "Every one of the 100 visitors to a fair bought a toy, a book or a lamp"), (140, 85, 70, 62, 22, "Every one of the 140 shops in a market sells sugar, rice or oil")):
    e2 = a+b+c_-N-2*t; p = ("bought a toy", "bought a book", "bought a lamp") if N == 100 else ("sell sugar", "sell rice", "sell oil")
    add("M", "three sets: exactly two", f"{s}. {a} {p[0]}, {b} {p[1]}, {c_} {p[2]} and {t} did so with all three. How many did so with exactly two?", e2, [(e2+t, "takes the 'all three' group away only once"), (e2+2*t, "does not take the 'all three' group away"), (N-e2-t, "gives those with exactly one"), (N-t, "takes the 'all three' group away from all")], f"{a} + {b} + {c_} = {a+b+c_} counts 'two' twice and 'three' three times. {a+b+c_} − {N} = {a+b+c_-N} = e + 2 × {t}, so e = {e2}.")
@K.rule(r"^Every one of the (\d+) .+?\. (\d+) .+?, (\d+) .+?, (\d+) .+? and (\d+) did so with all three\. How many did so with exactly two")
def _(m, o, d, data): N, a, b, c_, t = map(int, m.groups()); return [e for e in range(N) if (N-e-t)+2*e+3*t == a+b+c_ and N-e-t >= 0]
for N, a1, b1, n, s, x, y in ((90, 31, 27, 8, "villagers", "Hindi", "Marathi"), (160, 54, 47, 23, "engineers", "French", "German")):
    z = N-a1-b1-n; add("M", "two sets: from 'only' groups", f"In a survey of {N} {s}, {a1} speak only {x}, {b1} speak only {y} and {n} speak neither language. How many speak {x}?", a1+z, [(a1, f"gives those who speak only {x}"), (z, "gives those who speak both"), (b1+z, f"gives those who speak {y}"), (a1+z+n, "adds those who speak neither")], f"Both: {N} − {a1} − {b1} − {n} = {z}. {x}: {a1} + {z} = {a1+z}.")
@K.rule(r"^In a survey of (\d+) .+?, (\d+) speak only .+?, (\d+) speak only .+? and (\d+) speak neither")
def _(m, o, d, data): N, a, b, n = map(int, m.groups()); return N-b-n
for N, p, q_, r, s, x, y in ((400, 55, 45, 20, "readers", "novels", "poems"), (600, 48, 62, 24, "viewers", "films", "serials")):
    v_ = "read" if x == "novels" else "watch"; f = lambda z: N*z//100
    add("M", "percentages: first but not second", f"{p}% of {N} {s} {v_} {x}, {q_}% {v_} {y} and {r}% {v_} both. How many {v_} {x} but not {y}?", f(p-r), [(f(p), f"gives all who {v_} {x}"), (f(q_-r), f"gives those who {v_} {y} but not {x}"), (f(r), "gives those who do both"), (f(100-p-q_+r) or None, "gives those who do neither"), (f(p-r)+f(q_-r), "gives those who do exactly one")], f"{p}% − {r}% = {p-r}% of {N} = {f(p-r)}.")
@K.rule(r"^(\d+)% of (\d+) .+?, (\d+)% \w+ .+? and (\d+)% \w+ both\. How many \w+ \w+ but not")
def _(m, o, d, data): p, N, q_, r = map(int, m.groups()); return N*p//100 - N*r//100
add("D", "three sets: least common part", "In a locality 85% of the houses have a fridge, 75% have a computer and 70% have a car. What is the least percentage of houses that must have all three?", "30%", [("45%", "stops after two things: 85 + 75 + 70 − 2 × 100 is not used correctly, 15 + 25 + 30 = 70 is left"), ("70%", "gives the largest possible value (the smallest of the three)"), ("60%", "takes only the fridge and the computer"), ("55%", "takes only the fridge and the car")], "Without a fridge 15%, without a computer 25%, without a car 30%. At most 15 + 25 + 30 = 70% miss something, so at least 30% have all three.", "percentages")
K.Q[-1]["wrong"][0] = ("45%", "takes only the computer and the car (75 + 70 − 100)")
@K.rule(r"(\d+)% of the houses have a fridge, (\d+)% .+? and (\d+)% .+ least percentage .+ all three")
def _(m, o, d, data): return f"{100-min(100, sum(100-int(x) for x in m.groups()))}%"
for N, a, b, s, x, y in ((75, 52, 44, "trainees", "typing", "driving"), (130, 94, 81, "nurses", "Hindi", "English")):
    lo, hi = a+b-N, min(a, b); add("D", "two sets: least and greatest", f"Among {N} {s}, {a} know {x} and {b} know {y}. What are the least and the greatest possible numbers of those who know both?", f"{lo} and {hi}", [(f"0 and {hi}", "thinks the two groups can be fully separate, but there are too many people"), (f"{lo} and {a}", "takes the larger group as the greatest value"), (f"{N-a} and {hi}", "takes those who do not know the first as the least value"), (f"{lo} and {N}", "takes everybody as the greatest value")], f"Least: {a} + {b} − {N} = {lo}. Greatest: the smaller group, {hi}.", "pairs of numbers")
@K.rule(r"^Among (\d+) .+?, (\d+) know .+? and (\d+) know .+ least and the greatest")
def _(m, o, d, data): N, a, b = map(int, m.groups()); z = [k for k in range(N+1) if k <= a and k <= b and a+b-k <= N]; return f"{z[0]} and {z[-1]}"
for N, n, (a, b, c_), (ab, bc, ca), s, q_ in ((180, 20, (84, 76, 70), (36, 30, 28), ("tennis", "chess", "golf"), "play"), (240, 35, (110, 95, 88), (42, 38, 34), ("rice", "maize", "pulses"), "grow")):
    t = N-n-(a+b+c_)+ab+bc+ca; assert 0 < t < min(ab, bc, ca), t
    add("D", "three sets: find all three", f"Of {N} people, {n} {q_} none of the three: {s[0]}, {s[1]} and {s[2]}. {a} {q_} {s[0]}, {b} {q_} {s[1]}, {c_} {q_} {s[2]}, {ab} {q_} {s[0]} and {s[1]}, {bc} {q_} {s[1]} and {s[2]}, and {ca} {q_} {s[2]} and {s[0]}. How many {q_} only {s[0]}?", a-ab-ca+t, [(t, "gives those in all three groups"), (a-ab-ca, "takes the 'all three' group away twice"), (a-ab-ca+2*t, "adds the 'all three' group twice"), (b-ab-bc+t, f"gives those who {q_} only {s[1]}"), (c_-bc-ca+t, f"gives those who {q_} only {s[2]}")], f"At least one: {N-n}. {a+b+c_} − {ab+bc+ca} + t = {N-n}, so t = {t}. Only {s[0]}: {a} − {ab} − {ca} + {t} = {a-ab-ca+t}.")
@K.rule(r"^Of (\d+) people, (\d+) \w+ none of the three: .+?\. (\d+) .+?, (\d+) .+?, (\d+) .+?, (\d+) .+?, (\d+) .+?, and (\d+) .+?\. How many \w+ only")
def _(m, o, d, data):
    N, n, a, b, c_, ab, bc, ca = map(int, m.groups())
    return [a-ab-ca+t for t in range(min(ab, bc, ca)+1) if (a-ab-ca+t)+(b-ab-bc+t)+(c_-bc-ca+t)+(ab-t)+(bc-t)+(ca-t)+t+n == N and min(a-ab-ca+t, b-ab-bc+t, c_-bc-ca+t) >= 0]
def core(s): return s.split("classes: ")[-1]
FRAME = "the fixed direction 'Choose the Venn diagram …' is left out"
def draw(W, order):
    for q in order:
        if q["img"]: q["img"] = f"d{q['no']:02d}.png"; V.strip(os.path.join(W, q["img"]), q["data"]["strip"])
    V.numbers(os.path.join(W, "regions.png"), SH1, num, [("women", -.1, 1.5, "center"), ("lawyers", -1.35, .05, "right"), ("doctors", 1.38, -.4, "left")])
    for sid, v, n in (("G", v2, ("Cricket", "Hockey", "Tennis")), ("N", v3, ("Hindi", "Marathi", "English"))):
        V.numbers(os.path.join(W, sid+".png"), SH3, v, [(n[0], .62, 1.1, "left"), (n[1], -1.32, -.9, "right"), (n[2], 1.32, -.9, "left")])
if __name__ == "__main__":
    from collections import Counter; print(Counter(q["diff"] for q in K.Q))
