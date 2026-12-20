"""Sign Replacement: coded and exchanged signs; 30 question forms, two of each. Generator uses Fraction arithmetic through eval, solver its own parser."""
import re, itertools
from fractions import Fraction as Fr
from lrkit import Kit, clean
NAME = "Sign Replacement"; SHORT = "sign"; KIT = K = Kit(20); rng = K.rng
EASY_TEXT = "Change the signs first, then work in the right order."
PATTERN = ("No pattern in this paper: 2024 Slot 1 LR did not ask Sign Replacement. The set follows the usual CET forms: coded signs, exchanged signs and numbers, "
           "signs that make an equation true, and new operations.")
SOLVER = "The solver gets only the text read back from the final PDF, changes the signs and numbers as the question says and works the line out with its own parser (brackets, then × and ÷, then + and −); for 'which makes it true' it tries every option"
OPS = "+−×÷"; W2 = {"+": "plus", "−": "minus", "×": "multiplied by", "÷": "divided by"}
# ---- generator arithmetic
def E(t):
    """value of a token list"""
    try: return eval("".join(f"Fr({x})" if x.isdigit() else {"−": "-", "×": "*", "÷": "/"}.get(x, x) for x in t))
    except ZeroDivisionError: return None
def LR(t):
    t = [x for x in t if x not in "()"]; v = Fr(int(t[0]))
    for o, n in zip(t[1::2], t[2::2]):
        n = int(n)
        if o == "÷" and not n: return None
        v = {"+": v+n, "−": v-n, "×": v*n, "÷": v/n if n else None}[o]
    return v
ok = lambda v: v is not None and v.denominator == 1 and v > 0
J = lambda t: re.sub(r"\( ", "(", " ".join(t)).replace(" )", ")")
def good(t):
    """every ÷ must come out whole when it is reached"""
    for i, x in enumerate(t):
        if x == "÷":
            j = i
            while j >= 2 and t[j-2] in "×÷": j -= 2
            if t[i+1] == "(" or t[j-1] == ")": continue
            if not ok(E(t[j-1:i+2])): return False
    return ok(E(t))
def rnd(ops, lo=2, hi=20):
    n = [str(rng.randint(lo, hi)) for _ in range(len(ops)+1)]; return [x for p in zip(n, ops) for x in p]+[n[-1]]
def find(ops, cond=lambda t: True, top=150):
    for _ in range(400000):
        t = rnd(ops)
        for i, x in enumerate(t):
            if x == "÷" and rng.random() < .7: t[i-1] = str(int(t[i+1])*rng.randint(2, 9))
        if max(int(x) for x in t if x.isdigit()) < 100 and len(set(x for x in t if x.isdigit())) == len(ops)+1 and good(t) and E(t) <= top and cond(t): return t
    raise AssertionError(ops)
mp = lambda t, m: [m.get(x, x) for x in t]
def opts(v, cand): return [(str(x), y) for x, y in [(c, n) for c, n in cand if ok(c)]+[(v+1, "slip of 1"), (v-1, "slip of 1"), (v+10, "slip of 10"), (v+2, "slip of 2"), (v-2, "slip of 2"), (v-10, "slip of 10")] if ok(x) and x != v]
def steps(t):
    a = [];
    for i, x in enumerate(t):
        if x in "×÷" and (i < 2 or t[i-2] not in "×÷"):
            j = i+2
            while j < len(t) and t[j] in "×÷": j += 2
            if t[i-1].isdigit() and all(y.isdigit() or y in "×÷" for y in t[i-1:j]): a.append(f"{J(t[i-1:j])} = {E(t[i-1:j])}")
    return f"{J(t)}: "+("; ".join(a)+"; " if a and len(t) > 3 else "")+f"result {E(t)}."
# ---- solver arithmetic
def ev(s):
    t = re.findall(r"\d+|[+−×÷()]", s); t = [Fr(int(x)) if x.isdigit() else x for x in t]; pos = 0
    def atom():
        nonlocal pos
        x = t[pos]; pos += 1
        if x == "(": v = exp(); assert t[pos] == ")"; pos += 1; return v
        assert isinstance(x, Fr); return x
    def term():
        nonlocal pos
        v = atom()
        while pos < len(t) and t[pos] in ("×", "÷"):
            o = t[pos]; pos += 1; n = atom(); v = v*n if o == "×" else v/n
        return v
    def exp():
        nonlocal pos
        v = term()
        while pos < len(t) and t[pos] in ("+", "−"):
            o = t[pos]; pos += 1; n = term(); v = v+n if o == "+" else v-n
        return v
    v = exp(); assert pos == len(t), s; return v
def true(eq):
    try: a, b = eq.split("="); return ev(a) == ev(b)
    except ZeroDivisionError: return False
