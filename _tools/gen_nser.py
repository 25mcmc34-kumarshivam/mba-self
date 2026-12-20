"""Number Series: 30 rules, two of each. Solver: puts every option into the gap and looks for a rule in a large family."""
import re
from fractions import Fraction as Fr
from lrkit import Kit, clean
NAME = "Number Series"; SHORT = "nser"; KIT = K = Kit(16); rng = K.rng
EASY_TEXT = "Look at the differences first."
NOTE = "<b>All questions:</b> a series is given with one term missing. Choose the number that must stand in place of the question mark."
PATTERN = ("2024 Slot 1 LR: two questions, both with the missing term inside the series: two steps by turns (up and down), and two series mixed. "
           "Growing differences, factors, powers, primes and sums of earlier terms follow the syllabus.")
SOLVER = "The solver gets only the text read back from the final PDF, puts every option into the gap and tests the series against a family of rules (steps, steps by turns, mixed series, second and third differences, factors, factor and step, powers, primes, sums of terms, digit rules); exactly one option may fit"
PR = [p for p in range(2, 400) if all(p % k for k in range(2, int(p**.5)+1))]; ds = lambda n: sum(map(int, str(abs(n)))); D = lambda t: [b-a for a, b in zip(t, t[1:])]; same = lambda t: len(set(t)) == 1
def simple(t):
    """plain rules for one series; returns the name or None"""
    d = D(t); n = len(t)
    if n < 3: return None
    if same(d): return "constant step"
    if all(t[:-1]) and same([Fr(b, a) for a, b in zip(t, t[1:])]): return "constant factor"
    if n >= 4 and same(D(d)): return "steps that change evenly"
    if n >= 3 and all(x > 0 for x in t):
        for c in range(-3, 4):
            r = [round((x-c)**.5) if x >= c else -1 for x in t]
            if all(a*a+c == x for a, x in zip(r, t)) and same(D(r)) and n >= 3: return f"squares {c:+d}"
            r = [round((x-c)**(1/3)) if x >= c else -1 for x in t]
            if all(a**3+c == x for a, x in zip(r, t)) and same(D(r)): return f"cubes {c:+d}"
    return None
