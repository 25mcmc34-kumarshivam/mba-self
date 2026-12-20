"""Question forms for the sets of arr.py; every function returns stem, right answer, wrong options with the mistake, method."""
import itertools, re
import numpy as np
from arr import Theme, Read, cap, ORD, CNT
ALT = {"Which of the following must be true?": ["Which statement holds in every possible arrangement?", "Only one of these is certain. Which one?"], "Which of the following cannot be true?": ["Which statement is impossible?", "Four of these can happen. Which one can never happen?"],
       "Which statement is true?": ["Which of these sentences is right?", "Only one sentence agrees with the arrangement. Which one?"], "Which statement is false?": ["Which of these sentences is wrong?", "Four sentences agree with the arrangement. Which one does not?"],
       "Which of the following could be the order, from the first to the last?": ["Which row of names breaks no clue, read from the first to the last?"]}
def alt(K, stem):
    """the third question with the same wording gets another wording"""
    u = K.__dict__.setdefault("used", {}); u[stem] = u.get(stem, 0)+1
    return ALT[stem][(u[stem]-3)//2] if stem in ALT and u[stem] > 2 else stem
def ask(K, T, d, kinds, label):
    rng = K.rng; S = T.S; w = S[0]; uniq = len(S) == 1; P = T.people; pos = lambda x, r=w: int(r[T.col[x]]); CP = {frozenset(map(str, c[1:3])) for c in T.cs}; FX = {c[1] for c in T.cs if c[0] in ('at', 'notat', 'either')}; IM = [set(c[1:3]) for c in T.cs if c[0] == 'imm']; lab = T.labs; n = T.n; done = set(); WH = 'Who' if T.one in ('person', 'player', 'friend') else f'Which {T.one}'; G = {frozenset(c[1:3]) for c in T.cs if c[0] == 'same'}; AT = {c[1] for c in T.cs if c[0] == 'at'}
    whole = f"Arrangement: {T.show(w)}." if uniq else f"{len(S)} orders fit the clues."
    where = lambda x: f"{x} {T.v3} {lab[pos(x)]}" if not T.fixed else x
    def put(k, stem, c, wr, meth=None): stem = alt(K, stem); K.add(d, f"{label}: {k}", stem, c, wr, meth or whole, {"statement": "statements"}.get(k.split()[0], "names"), set=T.sid)
    def pick(seq, key):
        seq = [x for x in seq if (key, x) not in done]; x = rng.choice(seq); done.add((key, x)); return x
    def subj(q, avoid=None):
        """a way to point at slot q: the place itself or a feature"""
        z = [("slot", f"the {T.one} who {T.v3} {lab[q]}")] if not T.fixed else []
        for c in range(1, len(T.cats)+1):
            if c != avoid: z.append(("f", T.ph[T.at(w, q, c)]))
        return rng.choice(z)[1]
    def stmt(true, S=S, kinds=("bef", "imm", "gap", "adj", "same", "either", "notadj", "at", "notat"), k=1, always=True):
        """statements that hold in all worlds (true) or fail in some / all"""
        al = [x for x in T.cands(S[rng.randrange(len(S))], rng) if x[0] in kinds] if true else [y for y in fakes() if y[0] in kinds]
        rng.shuffle(al); out, seen = [], set()
        for c in al:
            if c in T.cs or frozenset(map(str, c[1:3])) in CP or (len(c) > 2 and not isinstance(c[2], str) and c[1] in FX): continue
            v = T.ok(c, S); key = (c[0],) ; ks = frozenset(map(str, c[1:3]))
            if (v.all() if true else (not v.all() if always else not v.any())) and ks not in seen and sum(o[0] == c[0] for o in out) < (9 if T.fixed else 2): out.append(c); seen.add(ks)
            if len(out) == k: break
        assert len(out) == k, (T.sid, true, kinds, len(out)); return out
    def fakes():
        r = []
        for a in T.names:
            if not T.fixed: r += [("at", a, q) for q in range(n)]
            for b in T.names:
                if a == b: continue
                if not T.fixed and (T.cat[a], T.cat[b]) != (1, 0): r += [("bef", a, b), ("imm", a, b), ("adj", a, b)]+[("gap", a, b, g) for g in (1, 2)]
                if T.cat[b] > T.cat[a]: r += [("same", a, b)]
        return r
    def why(c):
        bad = S[~T.ok(c, S)]
        if not len(bad): return "true in every order that fits"
        if uniq:
            xs = [x for x in c[1:3] if isinstance(x, str)]; own = lambda x: T.at(w, pos(x))
            return "not true: "+" and ".join((f"{x} {T.v3} {lab[pos(x)]}" if T.cat[x] == 0 and not T.fixed else f"{T.ph[x]} is {own(x)}"+(f", who {T.v3} {lab[pos(x)]}" if not T.fixed else "") if T.cat[x] else f"{x} {T.hs[T.at(w, pos(x), T.cat[c[2]])]}" if T.fixed else "") for x in xs)
        return f"fails in the order {T.line(bad[0])}"+("" if len(bad) == len(S) else ", which fits all clues")
    for k in kinds:
        if k == "who at":
            q = pick([q for q in range(n) if T.at(w, q) not in AT], "q"); c = T.at(w, q); put(k, f"{WH} {T.v3} {lab[q]}?", c, [(x, where(x)) for x in P if x != c])
        elif k == "when":
            x = pick([x for x in P if x not in AT], "p"); put(k, T.asks.format(x), cap(re.sub("^(on|in) ", "", lab[pos(x)])), [(cap(re.sub("^(on|in) ", "", lab[q])), f"{T.at(w, q)} {T.v3} {lab[q]}") for q in rng.sample(range(n), n) if q != pos(x)])
        elif k == "between":
            a, b = rng.choice([(a, b) for a, b in itertools.combinations(P, 2) if 1 < abs(pos(a)-pos(b)) < n and frozenset((a, b)) not in CP]); r = abs(pos(a)-pos(b))-1
            put(k, f"How many {T.many} {T.v} between {a} and {b}?", r, [(r+1, "subtracts the two places and forgets to take 1 away"), (r-1 if r else r+2, "leaves out one more"), (r+2, "counts both ends"), (r+3, "adds where it must subtract"), (r-2 if r > 1 else r+4, "wrong count")])
        elif k in ("next after", "next before"):
            g = 1 if k == "next after" else -1; x = pick([x for x in P if 0 <= pos(x)+g < n and frozenset((x, T.at(w, pos(x)+g))) not in CP], "p"); c = T.at(w, pos(x)+g)
            put(k, f"{WH} {T.v3} immediately {T.aft if g == 1 else T.bef} {x}?", c, sorted([(y, where(y)+(" (reads the direction the wrong way)" if pos(y) == pos(x)-g else "")) for y in P if y not in (c, x)], key=lambda z: "wrong way" not in z[1])+[(x, "is the one named in the question")])
        elif k.startswith("feature"):
            c = int(k.split()[1]); q = pick([q for q in range(n) if frozenset((T.at(w, q), T.at(w, q, c))) not in G and T.at(w, q, c) not in AT], "f"+str(c)); r = T.at(w, q, c); put(f"feature: {T.cats[c-1][0]}", T.cats[c-1][5].format(subj(q, c) if rng.random() < .6 or T.fixed and n < 3 else T.at(w, q)), r, [(y, f"goes with {T.at(w, pos(y))}") for y in T.cats[c-1][1] if y != r])
        elif k.startswith("person of"):
            c = int(k.split()[2]); q = pick([q for q in range(n) if frozenset((T.at(w, q), T.at(w, q, c))) not in G], "f"+str(c)); r = T.at(w, q); put(f"person of a feature: {T.cats[c-1][0]}", f"{WH} {T.hs[T.at(w, q, c)]}?", r, [(y, f"{y} {T.hs[T.at(w, pos(y), c)]}") for y in P if y != r])
        elif k in ("statement true", "must be true"):
            c, = stmt(True); f = stmt(False, k=4)
            put(k if uniq else "statement that must be true", "Which statement is true?" if uniq else "Which of the following must be true?", T.txt(c), [(T.txt(x), why(x)) for x in f], whole if uniq else f"{whole} In all of them this statement holds.")
        elif k in ("statement false", "cannot be true"):
            kd = ("bef", "imm", "gap", "adj", "same", "at"); c, = stmt(False, always=False, kinds=kd); t = []
            if uniq: t = stmt(True, k=4); put(k, "Which statement is false?", T.txt(c), [(T.txt(x), "true in this arrangement") for x in t], whole+" "+cap(why(c))+".")
            else:
                cand = fakes(); rng.shuffle(cand)
                for x in cand:
                    if T.ok(x, S).any() and x[0] in kd and frozenset(map(str, x[1:3])) not in [frozenset(map(str, y[1:3])) for y in t+[c]] and sum(y[0] == x[0] for y in t) < 2 and len(t) < 4: t.append(x)
                put("statement that cannot be true", "Which of the following cannot be true?", T.txt(c), [(T.txt(x), f"possible: {T.line(S[T.ok(x, S)][0])}") for x in t], whole+" In none of them this statement holds.")
        elif k == "exchange":
            a, b = rng.sample(P, 2); z = w.copy(); z[T.col[a]], z[T.col[b]] = w[T.col[b]], w[T.col[a]]; g = rng.choice([x for x in (a, b) if 0 < pos(x, z) < n-1] or [a]); s_ = 1 if pos(g, z) < n-1 else -1; c = T.at(z, pos(g, z)+s_)
            put(k, f"If {a} and {b} change places, {WH[0].lower()+WH[1:]} {T.v3} immediately {T.aft if s_ == 1 else T.bef} {g}?", c, sorted([(y, "is next on the other side" if pos(y, z) == pos(g, z)-s_ else "was there before the change" if pos(y) == pos(g)+s_ else f"{T.v3} {lab[pos(y, z)]} after the change") for y in P if y not in (c, g)], key=lambda u: "after the change" in u[1])+[(g, "is the one named")], whole+f" After the change: {T.line(z)}.")
        elif k == "pair":
            adj = [(a, b) for a, b in itertools.combinations(P, 2) if abs(pos(a)-pos(b)) == 1 and frozenset((a, b)) not in CP]; non = [(a, b) for a, b in itertools.combinations(P, 2) if abs(pos(a)-pos(b)) > 1]; a, b = rng.choice(adj); rng.shuffle(non)
            put("pair next to each other", f"Which two {T.many} are directly next to each other?", f"{a} and {b}", [(f"{x} and {y}", f"{abs(pos(x)-pos(y))-1} between them") for x, y in non])
        elif k in ("except after", "except before"):
            g = 1 if k == "except after" else -1; best = None
            for x in rng.sample(P, n):
                cn = {y: sum(int(pos(y, r)-pos(x, r) == g) for r in S) for y in P if y != x}; z = [y for y in cn if not cn[y]]
                if len(z) == 1 and len(cn) >= 5: best = (x, z[0], cn); break
            assert best, (T.sid, k); x, c, cn = best; ex = lambda y: T.line(next(r for r in S if pos(y, r)-pos(x, r) == g))
            put(k, f"Any of these could {T.v} immediately {T.aft if g == 1 else T.bef} {x} except:", c, [(y, f"possible: {ex(y)}") for y in cn if y != c], f"{whole} In none of them {c} {T.v3} immediately {T.aft if g == 1 else T.bef} {x}.")
        elif k == "possible order":
            c = T.line(S[rng.randrange(len(S))]); bad = []; 
            rows = [r for r in T.W[rng.sample(range(len(T.W)), min(700, len(T.W)))]]
            for r in rows:
                f = [T.txt(x) for x in T.cs if not T.ok(x, r[None, :])[0]]
                if len(f) == 1 and f[0] not in [b[1] for b in bad]: bad.append((T.line(r), f[0]))
            for r in rows:
                f = [T.txt(x) for x in T.cs if not T.ok(x, r[None, :])[0]]
                if len(f) == 1 and len(bad) < 8 and T.line(r) not in [b[0] for b in bad]: bad.append((T.line(r), f[0]))
            put(k, f"Which of the following could be the order, from the first to the last?", c, [(a, f"breaks the clue '{b}'") for a, b in bad], "Test every clue on each option; only this order breaks none.")
        elif k == "count":
            r = len(S); put("number of orders", "How many different orders are possible?", r, [(r+1, "counts one order that breaks a clue"), (r-1, "misses one order"), (r*2, "counts every order twice"), (r+2, "counts two orders that break a clue"), (r+3, "counts three too many")], "The orders: "+"; ".join(T.line(x) for x in S)+".")
        elif k in ("if then when", "if then who"):
            cd = [c for c in T.cands(S[rng.randrange(len(S))], rng) if c[0] in ("at", "imm", "bef", "gap") and c not in T.cs]; hit = None
            for c in cd:
                if (c[0], "if") in done and c[0] != "at": continue
                R_ = S[T.ok(c, S)]
                if len(R_) == len(S) or len(R_) < 2 and rng.random() < .5: continue
                fx = [x for x in P if len(set(R_[:, T.col[x]])) == 1 and x not in c[1:3] and len(set(S[:, T.col[x]])) > 1 and (x, "t") not in done and not any({x, y} in IM for y in c[1:3] if isinstance(y, str))]
                if fx: hit = (c, rng.choice(fx), R_); break
            assert hit, (T.sid, k); c, x, R_ = hit; done.add((c[0], "if")); done.add((x, "t")); q = int(R_[0][T.col[x]]); m = f"With this condition {len(R_)} order{'s' if len(R_) > 1 else ''} remain{'s' if len(R_) == 1 else ''}, for example {T.line(R_[0])}. {x} {T.v3} {lab[q]} in {'all of them' if len(R_) > 1 else 'it'}."
            lead = T.txt(c); lead = f"If {lead[0].lower()+lead[1:] if lead.split()[0] in ('Exactly', 'No', 'The', 'At') else lead}, "
            if k == "if then when": put(f"extra condition: place ({c[0]})", lead+T.asks[0].lower()+T.asks[1:].format(x).replace(" does ", " must ").replace(" speaks", " speak"), cap(re.sub("^(on|in) ", "", lab[q])), [(cap(re.sub("^(on|in) ", "", lab[p])), "possible only without the extra condition" if any(S[:, T.col[x]] == p) else "breaks the clues") for p in rng.sample(range(n), n) if p != q], m)
            else: put(f"extra condition: person ({c[0]})", lead+f"{WH[0].lower()+WH[1:]} must {T.v} {lab[q]}?", x, [(y, (f"{T.v3} {lab[int(R_[0][T.col[y]])]} in this case" if len(set(R_[:, T.col[y]])) == 1 else f"never {T.v3} {lab[q]} with this condition")) for y in P if y != x], m)
        else: raise AssertionError(k)
def add_set(K, T, d, kinds, label, title=None):
    K.fset(T.sid, T.text(), d); ask(K, T, d, kinds, label)
def rules(K):
    @K.rule(r"^(?=.*)(?!.*\d{2,}).*")
    def _(m, o, d, data): return Read(d).q(m.string, o)
