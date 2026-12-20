"""Kinship solver that reads plain English. It knows nothing about the generator: it gets the printed text only.
Rules of the family: a couple = one man + one woman, children belong to both; persons linked by 'only' are counted.
Every way to read a phrase ('grandfather' = father's or mother's father, 'son of X' = a known or a new son ...) becomes its own world;
an answer is accepted only if it holds in every world that fits the statements."""
import re, copy
from itertools import permutations, product
class Bad(Exception): pass
U = None
# path letters: P parent, K child, S brother/sister, X spouse; m/f/? = sex
PATHS = {"father": ["Pm"], "mother": ["Pf"], "parent": ["P?"], "son": ["Km"], "daughter": ["Kf"], "child": ["K?"], "brother": ["Sm"], "sister": ["Sf"], "husband": ["Xm"], "wife": ["Xf"],
 "grandfather": ["P? Pm"], "grandmother": ["P? Pf"], "paternal grandfather": ["Pm Pm"], "paternal grandmother": ["Pm Pf"], "maternal grandfather": ["Pf Pm"], "maternal grandmother": ["Pf Pf"],
 "grandson": ["K? Km"], "granddaughter": ["K? Kf"], "father-in-law": ["X? Pm"], "mother-in-law": ["X? Pf"], "son-in-law": ["Kf Xm"], "daughter-in-law": ["Km Xf"],
 "uncle": ["P? Sm", "P? Sf Xm"], "aunt": ["P? Sf", "P? Sm Xf"], "paternal uncle": ["Pm Sm"], "maternal uncle": ["Pf Sm"], "paternal aunt": ["Pm Sf"], "maternal aunt": ["Pf Sf"],
 "nephew": ["S? Km", "X? S? Km"], "niece": ["S? Kf", "X? S? Kf"], "cousin": ["P? S? K?"],
 "brother-in-law": ["X? Sm", "Sf Xm", "X? Sf Xm"], "sister-in-law": ["X? Sf", "Sm Xf", "X? Sm Xf"]}