def rules(t):
    """names of all rules that the complete series follows"""
    out = set(); n = len(t); d = D(t)
    if simple(t): out.add(simple(t))
    for k in (2, 3):
        if n-1 >= 2*k+1 and all(d[i] == d[i-k] for i in range(k, n-1)): out.add(f"{k} steps by turns")
    a, b = t[::2], t[1::2]
    if n >= 7 and len(a) >= 3 and len(b) >= 3 and simple(a) and simple(b): out.add("two series mixed")
    if n >= 6 and same(D(D(d))): out.add("third differences")
    if n >= 5:
        if all(d) and same([Fr(y, x) for x, y in zip(d, d[1:])]): out.add("steps with a constant factor")
        s = simple(d)
        if s and n >= 6: out.add("steps: "+s)
        if all(abs(x) in PR for x in d) and same(D([PR.index(abs(x)) for x in d])) and (min(d) > 0 or max(d) < 0): out.add("steps are primes")
        if all(x in PR for x in t) and same(D([PR.index(x) for x in t])): out.add("primes")
        for k in range(2, 7):
            for c in range(-12, 13):
                if all(y == k*x+c for x, y in zip(t, t[1:])): out.add("factor and step")
                if c and all(k*y == x+c for x, y in zip(t, t[1:])): out.add("divide and step")
        if all(y*(n-i) == x for i, (x, y) in enumerate(zip(t, t[1:]))): out.add("shrinking divisor")
        for k0 in range(1, 8):
            for c in range(-6, 7):
                if all(y == x*(k0+i)+c for i, (x, y) in enumerate(zip(t, t[1:]))): out.add("growing factor")
                if all(y*(k0+n-i) == x for i, (x, y) in enumerate(zip(t, t[1:]))): out.add("shrinking divisor")
                if all(y == x*(k0+i)+(c+i if c else i) for i, (x, y) in enumerate(zip(t, t[1:]))): out.add("growing factor and step")
        if n >= 6:
            for k in range(2, 6):
                for c in range(-9, 10):
                    for s in (0, 1):
                        if c and all(y == (x*k if i % 2 == s else x+c) for i, (x, y) in enumerate(zip(t, t[1:]))): out.add("factor and step by turns")
            for k in (2, 3, 4):
                for j in (2, 3, 5):
                    for s in (0, 1):
                        if k != j and all((y == x*k) if i % 2 == s else (y*j == x) for i, (x, y) in enumerate(zip(t, t[1:]))): out.add("factor and divisor by turns")
        for c in (-1, 0, 1, 2):
            if all(z == x+y+c for x, y, z in zip(t, t[1:], t[2:])): out.add("sum of two terms")
        if n >= 6 and all(w == x+y+z for x, y, z, w in zip(t, t[1:], t[2:], t[3:])): out.add("sum of three terms")
        if all(y == x+ds(x) for x, y in zip(t, t[1:])): out.add("digit sum added")
        if all(y == x-ds(x) for x, y in zip(t, t[1:])): out.add("digit sum taken away")
        for e in (2, 3):
            for m in range(1, 12):
                v = [(m+i)**e for i in range(n)]
                if all(x == a+(1 if i % 2 else -1) for i, (a, x) in enumerate(zip(v, t))) or all(x == a+(-1 if i % 2 else 1) for i, (a, x) in enumerate(zip(v, t))): out.add("powers, 1 more and 1 less by turns")
                if e == 2 and (t == [(m+i)**2 if i % 2 == 0 else (m+i)**3 for i in range(n)] or t == [(m+i)**3 if i % 2 == 0 else (m+i)**2 for i in range(n)]): out.add("squares and cubes by turns")
                if t == [(m+i)**e+(m+i) for i in range(n)] or t == [(m+i)**e-(m+i) for i in range(n)]: out.add("power and number")
    return out
@K.rule(r"((?:\d+|\?)(?:, (?:\d+|\?))+)")
def _(m, o, d, data):
    t = m[1].split(", "); h = t.index("?"); return [x for x in o.values() if rules([int(x) if i == h else int(v) for i, v in enumerate(t)])]