def subs(s, m): return re.sub(r"\d+|[A-Z]|[+−×÷@#$%&*△□○◇]", lambda z: m.get(z[0], z[0]), s)
QT = r"'([^']+)' (?:means|stands for) '([^']+)'"; BACK = {v: k for k, v in W2.items()}
def dec(t): return {BACK.get(a, a): BACK.get(b, b) for a, b in re.findall(QT, t)}
ex = lambda a, b: {a: b, b: a}
@K.rule(r"'(?:means|stands for)|' (?:means|stands for) '.*?what is the value of (.+?)\?$")
def _(m, o, d, x): v = ev(subs(m[1], dec(m.string))); return str(v)
# ---------------- coded signs, value
def code(d, concept, text, keys, ops, sep=", ", words=False, par=None):
    """keys: printed code signs; the real signs are a shuffled copy"""
    for _ in range(200):
        real = rng.sample(OPS, len(keys)) if len(keys) < 4 else rng.sample(OPS, 4)
        if all(a != b for a, b in zip(keys, real)) and set(ops) <= set(real): break
    back = dict(zip(real, keys)); t = find(ops, lambda t: LR(t) != E(t) if re.search('[+−].*[×÷]', ops) else True)
    if par:
        for _ in range(20000):
            t = find(ops); i = par; t = t[:i]+["("]+t[i:i+3]+[")"]+t[i+3:]
            if good(t) and ok(E(t)) and E(t) != E([x for x in t if x not in "()"]) and E(t) < 200: break
        else: raise AssertionError("bracket")
    p = mp(t, back); v = E(t); ss = [(t[i], i) for i in range(len(t)) if t[i] in OPS]; one = t[:]
    cand = [(LR(t), "works from left to right without the order of × and ÷")] if not par else [(E([x for x in t if x not in "()"]), "forgets the brackets")]
    if all(k in OPS for k in keys): cand += [(E(p), "calculates with the printed signs"), (E(mp(p, {keys[0]: real[0]})), f"changes only the sign {keys[0]}"), (E(mp(p, {keys[1]: real[1]})), f"changes only the sign {keys[1]}")]
    for a, b in itertools.combinations(real, 2): cand.append((E(mp(t, ex(a, b))), f"takes {a} for {b}"))
    q = W2 if words else {x: x for x in OPS}; l = [f"'{q.get(k, k)}' {'stands for' if rng.random() < 0 else 'means'} '{q[r]}'" for k, r in zip(keys, real)]
    K.add(d, concept, text.format(l=sep.join(l[:-1])+" and "+l[-1], s=J(p)), str(v), opts(v, cand), "After the change: "+steps(t))
for o in ("×+", "÷−"): code("E", "two coded signs", "If {l}, what is the value of {s}?", ["+", "−"] if o == "×+" else ["×", "+"], o)
for o in ("+×", "−÷"): code("E", "letters as signs", "{l}. Work out: what is the value of {s}?", ["P", "Q", "R"] if o[0] == "+" else ["A", "B", "C"], o)
for o in ("×−÷+", "+÷−×"): code("M", "four coded signs", "In a code {l}. In this code, what is the value of {s}?", list("+−×÷") if o[0] == "×" else list("÷×−+"), o)
for o in ("÷×−", "+×÷−"): code("M", "four letters as signs", "{l}. Using these meanings, what is the value of {s}?", list("PQRS") if len(o) == 3 else list("KLMN"), o)
for o in ("×÷+", "−×+"): code("M", "signs given in words", "On a faulty calculator {l}. On it, what is the value of {s}?", list("×+−÷") if o[0] == "×" else list("−÷+×"), o, "; ", True)
for o, b in (("×+−", 2), ("÷−+", 2)): code("M", "coded signs with brackets", "Keep the brackets: {l}. Then what is the value of {s}?", list("@#$%") if o[0] == "×" else list("&%@#"), o, ", ", False, b)
# ---------------- exchanged signs, value
def swap(d, concept, text, a, b, ops, nums_=False, dif=False):
    t = find(ops, lambda t: ok(E(mp(t, ex(a, b)))) is True or not dif); p = mp(t, ex(a, b)); v = E(t)
    if nums_:
        for _ in range(5000):
            t = find(ops); N = [x for x in t if x.isdigit()]; x, y = rng.sample(N, 2); p = mp(mp(t, ex(x, y)), ex(a, b)); v = E(t)
            if E(mp(p, ex(a, b))) != v and E(mp(p, ex(x, y))) != v: break
        K.add(d, concept, text.format(a=a, b=b, x=x, y=y, s=J(p)), str(v), opts(v, [(E(mp(p, ex(a, b))), "exchanges only the signs"), (E(mp(p, ex(x, y))), "exchanges only the numbers"), (E(p), "changes nothing"), (LR(t), "works from left to right without the order of × and ÷")]), "After the change: "+steps(t)); return
    if dif:
        for _ in range(5000):
            t = find(ops); p = mp(t, ex(a, b))
            if good(p) and E(p) != E(t): break
        v = abs(E(p)-E(t)); K.add(d, concept, text.format(a=a, b=b, s=J(p)), str(v), opts(v, [(E(t), "gives the new value, not the change"), (E(p), "gives the old value, not the change"), (E(t)+E(p), "adds the two values"), (abs(LR(t)-LR(p)), "works from left to right without the order of × and ÷")]), f"Before: {steps(p)} After: {steps(t)} Change: {v}."); return
    K.add(d, concept, text.format(a=a, b=b, s=J(p)), str(v), opts(v, [(E(p), "calculates with the printed signs"), (LR(t), "works from left to right without the order of × and ÷"), (E(mp(p, {a: b})), f"changes {a} to {b}, but not {b} to {a}"), (E(mp(p, {b: a})), f"changes {b} to {a}, but not {a} to {b}"), (LR(p), "printed signs from left to right")]), "After the change: "+steps(t))
