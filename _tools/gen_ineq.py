"""Inequality: chains and coded symbols. Generator derives relations with a path table; solver tries all orders of the letters."""
import re, itertools
from functools import lru_cache
from lrkit import Kit, clean
NAME = "Inequality"; SHORT = "ineq"; KIT = K = Kit(3); rng = K.rng
EASY_TEXT = "One chain, read between the two letters."
NOTE = "<b>All questions:</b> treat the statements as true. Read '≥' as 'greater than or equal to' and '≤' as 'less than or equal to'."
PATTERN = ("No pattern in this paper: 2024 Slot 1 LR did not ask Inequality. The set follows the usual CET forms: statements with two conclusions, coded symbols, either-or, "
           "and the sign or the statement that makes a relation true.")
SOLVER = "The solver gets only the text read back from the final PDF, decodes the symbols, tries every possible order of the letters (with equal values allowed) and keeps the orders in which all statements are true; a conclusion follows when it is true in all of them"
SG = [">", "≥", "=", "≤", "<"]; OPP = {">": "<", "<": ">", "≥": "≤", "≤": "≥", "=": "="}; NEG = {">": "≤", "<": "≥", "≥": "<", "≤": ">"}
WORDS = {">": "greater than", "<": "smaller than", "=": "equal to", "≥": "greater than or equal to", "≤": "smaller than or equal to"}
# ---- generator side: best relation through the chain (path closure)
def table(st):
    L = sorted({x for a, s, b in st for x in (a, b)}); R = {}
    def up(a, b, strict):
        if a != b and (R.get((a, b)) is None or (strict and not R[a, b])): R[a, b] = strict; return True
        return False
    for a, s, b in st:
        if s in ">≥=": up(a, b, s == ">")
        if s in "<≤=": up(b, a, s == "<")
    ch = True
    while ch:
        ch = False
        for (a, b), x in list(R.items()):
            for c in L:
                if (b, c) in R and a != c: ch |= up(a, c, x or R[b, c])
    return R
def rel(R, a, b):
    """strongest sign known between a and b, or None"""
    g, l = R.get((a, b)), R.get((b, a))
    if g is not None and l is not None: return "="
    if g is not None: return ">" if g else "≥"
    if l is not None: return "<" if l else "≤"
IMP = {">": ">≥", "≥": "≥", "=": "=≥≤", "≤": "≤", "<": "<≤", None: ""}
def foll(R, c): return c[1] in IMP[rel(R, c[0], c[2])]
# ---- solver side: weak orders by brute force
@lru_cache(None)
def orders(n): return [v for v in itertools.product(range(n), repeat=n) if set(v) == set(range(max(v)+1))]
TST = {">": lambda a, b: a > b, "<": lambda a, b: a < b, "=": lambda a, b: a == b, "≥": lambda a, b: a >= b, "≤": lambda a, b: a <= b}
def worlds(st):
    L = sorted({x for a, s, b in st for x in (a, b)})
    return [dict(zip(L, v)) for v in orders(len(L)) if all(TST[s](v[L.index(a)], v[L.index(b)]) for a, s, b in st)]
def holds(W, c): return all(TST[c[1]](w[c[0]], w[c[2]]) for w in W)
def parse(t, dec=None):
    out = []
    for part in re.split(r"[,;]| and ", t):
        tk = re.findall(r"[A-Z]|[>≥=≤<@#$%&*]", part)
        for i in range(0, len(tk)-2, 2): out.append((tk[i], (dec or {}).get(tk[i+1], tk[i+1]), tk[i+2]))
    return out
WF = {v: k for k, v in WORDS.items()}; FO = "greater than or equal to|smaller than or equal to|greater than|smaller than|equal to"
NGF = {"not greater than": "≤", "not smaller than": "≥", "neither greater than nor smaller than": "=", "neither smaller than nor equal to": ">", "neither greater than nor equal to": "<"}
def legend(t): return {a: {**WF, **NGF}[b] for a, b in re.findall(r"'P (\S) Q' means P is (neither \w+ than nor (?:equal to|smaller than|greater than)|not \w+ than|"+FO+r") Q", t)}
OPT = ["Only conclusion I follows", "Only conclusion II follows", "Either I or II follows", "Neither I nor II follows", "Both I and II follow"]
def verdict(W, c1, c2):
    a, b = holds(W, c1), holds(W, c2)
    if a and b: return OPT[4]
    if a: return OPT[0]
    if b: return OPT[1]
    return OPT[2] if {c1[0], c1[2]} == {c2[0], c2[2]} and all(TST[c1[1]](w[c1[0]], w[c1[2]]) != TST[c2[1]](w[c2[0]], w[c2[2]]) for w in W) else OPT[3]
