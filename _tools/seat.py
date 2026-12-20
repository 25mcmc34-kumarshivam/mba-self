"""Seating puzzles, generator side: seats with step tables (numpy). The reader for the check is in seatread.py."""
import itertools
import numpy as np
from arrq import alt
OR = ["immediately", "second", "third", "fourth", "fifth"]; CN = ["no", "one", "two", "three", "four", "five", "six"]
cap = lambda s: s[0].upper()+s[1:]
def lr(k, side): return (f"immediately to the {side} of" if k == 1 else f"{OR[k-1]} to the {side} of")
class Table:
    """shape: ring (n seats clockwise), row (west to east), rows (upper row facing South, lower row facing North), square (corner, side, corner ...)
    face: 'in', 'out', 'N', 'S', 'rows', 'mix'; sign +1: the left hand points to the next seat clockwise / to the east"""
    def __init__(s, sid, intro, people, shape, face):
        s.sid, s.intro, s.people, s.shape, s.face = sid, intro, people, shape, face; n = s.n = len(people); s.ring = shape in ("ring", "square"); h = n//2
        P = np.array(list(itertools.permutations(range(n))), dtype=np.int8)
        if shape == "ring": P = P[P[:, 0] == 0]
        if shape == "square": P = P[P[:, 0] < 2]
        s.W = P; s.col = {p: i for i, p in enumerate(people)}
        if face == "mix":
            B = np.array([b for b in itertools.product([1, -1], repeat=n)], dtype=np.int8); i, j = np.meshgrid(np.arange(len(P)), np.arange(len(B)), indexing="ij"); s.W = P[i.ravel()]; s.F = B[j.ravel()]
        else: s.F = np.array({"in": [1]*n, "out": [-1]*n, "N": [-1]*n, "S": [1]*n, "rows": [1]*h+[-1]*(n-h)}[face], dtype=np.int8)[s.W]
        s.go = np.full((n, 2*n+1), -1, dtype=np.int8)
        for a in range(n):
            for k in range(-n, n+1):
                if s.ring: s.go[a, k+n] = (a+k) % n
                elif shape == "row": s.go[a, k+n] = a+k if 0 <= a+k < n else -1
                else: c = a % h+k; s.go[a, k+n] = (a//h)*h+c if 0 <= c < h else -1
        s.op = [(a+h) % n for a in range(n)] if shape == "rows" or s.ring and n % 2 == 0 else None
        s.dirs = ("the centre", "outside") if s.ring else ("South", "North")
    def ok(s, c, I=None):
        W = s.W if I is None else s.W[I]; F = s.F if I is None else s.F[I]; n = s.n; h = n//2; S = lambda x: W[:, s.col[x]].astype(int); f = lambda x: F[:, s.col[x]].astype(int); k = c[0]; a = S(c[1]); b = S(c[2]) if len(c) > 2 and c[2] in s.col else None
        nb = lambda q, r: (s.go[q, n+1] == r) | (s.go[q, n-1] == r)
        if k == "L": return s.go[b, f(c[2])*c[3]+n] == a
        if k == "R": return s.go[b, -f(c[2])*c[3]+n] == a
        if k == "opp": return np.array(s.op)[b] == a
        if k == "notopp": return np.array(s.op)[b] != a
        if k == "adj": return nb(a, b)
        if k == "notadj": return ~nb(a, b)
        if k == "end": return np.isin(a, [0, n-1] if s.shape == "row" else [0, h-1, h, n-1])
        if k == "notend": return ~s.ok(("end", c[1]), I)
        if k == "betw": return abs(a-b) == c[3]+1
        if k == "mid": return nb(a, b) & nb(a, S(c[3]))
        if k == "same": return a//h == b//h
        if k == "diff": return a//h != b//h
        if k == "corner": return a % 2 == 0
        if k == "side": return a % 2 == 1
        if k == "face": return f(c[1]) == c[2]
        if k == "samedir": return f(c[1]) == f(c[2])
        if k == "oppdir": return f(c[1]) != f(c[2])
        raise KeyError(k)
    def txt(s, c):
        k, a = c[:2]; b = c[2] if len(c) > 2 else None; e = "an end of "+("the row" if s.shape == "row" else "a row")
        return {"L": lambda: f"{a} sits {lr(c[3], 'left')} {b}", "R": lambda: f"{a} sits {lr(c[3], 'right')} {b}", "opp": lambda: f"{a} sits opposite {b}", "notopp": lambda: f"{a} does not sit opposite {b}", "adj": lambda: f"{a} sits next to {b}", "notadj": lambda: f"{a} does not sit next to {b}",
                "end": lambda: f"{a} sits at {e}", "notend": lambda: f"{a} does not sit at {e}", "betw": lambda: f"Exactly {CN[c[3]]} {'person sits' if c[3] == 1 else 'persons sit'} between {a} and {b}", "mid": lambda: f"{a} sits next to both {b} and {c[3]}",
                "same": lambda: f"{a} and {b} sit in the same row", "diff": lambda: f"{a} and {b} sit in different rows", "corner": lambda: f"{a} sits at a corner", "side": lambda: f"{a} sits in the middle of a side", "face": lambda: f"{a} faces {s.dirs[0] if b == 1 else s.dirs[1]}", "samedir": lambda: f"{a} and {b} face the same direction", "oppdir": lambda: f"{a} and {b} face opposite directions"}[k]()
    def cands(s, i, rng, every=False):
        """clues true in world i (every: all that can be said)"""
        o = []; P = s.people
        for a in P:
            if s.shape in ("row", "rows"): o += [("end", a), ("notend", a)]
            if s.shape == "square": o += [("corner", a), ("side", a)]
            if s.face in ("mix", "rows"): o += [("face", a, 1), ("face", a, -1)]
            for b in P:
                if a == b: continue
                o += [(t, a, b, k) for t in "LR" for k in range(1, 4 if s.n > 5 else 3)]+[("adj", a, b), ("notadj", a, b)]
                if s.op: o += [("opp", a, b), ("notopp", a, b)]
                if s.shape == "row": o += [("betw", a, b, k) for k in range(1, 4)]
                if s.shape == "rows": o += [("same", a, b), ("diff", a, b)]
                if s.face == "mix": o += [("samedir", a, b), ("oppdir", a, b)]
                o += [("mid", a, b, c) for c in P if c > b and c != a]
        if not every: I = np.array([i]); o = [c for c in o if s.ok(c, I)[0]]
        rng.shuffle(o); return o
    def build(s, rng, lim, maxc=8):
        for _ in range(500):
            w = rng.randrange(len(s.W))
            while s.face == 'mix' and not 2 <= int((s.F[w] == 1).sum()) <= s.n-2: w = rng.randrange(len(s.W))
            cs, used, I, prs = [], {}, np.arange(len(s.W)), set()
            for c in s.cands(w, rng):
                k = "LR" if c[0] in "LR" else c[0]; key = frozenset(x for x in c[1:] if x in s.col)
                if used.get(k, 0) >= lim.get(k, 0) or (len(key) == 2 and key in prs): continue
                J = I[s.ok(c, I)]
                if len(J) > len(I)*0.85: continue
                cs.append(c); used[k] = used.get(k, 0)+1; prs.add(key); I = J
                if len(I) == 1: break
            if len(I) != 1: continue
            m = {c: s.ok(c) for c in cs}
            for c in list(cs):
                r = [x for x in cs if x != c]
                if r and np.logical_and.reduce([m[x] for x in r]).sum() == 1: cs = r
            if len(cs) <= maxc and len({x for c in cs for x in c[1:] if x in s.col}) >= s.n-1: break
        else: raise AssertionError("no clues "+s.sid)
        rng.shuffle(cs); s.cs = cs; s.i = int(I[0]); s.p = {x: int(s.W[s.i][j]) for x, j in s.col.items()}; s.f = {x: int(s.F[s.i][j]) for x, j in s.col.items()}; return s
    def text(s): return s.intro+" <b>Clues:</b> "+". ".join(s.txt(c) for c in s.cs)+"."
    def at(s, q, p=None): return next((x for x, y in (p or s.p).items() if y == q), None)
    def show(s, p=None):
        n, h = s.n, s.n//2; nm = lambda q: s.at(q, p)+("" if s.face != "mix" else f" (faces {s.dirs[0 if s.f[s.at(q, p)] == 1 else 1]})")
        if s.ring: return "Clockwise: "+", ".join(nm(q)+(" (corner)" if s.shape == "square" and q % 2 == 0 else "") for q in range(n))
        if s.shape == "row": return "From West to East: "+", ".join(nm(q) for q in range(n))
        return "From West to East, row facing South: "+", ".join(nm(q) for q in range(h))+"; row facing North: "+", ".join(nm(q) for q in range(h, n))
    def step(s, x, st, p=None): q = s.go[(p or s.p)[x], st+s.n]; return s.at(int(q), p) if q >= 0 else None
def ask(K, T, d, kinds, label):
    rng = K.rng; P = T.people; n = T.n; CP = {frozenset(x for x in c[1:] if x in T.col) for c in T.cs}; one = np.array([T.i]); whole = T.show()+"."; usedx = set(); wd = ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven"]
    def rel(x, y, p=None):
        """where x sits, seen from y"""
        for k in range(1, n):
            for sg, sd in ((1, "left"), (-1, "right")):
                if k < 6 and T.step(y, sg*T.f[y]*k, p) == x: return f"{x} sits {lr(k, sd)} {y}"
        return f"{x} sits in the other row" if T.shape == "rows" else f"{x} sits far from {y}"
    def put(k, stem, c, w, m=None, fmt="names"): K.add(d, f"{label}: {k}", alt(K, stem), c, w, m or whole, fmt, set=T.sid)
    def pick(cond=lambda x: True):
        z = [x for x in P if x not in usedx and cond(x)] or [x for x in P if cond(x)]; x = rng.choice(z); usedx.add(x); return x
    both = lambda x: T.step(x, 1) and T.step(x, -1) and not any({x, T.step(x, 1), T.step(x, -1)} <= set(q) for q in T.cs)
    for k in kinds:
        if k == "opposite": x = pick(lambda x: frozenset((x, T.at(T.op[T.p[x]]))) not in CP); c = T.at(T.op[T.p[x]]); put(k, f"Who sits opposite {x}?", c, [(y, rel(y, x)) for y in rng.sample(P, n) if y not in (x, c)])
        elif k.startswith("k "):
            j = int(k[2]); sd = rng.choice([1, -1]); ok = lambda x, sd: T.step(x, sd*T.f[x]*j) and frozenset((x, T.step(x, sd*T.f[x]*j))) not in CP
            if not any(ok(x, sd) for x in P): sd = -sd
            x = pick(lambda x: ok(x, sd)); g = lambda m: T.step(x, sd*T.f[x]*m); c = g(j); w = [(g(-j), "takes left for right"), (g(j+1), "goes one seat too far")]+[(g(j-1), "stops one seat too early")]*(j > 1)+[(y, rel(y, x)) for y in rng.sample(P, n)]
            put("neighbour on one side" if j == 1 else f"{OR[j-1]} on one side", f"Who sits {lr(j, 'left' if sd == 1 else 'right')} {x}?", c, [z for z in w if z[0] and z[0] != x]+[(x, "is the one named in the question")])
        elif k == "neighbours":
            x = pick(both); a, b = sorted([T.step(x, 1), T.step(x, -1)]); o = [y for y in P if y not in (a, b, x)]; pr = [(a, y) for y in o]+[(b, y) for y in o]+list(itertools.combinations(o, 2)); rng.shuffle(pr)
            put(k, f"Between which two persons does {x} sit?", f"{a} and {b}", [(" and ".join(sorted(z)), f"only {next(q for q in z if q in (a, b))} sits next to {x}" if set(z) & {a, b} else f"neither of them sits next to {x}") for z in pr])
        elif k == "middle":
            x = pick(both); a, b = sorted([T.step(x, 1), T.step(x, -1)]); put(k, f"Who sits in between {a} and {b}, next to both?", x, [(y, rel(y, a)) for y in rng.sample(P, n) if y not in (a, b, x)]+[(a, "is one of the two named"), (b, "is one of the two named")])
        elif k == "count":
            if T.ring:
                a, b = rng.choice([(a, b) for a in P for b in P if a != b and 2 <= (T.p[b]-T.p[a]) % n <= n-2 and (T.p[b]-T.p[a]) % n != n/2 and frozenset((a, b)) not in CP]); r = (T.p[b]-T.p[a]) % n-1
                put("number between, clockwise", f"Going clockwise from {a}, how many persons sit between {a} and {b}?", r, [(n-2-r, "goes anticlockwise"), (r+1, f"counts {b} as well"), (r-1 if r > 1 else r+2, "counts one seat wrongly"), (r+2, "counts both ends"), (r+3, "counts too many seats"), (r+4, "counts too many seats")], fmt="numbers")
            else:
                a, b = rng.choice([z for z in itertools.combinations(P, 2) if frozenset(z) not in CP and abs(T.p[z[0]]-T.p[z[1]]) > 1]); r = abs(T.p[a]-T.p[b])-1; put("number between", f"How many persons sit between {a} and {b}?", r, [(r+1, "forgets to take 1 away"), (r-1, "counts one person too few"), (r+2, "counts both ends"), (r+3, "counts too many"), (r+4, "counts too many")], fmt="numbers")
        elif k in ("true", "false"):
            ppl = lambda c: frozenset(x for x in c[1:] if x in T.col); al = [c for c in T.cands(0, rng, True) if c[0] not in ("notopp", "notadj", "notend", "side", "oppdir") and ppl(c) not in CP]; t = [c for c in al if T.ok(c, one)[0]]; f = [c for c in al if not T.ok(c, one)[0]]
            def some(z, m, av=()):
                o, pr, kk = [], [ppl(y) for y in av], []
                for c in sorted(z, key=lambda c: rng.random()*(2 if c[0] in "LR" else 1)):
                    if ppl(c) in pr or kk.count(c[0]) > (c[0] in "LR"): continue
                    o.append(c); pr.append(ppl(c)); kk.append(c[0])
                    if len(o) == m: return o
                raise AssertionError((T.sid, k, len(o)))
            fc = lambda x: f"{x} faces {T.dirs[0 if T.f[x] == 1 else 1]}"
            def why(c):
                if c[0] == "face": return "not true: "+fc(c[1])
                if c[0] == "samedir": return f"not true: {fc(c[1])} and {fc(c[2])}"
                if c[0] in ("end", "corner"): return f"not true: {c[1]} sits {'in between' if c[0] == 'end' else 'in the middle of a side'}"
                if c[0] == "same": return "not true: they sit in different rows"
                if c[0] == "diff": return "not true: they sit in the same row"
                return "not true: "+(rel(c[1], c[2]) if c[0] != "mid" else next((rel(c[1], q) for q in c[2:] if q not in (T.step(c[1], 1), T.step(c[1], -1)))))
            key, = some(t if k == "true" else f, 1); w = some(f if k == "true" else t, 4, [key]); put("statement "+k, f"Which statement is {k}?", T.txt(key), [(T.txt(c), why(c) if k == "true" else "true in this arrangement") for c in w], whole if k == "true" else whole+" "+cap(why(key))+".", "statements")
        elif k == "exchange":
            a, b = rng.sample(P, 2); p = dict(T.p); p[a], p[b] = p[b], p[a]; f0 = T.f; fx = dict(f0)
            if T.shape == "rows": fx[a], fx[b] = f0[b], f0[a]
            T.f = fx; g, sd = rng.choice([(g, sd) for g in (a, b) for sd in (1, -1) if T.step(g, sd*fx[g], p)]); c = T.step(g, sd*fx[g], p); w = [(T.step(g, -sd*fx[g], p), "takes left for right"), (T.step(g, sd*f0[g]), "sat there before the change")]+[(y, rel(y, g, p)+" after the change") for y in rng.sample(P, n)]
            put(k, f"If {a} and {b} change seats"+(", but not the direction they face" if T.face == "mix" else "")+f", who sits {lr(1, 'left' if sd == 1 else 'right')} {g} then?", c, [z for z in w if z[0] and z[0] != g]+[(g, "is the one named")], whole+" After the change: "+T.show(p)+"."); T.f = f0
        elif k == "place":
            a, b = rng.choice([(a, b) for a in P for b in P if a != b and frozenset((a, b)) not in CP and any(T.step(b, s*j) == a for s in (1, -1) for j in (2, 3)) and (not T.ring or (T.p[a]-T.p[b]) % n != n/2)]); tr = {(sd, j) for sd in (1, -1) for j in range(1, 6) if T.step(b, sd*T.f[b]*j) == a}
            nm = lambda sd, j: ("Immediate" if j == 1 else cap(OR[j-1])+" to the")+" "+("left" if sd == 1 else "right"); c = min(tr, key=lambda z: z[1]); w = [((-c[0], c[1]), "takes left for right"), ((c[0], c[1]+1), "counts one seat too many")]+[(z, f"{T.step(b, z[0]*T.f[b]*z[1]) or 'nobody'} is there") for z in [(sd, j) for j in (1, 2, 3, 4) for sd in (1, -1)]]
            put("place of one person seen from another", f"What is the place of {a} with respect to {b}?", nm(*c), [(nm(*z), y) for z, y in w if z not in tr], fmt="places")
        elif k == "ends":
            h = n//2; row = T.shape == "row"; a, b = (T.at(0), T.at(n-1)) if row else rng.choice([(T.at(0), T.at(n-1)), (T.at(h-1), T.at(h))]); pr = [z for z in itertools.combinations(P, 2) if set(z) != {a, b} and (row or {T.p[z[0]], T.p[z[1]]} not in ({0, n-1}, {h-1, h}))]; rng.shuffle(pr); pr.sort(key=lambda z: -len(set(z) & {a, b}))
            def wy(z):
                i = set(z) & {a, b}
                if row: return f"{[q for q in z if q not in (a, b)][0]} does not sit at an end" if i else "neither of them sits at an end"
                return "sit in the same row" if T.p[z[0]]//h == T.p[z[1]]//h else "sit in two rows, but not in opposite corners"
            put("two ends" if row else "diagonal", "Which two sit at the two ends of the row?" if row else "Which two sit in corner seats that are diagonally opposite?", " and ".join(sorted((a, b))), [(" and ".join(z), wy(z)) for z in pr[:2]+pr[-4:]])
        elif k == "row":
            h = n//2; r = rng.choice([0, 1]); c = [T.at(q) for q in range(r*h, r*h+h)]; o = [x for x in P if x not in c]; rng.shuffle(o); w = [c[:i]+c[i+1:]+[o[i]] for i in range(h)]+[c[:1]+o[:h-1], c[1:2]+o[1:h]]
            put("who sits in one row", f"Which {CN[h]} sit in the same row?", ", ".join(sorted(c)), [(", ".join(sorted(z)), (lambda q: f"{' and '.join(q)} sit{'s' if len(q) == 1 else ''} in the other row")([x for x in sorted(z) if x in (o if sum(y in c for y in z) >= h/2 else c)])) for z in w], fmt="groups")
        elif k == "alphabet":
            q = sorted(P); s0 = T.p[q[0]]; st = [x for i, x in enumerate(q) if i and (s0+i) % n == T.p[x]]; r = len(st)
            put("alphabetical order", f"If all sit again in alphabetical order, clockwise from {q[0]}, how many keep their seats, {q[0]} not counted?", wd[r], [(wd[j], "also counts "+q[0] if j == r+1 else f"counts {abs(j-r)} too {'many' if j > r else 'few'}") for j in [r+1]+[x for x in range(6) if x not in (r, r+1)]], whole+" New order: "+", ".join(q)+". Same seats: "+(", ".join(st) or "nobody")+".", "counts")
        elif k == "facing":
            r = sum(v == 1 for v in T.f.values()); put("number facing one way", f"How many persons face {T.dirs[0]}?", wd[r], [(wd[j], f"is the number facing {T.dirs[1]}" if j == n-r else f"counts {abs(j-r)} too {'many' if j > r else 'few'}") for j in sorted([j for j in range(1, n) if j != r], key=lambda j: abs(j-r))], whole, "counts")
        else: raise AssertionError(k)
def add_set(K, T, d, kinds, label): K.fset(T.sid, T.text(), d); ask(K, T, d, kinds, label)