swap("E", "two signs exchanged", "The signs {a} and {b} change places. Calculate {s}.", "+", "×", "×+"); swap("E", "two signs exchanged", "The signs {a} and {b} change places. Calculate {s}.", "−", "÷", "−÷")
swap("M", "two signs exchanged in a long line", "Find the result of {s} after the signs {a} and {b} have been interchanged.", "÷", "+", "+÷−×"); swap("M", "two signs exchanged in a long line", "Find the result of {s} after the signs {a} and {b} have been interchanged.", "×", "−", "×+÷−")
swap("M", "signs and numbers exchanged", "Interchange {a} and {b}, and also the numbers {x} and {y}. What does {s} give then?", "+", "−", "×+−", True); swap("M", "signs and numbers exchanged", "Interchange {a} and {b}, and also the numbers {x} and {y}. What does {s} give then?", "×", "÷", "÷+×", True)
swap("M", "change of the value", "By how much does the value of {s} change when {a} and {b} are interchanged?", "+", "−", "×+−", False, True); swap("M", "change of the value", "By how much does the value of {s} change when {a} and {b} are interchanged?", "×", "+", "+×−", False, True)
@K.rule(r"^The signs (\S) and (\S) change places\. Calculate (.+)\.$")
def _(m, o, d, x): return str(ev(subs(m[3], ex(m[1], m[2]))))
@K.rule(r"^Find the result of (.+?) after the signs (\S) and (\S) have been interchanged")
def _(m, o, d, x): return str(ev(subs(m[1], ex(m[2], m[3]))))
@K.rule(r"^Interchange (\S) and (\S), and also the numbers (\d+) and (\d+)\. What does (.+?) give then")
def _(m, o, d, x): return str(ev(subs(m[5], {**ex(m[1], m[2]), **ex(m[3], m[4])})))
@K.rule(r"^By how much does the value of (.+?) change when (\S) and (\S) are interchanged")
def _(m, o, d, x): return str(abs(ev(m[1])-ev(subs(m[1], ex(m[2], m[3])))))
# ---------------- which sign
for a, g in (("÷", 0), ("×", 1)):
    for _ in range(9999):
        t = find(a+"+" if not g else "+"+a); r = E(t); i = t.index(a); V = {o: E(t[:i]+[o]+t[i+1:]) for o in OPS}; J2 = {("+", "−"): 1}
        if [o for o in OPS if V[o] == r] == [a] and all(x is not None for x in V.values()): break
    f = lambda v: f"{v}" if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    K.add("E", "one missing sign", f"Which sign takes the place of the star in {J(t[:i]+['*']+t[i+1:])} = {r}?", a, [(o, f"gives {f(V[o])}") for o in OPS if o != a]+[("No sign fits", f"{a} gives {r}")], f"Try the signs: {steps(t)}", "signs")
@K.rule(r"^Which sign takes the place of the star in (.+?)\?$")
def _(m, o, d, x): return [v for v in o.values() if len(v) == 1 and true(m[1].replace("*", v))]
PAIRS = list(itertools.combinations(OPS, 2))
def whichswap(d, concept, text, ops, n=4):
    for _ in range(20000):
        t = find(ops); pr = [p for p in PAIRS if set(p) & set(t)]; a, b = rng.choice([p for p in pr if set(p) <= set(t)]); p = mp(t, ex(a, b)); r = E(t); V = {q: E(mp(p, ex(*q))) for q in pr}
        if sum(v == r for v in V.values()) == 1 and E(p) != r and sum(v is not None for v in V.values()) > 4: break
    K.add(d, concept, text.format(s=f"{J(p)} = {r}"), f"{a} and {b}", [(f"{x} and {y}", f"gives {V[x, y] if V[x, y].denominator == 1 else 'no whole number'} instead of {r}") for x, y in rng.sample(pr, len(pr)) if (x, y) != (a, b) and V[x, y] is not None], f"After {a} and {b} change places: {steps(t)}", "pairs of signs")