two = lambda m, o, dec=None: [x for x in o.values() if x == verdict(worlds(parse(m["s"], dec)), parse(m["a"], dec)[0], parse(m["b"], dec)[0])]
C2 = r"Conclusions?: I\. (?P<a>[^.]+?) II\. (?P<b>[^.]+?)(?: |$)*$"
# ---------------- building
LET = "ABCDEFGHJKLMNPQRSTUVWXYZ"; seen = set()
def letters(n): return rng.sample(LET, n)
def chain(L, S): return "".join(L[0:1])+"".join(f" {s} {x}" for s, x in zip(S, L[1:]))
def cst(L, S): return [(a, s, b) for a, s, b in zip(L, S, L[1:])]
f3 = lambda c: " ".join(c)
def why(R, c, st):
    r = rel(R, c[0], c[2])
    if foll(R, c): return f"{f3(c)} is true, because the statements give {c[0]} {r} {c[2]}."
    if r and (c[1] == NEG.get(r) or c[1] == OPP[r] and r in "<>" or {c[1], r} in ({"=", ">"}, {"=", "<"}) and r != "=" or r == "=" and c[1] in "<>" or (r, c[1]) in ((">", "≤"), ("<", "≥"))): return f"{f3(c)} is false: the statements give {c[0]} {r} {c[2]}."
    if r: return f"{f3(c)} is not certain: the statements give only {c[0]} {r} {c[2]}."
    return f"{f3(c)} is not certain: the signs between {c[0]} and {c[2]} do not all point the same way."
def key2(R, c1, c2):
    a, b = foll(R, c1), foll(R, c2)
    if a or b: return OPT[4] if a and b else OPT[0] if a else OPT[1]
    if (c2[0], c2[2]) == (c1[2], c1[0]): c2 = (c1[0], OPP[c2[1]], c1[2])
    if (c1[0], c1[2]) == (c2[0], c2[2]):
        s = {c1[1], c2[1]}; r = rel(R, c1[0], c1[2])
        if (r == "≥" and s == {">", "="}) or (r == "≤" and s == {"<", "="}) or (r is None and c2[1] == NEG.get(c1[1])): return OPT[2]
    return OPT[3]
def wrong2(R, c1, c2, key):
    a, b = foll(R, c1), foll(R, c2); w = []
    for x, (p, q) in zip(OPT, ((1, 0), (0, 1), (None, None), (0, 0), (1, 1))):
        if x == key: continue
        if x == OPT[2]: w.append((x, "one of them follows for certain, so this is not an either-or case" if a or b else "the two conclusions are about different letters, so they are no pair" if {c1[0], c1[2]} != {c2[0], c2[2]} else "the two conclusions leave a third case open")); continue
        if key == OPT[2]: w.append((x, "misses that one of the two must be true: together they cover every case" if x == OPT[3] else "takes a possible case as certain")); continue
        e = []
        for n, g, h in (("I", p, a), ("II", q, b)):
            if g and not h: e.append(f"takes {n} as certain")
            if h and not g: e.append(f"misses {n}")
        w.append((x, " and ".join(e)))
    return w
def pick(make, want, n=4000):
    """make() -> (statements, c1, c2); looks for the wanted verdict"""
    for _ in range(n):
        st, c1, c2 = make()
        if c1 == c2 or (c1[0], c1[2]) == (c2[2], c2[0]) and c1[1] == OPP[c2[1]]: continue
        R = table(st)
        if len(worlds(st)) and key2(R, c1, c2) == want and verdict(worlds(st), c1, c2) == want: return st, c1, c2, R
    raise AssertionError("no case "+want)
def rc(L, far=2, eo=False):
    i, j = sorted(rng.sample(range(len(L)), 2))
    while j-i < far: i, j = sorted(rng.sample(range(len(L)), 2))
    a, b = (L[i], L[j]) if rng.random() < .5 else (L[j], L[i]); return (a, rng.choice([">", "<", "≥", "≤", "="]), b)
CNT = {o: 0 for o in OPT}
def nextkey(allow=OPT):
    k = min(allow, key=lambda o: (CNT[o], rng.random())); CNT[k] += 1; return k
def add2(d, concept, stem, st, c1, c2, R, dec="", sh=f3):
    K.add(d, concept, stem, key2(R, c1, c2), wrong2(R, c1, c2, key2(R, c1, c2)), dec+"I: "+why(R, c1, st)+" II: "+why(R, c2, st)+(" But one of the two must be true, so either I or II follows." if key2(R, c1, c2) == OPT[2] else ""), "two conclusions")
SA = [">", ">", "≥", "=", "<", "≤"]
def mk(n, far=2, signs=None, eo=False):
    def f():
        L = letters(n); S = signs() if signs else [rng.choice(SA) for _ in range(n-1)]; c1 = rc(L, far); c2 = (c1[0], rng.choice(">=<≥≤"), c1[2]) if eo else rc(L, far); f.L, f.S = L, S; return cst(L, S), c1, c2
    return f
down = lambda n: lambda: [rng.choice([">", "≥", "="]) for _ in range(n-1)] if rng.random() < .5 else [rng.choice(["<", "≤", "="]) for _ in range(n-1)]
# E1 one chain of four, all one way
def one(d, concept, text, n, sg=None, far=2, eo=False, allow=OPT):
    k = nextkey(allow); f = mk(n, far, sg, eo or k == OPT[2]); st, c1, c2, R = pick(f, k); add2(d, concept, text.format(s=chain(f.L, f.S), a=f3(c1), b=f3(c2)), st, c1, c2, R)
