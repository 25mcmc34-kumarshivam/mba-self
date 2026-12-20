"""Arrangement puzzles in one line of slots (days, floors, order ...).
Generator: all worlds as a numpy table (one column per thing, value = its slot). Reader (class Read): pure text, own search."""
import re, itertools, random
import numpy as np
from lrkit import val
DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(); MON = "January February March April May June July August September October November December".split()
ORD = "first second third fourth fifth sixth seventh eighth".split(); CNT = ["no", "one", "two", "three", "four", "five"]
def cap(s): return s[0].upper()+s[1:]
class Theme:
    """people; labs: slot texts ('on Monday'); v3/v: verb; bef/aft words; cats: list of (kind word, values, has('{}'), hasnot('{}'), phrase('{}')); fixed: the people are the slots (no order)"""
    def __init__(s, sid, intro, people, labs, v3="", v="", bef="before", aft="after", cats=(), fixed=False, one="person", many="persons", asks=""):
        s.__dict__.update(locals()); s.n = len(people); s.labs = labs; s.names = list(people); s.cat = {p: 0 for p in people}; s.ph = {p: p for p in people}; s.hs = {}; s.hn = {}
        for i, (k, vals, h, hn, ph, *_) in enumerate(cats, 1):
            for x in vals: s.names.append(x); s.cat[x] = i; s.ph[x] = ph.format(x); s.hs[x] = h.format(x); s.hn[x] = hn.format(x)
        P = np.array(list(itertools.permutations(range(s.n))), dtype=np.int8); ident = np.arange(s.n, dtype=np.int8)[None, :]; blocks = [ident if fixed else P]+[P]*len(cats)
        N = [len(b) for b in blocks]; idx = np.meshgrid(*[np.arange(k) for k in N], indexing="ij"); s.W = np.concatenate([b[i.ravel()] for b, i in zip(blocks, idx)], axis=1); s.col = {x: i for i, x in enumerate(s.names)}
    # ---- clues
    def ok(s, c, W=None):
        W = s.W if W is None else W; k = c[0]; a = W[:, s.col[c[1]]].astype(int); b = W[:, s.col[c[2]]].astype(int) if len(c) > 2 and isinstance(c[2], str) else None
        return {"at": lambda: a == c[2], "notat": lambda: a != c[2], "either": lambda: (a == c[2]) | (a == c[3]), "bef": lambda: a < b, "imm": lambda: b-a == 1, "gap": lambda: abs(a-b) == c[3]+1, "adj": lambda: abs(a-b) == 1, "notadj": lambda: abs(a-b) > 1, "same": lambda: a == b, "notsame": lambda: a != b}[k]()
    def txt(s, c):
        k = c[0]; A = s.ph[c[1]]; B = s.ph.get(c[2]) if isinstance(c[2], str) else None; v3, v = s.v3, s.v
        if k == "at": t = f"{A} {v3} {s.labs[c[2]]}"
        elif k == "notat": t = f"{A} does not {v} {s.labs[c[2]]}"
        elif k == "either": t = f"{A} {v3} {s.labs[c[2]]} or {s.labs[c[3]]}"
        elif k == "bef": t = f"{A} {v3} somewhere {s.bef} {B}"
        elif k == "imm": t = f"{A} {v3} immediately {s.bef} {B}"
        elif k == "gap": t = f"Exactly {CNT[c[3]]} {s.one if c[3] == 1 else s.many} {v3 if c[3] == 1 else v} between {A} and {B}"
        elif k == "adj": t = f"No {s.one} {v3} between {A} and {B}"
        elif k == "notadj": t = f"At least one {s.one} {v3} between {A} and {B}"
        elif k == "same": t = f"{A} {s.hs[c[2]]}"
        else: t = f"{A} {s.hn[c[2]]}"
        return cap(t)
    def cands(s, w, rng):
        """true clues for world w (a row)"""
        p = {x: int(w[i]) for x, i in s.col.items()}; out = []
        for a in s.names:
            if not s.fixed:
                out += [("at", a, p[a])]+[("notat", a, q) for q in range(s.n) if q != p[a]]
                for q in range(s.n):
                    if q != p[a]: out.append(("either", a, min(q, p[a]), max(q, p[a])))
            for b in s.names:
                if a == b: continue
                if not s.fixed and (s.cat[a], s.cat[b]) != (1, 0):
                    if p[a] < p[b]: out += [("bef", a, b)]*2
                    if p[b]-p[a] == 1: out += [("imm", a, b)]*2+[("adj", a, b)]
                    d = abs(p[a]-p[b]); out += [("gap", a, b, d-1)]*2 if 2 <= d <= 4 else []
                    if d > 1: out.append(("notadj", a, b))
                if s.cat[b] > s.cat[a]: out += [("same", a, b)] if p[a] == p[b] else [("notsame", a, b)]
        rng.shuffle(out); return out
    def build(s, rng, lim, lo=1, hi=1, maxc=9, tries=400, minc=1):
        """clues with a number of solutions in [lo, hi]; lim: most uses of each kind"""
        for _ in range(tries):
            w = s.W[rng.randrange(len(s.W))]; cs, used, I = [], {}, np.arange(len(s.W)); pairs = set(); memo = {}
            for c in s.cands(w, rng):
                k = c[0]; key = frozenset(x for x in c[1:3] if isinstance(x, str))
                if used.get(k, 0) >= lim.get(k, 0) or (len(key) == 2 and key in pairs): continue
                J = I[s.ok(c, s.W[I])]; n, m = len(I), len(J)
                if m > n*0.8 or m < lo: continue
                cs.append(c); used[k] = used.get(k, 0)+1; pairs.add(key); I = J
                if m <= hi or len(cs) > maxc+2: break
            if not lo <= len(I) <= hi: continue
            M = np.zeros(len(s.W), bool); M[I] = True; memo = {c: s.ok(c) for c in cs}
            for c in list(cs):      # drop clues that are not needed
                r = [x for x in cs if x != c]; M3 = np.logical_and.reduce([memo[x] for x in r]) if r else np.ones(len(s.W), bool)
                if lo <= M3.sum() <= hi: cs = r; M = M3
            if minc <= len(cs) <= maxc and len({x for c in cs for x in c[1:3] if isinstance(x, str)}) >= len(s.names)-1-(lo > 1): break
        else: raise AssertionError("no clue set "+s.sid)
        rng.shuffle(cs); s.cs = cs; s.S = s.W[M]; return s
    def text(s): return s.intro+" <b>Clues:</b> "+". ".join(s.txt(c) for c in s.cs)+"."
    def at(s, w, q, cat=0): return next(x for x, i in s.col.items() if s.cat[x] == cat and w[i] == q)
    def show(s, w):
        if s.fixed: return "; ".join(f"{p}: "+", ".join(s.at(w, i, k) for k in range(1, len(s.cats)+1)) for i, p in enumerate(s.people))
        return "; ".join(f"{cap(re.sub('^(on|in) ', '', s.labs[q]))}: {s.at(w, q)}"+("" if not s.cats else " ("+", ".join(s.at(w, q, k) for k in range(1, len(s.cats)+1))+")") for q in range(s.n))
    def line(s, w): return ", ".join(s.at(w, q) for q in range(s.n))