whichswap("E", "pair of signs to exchange, short", "{s} is wrong. Which two signs must change places to make it right?", "×−+"); whichswap("E", "pair of signs to exchange, short", "{s} is wrong. Which two signs must change places to make it right?", "+÷−")
whichswap("M", "pair of signs to exchange", "Which interchange of two signs corrects the equation {s}?", "÷×−+"); whichswap("M", "pair of signs to exchange", "Which interchange of two signs corrects the equation {s}?", "−×÷+")
@K.rule(r"^(.+?) is wrong\. Which two signs must change places")
def _(m, o, d, x): return [v for v in o.values() if true(subs(m[1], ex(v[0], v[-1])))]
@K.rule(r"^Which interchange of two signs corrects the equation (.+?)\?$")
def _(m, o, d, x): return [v for v in o.values() if true(subs(m[1], ex(v[0], v[-1])))]
def whichnum(d, concept, text, ops):
    for _ in range(20000):
        t = find(ops); N = [x for x in t if x.isdigit()]; pr = list(itertools.combinations(N, 2)); a, b = rng.choice(pr); p = mp(t, ex(a, b)); r = E(t); V = {q: E(mp(p, ex(*q))) for q in pr}
        if sum(v == r for v in V.values()) == 1 and E(p) != r: break
    q = [x for x in p if x.isdigit()]; s = lambda x, y: f"{x} and {y}" if q.index(x) < q.index(y) else f"{y} and {x}"
    K.add(d, concept, text.format(s=f"{J(p)} = {r}"), s(a, b), [(s(x, y), f"gives {V[x, y] if V[x, y].denominator == 1 else 'no whole number'} instead of {r}") for x, y in rng.sample(pr, len(pr)) if {x, y} != {a, b}], f"After {a} and {b} change places: {steps(t)}", "pairs of numbers")
whichnum("M", "pair of numbers to exchange", "Which two numbers have to be interchanged so that {s} becomes true?", "×+−"); whichnum("M", "pair of numbers to exchange", "Which two numbers have to be interchanged so that {s} becomes true?", "−÷+")
@K.rule(r"^Which two numbers have to be interchanged so that (.+?) becomes true")
def _(m, o, d, x): return [v for v in o.values() if true(subs(m[1].split("=")[0], ex(*v.split(" and ")))+"="+m[1].split("=")[1])]
# signs in gaps
def gaps(d, concept, text, ops, withresult=True, perm=False):
    allp = list(itertools.permutations(ops)) if perm else list(itertools.product(OPS, repeat=len(ops)))
    for _ in range(20000):
        t = find(ops, top=90); N = t[::2]; r = E(t); V = {q: E([x for p in zip(N, q) for x in p]+[N[-1]]) for q in allp}
        if sum(v == r for v in V.values()) == 1: break
    else: raise AssertionError(concept)
    key = tuple(ops); ot = [q for q in allp if q != key and V[q] is not None]; rng.shuffle(ot); ot.sort(key=lambda q: (-sum(x == y for x, y in zip(q, key)), V[q].denominator != 1)); sh = lambda q: " ".join(q)
    K.add(d, concept, text.format(s=" * ".join(N), r=r, o=", ".join(sorted(ops, key=OPS.index))), sh(key), [(sh(q), f"gives {V[q] if V[q].denominator == 1 else 'no whole number'} instead of {r}") for q in ot], steps(t), "rows of signs")
gaps("M", "three signs to fill in", "Put signs in place of the stars, from left to right, so that {s} = {r}.", "×−+"); gaps("M", "three signs to fill in", "Put signs in place of the stars, from left to right, so that {s} = {r}.", "÷+×")
gaps("M", "order of given signs", "The signs {o} are used once each. In which order do they replace the stars in {s} to give {r}?", "−÷+", perm=True); gaps("M", "order of given signs", "The signs {o} are used once each. In which order do they replace the stars in {s} to give {r}?", "+×÷", perm=True)
@K.rule(r"^Put signs in place of the stars, from left to right, so that (.+?) = (\d+)\.$")
def _(m, o, d, x):
    f = lambda v: (lambda i: re.sub(r"\*", lambda z: next(i), m[1]))(iter(v.split())); return [v for v in o.values() if true(f(v)+" = "+m[2])]
@K.rule(r"^The signs .+? are used once each\. In which order do they replace the stars in (.+?) to give (\d+)")
def _(m, o, d, x): f = lambda v: (lambda i: re.sub(r"\*", lambda z: next(i), m[1]))(iter(v.split())); return [v for v in o.values() if true(f(v)+" = "+m[2])]
def balance(d, concept, text, left, right):
    key = tuple(left)+("=",)+tuple(right); n = len(key)
    allq = [q for q in itertools.product("+−×÷=", repeat=n) if q.count("=") == 1]
    def val(N, q): i = q.index("="); g = lambda N, q: E([x for p in zip(N, q) for x in p]+[N[-1]]); return g(N[:i+1], q[:i]), g(N[i+1:], q[i+1:])
    for _ in range(20000):
        t, u = find(left, top=60), find(right, top=200) if right else None
        if u is None: break
        for k in range(2, 13):
            u2 = u[:]; u2[-1] = str(k)
            if good(u2) and E(u2) == E(t) and len(set(t[::2]+u2[::2])) == n+1:
                N = t[::2]+u2[::2]; V = {q: val(N, q) for q in allq}; good_ = [q for q, (a, b) in V.items() if a is not None and a == b]
                if key in good_: break
        else: continue
        break
    else: raise AssertionError(concept)
    ot = [q for q in allq if q not in good_ and None not in V[q]]; rng.shuffle(ot); ot.sort(key=lambda q: (-sum(a == b for a, b in zip(q, key)), q.index("=") != key.index("="))); f = lambda v: str(v) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    K.add(d, concept, text.format(s=" * ".join(N)), " ".join(key), [(" ".join(q), f"the two sides are {f(V[q][0])} and {f(V[q][1])}") for q in ot], f"{J(t)} = {E(t)} and {J(u2)} = {E(u2)}.", "rows of signs")
