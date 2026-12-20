"""Reader for the seating sets: works only from the printed text, with real coordinates and facing vectors and its own search."""
import re, math
OR = ["immediately", "second", "third", "fourth", "fifth"]; CN = ["no", "one", "two", "three", "four", "five", "six"]; WD = ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven"]
class Plan:
    memo = {}
    def __new__(c, d):
        if d not in c.memo: o = super().__new__(c); o.read(d); c.memo[d] = o
        return c.memo[d]
    def read(s, d):
        intro, cl = d.split("Clues:"); s.P = re.split(r", | and ", re.search(r"\(([^)]*)\)", intro)[1]); n = len(s.P); s.closed = True; first = list(range(n))
        if "round table" in intro or "in a circle" in intro: s.xy = [(math.cos(math.radians(90-360*i/n)), math.sin(math.radians(90-360*i/n))) for i in range(n)]; first = [0]
        elif "square table" in intro: s.xy = [(-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0)]; first = [0, 1]
        elif "two rows" in intro: h = n//2; s.xy = [(i, 1) for i in range(h)]+[(i, 0) for i in range(h)]; s.closed = False
        elif "in a row" in intro: s.xy = [(i, 0) for i in range(n)]; s.closed = False
        else: raise AssertionError(intro)
        V = {"North": (0, 1), "South": (0, -1)}; inn = lambda q: (-s.xy[q][0], -s.xy[q][1]); out = lambda q: s.xy[q]
        if "two rows" in intro: s.fc = lambda q: [V["South"] if s.xy[q][1] == 1 else V["North"]]
        elif re.search(r"Some of them .* others", intro): s.fc = (lambda q: [inn(q), out(q)]) if s.closed else (lambda q: [V["South"], V["North"]])
        elif "facing the centre" in intro: s.fc = lambda q: [inn(q)]
        elif "facing outside" in intro: s.fc = lambda q: [out(q)]
        else: z = re.search(r"facing (North|South)", intro)[1]; s.fc = lambda q: [V[z]]
        an = lambda i: -math.atan2(s.xy[i][1], s.xy[i][0]); s.ring = sorted(range(n), key=an)       # seats clockwise
        s.cl = [s.test(x) for x in re.split(r"\.\s+|\.$", cl.strip()) if x]; s.sol = []; s.go({}, first)
    def go(s, w, first):
        if len(w) == len(s.P): s.sol.append(dict(w)); return
        x = s.P[len(w)]; free = set(range(len(s.P)))-{v[0] for v in w.values()}
        for q in sorted(free & set(first)) if not w else sorted(free):
            for f in s.fc(q):
                w[x] = (q, f)
                if all(g(w) for ts, g in s.cl if x in ts and all(t in w for t in ts)): s.go(w, first)
                del w[x]
    def side(s, w, x, left, k):
        """seat k places to the left / right of x, or None: the hand is the facing vector turned by 90 degrees"""
        q, f = w[x]; hv = (-f[1], f[0]) if left else (f[1], -f[0]); X = s.xy[q]; dot = lambda i: round((s.xy[i][0]-X[0])*hv[0]+(s.xy[i][1]-X[1])*hv[1], 6)
        if not s.closed:
            z = sorted((dot(i), i) for i, p in enumerate(s.xy) if p[1] == X[1] and dot(i) > 0); return z[k-1][1] if len(z) >= k else None
        j = s.ring.index(q); n = len(s.ring); st = 1 if dot(s.ring[(j+1) % n]) > dot(s.ring[j-1]) else -1; return s.ring[(j+st*k) % n]
    def near(s, a, b):
        if not s.closed: return s.xy[a][1] == s.xy[b][1] and abs(s.xy[a][0]-s.xy[b][0]) == 1
        return (s.ring.index(a)-s.ring.index(b)) % len(s.ring) in (1, len(s.ring)-1)
    def across(s, a, b):
        A, B = s.xy[a], s.xy[b]; return (abs(A[0]+B[0]) < 1e-6 and abs(A[1]+B[1]) < 1e-6) if s.closed else A[0] == B[0] and a != b
    def names(s, t): return [x for _, x in sorted((m.start(), x) for x in s.P for m in re.finditer(r"\b"+x+r"\b", t))]
    def dirn(s, q, f): return ("South" if f[1] < 0 else "North") if not s.closed else "the centre" if f[0]*s.xy[q][0]+f[1]*s.xy[q][1] < 0 else "outside"
    def test(s, t):
        k = s.names(t); a = k[0]; b = k[1] if len(k) > 1 else None; nt = "not sit" in t; Q = lambda w, x: w[x][0]; X = lambda w, x: s.xy[w[x][0]]
        m = re.search(r"(\w+) to the (left|right) of", t)
        if m: j = OR.index(m[1])+1; return k, lambda w: s.side(w, b, m[2] == "left", j) == Q(w, a)
        if "opposite directions" in t: return k, lambda w: s.dirn(*w[a]) != s.dirn(*w[b])
        if "same direction" in t: return k, lambda w: s.dirn(*w[a]) == s.dirn(*w[b])
        if "opposite" in t: return k, lambda w: s.across(Q(w, a), Q(w, b)) != nt
        if "next to both" in t: return k, lambda w: s.near(Q(w, a), Q(w, b)) and s.near(Q(w, a), Q(w, k[2]))
        if "next to" in t: return k, lambda w: s.near(Q(w, a), Q(w, b)) != nt
        m = re.match(r"Exactly (\w+) ", t)
        if m: return k, lambda w: abs(X(w, a)[0]-X(w, b)[0])-1 == CN.index(m[1])
        if "at an end" in t: mx = max(p[0] for p in s.xy); return k, lambda w: (X(w, a)[0] in (0, mx)) != nt
        if "same row" in t: return k, lambda w: X(w, a)[1] == X(w, b)[1]
        if "different rows" in t: return k, lambda w: X(w, a)[1] != X(w, b)[1]
        if "at a corner" in t: return k, lambda w: 0 not in X(w, a)
        if "middle of a side" in t: return k, lambda w: 0 in X(w, a)
        m = re.search(r"faces (North|South|the centre|outside)", t); assert m, t; return k, lambda w: s.dirn(*w[a]) == m[1]
    def q(s, t, o):
        O = list(o.values()); assert len(s.sol) == 1, f"{len(s.sol)} arrangements"; w = dict(s.sol[0]); k = s.names(t); Q = lambda x: w[x][0]
        if t.startswith("If all sit again"):
            a = sorted(s.P); j = s.ring.index(Q(a[0])); return WD[sum(s.ring[(j+i) % len(a)] == Q(x) for i, x in enumerate(a) if i)]
        m = re.match(r"If (\w+) and (\w+) change seats(, but not the direction they face)?, (.*) then\?$", t)
        if m:
            a, b = m[1], m[2]; qa, qb = w[a][0], w[b][0]; keep = {a: s.dirn(*w[a]), b: s.dirn(*w[b])}
            for x, q in ((a, qb), (b, qa)): w[x] = (q, next(v for v in s.fc(q) if not m[3] or s.dirn(q, v) == keep[x]))
            t = m[4][0].upper()+m[4][1:]+"?"; k = s.names(t)
        who = lambda q: next((x for x in s.P if w[x][0] == q), None); mx = max(p[0] for p in s.xy)
        if re.search("Which statement is true|sentences is right|Only one sentence agrees", t): return [x for x in O if s.test(x)[1](w)]
        if re.search("Which statement is false|sentences is wrong|Which one does not", t): return [x for x in O if not s.test(x)[1](w)]
        m = re.match(r"Who sits (\w+) to the (left|right) of", t)
        if m: return who(s.side(w, k[0], m[2] == "left", OR.index(m[1])+1))
        if t.startswith("Who sits opposite"): return [x for x in O if s.across(Q(x), Q(k[0]))]
        if t.startswith("Between which two"): return [x for x in O if all(s.near(Q(y), Q(k[0])) for y in s.names(x))]
        if t.startswith("Who sits in between"): return [x for x in O if x not in k and s.near(Q(x), Q(k[0])) and s.near(Q(x), Q(k[1]))]
        if t.startswith("Going clockwise"): return (s.ring.index(Q(k[-1]))-s.ring.index(Q(k[0]))) % len(s.ring)-1
        if t.startswith("How many persons sit between"): return abs(s.xy[Q(k[0])][0]-s.xy[Q(k[1])][0])-1
        if t.startswith("What is the place of"):
            r = []
            for x in O: m = re.match(r"(Immediate|\w+ to the) (left|right)", x); j = 1 if m[1] == "Immediate" else OR.index(m[1].split()[0].lower())+1; r += [x]*(s.side(w, k[1], m[2] == "left", j) == Q(k[0]))
            return r
        E = lambda x: {s.xy[Q(y)][0] for y in s.names(x)} == {0, mx}; rows = lambda x: len({s.xy[Q(y)][1] for y in s.names(x)})
        if "two ends" in t: return [x for x in O if E(x)]
        if "diagonally" in t: return [x for x in O if E(x) and rows(x) == 2]
        if "sit in the same row" in t: return [x for x in O if rows(x) == 1]
        m = re.match(r"How many persons face (.+)\?", t); assert m, t; return WD[sum(s.dirn(*w[x]) == m[1] for x in s.P)]