PAIR = [("brother", "sister"), ("nephew", "niece"), ("grandson", "granddaughter"), ("son", "daughter"), ("uncle", "aunt")]
RW = "|".join(sorted(PATHS, key=len, reverse=True))
OPP = {"m": "f", "f": "m"}
class World:
    def __init__(s): s.sex, s.pc, s.mc, s.name, s.mem, s.only, s.diff, s.k = {}, {}, {}, {}, {}, [], set(), 0
    def copy(s):
        w = World.__new__(World); w.sex, w.pc, w.mc, w.name = dict(s.sex), dict(s.pc), dict(s.mc), dict(s.name)
        w.mem = {c: list(m) for c, m in s.mem.items()}; w.only = list(s.only); w.diff = set(s.diff); w.k = s.k; return w
    def new(s, sex=U, name=U): s.k += 1; p = s.k; s.sex[p] = sex; s.pc[p] = s.mc[p] = U; s.name[p] = name; return p
    def couple(s, *m): s.k += 1; s.mem[s.k] = list(m); return s.k
    def PC(s, p):
        if s.pc[p] is U: s.pc[p] = s.couple()
        return s.pc[p]
    def MC(s, p):
        if s.mc[p] is U: s.mc[p] = s.couple(p)
        return s.mc[p]
    def setsex(s, p, x):
        if x in (U, "?"): return
        if s.sex[p] not in (U, x): raise Bad
        if s.sex[p] is U:
            s.sex[p] = x
            if s.mc[p] is not U:
                for q in s.mem[s.mc[p]]:
                    if q != p: s.setsex(q, OPP[x])
    def merge(s, a, b):
        if a == b: return a
        if (s.name[a] and s.name[b]) or frozenset((a, b)) in s.diff: raise Bad
        s.diff = {frozenset(a if x == b else x for x in d) for d in s.diff}
        s.setsex(a, s.sex[b]); s.name[a] = s.name[a] or s.name[b]
        pa, pb, ma, mb = s.pc[a], s.pc[b], s.mc[a], s.mc[b]
        for c in s.mem: s.mem[c] = list(dict.fromkeys(a if q == b else q for q in s.mem[c]))
        s.only = [(r, a if x == b else x) for r, x in s.only]
        for d in (s.sex, s.pc, s.mc, s.name): del d[b]
        s.pc[a] = pa if pa is not U else pb; s.mc[a] = ma if ma is not U else mb
        if pa is not U and pb is not U: s.mergeC(pa, pb)
        if ma is not U and mb is not U: s.mergeC(ma, mb)
        return a
    def mergeC(s, c, d):
        if c == d: return
        mm = s.mem.pop(d)
        for t in (s.pc, s.mc):
            for p in t:
                if t[p] == d: t[p] = c
        for q in mm:
            if q in s.mem.get(c, ()) or q not in s.sex: continue
            same = [x for x in s.mem[c] if s.sex[x] and s.sex[x] == s.sex[q]]
            if same: s.merge(same[0], q); continue
            if len(s.mem[c]) == 2: raise Bad
            s.mem[c].append(q); s.mc[q] = c
            if len(s.mem[c]) == 2:
                x, y = s.mem[c]
                for u, v in ((x, y), (y, x)):
                    if s.sex[u]: s.setsex(v, OPP[s.sex[u]])
    def kids(s, c): return [p for p in s.pc if c is not U and s.pc[p] == c]
    def step(s, p, t):
        """one step, creating the person if needed -> list of (world, person)"""
        op, sx = t; out = []
        def go(f):
            w = s.copy()
            try: out.append((w, f(w)))
            except Bad: pass
        if op == "X":
            def f(w):
                c = w.MC(p); o = [q for q in w.mem[c] if q != p]
                if not o: q = w.new(OPP.get(w.sex[p])); w.mem[c].append(q); w.mc[q] = c; o = [q]
                w.setsex(o[0], sx); w.setsex(p, OPP.get(sx)); return o[0]
            go(f)
        elif op == "P":
            for x in ("m", "f") if sx == "?" else (sx,):
                def f(w):
                    c = w.PC(p); o = [q for q in w.mem[c] if w.sex[q] == x]
                    if o: return o[0]
                    if len(w.mem[c]) == 2: raise Bad
                    if w.mem[c]: w.setsex(w.mem[c][0], OPP[x])
                    q = w.new(x); w.mem[c].append(q); w.mc[q] = c; return q
                go(f)
                w0 = s.copy(); c = w0.PC(p)
                for q in [q for q in w0.mem[c] if w0.sex[q] is U]: go(lambda w, q=q: (w.setsex(q, x), q)[1])
        else:
            w0 = s.copy(); c = w0.MC(p) if op == "K" else w0.PC(p)
            for q in w0.kids(c):
                if q != p:
                    w = w0.copy()
                    if op == 'S': w.diff.add(frozenset((p, q)))
                    try: w.setsex(q, sx); out.append((w, q))
                    except Bad: pass
            w = w0.copy(); q = w.new(U if sx == "?" else sx); w.pc[q] = c; w.diff |= {frozenset((p, q))} if op == 'S' else set(); out.append((w, q))
        return out
    def rel(s, p, r):
        out = []
        for path in PATHS[r]:
            cur = [(s, p)]
            for t in path.split(): cur = [y for w, q in cur for y in w.step(q, t)]
            out += cur
        return out
    def walk(s, p, path):
        """everybody reached by the path, nothing is created"""
        cur = {p}
        for op, sx in path.split():
            nx = set()
            for q in cur:
                if op == "P": z = s.mem.get(s.pc[q], [])
                elif op == "X": z = [x for x in s.mem.get(s.mc[q], []) if x != q]
                elif op == "K": z = s.kids(s.mc[q])
                else: z = [x for x in s.kids(s.pc[q]) if x != q]
                nx |= {x for x in z if sx == "?" or s.sex[x] == sx}
            cur = nx
        return cur
    def is_(s, a, r, b): return any(a in s.walk(b, p) for p in PATHS[r])
    def labels(s, a, b): return {r for r in PATHS if s.is_(a, r, b)} - {"parent", "child"}
    def sane(s):
        """nobody is his own ancestor; no marriage with an ancestor, a brother or a sister"""
        for p in s.pc:
            seen, cur = set(), {p}
            while cur:
                cur = {q for x in cur for q in s.mem.get(s.pc[x], [])}
                if p in cur: return False
                cur -= seen; seen |= cur
            if s.walk(p, "X?") & (seen | s.walk(p, "S?")): return False
        return True
    def valid(s):
        for c in list(s.mem):
            if s.kids(c):
                while len(s.mem[c]) < 2:
                    x = s.sex[s.mem[c][0]] if s.mem[c] else "f"; q = s.new(OPP.get(x)); s.mem[c].append(q); s.mc[q] = c
        return s.sane() and all(len([q for q in s.pc if s.is_(q, r, x)]) == 1 for r, x in s.only)