balance("M", "signs that balance an equation", "Which row of signs, put in place of the stars in {s}, gives a true equation?", "×−", "+"); balance("M", "signs that balance an equation", "Which row of signs, put in place of the stars in {s}, gives a true equation?", "÷+", "−")
@K.rule(r"^Which row of signs, put in place of the stars in (.+?), gives a true equation")
def _(m, o, d, x): f = lambda v: (lambda i: re.sub(r"\*", lambda z: next(i), m[1]))(iter(v.split())); return [v for v in o.values() if true(f(v))]
# ---------------- equations as options
def eqs(d, concept, text, m_, keys, real, neg=False, shapes=("×+", "÷−", "+×", "−÷", "×−")):
    """options are equations in printed (coded) signs"""
    back = dict(zip(real, keys)); L = []
    for i, s in enumerate(shapes):
        right = (i == 0) != neg
        for _ in range(9999):
            t = find(s, top=99); p = mp(t, back); v = E(t); bad = [(E(p) if all(k in OPS for k in keys) else LR(t), "is right only with the printed signs" if all(k in OPS for k in keys) else "is right only when one works from left to right"), (LR(t), "is right only when one works from left to right"), (v+rng.choice([2, 3, 10]), "does not come out")]
            b = next((z for z in bad if ok(z[0]) and z[0] != v and z[0] < 200), None)
            if b: break
        L.append((J(p)+f" = {v if right else b[0]}", t, v, b))
    k = L[0]; K.add(d, concept, text.format(l=m_), k[0], [(e, f"{J(t)} = {v}"+("; so it is right" if neg else f", so it {b[1]}" if "comes" not in b[1] else "")) for e, t, v, b in L[1:]], f"After the change: {J(k[1])} = {k[2]}"+(f", and not {k[0].split('= ')[1]}. The other four are right." if neg else "."), "equations")
qq = lambda ks, rs: ", ".join(f"'{k}' means '{r}'" for k, r in zip(ks, rs))
eqs("M", "true equation in a code", "Here {l}. Which equation is then correct?", qq("+÷×−", "÷×−+"), "+÷×−", "÷×−+"); eqs("M", "true equation in a code", "Here {l}. Which equation is then correct?", qq("ABCD", "+÷−×"), "ABCD", "+÷−×", False, ("−÷", "+×", "×−", "÷+", "×+"))
eqs("M", "false equation in a code", "Suppose {l}. Four equations are then correct. Which one is wrong?", qq("△□○◇", "×−÷+"), "△□○◇", "×−÷+", True); eqs("M", "false equation in a code", "Suppose {l}. Four equations are then correct. Which one is wrong?", qq("×+÷−", "+×−÷"), "×+÷−", "+×−÷", True, ("÷+", "×−", "+×", "−÷", "×+"))
@K.rule(r"^Here (.+?)\. Which equation is then correct")
def _(m, o, d, x): k = dec(m.string); return [v for v in o.values() if true(subs(v, k))]
@K.rule(r"^Suppose (.+?)\. Four equations are then correct")
def _(m, o, d, x): k = dec(m.string); return [v for v in o.values() if not true(subs(v, k))]
eqs("M", "true equation after an exchange", "The signs {l} are interchanged everywhere. Which of these becomes a true equation?", "+ and ÷", "+÷×−", "÷+×−", False, ("×−", "÷+", "+×", "−÷", "×+")); eqs("M", "true equation after an exchange", "The signs {l} are interchanged everywhere. Which of these becomes a true equation?", "× and −", "×−+÷", "−×+÷", False, ("÷+", "×−", "+×", "−÷", "×+"))
@K.rule(r"^The signs (\S) and (\S) are interchanged everywhere\. Which of these becomes a true")
def _(m, o, d, x): return [v for v in o.values() if true(subs(v, ex(m[1], m[2])))]
# missing number
def missing(d, concept, text, keys, real, ops, h):
    back = dict(zip(real, keys)); t = find(ops); r = E(t); p = mp(t, back); v = Fr(int(t[h])); p[h] = "?"; c = []
    for w in range(1, 200):
        if E(t[:h]+[str(w)]+t[h+1:]) == r and w != v: raise AssertionError("two numbers")
    for w in range(1, 200):
        if LR(t[:h]+[str(w)]+t[h+1:]) == r: c.append((Fr(w), "works from left to right without the order of × and ÷"))
    for a, b in itertools.combinations(OPS, 2):
        for w in range(1, 100):
            if E(mp(t[:h]+[str(w)]+t[h+1:], ex(a, b))) == r: c.append((Fr(w), f"takes {a} for {b}"))
    K.add(d, concept, text.format(l=qq(keys, real), s=f"{J(p)} = {r}"), str(v), opts(v, c), f"In real signs: {J(t[:h]+['?']+t[h+1:])} = {r}. The missing number is {v}, because {steps(t)}")