ASK = ["Find the missing term.", "Which number takes the place of the question mark?", "Which term is missing?", "Complete the series.", "Choose the term that fits."]; cnt = [0]; DROP = []
def s(d, concept, t, h, rule, *wr):
    """t: full series, h: place of the gap; wr: (value, named mistake)"""
    key = t[h]; assert rules(t), (concept, t); fit = lambda v: rules(t[:h]+[v]+t[h+1:]); w = []
    nb = [(t[h-1]+t[h+1])//2 if 0 < h < len(t)-1 else None]; fill = list(wr)+[(key+x, f"slip of {abs(x)} in the last step") for x in (1, -1, 2, -2, 10)]+([(nb[0], "takes the mean of the two neighbours")] if nb[0] else [])
    for v, y in fill:
        if v is None or v <= 0 or v == key or v in [z[0] for z in w]: continue
        if fit(v): DROP.append((concept, v, fit(v)))
        if not fit(v): w.append((v, y))
    cnt[0] += 1; K.add(d, concept, f"{ASK[cnt[0] % 5]}<br/>"+", ".join("?" if i == h else str(v) for i, v in enumerate(t)), key, w, rule)
def st(a, steps):
    o = [a]
    for x in steps: o.append(o[-1]+x)
    return o
def it(a, f, n):
    o = [a]
    for i in range(n-1): o.append(f(o[-1], i))
    return o
mix = lambda a, b: [x for p in zip(a, b) for x in p]+list(a[len(b):])
# easy
s("E", "one step", st(17, [9]*6), 4, "The step is always + 9: 44 + 9 = 53.", (52, "adds 8"), (54, "adds 10"), (51, "adds 7"), (62, "adds 9 twice"))
s("E", "one step", st(96, [-7]*6), 3, "The step is always − 7: 82 − 7 = 75.", (76, "takes 6 away"), (74, "takes 8 away"), (68, "takes 7 away twice"), (89, "adds 7"))
s("E", "one factor", it(3, lambda x, i: 2*x, 7), 5, "Every term is twice the one before it: 48 × 2 = 96.", (72, "adds 24 once more"), (98, "slip in doubling"), (64, "adds 16"), (144, "multiplies by 3"))
s("E", "one factor", it(1458, lambda x, i: x//3, 6), 2, "Every term is a third of the one before it: 486 ÷ 3 = 162.", (243, "divides by 2"), (164, "slip in dividing"), (270, "takes the mean of the neighbours"), (172, "slip of 10"))
s("E", "steps that grow by a fixed number", st(5, [2, 4, 6, 8, 10, 12]), 6, "The steps are 2, 4, 6, 8, 10, 12: 35 + 12 = 47.", (45, "adds 10 again"), (49, "adds 14"), (46, "adds 11"), (70, "doubles the last term"))
s("E", "steps that grow by a fixed number", st(8, [3, 4, 5, 6, 7, 8]), 4, "The steps are 3, 4, 5, 6, 7, 8: 20 + 6 = 26.", (25, "adds 5 again"), (27, "adds 7"), (24, "adds 4"), (28, "adds 8"))
s("E", "squares", [x*x for x in range(6, 13)], 3, "The terms are the squares of 6, 7, 8 …: 9² = 81.", (80, "slip in the square"), (79, "adds 15 again"), (72, "takes 8 × 9"), (90, "takes 9 × 10"))
s("E", "squares", [x*x for x in range(21, 8, -2)], 4, "The terms are the squares of 21, 19, 17 …: 13² = 169.", (144, "takes 12²"), (196, "takes 14²"), (173, "takes the mean of the neighbours"), (159, "slip of 10"))
s("E", "prime numbers", PR[6:13], 3, "The terms are the prime numbers after 13: 17, 19, 23, 29 …", (25, "takes the next odd number, but 25 = 5 × 5"), (27, "takes an odd number, but 27 = 3 × 9"), (28, "is an even number"), (26, "adds 3"))
s("E", "prime numbers", PR[12:19], 4, "The terms are the prime numbers from 41: 41, 43, 47, 53, 59 …", (57, "takes 57, but 57 = 3 × 19"), (55, "takes the next odd number, but 55 = 5 × 11"), (58, "takes an even number"), (63, "adds 10"))
# medium
s("M", "two steps by turns", st(40, [14, -6]*4+[14]), 5, "The steps are + 14 and − 6 by turns: 56 + 14 = 70.", (50, "takes 6 away where 14 must be added"), (68, "adds 12"), (64, "adds 8"), (62, "takes the mean step"))
s("M", "two steps by turns", st(90, [-13, 5]*4), 6, "The steps are − 13 and + 5 by turns: 61 + 5 = 66.", (48, "takes 13 away where 5 must be added"), (64, "adds 3"), (74, "adds 13"), (56, "takes 5 away"))
s("M", "three steps by turns", st(6, [3, 5, 9]*3), 5, "The steps are + 3, + 5, + 9 by turns: 26 + 5 = 31.", (35, "adds 9"), (29, "adds 3"), (33, "adds 7"), (34, "adds 8"))
s("M", "three steps by turns", st(60, [4, -10, 8]*3), 6, "The steps are + 4, − 10, + 8 by turns: 56 + 8 = 64.", (60, "adds 4"), (46, "takes 10 away"), (62, "adds 6"), (66, "adds 10"))
s("M", "two series mixed: two steps", mix([7, 12, 17, 22, 27], [50, 46, 42, 38]), 5, "Read every second term: 7, 12, 17 … (+ 5) and 50, 46, 42, 38 (− 4). 46 − 4 = 42.", (22, "goes on with the other series"), (44, "takes 2 away"), (41, "takes 5 away"), (20, "is near the middle of the two neighbours"))
s("M", "two series mixed: two steps", mix([80, 71, 62, 53, 44], [15, 22, 29, 36]), 4, "Read every second term: 80, 71, 62 … (− 9) and 15, 22, 29 … (+ 7). 71 − 9 = 62.", (29, "goes on with the other series"), (64, "takes 7 away"), (61, "takes 10 away"), (25, "takes the mean of the neighbours"))
s("M", "two series mixed: step and factor", mix([3, 6, 12, 24, 48], [90, 79, 68, 57]), 6, "Read every second term: 3, 6, 12 … (× 2) and 90, 79, 68 … (− 11). 12 × 2 = 24.", (57, "goes on with the other series"), (18, "adds 6 again"), (36, "multiplies by 3"), (20, "adds 8"))
s("M", "two series mixed: step and factor", mix([5, 14, 23, 32, 41], [2, 6, 18, 54]), 7, "Read every second term: 5, 14, 23 … (+ 9) and 2, 6, 18 … (× 3). 18 × 3 = 54.", (36, "multiplies by 2"), (30, "adds 12 again"), (50, "goes on with the other series"), (72, "multiplies by 4"))
s("M", "steps that double", st(4, [3, 6, 12, 24, 48, 96]), 4, "The steps are 3, 6, 12, 24, 48: 25 + 24 = 49.", (43, "adds 18"), (50, "doubles the term before"), (61, "adds 36"), (47, "adds 22"))
s("M", "steps that double", st(400, [-128, -64, -32, -16, -8, -4]), 3, "The steps are − 128, − 64, − 32, − 16 …: 208 − 32 = 176.", (192, "takes 16 away"), (144, "takes 64 away again"), (184, "takes 24 away"), (160, "takes 48 away"))
s("M", "steps are squares", st(3, [1, 4, 9, 16, 25, 36]), 5, "The steps are 1, 4, 9, 16, 25, 36: 33 + 25 = 58.", (56, "adds 23"), (57, "adds 24"), (54, "adds 21"), (69, "adds 36"))
s("M", "steps are squares", st(150, [-49, -36, -25, -16, -9, -4]), 2, "The steps are − 49, − 36, − 25 …: 101 − 36 = 65.", (52, "takes 49 away again"), (76, "takes 25 away"), (63, "takes 38 away"), (70, "is near the middle of the two neighbours"))
s("M", "steps are prime numbers", st(10, [2, 3, 5, 7, 11, 13, 17]), 5, "The steps are the primes 2, 3, 5, 7, 11, 13, 17: 27 + 11 = 38.", (36, "adds 9, which is not a prime"), (40, "adds 13"), (37, "adds 10"), (34, "adds 7 again"))
s("M", "steps are prime numbers", st(200, [-23, -19, -17, -13, -11, -7]), 3, "The steps are the primes 23, 19, 17, 13 …: 158 − 17 = 141.", (143, "takes 15 away, which is not a prime"), (139, "takes 19 away again"), (145, "takes 13 away"), (142, "takes 16 away"))
s("M", "factor and step", it(4, lambda x, i: 3*x-2, 6), 4, "Every term is 3 times the one before it, less 2: 82 × 3 − 2 = 244.", (246, "forgets the − 2"), (248, "adds 2"), (162, "multiplies by 2 and takes 2 away"), (406, "takes the mean of the neighbours"))
s("M", "factor and step", it(7, lambda x, i: 2*x+5, 7), 3, "Every term is twice the one before it, plus 5: 43 × 2 + 5 = 91.", (86, "forgets the + 5"), (81, "takes 5 away"), (79, "adds 36"), (134, "multiplies by 3 and adds 5"))
s("M", "factor and step by turns", it(5, lambda x, i: 2*x if i % 2 == 0 else x+3, 8), 5, "By turns × 2 and + 3: 5, 10, 13, 26, 29. Now × 2: 29 × 2 = 58.", (32, "adds 3 where 2 must multiply"), (55, "doubles and takes 3 away"), (61, "doubles and adds 3"), (87, "multiplies by 3"))
s("M", "factor and step by turns", it(4, lambda x, i: 3*x if i % 2 == 0 else x-5, 7), 4, "By turns × 3 and − 5: 4, 12, 7, 21. Now − 5: 21 − 5 = 16.", (63, "multiplies by 3 where 5 must be taken away"), (26, "adds 5"), (14, "takes 7 away"), (18, "takes 3 away"))
s("M", "growing factors", it(3, lambda x, i: x*(i+1), 7), 5, "The factors are 1, 2, 3, 4, 5, 6: 72 × 5 = 360.", (288, "multiplies by 4 again"), (432, "multiplies by 6"), (216, "multiplies by 3"), (350, "slip of 10"))
s("M", "growing factors", it(2, lambda x, i: x*(i+2), 6), 3, "The factors are 2, 3, 4, 5, 6: 12 × 4 = 48.", (36, "multiplies by 3 again"), (60, "multiplies by 5"), (72, "multiplies by 6"), (24, "doubles"))
s("M", "growing factor and + 1", it(1, lambda x, i: x*(i+1)+1, 7), 4, "× 1 + 1, × 2 + 1, × 3 + 1, × 4 + 1 …: 16 × 4 + 1 = 65.", (64, "forgets the + 1"), (49, "multiplies by 3 again"), (81, "multiplies by 5"), (63, "takes 1 away"))
s("M", "growing factor and + 1", it(5, lambda x, i: x*(i+2)-1, 6), 2, "× 2 − 1, × 3 − 1, × 4 − 1 …: 9 × 3 − 1 = 26.", (27, "forgets the − 1"), (28, "adds 1"), (17, "multiplies by 2 again"), (35, "multiplies by 4"))
s("M", "squares with a fixed change", [x*x+2 for x in range(4, 11)], 4, "The terms are 4² + 2, 5² + 2, 6² + 2 …: 8² + 2 = 66.", (64, "forgets the + 2"), (62, "takes 2 away"), (68, "adds 4"), (72, "takes 8 × 9"))
s("M", "squares with a fixed change", [x*x-3 for x in range(13, 6, -1)], 3, "The terms are 13² − 3, 12² − 3, 11² − 3 …: 10² − 3 = 97.", (100, "forgets the − 3"), (103, "adds 3"), (99, "takes 1 away"), (95, "takes 5 away"))
s("M", "cubes with a fixed change", [x**3+1 for x in range(1, 8)], 4, "The terms are 1³ + 1, 2³ + 1, 3³ + 1 …: 5³ + 1 = 126.", (125, "forgets the + 1"), (124, "takes 1 away"), (141, "takes the mean of the neighbours"), (101, "adds 36 instead of 61"))
s("M", "cubes with a fixed change", [x**3-2 for x in range(2, 9)], 5, "The terms are 2³ − 2, 3³ − 2, 4³ − 2 …: 7³ − 2 = 341.", (343, "forgets the − 2"), (345, "adds 2"), (362, "takes the mean of the neighbours"), (294, "takes 6 × 49"))
s("M", "product of neighbouring numbers", [x*(x+1) for x in range(5, 12)], 3, "The terms are 5 × 6, 6 × 7, 7 × 8, 8 × 9 …: 72.", (64, "takes 8²"), (70, "adds 14 again"), (81, "takes 9²"), (74, "adds 18"))
s("M", "product of neighbouring numbers", [x**3-x for x in range(2, 8)], 3, "The terms are n³ − n: 2³ − 2, 3³ − 3, 4³ − 4, 5³ − 5 = 120.", (125, "forgets to take 5 away"), (130, "adds 5"), (135, "takes the mean of the neighbours"), (100, "takes 5² away"))
s("M", "sum of the two terms before", it(0, lambda x, i: 0, 1)[:0]+[4, 7, 11, 18, 29, 47, 76], 5, "Every term is the sum of the two before it: 18 + 29 = 47.", (40, "adds 11 again"), (58, "doubles 29"), (43, "adds 14"), (45, "adds 16"))
s("M", "sum of the two terms before", [5, 6, 12, 19, 32, 52, 85], 4, "Every term is the sum of the two before it, plus 1: 12 + 19 + 1 = 32.", (31, "forgets the + 1"), (33, "adds 2"), (38, "doubles 19"), (26, "adds 7 again"))
s("M", "digit sum added", it(38, lambda x, i: x+ds(x), 7), 3, "Add the digit sum of every term: 38 + 11 = 49, 49 + 13 = 62, 62 + 8 = 70.", (77, "adds 15"), (75, "adds 13 again"), (74, "adds the product of the digits, 12"), (64, "adds only the last digit"))
s("M", "digit sum added", it(95, lambda x, i: x+ds(x), 6), 4, "Add the digit sum of every term: 95 + 14 = 109, + 10 = 119, + 11 = 130, + 4 = 134.", (142, "adds 12"), (133, "adds only the middle digit"), (141, "adds 11 again"), (140, "adds 10"))
s("M", "factor and divisor by turns", [12, 36, 18, 54, 27, 81], 3, "By turns × 3 and ÷ 2: 18 × 3 = 54.", (9, "divides by 2 where 3 must multiply"), (36, "multiplies by 2"), (45, "adds 27"), (72, "multiplies by 4"))
s("M", "factor and divisor by turns", [8, 32, 16, 64, 32, 128, 64], 4, "By turns × 4 and ÷ 2: 64 ÷ 2 = 32.", (256, "multiplies by 4 where 2 must divide"), (48, "adds 32 to 16"), (16, "divides by 4"), (96, "takes the mean of the neighbours"))
s("M", "sum of the three terms before", [2, 3, 5, 10, 18, 33, 61], 5, "Every term is the sum of the three before it: 5 + 10 + 18 = 33.", (28, "adds only the last two terms"), (36, "doubles the last term"), (31, "adds 13"), (38, "adds 2, 3, 5, 10 and 18"))
s("M", "sum of the three terms before", [1, 4, 6, 11, 21, 38, 70, 129], 4, "Every term is the sum of the three before it: 4 + 6 + 11 = 21.", (17, "adds only the last two terms"), (22, "adds all four terms before"), (16, "adds 5 again"), (24, "takes the mean of the neighbours"))
s("M", "divisors that get smaller", [5040, 720, 120, 24, 6, 2, 1], 3, "Divide by 7, 6, 5, 4, 3, 2: 120 ÷ 5 = 24.", (20, "divides by 6 again"), (30, "divides by 4"), (40, "divides by 3"), (60, "divides by 2"))
s("M", "divisors that get smaller", [1440, 240, 48, 12, 4, 2], 2, "Divide by 6, 5, 4, 3, 2: 240 ÷ 5 = 48.", (40, "divides by 6 again"), (60, "divides by 4"), (80, "divides by 3"), (126, "takes the mean of the neighbours"))
s("M", "step, then division", [198, 102, 54, 30, 18, 12], 3, "Add 6 and halve: (54 + 6) ÷ 2 = 30.", (27, "halves and forgets the 6"), (33, "halves first and then adds 6"), (24, "takes 6 away and halves"), (36, "takes the mean of the neighbours"))
s("M", "step, then division", [727, 241, 79, 25, 7, 1], 2, "Take 4 away and divide by 3: (241 − 4) ÷ 3 = 79.", (80, "divides 241 by 3 without taking 4 away and drops the remainder"), (76, "divides first and then takes 4 away"), (133, "takes the mean of the neighbours"), (120, "divides by 2"))
# difficult
s("D", "third differences", st(3, [2, 5, 11, 20, 32, 47]), 5, "The steps are 2, 5, 11, 20, 32, 47 and their steps 3, 6, 9, 12, 15: 41 + 32 = 73.", (70, "adds 29 (steps grow by 9 again)"), (72, "adds 31"), (61, "adds 20 again"), (76, "adds 35"))
s("D", "third differences", st(6, [4, 6, 12, 22, 36, 54]), 4, "The steps are 4, 6, 12, 22, 36, 54 and their steps 2, 6, 10, 14, 18: 28 + 22 = 50.", (46, "adds 18 (steps grow by 6 again)"), (52, "adds 24"), (57, "takes the mean of the neighbours"), (40, "adds 12 again"))
s("D", "two series mixed: squares and steps", mix([4, 9, 16, 25, 36], [70, 63, 56, 49]), 7, "Read every second term: 4, 9, 16, 25, 36 (squares) and 70, 63, 56, 49 (− 7). 56 − 7 = 49.", (34, "goes on with the squares"), (48, "takes 8 away"), (46, "takes 10 away"), (30, "takes the mean of the neighbours"))
s("D", "two series mixed: squares and steps", mix([1, 8, 27, 64, 125], [12, 24, 48, 96]), 6, "Read every second term: 1, 8, 27, 64, 125 (cubes) and 12, 24, 48, 96 (× 2). 4³ = 64.", (72, "takes the mean of the neighbours"), (54, "doubles 27"), (46, "adds 19 again"), (81, "multiplies 27 by 3"))
s("D", "powers with changes by turns", [x*x+(1 if i % 2 == 0 else -1) for i, x in enumerate(range(6, 13))], 4, "Squares of 6, 7, 8 … with + 1 and − 1 by turns: 37, 48, 65, 80, 10² + 1 = 101.", (99, "takes 1 away where 1 must be added"), (100, "forgets the + 1"), (102, "adds 2"), (97, "adds 17 again"))
s("D", "powers with changes by turns", [x**3+(-1 if i % 2 == 0 else 1) for i, x in enumerate(range(2, 8))], 3, "Cubes of 2, 3, 4 … with − 1 and + 1 by turns: 7, 28, 63, 5³ + 1 = 126.", (124, "takes 1 away where 1 must be added"), (125, "forgets the + 1"), (139, "takes the mean of the neighbours"), (98, "adds 35 again"))
s("D", "squares and cubes by turns", [x**2 if i % 2 == 0 else x**3 for i, x in enumerate(range(3, 10))], 4, "By turns square and cube of 3, 4, 5 …: 3², 4³, 5², 6³, 7² = 49.", (343, "takes the cube of 7"), (36, "takes 6²"), (64, "takes 8²"), (81, "takes 9²"))
s("D", "squares and cubes by turns", [x**3 if i % 2 == 0 else x**2 for i, x in enumerate(range(2, 9))], 5, "By turns cube and square of 2, 3, 4 …: 2³, 3², 4³, 5², 6³, 7² = 49.", (343, "takes the cube of 7"), (36, "takes 6²"), (64, "takes 8²"), (125, "takes 5³"))
s("D", "growing factor and growing step", it(2, lambda x, i: x*(i+1)+(i+1), 6), 3, "× 1 + 1, × 2 + 2, × 3 + 3, × 4 + 4 …: 8 × 3 + 3 = 27.", (24, "forgets the + 3"), (26, "adds 2 again"), (18, "multiplies by 2 again and adds 2"), (36, "multiplies by 4 and adds 4"))
s("D", "growing factor and growing step", it(5, lambda x, i: x*(i+2)+(i+2), 5), 2, "× 2 + 2, × 3 + 3, × 4 + 4 …: 12 × 3 + 3 = 39.", (36, "forgets the + 3"), (38, "adds 2 again"), (26, "multiplies by 2 again and adds 2"), (52, "multiplies by 4 and adds 4"))
SIM = "tokens"; SKEL_BY_RULE = True
def core(s): return re.sub(r"^.*(?:\?|\.)\s(?=[\d?])", " ", clean(s))
FRAME = "the sentence before the series is left out, the terms are compared"