for _ in range(2): one("E", "one chain, one way", "Statement: {s}. Conclusions: I. {a} II. {b}", 4, down(4))
@K.rule(r"^Statement: (?P<s>[^.]+)\. "+C2)
def _(m, o, d, x): return two(m, o)
# E2 relation between two letters
def relq(d, concept, text, n, sg, want):
    for _ in range(4000):
        L = letters(n); S = sg(); R = table(cst(L, S)); r = rel(R, L[0], L[-1])
        if r == want and (r is None or len(set(S)) > 1): break
    else: raise AssertionError(concept)
    sh = lambda r: f"{L[0]} {r} {L[-1]}" if r else "No relation is certain"; ws = {">": "takes the strict sign from the wrong side" , "<": "reads the chain in the wrong direction", "=": "looks only at the equal signs", "≥": "keeps the 'or equal', although the chain has a strict sign", "≤": "keeps the 'or equal' in the wrong direction", None: "gives up, although all signs point the same way"}
    if want in ("≥", "≤"): ws[{"≥": ">", "≤": "<"}[want]] = "takes a strict sign, although all letters may be equal"; ws[{"≥": "<", "≤": ">"}[want]] = "reads the chain in the wrong direction"
    if want == "<": ws[">"] = "reads the chain in the wrong direction"; ws["≤"] = "keeps the 'or equal', although the chain has a strict sign"; ws["≥"] = "keeps the 'or equal' in the wrong direction"
    if want is None: ws = {s: "two signs of the chain point in opposite directions, so this is not certain" for s in SG}
    K.add(d, concept, text.format(s=chain(L, S), a=L[0], b=L[-1]), sh(want), [(sh(s), ws[s]) for s in sorted([">", "≥", "=", "≤", "<"]+([None] if want else []), key=lambda s: (s is not None and want is not None, rng.random())) if s != want], (f"All signs from {L[0]} to {L[-1]} point the same way; "+("there is a strict sign, so the result is strict" if want in "<>" else "there is no strict sign, so 'or equal' stays")+f": {L[0]} {want} {L[-1]}." if want else f"Between {L[0]} and {L[-1]} there are signs in both directions, so nothing is certain."), "relations")
def relsolve(m, o, dec=None):
    st = parse(m["s"], dec); W = worlds(st); a, b = m["a"], m["b"]; s = [x for x in (">", "<", "=") if holds(W, (a, x, b))] or [x for x in ("≥", "≤") if holds(W, (a, x, b))]
    return f"{a} {s[0]} {b}" if s else "No relation is certain"
for w in (">", "≤"): relq("E", "relation between the ends of a chain", "Given that {s}, which relation between {a} and {b} is certain?", 4, down(4), w)
@K.rule(r"^Given that (?P<s>[^?]+), which relation between (?P<a>\w) and (?P<b>\w) is certain")
def _(m, o, d, x): return relsolve(m, o)
# E3 largest / smallest
for big in (1, 0):
    L = letters(5); S = [">", ">", "<", "<"]; st = [(L[0], ">", L[1]), (L[2], "<", L[1]), (L[3], ">", L[0]), (L[4], "<", L[2])] if big else [(L[0], "<", L[1]), (L[2], ">", L[1]), (L[3], "<", L[0]), (L[4], ">", L[2])]
    r = L[3]; K.add("E", "largest or smallest of five", f"Five numbers satisfy {', '.join(map(f3, st))}. Which of them is the {'largest' if big else 'smallest'}?", r, [(L[4], f"is the {'smallest' if big else 'largest'}"), (L[0], f"{r} {'>' if big else '<'} {L[0]}"), (L[1], f"{L[0]} is {'larger' if big else 'smaller'} than {L[1]}"), (L[2], f"{L[1]} is {'larger' if big else 'smaller'} than {L[2]}")], "One chain: "+(" > " if big else " < ").join([L[3], L[0], L[1], L[2], L[4]])+".", "letters")
@K.rule(r"^Five numbers satisfy (?P<s>[^.]+)\. Which of them is the (?P<k>largest|smallest)")
def _(m, o, d, x): W = worlds(parse(m["s"])); f = max if m["k"] == "largest" else min; return [v for v in o.values() if all(w[v] == f(w.values()) and list(w.values()).count(w[v]) == 1 for w in W)]
# E4 words into one conclusion
for w in (">", "<"):
    L = letters(3); s1, s2 = (("=", ">") if w == ">" else ("<", "=")); R = table(cst(L, [s1, s2])); K.add("E", "statement in words", f"{L[0]} is {WORDS[s1]} {L[1]}, and {L[1]} is {WORDS[s2]} {L[2]}. What follows for {L[0]} and {L[2]}?", f"{L[0]} {w} {L[2]}", [(f"{L[0]} {OPP[w]} {L[2]}", "reads the relation in the wrong direction"), (f"{L[0]} = {L[2]}", "looks only at the equal pair"), (f"{L[0]} {'≥' if w == '>' else '≤'} {L[2]}", "keeps an 'or equal' that is not there"), ("Nothing is certain", "does not put the equal value in")], f"{L[0]} {s1} {L[1]} {s2} {L[2]} gives {L[0]} {w} {L[2]}.", "relations")
@K.rule(r"^(\w) is ("+FO+r") (\w), and (\w) is ("+FO+r") (\w)\. What follows for")
def _(m, o, d, x): W = worlds([(m[1], WF[m[2]], m[3]), (m[4], WF[m[5]], m[6])]); return next(f"{m[1]} {s} {m[6]}" for s in "><=" if holds(W, (m[1], s, m[6])))
# E5 coded single
CODES = ["@#$%&", "#@&$%", "%&@#$", "&$#%@", "$%&@#"]
def leg(code, sg=">≥=≤<", neg=False):
    inv = {v: k for k, v in NGF.items()}; return "; ".join(f"'P {c} Q' means P is {(inv if neg else WORDS)[s]} Q" for c, s in zip(code, sg))
