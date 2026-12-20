"""Input-Output: 12 machines with 5 questions each. Generator moves the items one by one; solver finds the rule from the printed example and builds every step in closed form."""
import re, itertools
from lrkit import Kit, clean, ordn
NAME = "Input-Output"; SHORT = "io"; KIT = K = Kit(11); rng = K.rng
EASY_TEXT = "One item moves in each step."
NOTE = "<b>All questions:</b> the machine works by the same rule on every input. An item that is already in its place needs no step: the machine then moves the next item in the same step."
PATTERN = ("No pattern in this paper: 2024 Slot 1 LR did not ask Input-Output. The set follows the usual CET form: an example with all its steps, then five questions on a new input; "
           "one or two items a step, both ends, exchange instead of shifting, and steps that also change the numbers.")
SOLVER = "The solver gets only the text read back from the final PDF; it tests about 70 rules on the printed example, keeps those that give every printed step, and builds the steps of the new input by a closed formula; all rules that fit the example must give the same answer"
RO = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
num = lambda x: x.isdigit(); ds = lambda x: sum(map(int, x))
KEY = {"value": lambda x: int(x), "alpha": lambda x: x, "length": len, "last": lambda x: x[-1], "digits": ds}
OP = {"same": lambda x: x, "plus1": lambda x: str(int(x)+1), "minus1": lambda x: str(int(x)-1), "turn": lambda x: x[::-1], "plus2": lambda x: str(int(x)+2)}
# ------------- generator: real moves
def run(inp, r):
    """r: dict(kind, key, rev, ...) -> list of states after every step that changes something"""
    s = inp[:]; n = len(s); out = []; k = r["kind"]
    if k in ("left", "right", "swap"):
        f = KEY[r["key"]]; todo = sorted(s, key=f, reverse=r["rev"]); todo = todo if k != "right" else todo[::-1]
        for i, x in enumerate(todo):
            b = s[:]; p = i if k != "right" else n-1-i
            if k == "swap": j = s.index(x); s[j], s[p] = s[p], s[j]
            else: s.remove(x); s.insert(p, x)
            if s != b: out.append(s[:])
    if k == "turns":          # word and number by turns
        W = sorted([x for x in s if not num(x)], reverse=r["wrev"]); N = sorted([x for x in s if num(x)], key=int, reverse=r["nrev"]); a, b_ = (W, N) if r["first"] == "w" else (N, W)
        for i, x in enumerate(y for p in zip(a, b_) for y in p):
            b = s[:]; s.remove(x); s.insert(i, x)
            if s != b: out.append(s[:])
    if k == "both":           # two items a step
        f = KEY[r["key"]]; todo = sorted(s, key=f, reverse=r["rev"]); i = 0
        while len(todo) > 1:
            b = s[:]; lo, hi = todo.pop(0), todo.pop(); s.remove(lo); s.insert(i, OP[r["op1"]](lo)); s.remove(hi); s.insert(n-1-i, OP[r["op2"]](hi)); i += 1
            if s != b: out.append(s[:])
    if k == "split":          # words to the left end, numbers to the right end
        W = sorted(x for x in s if not num(x)); N = sorted((x for x in s if num(x)), key=int, reverse=True)
        for i, (w, z) in enumerate(zip(W, N)):
            b = s[:]; s.remove(w); s.insert(i, w); s.remove(z); s.insert(n-1-i, OP[r["op2"]](z))
            if s != b: out.append(s[:])
    return out
