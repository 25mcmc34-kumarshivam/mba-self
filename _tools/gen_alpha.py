"""Alpha Series: terms of letters (and numbers), one term missing; 30 patterns, two of each."""
import re
from fractions import Fraction as Fr
from lrkit import Kit, clean
NAME = "Alpha Series"; SHORT = "alpha"; KIT = K = Kit(4); rng = K.rng
EASY_TEXT = "One letter or one step."
NOTE = "<b>All questions:</b> a series of terms is given and one term is missing. Choose the term that must stand in place of the question mark. After z the alphabet starts again with a."
PATTERN = ("2024 Slot 1 LR: one question: terms of three letters, every letter position with its own step, last term missing. "
           "Terms of one, two and four letters, letters with numbers, growing steps and mixed series follow the syllabus.")
SOLVER = "The solver gets only the text read back from the final PDF, puts every option into the gap and tests each letter or number position against a family of rules (fixed step, steps that change evenly, steps by turns, two mixed series, primes, vowels, factors, number made from the letters); exactly one option may make all positions regular"
AZ = "abcdefghijklmnopqrstuvwxyz"; PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]; N = lambda c: AZ.index(c.lower())+1; C = lambda n: AZ[(n-1) % 26]
same = lambda t: len(set(t)) == 1
def reg(t, letter, depth=0):
    """is one position (list of places or numbers) regular?"""
    n = len(t); m = (lambda x: x % 26) if letter else (lambda x: x)
    if n < 3: return False
    d = [m(b-a) for a, b in zip(t, t[1:])]; e = [m(b-a) for a, b in zip(d, d[1:])]
    if same(d) or (n >= 4 and same(e)): return True
    if n >= 5 and len({d.index(x) for x in d}) and any(d == [PR[i+k] % 26 if letter else PR[i+k] for k in range(n-1)] for i in range(len(PR)-n+2)): return True
    if n >= 5 and any(t == PR[i:i+n] for i in range(len(PR)-n+1)): return True
    if n >= 4 and letter and all(x in (1, 5, 9, 15, 21) for x in t):
        v = [(1, 5, 9, 15, 21).index(x) for x in t]
        if same([(b-a) % 5 for a, b in zip(v, v[1:])]): return True
    if n >= 4 and not letter and all(t) and same([Fr(b, a) for a, b in zip(t, t[1:])]): return True
    if n >= 4 and letter and all(x == y for x, y in zip(d[1:], [m(2*z) for z in d])): return True
    if n >= 6 and all(d[i] == d[i-2] for i in range(2, n-1)): return True
    if n >= 7 and not depth and reg(t[::2], letter, 1) and reg(t[1::2], letter, 1): return True
    return False
LINK = {"place of the letter": lambda L: L[0], "square of the place": lambda L: L[0]**2, "sum of the places": sum, "product of the places": lambda L: L[0]*L[1] if len(L) > 1 else None,
        "place from the end": lambda L: 27-L[0], "twice the place": lambda L: 2*L[0], "difference of the places": lambda L: abs(L[0]-L[1]) if len(L) > 1 else None}
def fits(terms):
    tk = [re.findall(r"[A-Za-z]|\d+", t) for t in terms]
    if not same([len(x) for x in tk]) or not same(["".join("n" if y.isdigit() else "l" for y in x) for x in tk]): return False
    for p in range(len(tk[0])):
        let = not tk[0][p].isdigit(); col = [N(x[p]) if let else int(x[p]) for x in tk]
        if reg(col, let): continue
        if not let and any(all(f([N(y) for y in x if not y.isdigit()]) == c for x, c in zip(tk, col)) for f in LINK.values()): continue
        return False
    return True
@K.rule(r"((?:[A-Za-z0-9]+|\?)(?:, (?:[A-Za-z0-9]+|\?)){3,})\s*$")
def _(m, o, d, data):
    t = m[1].split(", "); h = t.index("?"); return [x for x in o.values() if fits(t[:h]+[x]+t[h+1:])]