for i, w in enumerate((">", "<")):
    code = CODES[i][:3]; dec = dict(zip(code, ">=<")); enc = {v: k for k, v in dec.items()}; L = letters(4); S = {">": [">", "=", ">"], "<": ["<", "<", "="]}[w]
    K.add("E", "one coded chain", f"{leg(code, '>=<')}. If {chain(L, [enc[s] for s in S])}, which statement is true?", f"{L[0]} {enc[w]} {L[3]}", [(f"{L[0]} {enc[OPP[w]]} {L[3]}", "decodes the sign the wrong way round"), (f"{L[0]} {enc['=']} {L[3]}", "looks only at the equal pair"), (f"{L[2]} {enc[w]} {L[0]}", "takes the two letters in the wrong order"), (f"{L[3]} {enc[w]} {L[1]}", "takes the last letter first")], f"Decoded: {chain(L, S)}. So {L[0]} {w} {L[3]}, which is written {L[0]} {enc[w]} {L[3]}.", "coded relations")
@K.rule(r"(?P<l>'P \S Q' means.*) Q\. If (?P<s>[^,]+), which statement is true")
def _(m, o, d, x): dec = legend(m.string); W = worlds(parse(m["s"], dec)); return [v for v in o.values() if holds(W, parse(v, dec)[0])]
# ---------------- medium: two conclusions, many dresses
for _ in range(2): one("M", "chain of five with mixed signs", "Study the statement {s}. Decide which conclusion is certain. Conclusions: I. {a} II. {b}", 5)
@K.rule(r"^Study the statement (?P<s>[^.]+)\. .*?"+C2)
def _(m, o, d, x): return two(m, o)
for _ in range(2): one("M", "chain of six", "The relation between six numbers is {s}. What can be said about the two conclusions? Conclusions: I. {a} II. {b}", 6, None, 3)
@K.rule(r"^The relation between six numbers is (?P<s>[^.]+)\. .*?"+C2)
def _(m, o, d, x): return two(m, o)
def multi(d, concept, text, shape, allow=OPT):
    """several statements that share a letter"""
    k = nextkey(allow)
    def f():
        parts = shape(); st = [x for L, S in parts for x in cst(L, S)]; A = sorted({x for L, _ in parts for x in L}); f.s = ", ".join(chain(L, S) for L, S in parts)
        c1 = (rng.choice(parts[0][0]), rng.choice(">=<≥≤"), rng.choice(parts[-1][0])); c2 = (c1[0], rng.choice(">=<≥≤"), c1[2]) if k == OPT[2] else (rng.choice(parts[-1][0]), rng.choice(">=<≥≤"), rng.choice(parts[0][0]))
        return (st, c1, c2) if c1[0] != c1[2] and c2[0] != c2[2] else (st, c1, c1)
    st, c1, c2, R = pick(f, k); add2(d, concept, text.format(s=f.s, a=f3(c1), b=f3(c2)), st, c1, c2, R)
rs = lambda n: [rng.choice(SA) for _ in range(n)]
def twoS(): L = letters(5); return [(L[:3], rs(2)), ([L[3], L[2], L[4]], rs(2))]
def threeS(): L = letters(5); return [([L[0], L[1]], rs(1)), ([L[2], L[1]], rs(1)), ([L[2], L[3], L[4]], rs(2))]
def twoL(): L = letters(6); return [(L[:4], rs(3)), ([L[4], L[1], L[5]], rs(2))]
for _ in range(2): multi("M", "two statements with a common letter", "Statements: {s}. Conclusions: I. {a} II. {b}", twoS)
@K.rule(r"^Statements: (?P<s>[^.]+)\. "+C2)
def _(m, o, d, x): return two(m, o)
for _ in range(2): multi("M", "three short statements", "Three facts are known: {s}. Which conclusion follows from them? Conclusions: I. {a} II. {b}", threeS)
@K.rule(r"^Three facts are known: (?P<s>[^.]+)\. .*?"+C2)
def _(m, o, d, x): return two(m, o)
for _ in range(2): multi("M", "long and short statement", "Join the two statements before you decide: {s}. Conclusions: I. {a} II. {b}", twoL)
@K.rule(r"^Join the two statements before you decide: (?P<s>[^.]+)\. "+C2)
def _(m, o, d, x): return two(m, o)
def coded(d, concept, text, n, sg=">≥=≤<", neg=False, shape=None, allow=OPT, ci=[0]):
    k = nextkey(allow); ci[0] += 1; code = CODES[ci[0] % 5]; dec = dict(zip(code, sg)); enc = {v: q for q, v in dec.items()}
    f = mk(n, 2, None, k == OPT[2]) if not shape else None
    if shape:
        parts = None
        def f():
            p = shape(); st = [x for L, S in p for x in cst(L, S)]; f.p = p; c1 = (rng.choice(p[0][0]), rng.choice(">=<≥≤"), rng.choice(p[-1][0])); c2 = (c1[0], rng.choice(">=<≥≤"), c1[2]) if k == OPT[2] else (rng.choice(p[-1][0]), rng.choice(">=<≥≤"), rng.choice(p[0][0])); return (st, c1, c2) if c1[0] != c1[2] and c2[0] != c2[2] else (st, c1, c1)
    st, c1, c2, R = pick(f, k); P_ = f.p if shape else [(f.L, f.S)]; sc = ", ".join(chain(L, [enc[s] for s in S]) for L, S in P_); e = lambda c: f"{c[0]} {enc[c[1]]} {c[2]}"
    add2(d, concept, text.format(l=leg(code, sg, neg), s=sc, a=e(c1), b=e(c2)), st, c1, c2, R, "Decoded: "+", ".join(chain(L, S) for L, S in P_)+". ")