def common(ls):
    assert ls, "no world"; res = set.intersection(*ls)
    for a, b in PAIR:
        if all(l & {a, b} for l in ls) and any(a in l for l in ls) and any(b in l for l in ls): res.add(f"{a} or {b}")
    return res or {"cannot be determined"}
def clean(t): return re.sub(r"\s+", " ", t.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")).strip()

NOUN = {"man": "m", "boy": "m", "gentleman": "m", "woman": "f", "girl": "f", "lady": "f"}
CODED = re.compile(r"'(\w) (\S) (\w)' means \1 is the ([\w-]+(?: [\w-]+)?) of \3")
class Text:
    """facts in a list of worlds; persons by key: 'me', 'T' (the person pointed at) or a name"""
    def __init__(s): s.ws = [(World(), {})]; s.nosib = False
    def key(s, w, d, k):
        if k not in d: d[k] = w.new(U, k)
        return d[k]
    def np(s, w, d, t):
        """noun phrase -> list of (world, names, person)"""
        t = re.sub(r"^(that|this) ", "", t.strip().rstrip(".,"))
        a = re.match(rf"^(?:the |an? )?(only )?({RW}) of (.+)$", t); b = None if a else re.match(rf"^(.+)'s (only )?({RW})$", t) or re.match(rf"^(my|his|her) (only )?({RW})$", t)
        if a or b:
            (only, r, base) = a.groups() if a else (b[2], b[3], b[1]); out = []
            base = {"my": "me", "his": "him", "her": "her"}.get(base, base)
            for w1, d1, p in s.np(w, d, base):
                for w2, q in w1.rel(p, r):
                    if only: w2.only.append((r, p))
                    out.append((w2, d1, q))
            return out
        w, d = w.copy(), dict(d); sx = NOUN.get(t.split()[-1])
        if t in ("me", "I"): k = "me"
        elif t.lower() in ("him", "he", "her", "she") or sx: k = "T"; sx = sx or ("m" if t.lower() in ("he", "him") else "f")
        else: k = t; assert re.fullmatch(r"[A-Z][a-z]*", t), f"cannot read '{t}'"
        p = s.key(w, d, k)
        try: w.setsex(p, sx)
        except Bad: return []
        return [(w, d, p)]
    def fact(s, f):
        f = f.strip().rstrip("."); new = []
        f = re.sub(r"^(His|Her|My|The|This) ", lambda m: m[0].lower(), f)
        m = re.fullmatch(r"(\w+) and (\w+) are (brother|sister)s", f)
        if m: s.fact(f"{m[1]} is the {m[3]} of {m[2]}"); s.fact(f"{m[2]} is the {m[3]} of {m[1]}"); return
        m = re.fullmatch(r"(.+ husband) and (\w+) are brothers", f)
        if m: s.fact(f"{m[2]} is the brother of {m[1]}"); return
        m = re.fullmatch(r"(\w+) is a woman whose (son|daughter) is (.+)", f)
        if m: s.fact(f"{m[1]} is the mother of {m[3]}"); return
        m = re.fullmatch(rf"(.+) is married to (.+)", f)
        if m: s.fact(f"{m[1]} is the wife of {m[2]}"); return
        m = re.fullmatch(rf"(.+) has only one ({RW}), and (?:he|she) is (.+)", f)
        if m: s.fact(f"{m[1]}'s only {m[2]} is {m[3]}"); return
        if f == "I have no brother or sister": s.nosib = True; return
        m = re.fullmatch(r"(.+ of )(\w) and (\w)", f)
        if m: s.fact(m[1]+m[2]); s.fact(m[1]+m[3]); return
        l, r = f.split(" is ", 1)
        for w, d in s.ws:
            for w1, d1, a in s.np(w, d, l):
                for w2, d2, b in s.np(w1, d1, r):
                    w3 = w2.copy()
                    try: w3.merge(a, b)
                    except Bad: continue
                    new.append((w3, {n: next(p for p in w3.name if w3.name[p] == n) for n in d2}))
        s.ws = new; assert new, f"no world fits: {f}"
    def same(s, w):
        """an unnamed child may be the same person as another child of the same couple: list both cases"""
        out, todo, seen = [], [w], set()
        while todo:
            w = todo.pop(); out.append(w)
            for c in w.mem:
                ks = w.kids(c)
                for i, x in enumerate(ks):
                    for y in ks[i+1:]:
                        if w.name[x] and w.name[y]: continue
                        v = w.copy(); hi, lo = (x, y) if w.name[x] else (y, x) if w.name[y] else (x, y)
                        try: v.merge(hi, lo)
                        except Bad: continue
                        k = (tuple(sorted(v.pc.items(), key=str)), tuple(sorted(v.mc.items(), key=str)))
                        if k not in seen: seen.add(k); todo.append(v)
        return out
    def worlds(s):
        out = []
        for w0, d0 in s.ws:
            for w in s.same(w0):
                d = {n: next(p for p in w.name if w.name[p] == n) for n in d0}
                if w.valid() and not (s.nosib and w.walk(d["me"], "S?")) and not ("T" in d and "me" in d and d["T"] == d["me"]): out.append((w, d))
        return out
    def answer(s, a, b):
        ls = []
        for w, d in s.worlds():
            if w.sex[d[a]] is U:
                for x in "mf":
                    v = w.copy()
                    try: v.setsex(d[a], x)
                    except Bad: continue
                    ls.append(v.labels(d[a], d[b]))
            else: ls.append(w.labels(d[a], d[b]))
        return common(ls)
def coded(legend, expr):
    t = Text(); e = expr.split()
    for a, o, b in zip(e[::2], e[1::2], e[2::2]): t.fact(f"{a} is the {legend[o]} of {b}")
    return t
def solve_single(stem, opts):
    """-> letters of all options that are right"""
    q = clean(stem); pick = lambda res: [L for L, o in opts.items() if clean(o).lower() in res]
    m = re.search(r"each son has (.+?) many brothers as sisters, and each daughter has (.+?) as many brothers as sisters", q)
    if m:
        F = {"as": 1, "twice": 2, "three times": 3}; a, b = F[m[1]], F[m[2]]
        sol = {x+y for x in range(2, 30) for y in range(2, 30) if x-1 == a*y and x == b*(y-1)}; assert len(sol) == 1
        return [L for L, o in opts.items() if int(re.search(r"\d+", o)[0]) in sol]
    leg = {o: r for _, o, _, r in CODED.findall(q)}
    if leg:
        m = re.search(r"[Ww]hich of the following means that (\w) is the ([\w-]+) of (\w)\?", q)
        if m: return [L for L, o in opts.items() if m[2] in coded(leg, clean(o)).answer(m[1], m[3])]
        m = re.search(r"If (\w(?: \S \w)+) is true, how is (\w) related to (\w)\?", q); return pick(coded(leg, m[1]).answer(m[2], m[3]))
    t = Text(); m = re.fullmatch(r"(.+?), (.+?) (?:said|remarked), \"(.+)\" How is (.+?) related to (.+?)\?", q); who = {}
    if m:
        tg, sp = re.search(r"\b(%s)\b" % "|".join(NOUN), m[1])[1], m[2].split()[-1]
        assert tg != sp, "same noun for both persons"; who = {tg: "T", sp: "me"}
        w, d = t.ws[0]; w.setsex(t.key(w, d, "T"), NOUN[tg]); w.setsex(t.key(w, d, "me"), NOUN[sp])
        for f in re.split(r"(?<=\.) ", m[3]): t.fact(f)
        a, b = m[4], m[5]
    else:
        m = re.fullmatch(r"(.+?),? how is (\w+) related to (\w+)\?", q, re.I); body = re.sub(r"^If ", "", m[1].rstrip("., "))
        for f in re.split(r"\. |, and (?=\w+ is )", body): t.fact(f)
        a, b = m[2], m[3]
    k = lambda x: who.get(x.split()[-1], x)
    return pick(t.answer(k(a), k(b)))

# ---------------------------------------------------------------- family sets: every possible family is listed and tested
N_ = {"no": 0, "only one": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
class FamilySet:
    def __init__(s, text):
        t = clean(text); s.P = re.search(r"family: ((?:\w, )+\w and \w)\.", t)[1].replace(" and ", ", ").split(", ")
        m = re.search(r"They are, in some order, ((?:an? [a-z]+, )+an? [a-z]+ and an? [a-z]+)\.", t)
        s.J = [x.split()[-1] for x in re.split(r", | and ", m[1])] if m else []
        assert not s.J or len(s.J) == len(s.P)
        s.cl = [c.strip(". ") for c in re.split(r"\s*\b\d+\. ", t.split("Clues:")[1]) if c.strip(". ")]
        s.W = s.run()
    def ent(s, w, e):
        e = e.strip(); return e if e in s.P else next(p for p in s.P if w.job[p] == re.sub(r"^the ", "", e))
    def test(s, w, c):
        c = c[0].lower()+c[1:] if c.startswith("The ") else c; E = lambda e: w.id[s.ent(w, e)]
        m = re.fullmatch(r"There (?:is|are) (only one|\w+) married couples?", c)
        if m: return len(w.pairs) == N_[m[1]]
        m = re.fullmatch(r"(\w) has one son and one daughter", c)
        if m: return sorted(str(w.sex[x]) for x in w.walk(E(m[1]), "K?")) == ["f", "m"]
        m = re.fullmatch(r"(.+) is (unmarried|a widow|a man|a woman)", c)
        if m: p = E(m[1]); return {"unmarried": not w.walk(p, "X?"), "a widow": not w.walk(p, "X?") and w.sex[p] == "f", "a man": w.sex[p] == "m", "a woman": w.sex[p] == "f"}[m[2]]
        m = re.fullmatch(r"(.+) is married to (.+)", c)
        if m: return E(m[1]) in w.walk(E(m[2]), "X?")
        m = re.fullmatch(r"(\w) is (not )?the (%s)" % "|".join(s.J or ["#"]), c)
        if m: return (w.job[m[1]] == m[3]) != bool(m[2])
        m = re.fullmatch(rf"(.+?) is the (only )?({RW}) of (.+)", c); assert m, f"cannot read clue '{c}'"
        for b in m[4].split(" and "):
            a, b = E(m[1]), E(b)
            if not w.is_(a, m[3], b) or (m[2] and sum(w.is_(x, m[3], b) for x in w.id.values()) != 1): return False
        return True
    def run(s):
        out = []; nc = next(N_[m[1]] for c in s.cl for m in [re.fullmatch(r"There (?:is|are) (only one|\w+) married couples?", c)] if m)
        widow = [c[0] for c in s.cl if c.endswith("is a widow")]; job = re.compile(r"\b[Tt]he (%s)\b" % "|".join(s.J or ["#"]))
        C1 = [c for c in s.cl if not job.search(c)]; C2 = [c for c in s.cl if job.search(c)]; fix = {}
        for c in C1:
            m = re.fullmatch(rf"(\w) is (?:the (?:only )?({RW}) of .+|a (man|woman|widow))", c)
            if m:
                g = {"man": "m", "woman": "f", "widow": "f"}.get(m[3]) or {"m": "m", "f": "f"}.get(PATHS[m[2]][0][-1])
                if g: assert fix.setdefault(m[1], g) == g
        def match(left, k):
            if k == 0: yield []; return
            if len(left) < 2*k: return
            a, *r = left
            for b in r: yield from ([(a, b)]+z for z in match([x for x in r if x != b], k-1))
            yield from match(r, k)
        for pr in match(s.P, nc):
            sp = {a: b for a, b in pr} | {b: a for a, b in pr}; units = pr + [(x,) for x in widow]
            if any(x in sp for x in widow): continue
            for sx in product("mf", repeat=len(s.P)):
                g = dict(zip(s.P, sx))
                if any(g[p] != v for p, v in fix.items()) or any(g[a] == g[b] for a, b in pr): continue
                ch = []
                for p in s.P:
                    o = [U] + [i for i, u in enumerate(units) if p not in u]
                    for c in C1:                           # direct parent / child clues fix the parents at once
                        m = re.fullmatch(r"(\w) is the (?:father|mother) of (\w)(?: and (\w))?", c)
                        if m and p in (m[2], m[3]): o = [i for i in o if i is not U and m[1] in units[i]]
                        m = re.fullmatch(r"(\w) is the (?:only )?(?:son|daughter|child) of (\w)", c)
                        if m and m[1] == p: o = [i for i in o if i is not U and m[2] in units[i]]
                    ch.append(o)
                for pa in product(*ch):
                    w = World(); w.id = {p: w.new(g[p], p) for p in s.P}; w.pairs = pr; w.job = {}
                    cs = [w.couple(*(w.id[x] for x in u)) for u in units]
                    for u, c in zip(units, cs):
                        for x in u: w.mc[w.id[x]] = c
                    for p, i in zip(s.P, pa):
                        if i is not U: w.pc[w.id[p]] = cs[i]
                    if not all(s.test(w, c) for c in C1) or not w.sane(): continue
                    if any(w.pc[q] is U and not w.walk(q, "X?") and not w.walk(q, "K?") for q in w.id.values()): continue   # everybody belongs to the family
                    if not s.J: out.append(w); continue
                    for jb in permutations(s.J):
                        w.job = dict(zip(s.P, jb))
                        if all(s.test(w, c) for c in C2): v = copy.copy(w); v.job = dict(w.job); out.append(v)
        assert out, "no family fits"; return out
    def ask(s, stem, opts):
        q = clean(stem); W = s.W; O = {L: clean(o).rstrip(".") for L, o in opts.items()}
        def same(f): v = [f(w) for w in W]; assert all(x == v[0] for x in v), f"not fixed: {v[:4]}"; return v[0]
        m = re.fullmatch(r"How is (\w) related to (\w)\?", q)
        if m: r = common([w.labels(w.id[m[1]], w.id[m[2]]) for w in W]); return [L for L, o in O.items() if o.lower() in r]
        m = re.fullmatch(r"Who is the (\w+)\?", q)
        if m: v = same(lambda w: s.ent(w, m[1])); return [L for L, o in O.items() if o == v]
        m = re.fullmatch(r"What is the profession of (\w)\?", q)
        if m: v = same(lambda w: w.job[m[1]]); return [L for L, o in O.items() if o.lower() == v]
        m = re.fullmatch(r"How many (women|men) are there in the family\?", q)
        if m: v = same(lambda w: sum(w.sex[p] == ("f" if m[1] == "women" else "m") for p in w.id.values())); return [L for L, o in O.items() if int(o) == v]
        if q == "Which of the following is a married couple?": return [L for L, o in O.items() if all(tuple(sorted(o.split(" and "))) in [tuple(sorted(p)) for p in w.pairs] for w in W)]
        if q == "Which of the following groups has only women?": return [L for L, o in O.items() if all(w.sex[w.id[p]] == "f" for w in W for p in re.findall(r"\b[A-Z]\b", o))]
        if q == "Which of the following statements is true?": return [L for L, o in O.items() if all(s.test(w, o) for w in W)]
        raise AssertionError(f"cannot read '{q}'")