missing("M", "missing number in a coded equation", "If {l}, which number is missing in {s}?", "WXYZ", "−+÷×", "×−+", 4); missing("M", "missing number in a coded equation", "If {l}, which number is missing in {s}?", "÷×+−", "+÷−×", "+×−", 2)
@K.rule(r"which number is missing in (.+?)\?$")
def _(m, o, d, x): k = dec(m.string); return [v for v in o.values() if true(subs(m[1].replace("?", v), k))]
# largest value
def largest(d, concept, text, a, b, big):
    for _ in range(9999):
        T = [find(s, top=120) for s in ("×+", "+×", "÷+", "−÷", "×−")]; V = [E(t) for t in T]; P = [mp(t, ex(a, b)) for t in T]; f = max if big else min; k = V.index(f(V)); U = [E(p) for p in P]
        if V.count(f(V)) == 1 and None not in U and U.index(f(U)) != k: break
    K.add(d, concept, text.format(a=a, b=b), J(P[k]), [(J(P[i]), f"gives {V[i]}"+("; it is the "+("largest" if big else "smallest")+" only with the printed signs" if U[i] == f(U) else "")) for i in range(5) if i != k], f"After the change: {J(T[k])} = {V[k]}; the others give {', '.join(str(V[i]) for i in range(5) if i != k)}.", "expressions")
largest("M", "largest or smallest value", "After {a} and {b} have been interchanged, which expression has the largest value?", "+", "×", 1); largest("M", "largest or smallest value", "After {a} and {b} have been interchanged, which expression has the smallest value?", "−", "÷", 0)
@K.rule(r"^After (\S) and (\S) have been interchanged, which expression has the (largest|smallest) value")
def _(m, o, d, x): V = {v: ev(subs(v, ex(m[1], m[2]))) for v in o.values()}; b = (max if m[3] == "largest" else min)(V.values()); return [v for v in V if V[v] == b]
# new operations
NEW = {"2a + b": lambda a, b: 2*a+b, "a × b − a": lambda a, b: a*b-a, "a² − b": lambda a, b: a*a-b, "(a + b) × 2": lambda a, b: (a+b)*2, "3a − b": lambda a, b: 3*a-b, "a × b + 1": lambda a, b: a*b+1}
def new1(d, concept, text, f, g, a, b, c):
    F, G = NEW[f], NEW[g]; u = F(a, b); v = G(u, c); cand = [(G(F(b, a), c), "exchanges the two numbers in the first step"), (G(c, u), "exchanges the two numbers in the second step"), (F(a, G(b, c)), "starts with the second operation"), (F(u, c), "uses the first rule twice"), (G(G(a, b), c), "uses the second rule twice"), (F(G(a, b), c), "exchanges the two rules")]
    K.add(d, concept, text.format(f=f, g=g, a=a, b=b, c=c), str(v), opts(Fr(v), [(Fr(x), y) for x, y in cand]), f"First {a} and {b}: {f} = {u}. Then {u} and {c}: {g} = {v}.")
new1("M", "two new operations", "For any numbers, a △ b = {f} and a □ b = {g}. What is ({a} △ {b}) □ {c}?", "2a + b", "a × b − a", 4, 3, 5); new1("M", "two new operations", "For any numbers, a △ b = {f} and a □ b = {g}. What is ({a} △ {b}) □ {c}?", "a² − b", "(a + b) × 2", 5, 12, 6)
def lit(f, a, b):
    s = f.replace("a²", f"{a} × {a}"); s = re.sub(r"(\d)([ab])", r"\1 × \2", s); return ev(s.replace("a", str(a)).replace("b", str(b)))
@K.rule(r"^For any numbers, a △ b = (.+?) and a □ b = (.+?)\. What is \((\d+) △ (\d+)\) □ (\d+)")
def _(m, o, d, x): return str(lit(m[2], lit(m[1], int(m[3]), int(m[4])), int(m[5])))
def digits(d, concept, text, ops, x, y):
    tr = str.maketrans(x+y, y+x)
    for _ in range(9999):
        t = find(ops); p = [z.translate(tr) for z in t]
        if sum(a != b for a, b in zip(t, p)) > 1 and any(len(a) == 2 and a != b for a, b in zip(t, p)) and all(z != "0" and not z.startswith("0") for z in p) and x in "".join(p) and y in "".join(p) and E(t) > 12: break
    v = E(t); K.add(d, concept, text.format(x=x, y=y, s=J(p)), str(v), opts(v, [(E(p), "changes nothing"), (E([z.translate(str.maketrans(x, y)) for z in p]), f"changes only {x} to {y}"), (E([z.translate(str.maketrans(y, x)) for z in p]), f"changes only {y} to {x}"), (LR(t), "works from left to right without the order of × and ÷"), (E([z.translate(tr) if len(z) == 1 else z for z in p]), "does not change the digits inside the numbers of two digits")]), "After the change: "+steps(t))