for _ in range(2): coded("M", "coded chain", "{l}. Statement: {s}. Conclusions: I. {a} II. {b}", 4)
for _ in range(2): coded("M", "code with negative words", "In a code, {l}. The statement reads {s}. Conclusions: I. {a} II. {b}", 4, ">≥=≤<", True)
for _ in range(2): coded("D", "two coded statements with negative words", "Each symbol stands for a relation: {l}. Take these as true: {s}. Conclusions: I. {a} II. {b}", 0, ">≥=≤<", True, twoS)
@K.rule(r"means P is .*? Q\. (?:Statement:|The statement reads|Take these as true:) (?P<s>[^.]+)\. "+C2)
def _(m, o, d, x): return two(m, o, legend(m.string))
for _ in range(2): one("M", "either-or with the same two letters", "It is known that {s}. Look at the conclusions as a pair. Conclusions: I. {a} II. {b}", 5, None, 2, True, [OPT[2], OPT[3]])
@K.rule(r"^It is known that (?P<s>[^.]+)\. .*?"+C2)
def _(m, o, d, x): return two(m, o)
# sign to be filled in
def fill(d, concept, text, sh):
    for _ in range(8000):
        L = letters(5); S = [rng.choice(SA) for _ in range(4)]; h = rng.choice([1, 2]); c = (L[0], rng.choice("><"), L[4]); ok = [s for s in SG if c[1] in IMP[rel(table(cst(L, S[:h]+[s]+S[h+1:])), c[0], c[2])]]
        if len(ok) == 1 and len(set(S[:h]+S[h+1:])) > 1 and (ok[0] == '>') == bool(sh): break
    else: raise AssertionError(concept)
    c = c if sh else (L[4], OPP[c[1]], L[0]); r = ok[0]; s = chain(L, S[:h]+["__"]+S[h+1:]); T = {x: rel(table(cst(L, S[:h]+[x]+S[h+1:])), L[0], L[4]) for x in SG}
    K.add(d, concept, text.format(s=s, c=f3(c)), r, [(x, f"with {x} the chain gives "+(f"only {L[0]} {T[x]} {L[4]}" if T[x] else f"no certain relation between {L[0]} and {L[4]}")) for x in SG if x != r], f"The other signs {'have no strict sign, so the gap must bring it' if r in '<>' else 'must not be turned round by the gap'}: with {r} the chain gives {L[0]} {T[r]} {L[4]}. Every other sign leaves it open.", "signs")
for sh in (1, 0): fill("M", "missing sign", "Which sign must stand in the gap of {s} so that {c} is certain?", sh)
@K.rule(r"^Which sign must stand in the gap of (?P<s>.+?) so that (?P<c>.+?) is certain")
def _(m, o, d, x): c = parse(m["c"])[0]; return [v for v in o.values() if holds(worlds(parse(m["s"].replace("__", v))), c)]
# which conclusion follows / does not
def five(d, concept, text, n, neg, shape=None):
    for _ in range(6000):
        if shape: p = shape()
        else: L = letters(n); p = [(L, rs(n-1))]
        st = [x for a, S in p for x in cst(a, S)]; R = table(st); A = sorted({x for a, _ in p for x in a}); adj = {frozenset((a, b)) for a, s, b in st}
        C = [(a, s, b) for a, b in itertools.permutations(A, 2) for s in "><≥≤=" if frozenset((a, b)) not in adj]; Y = [c for c in C if foll(R, c)]; N = [c for c in C if not foll(R, c) and not foll(R, (c[0], OPP[c[1]], c[2]))]
        g = lambda S: {frozenset((c[0], c[2])): c for c in rng.sample(S, len(S))}
        y, nn = list(g(Y).values()), list(g(N).values())
        if neg and len(y) >= 4 and nn: r, w = nn[0], y[:4]; break
        if not neg and y and len(nn) >= 4: r, w = y[0], nn[:4]; break
    else: raise AssertionError(concept)
    s = ", ".join(chain(a, S) for a, S in p); K.add(d, concept, text.format(s=s), f3(r), [(f3(c), why(R, c, st).rstrip(".")) for c in w], why(R, r, st)+(" The other four are certain." if neg else " None of the others is certain."), "relations")