ASK = ["Find the missing term.", "Which term takes the place of the question mark?", "Which term is missing?", "Complete the series.", "Choose the term that fits."]; cnt = [0]
PN = ["first", "second", "third", "fourth"]
def st(a, steps):
    o = [a]
    for x in steps: o.append(o[-1]+x)
    return o
def s(d, concept, cols, h, rule, up=False, kinds=None, extra=()):
    """cols: one list per position (places of letters, or numbers where kinds has 'n')"""
    k = kinds or "l"*len(cols); n = len(cols[0]); ch = lambda p, v: str(v) if k[p] == "n" else (C(v).upper() if up else C(v))
    T = ["".join(ch(p, c[i]) for p, c in enumerate(cols)) for i in range(n)]; assert fits(T), (concept, T); key = T[h]; W = list(extra)
    what = lambda p: ("the letter" if k[p] == "l" else "the number") if k.count(k[p]) == 1 else f"the {PN[[i for i in range(len(k)) if k[i] == k[p]].index(p)]} {'letter' if k[p] == 'l' else 'number'}"
    def put(ch_): return "".join(ch(p, ch_.get(p, cols[p][h])) for p in range(len(cols)))
    cand = []
    for p in range(len(cols)):
        c = cols[p]; a = c[h-1] if h else c[1]; step = c[h]-a
        if h > 1 and c[h-1]-c[h-2] != step: cand.append((put({p: a+c[h-1]-c[h-2]}), f"{what(p)} goes on with the step before, which is not right here"))
        if step: cand.append((put({p: a-step}), f"{what(p)} goes the wrong way"))
        cand.append((put({p: c[h]+1}), f"{what(p)} is 1 too far (miscount)")); cand.append((put({p: c[h]-1}), f"{what(p)} is 1 too early (miscount)"))
        if step: cand.append((put({p: a}), f"{what(p)} is not moved at all"))
        cand.append((put({p: c[h]+2}), f"{what(p)} is 2 too far"))
    rng.shuffle(cand)
    if k == "l"*len(k) and len(k) > 1: cand.insert(1, (key[::-1], "the right letters, but in the reverse order"))
    for x, y in cand:
        if re.search(r"-", x) or (re.search(r"\d", x) and re.search(r"(?<!\d)0", x)): continue
        if x != key and x not in [w[0] for w in W] and not fits(T[:h]+[x]+T[h+1:]): W.append((x, y))
    W = [w for w in W if not fits(T[:h]+[w[0]]+T[h+1:]) and w[0] != key]
    show = [f"{what(p)}: " + " → ".join(ch(p, v) for v in c) for p, c in enumerate(cols)]
    cnt[0] += 1; K.add(d, concept, f"{ASK[cnt[0] % 5]}<br/>"+", ".join("?" if i == h else t for i, t in enumerate(T)), key, W, rule+" "+(("; ".join(show)[0].upper()+"; ".join(show)[1:]+".") if len(cols) > 1 or len(show[0]) < 60 else ""), "terms of letters and numbers" if "n" in k else "letter groups")