digits("M", "two digits exchanged", "In every number of {s} the digits {x} and {y} are interchanged. What is the new result?", "×+−", "3", "5"); digits("M", "two digits exchanged", "In every number of {s} the digits {x} and {y} are interchanged. What is the new result?", "+÷−", "2", "4")
@K.rule(r"^In every number of (.+?) the digits (\d) and (\d) are interchanged")
def _(m, o, d, x): return str(ev("".join({m[2]: m[3], m[3]: m[2]}.get(c, c) for c in m[1])))
def compare(d, concept, text, keys, real, o1, o2):
    back = dict(zip(real, keys))
    while True:
        t, u = find(o1, top=99), find(o2, top=60)
        if E(t)-E(u) > 8: break
    v = E(t)-E(u); K.add(d, concept, text.format(l=qq(keys, real), s=J(mp(t, back)), u=J(mp(u, back))), str(v), opts(v, [(E(t), "gives only the first value"), (E(u), "gives only the second value"), (E(t)+E(u), "adds the two values"), (abs(LR(t)-LR(u)), "works from left to right without the order of × and ÷")]), f"First: {steps(t)} Second: {steps(u)} Difference: {v}.")
compare("M", "difference of two coded lines", "{l}. By how much is {s} greater than {u}?", "EFGH", "×+÷−", "×+", "−÷"); compare("M", "difference of two coded lines", "{l}. By how much is {s} greater than {u}?", "÷−+×", "+×−÷", "+×", "÷+")
@K.rule(r"By how much is (.+?) greater than (.+?)\?$")
def _(m, o, d, x): k = dec(m.string); return str(ev(subs(m[1], k))-ev(subs(m[2], k)))
# ---------------- difficult
def both(d, concept, text, ops):
    for _ in range(40000):
        t = find(ops); N = [x for x in t if x.isdigit()]; a, b = rng.choice([q for q in PAIRS if set(q) <= set(t)]); x, y = rng.sample(N, 2); p = mp(mp(t, ex(x, y)), ex(a, b)); r = E(t); C = [(s, n) for s in PAIRS if set(s) <= set(t) for n in itertools.combinations(N, 2)]; V = {c: E(mp(mp(p, ex(*c[0])), ex(*c[1]))) for c in C}
        if sum(v == r for v in V.values()) == 1 and all(E(mp(p, ex(*c))) != r for c in list(PAIRS)+list(itertools.combinations(N, 2))): break
    q = [z for z in p if z.isdigit()]; s = lambda c: f"{c[0][0]} and {c[0][1]}, "+" and ".join(sorted(c[1], key=q.index)); key = next(c for c in C if V[c] == r); ot = [c for c in C if c != key and V[c] is not None]; rng.shuffle(ot); ot.sort(key=lambda c: (c[0] != key[0])+(c[1] != key[1])); ot = ot[:2]+[c for c in ot if c[0] != key[0]][:4]
    K.add(d, concept, text.format(s=f"{J(p)} = {r}"), s(key), [(s(c), f"gives {V[c] if V[c].denominator == 1 else 'no whole number'} instead of {r}") for c in ot], f"After both changes: {steps(t)}", "signs and numbers")
both("D", "signs and numbers to exchange", "One pair of signs and one pair of numbers must change places so that {s} becomes true. Which pairs?", "×+−"); both("D", "signs and numbers to exchange", "One pair of signs and one pair of numbers must change places so that {s} becomes true. Which pairs?", "÷−×")
@K.rule(r"^One pair of signs and one pair of numbers must change places so that (.+?) becomes true")
def _(m, o, d, x):
    l, r = m[1].split("="); R = []
    for v in o.values(): a, b, p, q = re.match(r"(\S) and (\S), (\d+) and (\d+)", v).groups(); R += [v] if ev(subs(l, {**ex(a, b), **ex(p, q)})) == int(r) else []
    return R
def deduce(d, concept, text, keys, ops):
    """meaning of three letters must be found from examples"""
    for _ in range(40000):
        real = rng.sample(OPS, 3); dm = dict(zip(keys, real)); back = {v: k for k, v in dm.items()}; e1, e2, e3 = ([str(rng.randint(2, 12)), k, str(rng.randint(2, 12))] for k in keys)
        EX = [e1, e2, e3];
        for e in EX:
            if dm[e[1]] == "÷": e[0] = str(int(e[2])*rng.randint(2, 6))
        if not all(good(mp(e, dm)) and e[0] != e[2] and sum(E([e[0], o, e[2]]) == E(mp(e, dm)) for o in OPS) == 1 for e in EX): continue
        s = [rng.choice(real) for _ in range(3)]
        if set(s) != set(real): continue
        t = find(s); break
    v = E(t); p = mp(t, back); K.add(d, concept, text.format(e="; ".join(f"{J(e)} = {E(mp(e, dm))}" for e in EX), s=J(p)), str(v), opts(v, [(LR(t), "finds the signs, but works from left to right")]+[(E(mp(t, ex(a, b))), f"takes {a} for {b}") for a, b in itertools.combinations(real, 2)]), "The examples show: "+", ".join(f"{k} = {dm[k]}" for k in keys)+". Then "+steps(t))