for _ in range(2): five("M", "which relation is certain", "If {s}, which of the following is definitely true?", 5, 0)
@K.rule(r"^If (?P<s>[^?]+), which of the following is definitely true")
def _(m, o, d, x): W = worlds(parse(m["s"])); return [v for v in o.values() if holds(W, parse(v)[0])]
for _ in range(2): five("M", "which relation is not certain", "Four of these relations are certain when {s}. Which one is not?", 6, 1)
@K.rule(r"^Four of these relations are certain when (?P<s>[^?]+?)\. Which one is not")
def _(m, o, d, x): W = worlds(parse(m["s"])); return [v for v in o.values() if not holds(W, parse(v)[0])]
for _ in range(2): five("M", "relation from two statements", "Two statements are true: {s}. Choose the relation that must hold.", 0, 0, twoS)
@K.rule(r"^Two statements are true: (?P<s>[^.]+)\. Choose the relation that must hold")
def _(m, o, d, x): W = worlds(parse(m["s"])); return [v for v in o.values() if holds(W, parse(v)[0])]
# which chain gives a conclusion
def which(d, concept, text, neg):
    for _ in range(9000):
        L = letters(4); w = rng.choice("><"); c = (L[0], w, L[3]); pool = {tuple(S): rel(table(cst(L, S)), L[0], L[3]) for S in itertools.product(SG, repeat=3) if len(set(S)) > 1}
        y = [S for S, r in pool.items() if r == w]; n = [S for S, r in pool.items() if r != w]; n.sort(key=lambda S: (pool[S] in (OPP[w], None) and rng.random() < .6, rng.random()))
        r, ws = (n[0], rng.sample(y, 4)) if neg else (rng.choice(y), n[:4]); break
    sh = lambda S: chain(L, S); say = lambda S: f"gives {L[0]} {pool[S]} {L[3]}" if pool[S] else f"has signs in both directions between {L[0]} and {L[3]}"
    K.add(d, concept, text.format(c=f3(c)), sh(r), [(sh(S), say(S)) for S in ws], f"{sh(r)} {say(r)}"+(f"; the other four give {f3(c)}." if neg else "; no other chain makes it certain."), "chains")
for _ in range(2): which("M", "chain that gives a conclusion", "Which of these statements makes {c} certain?", 0)
@K.rule(r"^Which of these statements makes (?P<c>.+?) certain")
def _(m, o, d, x): return [v for v in o.values() if holds(worlds(parse(v)), parse(m["c"])[0])]
for _ in range(2): which("M", "chain that does not give a conclusion", "{c} follows from four of these statements. From which one does it not follow?", 1)
@K.rule(r"^(?P<c>\w \S \w) follows from four of these statements")
def _(m, o, d, x): return [v for v in o.values() if not holds(worlds(parse(v)), parse(m["c"])[0])]
# no relation / relation of inner letters
relq("M", "relation in a longer chain", "From {s} find the strongest certain relation of {a} to {b}.", 6, down(6), "<"); relq("M", "relation in a longer chain", "From {s} find the strongest certain relation of {a} to {b}.", 6, lambda: rs(5), None)
@K.rule(r"^From (?P<s>.+?) find the strongest certain relation of (?P<a>\w) to (?P<b>\w)")
def _(m, o, d, x): return relsolve(m, o)
# number of certain conclusions
WN = ["None", "One", "Two", "Three", "Four", "Five"]
def howmany(d, concept, text, n, k, m_):
    for _ in range(9000):
        L = letters(n); S = rs(n-1); st = cst(L, S); R = table(st); C = [(a, rng.choice(">=<≥≤"), b) for a, b in rng.sample([p for p in itertools.permutations(L, 2) if abs(L.index(p[0])-L.index(p[1])) > 1], m_)]
        if sum(foll(R, c) for c in C) == k and len({frozenset((c[0], c[2])) for c in C}) == m_ and len(set(S)) > 1: break
    else: raise AssertionError(concept)
    eq = sum(1 for c in C if not foll(R, c) and {c[1], rel(R, c[0], c[2])} in ({">", "≥"}, {"<", "≤"}))
    K.add(d, concept, text.format(s=chain(L, S), c=", ".join(f3(c) for c in C)), WN[k], ([(WN[k+eq], "also counts a strict sign where 'or equal' is possible")] if eq and k+eq <= m_ else [])+[(WN[i], "counts too many" if i > k else "misses at least one that is certain") for i in sorted(range(m_+1), key=lambda i: abs(i-k)) if i != k], " ".join(why(R, c, st) for c in C), "number words")
howmany("M", "number of certain relations", "How many of the relations {c} are certain if {s}?", 5, 2, 4); howmany("M", "number of certain relations", "How many of the relations {c} are certain if {s}?", 5, 3, 4)
@K.rule(r"^How many of the relations (?P<c>.+?) are certain if (?P<s>[^?]+)")
def _(m, o, d, x): W = worlds(parse(m["s"])); return WN[sum(holds(W, c) for c in parse(m["c"]))]
# words, heights
PN = ["Asha", "Bimal", "Charu", "Dev", "Esha", "Farid", "Gita", "Hari", "Indu", "Jatin"]
def heights(d, concept, rev):
    n = rng.sample(PN, 4); A_ = "taller than" if not rev else "older than"; B_ = "shorter than" if not rev else "younger than"; S = [">", "≥", ">"] if not rev else ["<", "≤", "="]
    tx = {">": A_, "<": B_, "≥": f"not {B_}", "≤": f"not {A_}", "=": "as tall as" if not rev else "as old as"}; s = "; ".join(f"{a} is {tx[x]} {b}" for a, x, b in zip(n, S, n[1:])); r = f"{n[0]} is {tx['<' if rev else '>']} {n[3]}"
    K.add(d, concept, f"{s}. Which of the following is certain?", r, [(f"{n[3]} is {tx['<' if rev else '>']} {n[0]}", "turns the relation round"), (f"{n[1]} is {tx['<' if rev else '>']} {n[2]}", f"'not {A_ if rev else B_}' also allows an equal value"), (f"{n[2]} is {tx['=']} {n[0]}", "ignores the strict sign"), (f"{n[2]} is {tx['=']} {n[1]}", "equal is possible but not certain"), (f"{n[2]} is {tx['<' if rev else '>']} {n[0]}", "reads the chain from the wrong end")], f"In signs: {n[0]} {S[0]} {n[1]} {S[1]} {n[2]} {S[2]} {n[3]}. All signs point the same way and one is strict.", "sentences")