L = lambda a, x, n: [a+x*i for i in range(n)]; places = lambda w: [N(c) for c in w]; num = lambda f, *c: [f(*t) for t in zip(*c)]
# easy
s("E", "one letter, one step", [L(2, 3, 7)], 4, "Every letter is 3 places after the one before it.", True)
s("E", "one letter, one step", [L(25, -4, 6)], 3, "Every letter is 4 places before the one before it.")
s("E", "one letter, steps that grow", [st(1, [1, 2, 3, 4, 5, 6])], 5, "The steps are + 1, + 2, + 3, + 4, + 5, + 6.", True)
s("E", "one letter, steps that grow", [st(26, [-2, -3, -4, -5, -6])], 4, "The steps are − 2, − 3, − 4, − 5, − 6.")
s("E", "two letters, one step each", [L(3, 2, 6), L(8, 2, 6)], 4, "Both letters move 2 places forward.", True)
s("E", "two letters, one step each", [L(20, -3, 6), L(1, 3, 6)], 5, "The first letter goes 3 places back, the second 3 places forward.")
s("E", "opposite letters", [L(4, 1, 6), L(23, -1, 6)], 3, "The two letters are opposites: their places add up to 27.", True)
s("E", "opposite letters", [L(1, 2, 6), L(26, -2, 6)], 4, "The two letters are opposites: their places add up to 27.")
s("E", "letter with its place", [L(3, 3, 6), L(3, 3, 6)], 3, "The number is the place of the letter; the letter moves 3 places.", True, "ln")
s("E", "letter with its place", [L(24, -5, 5), L(24, -5, 5)], 2, "The number is the place of the letter; the letter moves 5 places back.", True, "ln")
# medium
s("M", "three letters, three steps", [L(4, 4, 5), L(12, 2, 5), L(23, -3, 5)], 4, "The steps are + 4, + 2 and − 3.")
s("M", "three letters, three steps", [L(22, -4, 5), L(2, 5, 5), L(9, 1, 5)], 4, "The steps are − 4, + 5 and + 1.")
s("M", "three letters, steps over z", [L(10, 7, 5), L(17, 4, 5), L(26, 3, 5)], 4, "The steps are + 7, + 4 and + 3; after z go on with a.")
s("M", "three letters, steps over z", [L(5, -3, 6), L(16, 6, 6), L(8, 9, 6)], 5, "The steps are − 3, + 6 and + 9; before a comes z, after z comes a.")
s("M", "three letters, gap inside", [L(6, 3, 6), L(21, -2, 6), L(1, 5, 6)], 2, "The steps are + 3, − 2 and + 5.")
s("M", "three letters, gap inside", [L(24, -5, 6), L(11, 3, 6), L(15, 2, 6)], 3, "The steps are − 5, + 3 and + 2.")
s("M", "letters that stand together", [L(3, 3, 6), L(2, 3, 6), L(1, 3, 6)], 4, "Three neighbours of the alphabet, written backwards: cba, fed, ihg …")
s("M", "letters that stand together", [L(1, 4, 6), L(3, 4, 6), L(2, 4, 6)], 3, "Three neighbours with the last two exchanged; every letter moves 4 places.")
s("M", "two letters, steps that grow", [st(2, [1, 2, 3, 4, 5]), st(25, [-1, -2, -3, -4, -5])], 4, "The first letter moves + 1, + 2, + 3 …, the second − 1, − 2, − 3 …", True)
s("M", "two letters, steps that grow", [st(3, [2, 3, 4, 5, 6]), st(10, [1, 2, 3, 4, 5])], 3, "The steps grow by one: + 2, + 3, + 4 … and + 1, + 2, + 3 …", True)
s("M", "two letters, one step fixed, one growing", [L(5, 3, 6), st(1, [2, 3, 4, 5, 6])], 5, "The first letter moves + 3 each time, the second + 2, + 3, + 4 …", True)
s("M", "two letters, one step fixed, one growing", [st(26, [-1, -2, -3, -4, -5]), L(7, 4, 6)], 4, "The first letter moves − 1, − 2, − 3 …, the second + 4 each time.", True)
s("M", "one letter, two steps by turns", [st(3, [5, -2]*4)], 5, "The steps are + 5 and − 2 by turns.", True)
s("M", "one letter, two steps by turns", [st(20, [-6, 3]*4)], 4, "The steps are − 6 and + 3 by turns.")
s("M", "two series mixed", [[x for p in zip(L(1, 3, 5), L(26, -2, 5)) for x in p][:9]], 5, "Read every second letter: one series goes + 3, the other − 2.", True)
s("M", "two series mixed", [[x for p in zip(L(20, -4, 5), L(2, 5, 5)) for x in p][:9]], 6, "Read every second letter: one series goes − 4, the other + 5.")
s("M", "vowels with a second letter", [places("aeiou"), L(4, 3, 5)], 3, "The first letters are the vowels in order; the second letter moves 3 places.", True)
s("M", "vowels with a second letter", [L(22, -4, 5), places("uoiea")], 2, "The second letters are the vowels from the end; the first letter moves 4 places back.", True)
s("M", "letters on prime places", [PR[:8]], 4, "The places are the prime numbers 2, 3, 5, 7, 11, 13, 17, 19.", True)
s("M", "letters on prime places", [PR[2:9], L(9, 1, 7)], 5, "The first letters stand on the prime places 5, 7, 11, 13, 17, 19, 23; the second letter moves 1 place.", True)
s("M", "letters on square places", [[x*x for x in range(1, 6)], L(26, -4, 5)], 3, "The first letters stand on the places 1, 4, 9, 16, 25; the second letter moves 4 places back.", True)
s("M", "letters on square places", [L(5, 2, 5), [25, 16, 9, 4, 1]], 2, "The second letters stand on the places 25, 16, 9, 4, 1; the first letter moves 2 places.", True)
s("M", "letter and number with two steps", [L(2, 4, 6), L(50, -7, 6)], 4, "The letter moves 4 places, the number falls by 7.", True, "ln")
s("M", "letter and number with two steps", [L(11, 6, 6), L(90, -9, 6)], 3, "The number is written first in no term: the letter moves 6 places (after Z comes A), the number falls by 9.".replace("The number is written first in no term: the", "The"), True, "ln")
s("M", "letter, number, letter", [L(3, 2, 6), st(2, [3, 5, 7, 9, 11]), L(24, -3, 6)], 4, "The first letter moves + 2, the last letter − 3; the number grows by 3, 5, 7, 9, 11.", True, "lnl")
s("M", "letter, number, letter", [L(19, -3, 6), [2*3**i for i in range(6)], L(6, 4, 6)], 3, "The first letter moves − 3, the last letter + 4; the number is multiplied by 3.", True, "lnl")
s("M", "number is the square of the place", [st(2, [1, 2, 3, 4]), [x*x for x in st(2, [1, 2, 3, 4])]], 3, "The letter moves + 1, + 2, + 3, + 4 and the number is the square of its place.", True, "ln")
s("M", "number is the square of the place", [L(13, -2, 6), [x*x for x in L(13, -2, 6)]], 2, "The letter moves 2 places back and the number is the square of its place.", True, "ln")
s("M", "number is the sum of the places", [L(2, 3, 6), L(9, 1, 6), num(lambda a, b: a+b, L(2, 3, 6), L(9, 1, 6))], 3, "The number is the sum of the places of the two letters.", True, "lln")
s("M", "number is the sum of the places", [st(1, [1, 2, 3, 4, 5]), L(20, -2, 6), num(lambda a, b: a+b, st(1, [1, 2, 3, 4, 5]), L(20, -2, 6))], 4, "The number is the sum of the places of the two letters.", True, "lln")
s("M", "letters with a number that doubles", [L(1, 5, 6), [3*2**i for i in range(6)]], 4, "The letter moves 5 places and the number doubles.", True, "ln")
s("M", "letters with a number that doubles", [st(23, [-1, -2, -3, -4, -5]), [5*2**i for i in range(6)]], 3, "The letter moves − 1, − 2, − 3 … and the number doubles.", True, "ln")
s("M", "four letters, four steps", [L(1, 2, 5), L(13, 3, 5), L(26, -2, 5), L(18, -3, 5)], 3, "The steps are + 2, + 3, − 2 and − 3.")
s("M", "four letters, four steps", [L(7, 4, 5), L(5, 1, 5), L(19, -4, 5), L(14, 5, 5)], 4, "The steps are + 4, + 1, − 4 and + 5.")
s("M", "three letters, one step grows", [L(3, 3, 5), L(26, -5, 5), st(4, [1, 2, 3, 4])], 4, "The first two letters move + 3 and − 5, the last one + 1, + 2, + 3, + 4.")
s("M", "three letters, one step grows", [st(8, [2, 3, 4, 5]), L(16, 2, 5), L(21, -4, 5)], 4, "The first letter moves + 2, + 3, + 4, + 5; the others + 2 and − 4.")
s("M", "three opposite or fixed letters", [L(2, 3, 6), [13]*6, L(25, -3, 6)], 3, "The middle letter stays; the outer letters are opposites and move 3 places.")
s("M", "three opposite or fixed letters", [L(9, 2, 6), L(18, -2, 6), [20]*6], 4, "The last letter stays; the first two are opposites and move 2 places.")
s("M", "two letters, steps by turns", [st(2, [4, 1]*3), st(24, [-2, -3]*3)], 4, "The first letter moves + 4 and + 1 by turns, the second − 2 and − 3 by turns.", True)
s("M", "two letters, steps by turns", [st(10, [-3, 5]*3), st(5, [2, 3]*3)], 5, "The first letter moves − 3 and + 5 by turns, the second + 2 and + 3 by turns.", True)
# difficult
s("D", "three letters, all steps grow", [st(1, [1, 2, 3, 4, 5]), st(10, [2, 4, 6, 8, 10]), st(26, [-1, -3, -5, -7, -9])], 4, "The steps are + 1, + 2, + 3 …; + 2, + 4, + 6 … (over z); − 1, − 3, − 5 …")
s("D", "three letters, all steps grow", [st(20, [1, 3, 5, 7, 9]), st(9, [3, 4, 5, 6, 7]), st(25, [-2, -3, -4, -5, -6])], 4, "The steps are + 1, + 3, + 5 … (over z); + 3, + 4, + 5 … (over z); − 2, − 3, − 4 …")
s("D", "two series of pairs mixed", [[x for p in zip(L(3, 2, 4), L(26, -3, 4)) for x in p], [x for p in zip(L(22, -4, 4), L(5, 4, 4)) for x in p]], 6, "Read every second term: in one series the letters move + 2 and − 4, in the other − 3 and + 4.", True)
s("D", "two series of pairs mixed", [[x for p in zip(L(11, 3, 4), L(2, 5, 4)) for x in p], [x for p in zip(L(1, 6, 4), L(25, -2, 4)) for x in p]], 5, "Read every second term: in one series the letters move + 3 and + 6, in the other + 5 and − 2.", True)
s("D", "steps are prime numbers", [st(1, PR[:5]), st(26, [-x for x in (1, 2, 3, 4, 5)])], 4, "The first letter moves + 2, + 3, + 5, + 7, + 11 (primes, over Z), the second − 1, − 2, − 3 …", True)
s("D", "steps are prime numbers", [L(4, 3, 6), st(6, PR[1:6])], 5, "The first letter moves + 3; the second + 3, + 5, + 7, + 11, + 13 (primes, over Z).", True)
s("D", "number is the product of the places", [L(2, 1, 6), L(12, -2, 6), num(lambda a, b: a*b, L(2, 1, 6), L(12, -2, 6))], 4, "The number is the product of the places of the two letters.", True, "lln", [("FD28", "goes on with the last step, − 2, for the number"), ("FD10", "adds the places instead of multiplying")])
s("D", "number is the product of the places", [L(3, 2, 6), L(4, 1, 6), num(lambda a, b: a*b, L(3, 2, 6), L(4, 1, 6))], 3, "The number is the product of the places of the two letters.", True, "lln", [("IG16", "adds the places instead of multiplying")])
s("D", "letters over z with a number", [L(19, 9, 6), L(4, -5, 6), st(7, [4, 6, 8, 10, 12])], 4, "The letters move + 9 and − 5 over the end of the alphabet; the number grows by 4, 6, 8, 10, 12.", True, "lln")
s("D", "letters over z with a number", [L(23, 8, 6), st(15, [3, 5, 7, 9, 11]), L(120, -11, 6)], 3, "The letters move + 8 and + 3, + 5, + 7 … over the end of the alphabet; the number falls by 11.", True, "lln")
SIM = "tokens"; SKEL_BY_RULE = True
def core(x): return re.sub(r"^.*(?:mark\?|missing\?|\.)\s", " ", clean(x))
FRAME = "the sentence before the series is left out, the terms are compared"