class Read:
    """reads the printed directions and finds all arrangements by its own search (position dictionaries)"""
    memo = {}
    def __new__(c, d):
        if d not in c.memo: o = super().__new__(c); o.go(d); c.memo[d] = o
        return c.memo[d]
    def go(s, d):
        s.d = d; intro, cl = d.split("Clues:"); s.cats = [re.split(r", | and ", x) for x in re.findall(r"\(([^)]*)\)", intro)]; s.n = len(s.cats[0]); s.fixed = "[no order]" in d or "one of a kind" in d
        m = re.search(r"from (\w+) to (\w+)", intro); s.L = None
        if m:
            for tb in (DAYS, MON, ORD, [str(i) for i in range(1, 20)]):
                if m[1] in tb: s.L = tb[tb.index(m[1]):tb.index(m[2])+1]
        assert s.fixed or len(s.L) == s.n, (s.L, s.n); s.all = [x for c in s.cats for x in c]; s.cl = [x for x in re.split(r"\.\s+|\.$", cl.strip()) if x]; pr = [s.clue(x) for x in s.cl]; s.sol = list(s.find(pr))
    def find(s, pr):
        """category by category; a clue is tested as soon as its things are placed"""
        def go(i, pos):
            if i == len(s.cats): yield dict(pos); return
            for p in ([tuple(range(s.n))] if i == 0 and s.fixed else itertools.permutations(range(s.n))):
                q = dict(pos); q.update(zip(s.cats[i], p))
                if all(f(q) for ts, f in pr if all(t in q for t in ts) and not all(t in pos for t in ts)): yield from go(i+1, q)
        yield from go(0, {})
    def toks(s, t): return [x for _, x in sorted((m.start(), x) for x in s.all for m in re.finditer(r"(?<![\w-])"+re.escape(x)+r"(?![\w-])", t))]
    def slots(s, t): return [s.L.index(x) for _, x in sorted((m.start(), x) for x in (s.L or []) for m in re.finditer(r"\b("+x+"|"+x.capitalize()+r")\b", t))]
    def clue(s, t):
        """(things, test on the position dictionary)"""
        k = s.toks(t); q = s.slots(re.sub(r"Exactly \w+|At least one|No one", "", t)); a = k[0]; b = k[1] if len(k) > 1 else None
        if " between " in t:
            lo = re.match(r"(Exactly (\w+)|At least one|No)\b", t); w = lo[2]
            return k, (lambda p: abs(p[a]-p[b])-1 == CNT.index(w)) if w else (lambda p: abs(p[a]-p[b]) >= 2) if t.startswith("At least") else (lambda p: abs(p[a]-p[b]) < 2)
        m = re.search(r"(immediately|somewhere) (before|below|after|above|behind|ahead of|under)\b", t)
        if m:
            sg = 1 if m[2] in ("before", "below", "ahead of", "under") else -1; return k, (lambda p: (p[b]-p[a])*sg == 1) if m[1] == "immediately" else (lambda p: (p[b]-p[a])*sg > 0)
        neg = bool(re.search(r"\b(does|is|has|do) not\b|\bnot\b", t))
        if b: return k, lambda p: (p[a] == p[b]) != neg
        assert len(k) == 1 and q, t; return k, lambda p: (p[a] in q) != neg
    def q(s, t, o):
        O = list(o.values()); S = s.sol; m = re.match(r"If (.+?), (.*)$", t); 
        if m:
            x = re.match(r"(.+) and (.+) change places", m[1])
            if x: a, b = s.toks(m[1])[:2]; S = [{**w, a: w[b], b: w[a]} for w in S]
            else: f = s.clue(cap(m[1]))[1]; S = [w for w in S if f(w)]
            t = cap(m[2])
        assert S, t
        st = lambda x: s.clue(x)[1]
        if re.search("must be true|Which statement is true|holds in every|these is certain|sentences is right|Only one sentence agrees", t): return [x for x in O if all(st(x)(w) for w in S)]
        if re.search("cannot be true|Which statement is false|is impossible|can never happen|sentences is wrong|Which one does not", t): return [x for x in O if not any(st(x)(w) for w in S)]
        if "could be the" in t and "order" in t or "row of names" in t: L = [[w2 for w2, _ in sorted(((x, w[x]) for x in s.cats[0]), key=lambda z: z[1])] for w in S]; return [x for x in O if x.split(", ") in L]
        if "different orders" in t: return len(S)
        if "directly next to each other" in t: return [x for x in O if all(abs(w[a]-w[b]) == 1 for w in S for a, b in [s.toks(x)[:2]])]
        m = re.match(r"How many \w+ \w+ between (.+)\?", t)
        if m: a, b = s.toks(m[1]); r = {abs(w[a]-w[b])-1 for w in S}; assert len(r) == 1; return r.pop()
        k = s.toks(t); sl = s.slots(re.sub(r"Which one|which one", "", t)); m = re.search(r"immediately (before|below|after|above|behind|ahead of|under)", t); sh = 0 if not m else -1 if m[1] in ("before", "below", "ahead of", "under") else 1
        tgt = [lambda w, x=x: w[x] for x in k] or [lambda w: sl[0]]
        if all(s.slots(x) for x in O) and not any(s.toks(x) for x in O): r = {w[k[0]] for w in S}; assert len(r) == 1, (t, r); return [x for x in O if s.slots(x) == list(r)]
        r = [x for x in O if all(w[s.toks(x)[0]] == tgt[0](w)+sh for w in S)]
        if "except" in t: return [x for x in O if not any(w[s.toks(x)[0]] == tgt[0](w)+sh for w in S)]
        return r