# ------------- solver: closed form for every rule of the family
def family(it):
    W = [x for x in it if not x.isdigit()]; N = [x for x in it if x.isdigit()]; R = []
    if not W: keys = [("v", int), ("d", lambda x: sum(int(c) for c in x)), ("u", lambda x: int(x) % 10)]
    elif not N: keys = [("a", str), ("l", len), ("z", lambda x: x[-1]), ("s", lambda x: x[1])]
    else: keys = []
    for (nm, f), rev in itertools.product(keys, (0, 1)):
        if len({f(x) for x in it}) < len(it): continue
        g = sorted(it, key=f); g = g[::-1] if rev else g; n = len(it)
        R.append((nm, rev, "L", [g[:i]+[x for x in it if x not in g[:i]] for i in range(1, n+1)]))
        R.append((nm, rev, "R", [[x for x in it if x not in g[n-i:]]+g[n-i:] for i in range(1, n+1)]))
        sw, st = list(it), []
        for i in range(n): j = sw.index(g[i]); t = sw[i]; sw = sw[:]; sw[i] = g[i]; sw[j] = t if j != i else g[i]; st.append(sw)
        R.append((nm, rev, "X", st))
        for a, b in itertools.product((0, 1, 2, -1, "t"), repeat=2):
            if W and (a, b) != (0, 0): continue
            h = lambda x, q: x if q == 0 else x[::-1] if q == "t" else str(int(x)+q)
            R.append((nm, rev, "B", a, b, [[h(x, a) for x in g[:i]]+[x for x in it if x not in g[:i] and x not in g[n-i:]]+[h(x, b) for x in g[n-i:]] for i in range(1, n//2+1)]))
    if W and N and len(W) == len(N):
        for a, b in itertools.product((0, 1), repeat=2):
            w = sorted(W); z = sorted(N, key=int); w = w[::-1] if a else w; z = z[::-1] if b else z
            for q in ("w", "z"):
                g = [x for p in (zip(w, z) if q == "w" else zip(z, w)) for x in p]; R.append(("turn", a, b, q, [g[:i]+[x for x in it if x not in g[:i]] for i in range(1, len(it)+1)]))
            for o in (0, 1, 2, -1, "t"):
                h = lambda x, q=o: x if q == 0 else x[::-1] if q == "t" else str(int(x)+q)
                R.append(("split", a, b, o, [w[:i]+[x for x in it if x not in w[:i] and x not in z[len(z)-i:]]+[h(x) for x in z[len(z)-i:]] for i in range(1, len(W)+1)]))
    out = {}
    for r in R:
        s, prev = [], list(it)
        for x in r[-1]:
            if x != prev: s.append(x); prev = x
        out[r[:-1]] = s
    return out
def learn(ex, steps): return [k for k, v in family(ex).items() if v == steps]
def work(rs, it): F = family(it); r = [F[k] for k in rs if k in F]; return r
def read(d):
    m = re.search(r"Input: (.+?) Step I: (.+?) Step \w+ is the last step.*?new input: (.+?)\.$", d); ex = m[1].split(); st = [x.split() for x in re.split(r" Step \w+: ", m[2])]; rs = learn(ex, st); assert rs, "no rule"
    return rs, m[3].split()
def steps(d):
    rs, it = read(d); w = work(rs, it); assert w and all(x == w[0] for x in w), "example fits two rules"; return it, w[0]
R2 = {r: i for i, r in enumerate(RO) if r}; st_ = lambda x: R2[x]
ONUM = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8}; OW = {v: k for k, v in ONUM.items()}
def idx(p, side, n): return p-1 if side == "left" else n-p
# rules for the questions
@K.rule(r"^(?:Which line is|What does the machine give in|Choose the correct) [Ss]tep (\w+)")
def _(m, o, d, x): return " ".join(steps(d)[1][st_(m[1])-1])
@K.rule(r"^(?:How many steps (?:are needed|does the machine take) |After how many steps is the new input)")
def _(m, o, d, x): return str(len(steps(d)[1]))
@K.rule(r"^Which step is the last one")
def _(m, o, d, x): return "Step "+RO[len(steps(d)[1])]
@K.rule(r"^Which (?:item|number|word) (?:is|stands) (\w+) from the (left|right)(?: end)? in step (\w+)")
def _(m, o, d, x): s = steps(d)[1][st_(m[3])-1]; return s[idx(ONUM[m[1]], m[2], len(s))]
@K.rule(r"^In which place from the (left|right) (?:is|does) '(\w+)'(?: stand)? in step (\w+)")
def _(m, o, d, x): s = steps(d)[1][st_(m[3])-1]; i = s.index(m[2]); return ordn(i+1 if m[1] == "left" else len(s)-i)
@K.rule(r"^How many items stand between '(\w+)' and '(\w+)' in step (\w+)")
def _(m, o, d, x): s = steps(d)[1][st_(m[3])-1]; return str(abs(s.index(m[1])-s.index(m[2]))-1)
@K.rule(r"^'([^']+)': which step (?:of the new input )?is this")
def _(m, o, d, x): return "Step "+RO[[" ".join(s) for s in steps(d)[1]].index(m[1])+1]
@K.rule(r"^What is the (sum|difference) of the (\w+) and the (\w+) number from the left in step (\w+)")
def _(m, o, d, x): s = steps(d)[1][st_(m[4])-1]; a, b = (int(s[ONUM[m[i]]-1]) for i in (2, 3)); return str(a+b if m[1] == "sum" else abs(a-b))
@K.rule(r"^(?:Which is the last line|Give the finished line|How does the line look)")
def _(m, o, d, x): return " ".join(steps(d)[1][-1])
@K.rule(r"^For another input, step (\w+) is: (.+?)\. How many more steps are needed")
def _(m, o, d, x): rs, _i = read(d); w = work(rs, m[2].split()); assert len({len(y) for y in w}) == 1; return str(len(w[0]))
@K.rule(r"^Step (\w+) of another input reads: (.+?)\. What will step (\w+) be")
def _(m, o, d, x): rs, _i = read(d); w = {" ".join(y[st_(m[3])-st_(m[1])-1]) for y in work(rs, m[2].split())}; assert len(w) == 1; return list(w)
@K.rule(r"^Which two items stand next to '(\w+)' in step (\w+)")
def _(m, o, d, x): s = steps(d)[1][st_(m[2])-1]; i = s.index(m[1]); return f"{s[i-1]} and {s[i+1]}"
@K.rule(r"^In which step does '(\w+)' first come to the (\w+) place from the left")
def _(m, o, d, x): return "Step "+RO[next(i for i, s in enumerate(steps(d)[1], 1) if s[ONUM[m[2]]-1] == m[1])]
# ------------- question forms
IT = {"w": "word", "n": "number", "m": "item"}
class Set:
    def __init__(s, sid, d, name, r, pool, n, text, lo=4, hi=9):
        s.sid, s.d, s.name, s.r, s.t = sid, d, name, r, text; s.kind = "w" if pool is WP else "n" if pool is NP else "m"; s.used = 0
        for _ in range(40000):
            ex, it = pool(n, r), pool(n, r); A, B = run(ex, r), run(it, r)
            if not (3 <= len(A) <= 6 and lo <= len(B) <= hi): continue
            rs = learn(ex, A)
            if not rs: continue
            w = work(rs, it)
            if len(w) == len(rs) and all(x == B for x in w) and len({tuple(x) for x in B}) == len(B) and (d == "E" or r["kind"] in ("both", "split") or len(B) < n-1 or r["kind"] == "swap" or rng.random() < .02): break
        else: raise AssertionError("no example "+name)
        s.it, s.B, s.n = it, B, n; s.pool = pool; s.rs = rs
        K.fset(sid, f"A machine arranges {dict(w='words', n='numbers', m='words and numbers')[s.kind]} step by step. Example:<br/>Input: {' '.join(ex)}<br/>"+"<br/>".join(f"Step {RO[i]}: {' '.join(x)}" for i, x in enumerate(A, 1))+f"<br/>Step {RO[len(A)]} is the last step. Answer the questions for this new input: {' '.join(it)}.", dict(E="E", M="M", D="D")[d])
    def q(s, form, stem, key, wrong, meth, fmt="numbers"): K.add(s.d, f"{s.name}: {form}", stem, key, wrong, f"Rule: {s.t} {meth}", fmt, set=s.sid)
    def all(s): return "; ".join(f"{RO[i]}: {' '.join(x)}" for i, x in enumerate(s.B, 1))
    def lines(s, k):
        B = s.B; c = B[k-1]; w = []
        if k < len(B): w.append((" ".join(B[k]), f"this is step {RO[k+1]}"))
        if k > 1: w.append((" ".join(B[k-2]), f"this is step {RO[k-1]}"))
        r = s.r; alt = dict(r, kind={"left": "swap", "swap": "left", "right": "left"}.get(r["kind"], r["kind"]))
        if alt != r:
            a = run(s.it, alt)
            if len(a) >= k: w.append((" ".join(a[k-1]), "exchanges two items instead of shifting the line" if alt["kind"] == "swap" else "shifts the line instead of exchanging two items" if r["kind"] == "swap" else "starts at the wrong end"))
        if r["kind"] in ("both", "split") and (r.get("op1", "same"), r["op2"]) != ("same", "same"):
            a = run(s.it, dict(r, op1="same", op2="same")); w += [] if len(a) < k else [(" ".join(a[k-1]), "moves the items but does not change the numbers")]
        for i in rng.sample(range(s.n-1), s.n-1): x = c[:]; x[i], x[i+1] = x[i+1], x[i]; w.append((" ".join(x), f"{x[i+1]} and {x[i]} stand in the wrong order"))
        lines = {" ".join(x) for x in B}; return [(a, b) for a, b in w if a != " ".join(c) and (a not in lines or "this is step" in b)]
    def step(s, k, v=0): s.q("a full step", [f"Which line is step {RO[k]} of the new input?", f"What does the machine give in step {RO[k]}?", f"Choose the correct step {RO[k]}."][v], " ".join(s.B[k-1]), s.lines(k), f"Steps: {s.all()}.", "lines")
    def last(s, v=0): k = len(s.B); s.q("last line", ["Which is the last line, when the arrangement is complete?", "Give the finished line for the new input.", "How does the line look when no item has to move any more?"][v], " ".join(s.B[-1]), s.lines(k), f"Steps: {s.all()}.", "lines")
    def count(s, v=0):
        k = len(s.B); f = (lambda x: str(x)) if v != 2 else (lambda x: "Step "+RO[x]); miss = s.n-1-k if s.r["kind"] not in ("both", "split") else 0
        w = [(f(s.n-1) if miss > 0 else None, "counts a step for every item and forgets that some are already in place"), (f(k+1), "counts the input or an empty step"), (f(k-1), "stops one step too early"), (f(k+2), "counts two steps too many"), (f(k-2), "stops two steps too early"), (f(k+3) if k+3 < 10 else None, "counts three steps too many")]
        s.q("number of steps", ["How many steps are needed to complete the arrangement?", "How many steps does the machine take for this input?", "Which step is the last one for this input?", "After how many steps is the new input in order?"][v], f(k), w, f"Steps: {s.all()}. So {k} steps.", "steps" if v == 2 else "numbers")
    def at(s, k, p, side, v=0):
        c = s.B[k-1]; i = idx(p, side, s.n); j = s.n-1-i; w = [(c[j] if j != i else None, f"counts from the {'right' if side == 'left' else 'left'}")]; w += [(s.B[q][i], f"reads step {RO[q+1]}") for q in (k-2, k) if 0 <= q < len(s.B)]+[(c[i+1] if i+1 < s.n else None, "one place too far to the right"), (c[i-1] if i else None, "one place too far to the left"), (s.it[i], "reads the input")]+[(x, "stands in another place") for x in c]
        s.q("item at a place", f"Which {IT[s.kind]} {['is', 'stands'][v]} {OW[p]} from the {side}{['', ' end'][v]} in step {RO[k]}?", c[i], w, f"Step {RO[k]}: {' '.join(c)}.", "items")
    def place(s, k, x, side):
        c = s.B[k-1]; i = c.index(x); p = i+1 if side == "left" else s.n-i; w = [(ordn(s.n+1-p) if 2*p != s.n+1 else None, f"counts from the {'right' if side == 'left' else 'left'}")]
        for q in (k-2, k):
            if 0 <= q < len(s.B) and x in s.B[q]: j = s.B[q].index(x); w.append((ordn(j+1 if side == "left" else s.n-j), f"reads step {RO[q+1]}"))
        w += [(ordn(p+e), y) for e, y in ((1, "counts one place too many"), (-1, "counts one place too few"), (2, "counts two places too many"), (-2, "counts two places too few"), (3, "counts three places too many"), (-3, "counts three places too few")) if 1 <= p+e <= s.n]
        s.q("place of an item", f"In which place from the {side} is '{x}' in step {RO[k]}?", ordn(p), w, f"Step {RO[k]}: {' '.join(c)}.", "places")
    def between(s, k, x, y):
        c = s.B[k-1]; g = abs(c.index(x)-c.index(y))-1; i = s.it; f = lambda l: abs(l.index(x)-l.index(y))-1 if x in l and y in l else None; z = [(f(i), "reads the input")]+[(f(s.B[q]), f"reads step {RO[q+1]}") for q in (k-2, k) if 0 <= q < len(s.B)]+[(g+1, "counts one item too many"), (g-1, "counts one item too few"), (g+2, "counts both ends as well"), (g+3, "counts three too many"), (g+4, "counts four too many")]
        s.q("items between two", f"How many items stand between '{x}' and '{y}' in step {RO[k]}?", str(g), [(str(a), b) for a, b in z if a is not None and a >= 0], f"Step {RO[k]}: {' '.join(c)}.")
    def which(s, k): s.q("number of a given line", f"'{' '.join(s.B[k-1])}': which step of the new input is this?", "Step "+RO[k], [("Step "+RO[j], "gives '"+' '.join(s.B[j-1])+"'" if j <= len(s.B) else "the arrangement is complete before this step") for j in sorted(range(1, max(len(s.B), 5)+1), key=lambda j: abs(j-k)) if j != k], f"Steps: {s.all()}.", "steps")
    def calc(s, k, a, b, t="sum"):
        c = s.B[k-1]; f = (lambda x, y: int(x)+int(y)) if t == "sum" else (lambda x, y: abs(int(x)-int(y))); r = f(c[a-1], c[b-1]); w = [(f(s.it[a-1], s.it[b-1]), "reads the input")]+[(f(s.B[q][a-1], s.B[q][b-1]), f"reads step {RO[q+1]}") for q in (k-2, k) if 0 <= q < len(s.B)]+[(f(c[-a], c[-b]), "counts the places from the right"), (r+1, "slip of 1"), (r-1, "slip of 1"), (r+10, "slip of 10")]
        s.q("calculation with two numbers", f"What is the {t} of the {OW[a]} and the {OW[b]} number from the left in step {RO[k]}?", str(r), [(str(x), y) for x, y in w if x > 0], f"Step {RO[k]}: {' '.join(c)}. {c[a-1]} and {c[b-1]}: {r}.")
    def near(s, k, x):
        c = s.B[k-1]; i = c.index(x); g = lambda a, b: f"{a} and {b}"; L, R = c[i-1], c[i+1]; w = []
        for nm, l in [("the input", s.it)]+[(f"step {RO[q+1]}", s.B[q]) for q in (k-2, k) if 0 <= q < len(s.B)]:
            if x in l and 0 < l.index(x) < s.n-1:
                a, b = l[l.index(x)-1], l[l.index(x)+1]
                if {a, b} != {L, R}: w.append((g(a, b), f"reads {nm}"))
        ot = [y for y in c if y not in (x, L, R)]; w += [(g(L, y), f"{y} does not stand beside {x}") for y in ot[:2]]+[(g(y, R), f"{y} does not stand beside {x}") for y in ot[::-1][:2]]
        s.q("neighbours of an item", f"Which two items stand next to '{x}' in step {RO[k]}?", g(L, R), w, f"Step {RO[k]}: {' '.join(c)}.", "pairs of items")
    def first(s, x, p):
        k = next(i for i, c in enumerate(s.B, 1) if c[p-1] == x); s.q("step in which an item arrives", f"In which step does '{x}' first come to the {OW[p]} place from the left?", "Step "+RO[k], [("Step "+RO[j], f"'{s.B[j-1][p-1]}' stands there in this step" if j < k else "it has been there since an earlier step" if j <= len(s.B) and s.B[j-1][p-1] == x else "it is not the first time" if j <= len(s.B) else "the arrangement is complete before this step") for j in sorted(range(1, max(5, len(s.B))+1), key=lambda j: abs(j-k)) if j != k], f"Steps: {s.all()}.", "steps")
    def other(s, k, more=False, gap=2):
        """a later input of which only step k is known"""
        for _ in range(9999):
            it = s.pool(s.n, s.r); B = run(it, s.r);
            if len(B) < k+2: continue
            c = B[k-1]; C = run(c, s.r)
            if C == B[k:] and all(y == C for y in work(s.rs, c)) and (more or len(C) >= gap): break
        else: raise AssertionError("other")
        rest = "; ".join(f"{RO[k+i]}: {' '.join(x)}" for i, x in enumerate(C, 1))
        if more:
            n = len(C); s.q("steps that are still needed", f"For another input, step {RO[k]} is: {' '.join(c)}. How many more steps are needed?", str(n), [(str(n+k), "gives the number of all steps, not of those still needed"), (str(n+1), "counts the given step again"), (str(n-1) if n > 1 else None, "stops one step too early"), (str(n+2), "counts two steps too many"), (str(n+3), "counts three steps too many"), (str(n+5), "counts five steps too many")], f"Go on from the given step: {rest}. So {n} more.")
        else:
            key = C[gap-1]; w = [(" ".join(C[gap-2] if gap > 1 else c), f"this is step {RO[k+gap-1]}")]+([(" ".join(C[gap]), f"this is step {RO[k+gap+1]}")] if len(C) > gap else [])
            for i in rng.sample(range(s.n-1), s.n-1): x = key[:]; x[i], x[i+1] = x[i+1], x[i]; w.append((" ".join(x), f"{x[i+1]} and {x[i]} stand in the wrong order"))
            L = [" ".join(x) for x in C]; s.q("going on from a given step", f"Step {RO[k]} of another input reads: {' '.join(c)}. What will step {RO[k+gap]} be?", " ".join(key), [(a, b) for a, b in w if a not in L or "this is" in b], f"Go on from the given step: {rest}.", "lines")
# ------------- items
WORDS = "apple bridge candle desert engine forest garden hotel island jacket kettle lemon market needle orange pencil queen river silver temple umbrella village window yellow zebra cat sun moon tree stone flower holiday mountain computer ink fog ship plant school kingdom daughter hospital chocolate butterfly".split()
def WP(n, r):
    while True:
        w = rng.sample(WORDS, n)
        if r.get("key") == "length" and len({len(x) for x in w}) < n: continue
        if r.get("key") == "last" and len({x[-1] for x in w}) < n: continue
        if len({x[0] for x in w}) == n: return w
def NP(n, r):
    while True:
        w = [str(x) for x in rng.sample(range(13, 98), n)]
        if any(x.endswith("0") or x[0] == x[1] for x in w) or len({ds(x) for x in w}) < (n if r.get("key") == "digits" else 0) or (r.get("key") == "digits" and [ds(x) for x in w] == sorted(map(ds, w))): continue
        if "op1" in r and any(abs(int(a)-int(b)) < 4 for a, b in itertools.combinations(w, 2)): continue
        return w
def MP(n, r):
    while True:
        a = [x for x in WP(n//2, {})]; b = NP(n//2, dict(op1="x")); c = a+b; rng.shuffle(c)
        if not any(x[::-1] in b for x in b): return c
def mid(s, k): return rng.choice(s.B[k-1][1:-1])
# ------------- the twelve machines
a = Set("S1", "E", "words from A to Z", dict(kind="left", key="alpha", rev=False), WP, 6, "in each step the next word in the order of the dictionary goes to the left, the others move on.", 4); a.step(2); a.at(3, 3, "right"); a.count(); a.which(3); a.place(1, a.it[1], "left")
b = Set("S2", "E", "numbers from small to large", dict(kind="left", key="value", rev=False), NP, 6, "in each step the next smallest number goes to the left, the others move on.", 4); b.step(3, 1); b.at(2, 5, "left", 1); b.calc(1, 1, 6); b.last(1); b.count(2)
c = Set("S3", "M", "numbers from large to small", dict(kind="left", key="value", rev=True), NP, 7, "in each step the next largest number goes to the left, the others move on.", 4); c.step(3, 2); c.count(1); c.between(2, *rng.sample(c.it, 2)); c.calc(4, 2, 7, "difference"); c.other(2, True)
e = Set("S4", "M", "words filled from the right end", dict(kind="right", key="alpha", rev=False), WP, 7, "in each step the last word of the dictionary order that is not yet placed goes to the right end, in front of those already placed.", 4); e.step(2, 1); e.near(3, mid(e, 3)); e.count(2); e.at(4, 4, "left"); e.other(2)
f = Set("S5", "M", "word and number by turns", dict(kind="turns", first="w", wrev=False, nrev=True), MP, 8, "the line is filled from the left with a word (A to Z) and a number (large to small) by turns, one item a step.", 5, 7); f.step(4); f.at(3, 6, "left", 1); f.place(5, mid(f, 5), "right"); f.which(2); f.count()
g = Set("S6", "M", "number and word by turns", dict(kind="turns", first="n", wrev=True, nrev=False), MP, 8, "the line is filled from the left with a number (small to large) and a word (Z to A) by turns, one item a step.", 5, 7); g.step(3, 2); g.near(2, mid(g, 2)); g.last(2); g.between(4, *rng.sample(g.it, 2)); g.count(1)
h = Set("S7", "M", "two numbers a step, both ends", dict(kind="both", key="value", rev=False, op1="same", op2="same"), NP, 8, "in each step the smallest free number goes to the left end and the largest free number to the right end.", 3, 4); h.step(2); h.calc(3, 3, 6); h.place(1, mid(h, 1), "left"); h.at(2, 4, "right"); h.other(1)
i = Set("S8", "M", "exchange of two numbers", dict(kind="swap", key="value", rev=False), NP, 7, "in each step the next smallest number changes places with the number that stands in its place; the others do not move.", 4); i.step(2, 1); i.between(3, *rng.sample(i.it, 2)); i.count(3); i.calc(2, 4, 5); i.which(4)
j = Set("S9", "M", "words by number of letters", dict(kind="left", key="length", rev=False), WP, 6, "in each step the next shortest word goes to the left, the others move on.", 4); j.step(3); j.at(2, 4, "left", 1); j.last(1); j.place(1, mid(j, 1), "right"); j.other(1, True)
l = Set("S10", "M", "numbers by the sum of the digits", dict(kind="left", key="digits", rev=False), NP, 7, "in each step the number with the next smallest sum of digits goes to the left, the others move on.", 4); l.step(2, 2); l.near(3, mid(l, 3)); l.count(3); l.calc(4, 1, 6); l.which(3)
m = Set("S11", "D", "two numbers a step with a change", dict(kind="both", key="value", rev=True, op1="plus1", op2="minus1"), NP, 8, "in each step the largest free number goes to the left end and 1 is added to it, the smallest free number goes to the right end and 1 is taken from it.", 4, 4); m.step(3); m.calc(2, 2, 7); m.at(4, 5, "left"); m.last(2); m.calc(3, 1, 6, "difference") if 0 else m.near(2, m.B[1][3])
o = Set("S12", "D", "words left, turned numbers right", dict(kind="split", op2="turn"), MP, 8, "in each step the next word (A to Z) goes to the left end and the next largest number goes to the right end with its digits turned round.", 4, 4); o.step(2, 2); o.at(3, 3, "right", 1); o.near(1, o.B[0][4]); o.last(); o.between(3, o.B[2][1], o.B[2][5])
SIM = "chars"