heights("M", "comparison in words", 0); heights("M", "comparison in words", 1)
WM = {"taller than": ">", "older than": ">", "shorter than": "<", "younger than": "<", "not shorter than": "≥", "not younger than": "≥", "not taller than": "≤", "not older than": "≤", "as tall as": "=", "as old as": "="}
def wp(t): return [(a, WM[r], b) for a, r, b in re.findall(r"([A-Z]\w+) is ((?:not )?\w+ than|as \w+ as) ([A-Z]\w+)", t)]
@K.rule(r"^(?P<s>[A-Z]\w+ is [^.]+)\. Which of the following is certain")
def _(m, o, d, x): W = worlds(wp(m["s"])); return [v for v in o.values() if holds(W, wp(v)[0])]
# possible but not certain / impossible
def imposs(d, concept, text):
    for _ in range(9000):
        L = letters(5); S = rs(4); st = cst(L, S); W = worlds(st); R = table(st); C = [(a, s, b) for a, b in itertools.combinations(L, 2) for s in "><=" if L.index(b)-L.index(a) > 1]; no = [c for c in C if not any(TST[c[1]](w[c[0]], w[c[2]]) for w in W)]; may = [c for c in C if c not in no]
        if no and len({(c[0], c[2]) for c in may}) >= 4 and len(set(S)) > 2: break
    else: raise AssertionError(concept)
    r = rng.choice(no); u = list({(c[0], c[2]): c for c in rng.sample(may, len(may)) if (c[0], c[2]) != (r[0], r[2])}.values()); u += [c for c in may if c not in u and (c[0], c[2]) != (r[0], r[2])]
    K.add(d, concept, text.format(s=chain(L, S)), f3(r), [(f3(c), "is certain" if foll(R, c) else "is possible, although it is not certain") for c in u], f"The statement gives {r[0]} {rel(R, r[0], r[2])} {r[2]}, so {f3(r)} is impossible.", "relations")
for _ in range(2): imposs("M", "relation that cannot be true", "Suppose {s}. Which of these can never be true?")
@K.rule(r"^Suppose (?P<s>[^.]+)\. Which of these can never be true")
def _(m, o, d, x): W = worlds(parse(m["s"])); return [v for v in o.values() if not any(TST[c[1]](w[c[0]], w[c[2]]) for c in parse(v)[:1] for w in W)]
# two gaps? order of letters that fits
def order5(d, concept, text, up):
    L = letters(5); st = [(L[1], "<", L[0]), (L[1], ">", L[2]), (L[3], "<", L[2]), (L[3], ">", L[4])]; seq = L if not up else L[::-1]; sh = lambda q: ", ".join(q); q = seq[:]
    sw = lambda i: sh(q[:i]+[q[i+1], q[i]]+q[i+2:]); st2 = [st[i] for i in (2, 0, 3, 1)]
    K.add(d, concept, text.format(s=", ".join(map(f3, st2))), sh(q), [(sh(q[::-1]), "gives the opposite order"), (sw(0), f"{q[0]} and {q[1]} are exchanged"), (sw(1), f"{q[1]} and {q[2]} are exchanged"), (sw(3), f"{q[3]} and {q[4]} are exchanged")], "One chain: "+" > ".join(L)+".", "orders")
order5("M", "arranging by size", "Arrange from the largest to the smallest: {s}.", 0); order5("M", "arranging by size", "Arrange in rising order, the smallest first: {s}.", 1)
@K.rule(r"^Arrange (?P<k>from the largest|in rising order).*?: (?P<s>.+)\.$")
def _(m, o, d, x): W = worlds(parse(m["s"])); assert len(W) == 1; w = W[0]; return ", ".join(sorted(w, key=lambda c: w[c]*(1 if "rising" in m["k"] else -1)))
def same(d, concept, text):
    for _ in range(9000):
        L = letters(4); S = rs(3); R = table(cst(L, S))
        if len(set(S)) == 3 and "=" not in S and not all(rel(R, a, b) for a, b in itertools.combinations(L, 2)): break
    rv = lambda L, S: (L[::-1], [OPP[s] for s in S[::-1]]); good = rv(L, S); bad = [((L[::-1], S[::-1]), "turns the letters round but not the signs"), ((L, [OPP[s] for s in S]), "turns the signs but not the letters"), ((good[0], [good[1][0], S[1], good[1][2]]), "forgets to turn the middle sign"), ((good[0], [{">": "≥", "≥": ">", "<": "≤", "≤": "<"}[good[1][0]]]+good[1][1:]), "changes a strict sign and an 'or equal' sign")]
    K.add(d, concept, text.format(s=chain(L, S)), chain(*good), [(chain(*x), y) for x, y in bad]+[(chain(good[0], good[1][:2]+[S[0]]), "forgets to turn the last sign")], f"Read the chain from right to left and turn every sign: {chain(*good)}.", "chains")