deduce("D", "finding the code from examples", "The letters stand for the signs +, −, × or ÷: {e}. Find the value of {s}.", "PQR", 3); deduce("D", "finding the code from examples", "The letters stand for the signs +, −, × or ÷: {e}. Find the value of {s}.", "XYZ", 3)
@K.rule(r"^The letters stand for the signs .*?: (.+?)\. Find the value of (.+)\.$")
def _(m, o, d, x):
    L = sorted(set(re.findall("[A-Z]", m[1]))); r = set()
    for q in itertools.product(OPS, repeat=len(L)):
        k = dict(zip(L, q))
        if all(true(subs(e, k)) for e in m[1].split(";")): r.add(str(ev(subs(m[2], k))))
    return list(r)
def new2(d, concept, text, f, h, v):
    F = NEW[f]; r = F(F(h, v[0]), v[1]);
    sol = [n for n in range(1, 60) if F(F(n, v[0]), v[1]) == r]; assert sol == [h], sol
    a1 = [n for n in range(1, 300) if F(n, v[0]) == r]; a2 = [n for n in range(1, 300) if F(n, v[1]) == r]
    K.add(d, concept, text.format(f=f, a=v[0], b=v[1], r=r), str(h), opts(Fr(h), [(Fr(n), "goes back only one step") for n in a1+a2]+[(Fr(h+3), "slip of 3"), (Fr(h-2), "slip of 2")]), f"Go back step by step: the bracket must be {F(h, v[0])}, because with b = {v[1]} the rule then gives {r}. So the number is {h}: with b = {v[0]} the rule gives {F(h, v[0])}.")
new2("D", "unknown number in a new operation", "a ○ b stands for {f}. If (n ○ {a}) ○ {b} = {r}, what is n?", "3a − b", 7, (5, 8)); new2("D", "unknown number in a new operation", "a ○ b stands for {f}. If (n ○ {a}) ○ {b} = {r}, what is n?", "a × b + 1", 6, (4, 3))
@K.rule(r"^a ○ b stands for (.+?)\. If \(n ○ (\d+)\) ○ (\d+) = (\d+), what is n")
def _(m, o, d, x): return [str(n) for n in range(1, 400) if lit(m[1], lit(m[1], n, int(m[2])), int(m[3])) == int(m[4])]
def twoeq(d, concept, text, ops):
    for _ in range(40000):
        t, u = find(ops), find(ops[::-1]); a, b = rng.choice([q for q in PAIRS if set(q) <= set(ops)]); p, q = mp(t, ex(a, b)), mp(u, ex(a, b)); A_ = {s: (E(mp(p, ex(*s))) == E(t), E(mp(q, ex(*s))) == E(u)) for s in PAIRS}
        if sum(all(v) for v in A_.values()) == 1 and sum(any(v) for v in A_.values()) >= 2 and E(p) != E(t) and E(q) != E(u): break
    g = lambda s: "only the first equation becomes true" if A_[s][0] else "only the second equation becomes true" if A_[s][1] else "no equation becomes true"
    K.add(d, concept, text.format(s=f"{J(p)} = {E(t)}", u=f"{J(q)} = {E(u)}"), f"{a} and {b}", [(f"{s[0]} and {s[1]}", g(s)) for s in rng.sample(PAIRS, 6) if s != (a, b)], f"After {a} and {b} change places: {J(t)} = {E(t)} and {J(u)} = {E(u)}.", "pairs of signs")
twoeq("D", "one exchange for two equations", "The same exchange of two signs makes both {s} and {u} true. Which signs are exchanged?", "×−÷"); twoeq("D", "one exchange for two equations", "The same exchange of two signs makes both {s} and {u} true. Which signs are exchanged?", "+÷−")
@K.rule(r"^The same exchange of two signs makes both (.+?) and (\d.+?) true\. Which signs")
def _(m, o, d, x): return [v for v in o.values() if true(subs(m[1], ex(v[0], v[-1]))) and true(subs(m[2], ex(v[0], v[-1])))]
for o, w in (("÷+×−", "+×"), ("×−÷+", "−÷")):     # code and exchange of numbers together
    for _ in range(9999):
        keys = "EFGH" if o[0] == "÷" else "STUV"; real = rng.sample(OPS, 4); back = dict(zip(real, keys)); t = find(o, lambda t: LR(t) != E(t)); N = t[::2]; a, b = N[0], N[-1]; p = mp(mp(t, ex(a, b)), back); v = E(t); one = E(mp(t, ex(a, b)))
        if one != v: break
    K.add("D", "code and exchange of two numbers", f"{qq(keys, real)}. The first and the last number also change places. Find the result of {J(p)} now.", str(v), opts(v, [(one, "forgets to exchange the numbers"), (LR(t), "works from left to right without the order of × and ÷")]+[(E(mp(t, ex(x, y))), f"takes {x} for {y}") for x, y in PAIRS]), "After both changes: "+steps(t))
@K.rule(r"The first and the last number also change places\. Find the result of (.+?) now")
def _(m, o, d, x): s = subs(m[1], dec(m.string)); n = re.findall(r"\d+", s); i = iter([n[-1]]+n[1:-1]+[n[0]]); return str(ev(re.sub(r"\d+", lambda z: next(i), s)))
for q in K.Q: q["wrong"] = [(a, re.sub(r"(?<![\w)])-(?=\d)", "−", b)) for a, b in q["wrong"]]
SIM = "tokens"; SKEL_BY_RULE = True