for _ in range(2): same("M", "same statement read backwards", "Which of these says exactly the same as {s}?")
@K.rule(r"^Which of these says exactly the same as (?P<s>[^?]+)")
def _(m, o, d, x): f = lambda t: sorted(tuple(sorted(w.items())) for w in worlds(parse(t))); W = f(m["s"]); return [v for v in o.values() if f(v) == W]
# ---------------- difficult
def threeL(): L = letters(6); return [(L[:3], rs(2)), ([L[3], L[1]], rs(1)), ([L[4], L[3], L[5]], rs(2))]
for _ in range(2): multi("D", "three statements, six letters", "Combine all three statements {s} and test both conclusions. Conclusions: I. {a} II. {b}", threeL)
@K.rule(r"^Combine all three statements (?P<s>.+?) and test both conclusions\. "+C2)
def _(m, o, d, x): return two(m, o)
def extra(d, concept, text):
    for _ in range(9000):
        L = letters(5); S1, S2 = rs(1), rs(1); A_, B_ = [L[0], L[1]], [L[2], L[3]]; st = cst(A_, S1)+cst(B_, S2); c = (L[0], rng.choice("><"), L[3]); O = [(a, s, b) for a in A_ for b in B_ for s in ">≥=≤<" if (a, b) != (c[0], c[2])]
        ok = [q for q in O if foll(table(st+[q]), c)]
        if ok and c[1] not in S1+S2 or len(ok) in (1, 2): pass
        else: continue
        no = [q for q in O if q not in ok and len(worlds(st+[q]))]; rng.shuffle(no)
        if ok and len(no) >= 4: break
    else: raise AssertionError(concept)
    r = rng.choice(ok); R0 = lambda q: rel(table(st+[q]), c[0], c[2]); K.add(d, concept, text.format(s=f"{chain(A_, S1)}, {chain(B_, S2)}", c=f3(c)), f3(r), [(f3(q), f"gives only {c[0]} {R0(q)} {c[2]}" if R0(q) else f"leaves {c[0]} and {c[2]} without a certain relation") for q in no], f"With {f3(r)} the statements join to one chain from {c[0]} to {c[2]} with a strict sign: {f3(c)}.", "relations")
for _ in range(2): extra("D", "extra statement that is needed", "{s} are given. Which further statement makes {c} certain?")
@K.rule(r"^(?P<s>.+?) are given\. Which further statement makes (?P<c>.+?) certain")
def _(m, o, d, x): return [v for v in o.values() if holds(worlds(parse(m["s"])+parse(v)), parse(m["c"])[0])]
howmany("D", "number of certain relations in a long chain", "{s} is true. Out of {c}, how many must be true?", 7, 2, 5); howmany("D", "number of certain relations in a long chain", "{s} is true. Out of {c}, how many must be true?", 7, 3, 5)
@K.rule(r"^(?P<s>.+?) is true\. Out of (?P<c>.+), how many must be true")
def _(m, o, d, x): W = worlds(parse(m["s"])); return WN[sum(holds(W, c) for c in parse(m["c"]))]
def fill2(d, concept, text):
    for _ in range(9000):
        L = letters(6); S = [rng.choice(SA) for _ in range(5)]; c1, c2 = (L[0], rng.choice("><"), L[3]), (L[5], rng.choice("><≥≤"), L[2]); F = {(a, b): table(cst(L, [S[0], a, S[2], b, S[4]])) for a in SG for b in SG}; ok = [k for k, R in F.items() if foll(R, c1) and foll(R, c2)]
        if 1 <= len(ok) <= 3: break
    else: raise AssertionError(concept)
    r = rng.choice(ok); no = [k for k in F if k not in ok]; no.sort(key=lambda k: ((k[0] != r[0])+(k[1] != r[1]), rng.random())); sh = lambda k: f"{k[0]} and {k[1]}"
    def y(k): R = F[k]; b = [c for c in (c1, c2) if not foll(R, c)]; return f"{' and '.join(f3(c) for c in b)} {'is' if len(b) == 1 else 'are'} not certain with these signs"
    K.add(d, concept, text.format(s=f"{L[0]} {S[0]} {L[1]} _ {L[2]} {S[2]} {L[3]} _ {L[4]} {S[4]} {L[5]}", a=f3(c1), b=f3(c2)), sh(r), [(sh(k), y(k)) for k in no], f"With {sh(r)} the chain is {chain(L, [S[0], r[0], S[2], r[1], S[4]])}, which gives {f3(c1)} and {f3(c2)}.", "pairs of signs")
for _ in range(2): fill2("D", "two missing signs", "Put two signs into the gaps of {s}, in this order, so that both {a} and {b} are certain.")
@K.rule(r"^Put two signs into the gaps of (?P<s>.+?), in this order, so that both (?P<a>.+?) and (?P<b>.+?) are certain")
def _(m, o, d, x):
    r = []
    for v in o.values():
        a, b = v.split(" and "); i = iter((a, b)); W = worlds(parse(re.sub("_", lambda z: next(i), m["s"])))
        if holds(W, parse(m["a"])[0]) and holds(W, parse(m["b"])[0]): r.append(v)
    return r
for q in K.Q: q["stem"] = re.sub(r" (Conclusions: I\. .+?) (II\. )", r"<br/>\1&nbsp;&nbsp;&nbsp;&nbsp;\2", q["stem"])
SIM = "tokens"; SKEL_BY_RULE = True
def core(s): return re.sub(r"'P \S Q' means P is [^;.]*[;.]", " ", clean(s))
FRAME = "the list of code signs is left out"
