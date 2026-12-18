from qengine import *
NAME, SHORT = "Number Series", "number_series"
SKEL_BY_RULE = True   # every series stem has the same wording (exam format); the skeleton is the rule
PATTERN = ("PYQ Q1, Q20, Q37 (3 marks): 'find the wrong number' in a 7–8 term series; the options are terms of the series. Rules used: "
           "÷ by decreasing numbers, ÷ 4 with a planted error, ×2 + 1 / ×3 + 1 alternation. Medium questions: 10 wrong-term and 10 missing-term "
           "series with new rules (×a ± b, growing differences, n² / n³ ± k, alternating operations, Fibonacci-type, prime gaps).")

def regen(spec, n):
    k = spec["kind"]
    if k == "ops":
        t = [F(spec["a"])]
        for op, v in spec["ops"][:n - 1]:
            x = t[-1]; v = F(v); t.append({"+": x + v, "-": x - v, "*": x * v, "/": x / v}[op])
        return t
    if k == "fn": return [F(eval(spec["f"], {"n": i})) for i in range(spec["start"], spec["start"] + n)]
    if k == "fib":
        t = [F(spec["a"]), F(spec["b"])]
        while len(t) < n: t.append(t[-1] + t[-2])
        return t[:n]
    if k == "inter":
        a, b = regen(spec["s1"], (n + 1) // 2), regen(spec["s2"], n // 2)
        return [a[i // 2] if i % 2 == 0 else b[i // 2] for i in range(n)]
def show(t): return ", ".join(num(x) for x in t)

def nxt(add, tid, concept, spec, n, rule):
    t = regen(spec, n); ans = t[-1]; s = t[:-1]
    d1, d0 = s[-1] - s[-2], s[-2] - s[-3]
    cands = [(num(s[-1] + d1), "repeated the last difference"), (num(s[-1] * (s[-1] / s[-2])) if (s[-1] * s[-1] / s[-2]).denominator == 1 else None, "repeated the last ratio"),
             (num(ans + (d1 - d0)), "added the step change twice"), (num(ans - (d1 - d0) if d1 != d0 else ans - 1), "missed the step change"), (num(s[-1] + s[-2]), "added the last two terms"),
             (num(2 * s[-1]), "doubled the last term"), (num(ans + 2), "slipped by 2"), (num(ans - 2), "slipped by 2"), (num(ans + 10), "slipped by 10")]
    add(tid, concept, "number", f"What comes next in the series {show(s)}, ?", num(ans), cands, f"Rule: {rule}. Next term = {num(ans)}.", dict(spec=spec, n=n, mode="next"))

def mid(add, tid, concept, spec, n, k, rule):
    t = regen(spec, n); ans = t[k]; s = [num(x) if i != k else "?" for i, x in enumerate(t)]
    d = t[k - 1] - t[k - 2]
    cands = [(num(t[k - 1] + d), "repeated the previous difference"), (num(F(t[k - 1] + t[k + 1], 2)) if (t[k - 1] + t[k + 1]) % 2 == 0 else None, "averaged the neighbours"),
             (num(ans + 1), "slipped by 1"), (num(ans - 1), "slipped by 1"), (num(ans + d), "went one step too far"), (num(2 * t[k - 1]), "doubled the previous term"), (num(ans + 10), "slipped by 10"), (num(ans - 10), "slipped by 10")]
    add(tid, concept, "number", f"Which number should replace ? in the series {', '.join(s)}?", num(ans), cands, f"Rule: {rule}. ? = {num(ans)}.", dict(spec=spec, n=n, k=k, mode="mid"))

def wrong(add, tid, concept, spec, n, k, bad, rule):
    t = regen(spec, n); s = t[:]; s[k] = F(bad)
    others = [i for i in range(n) if i != k]
    others.sort(key=lambda i: abs(i - k))
    cands = [(num(s[i]), f"{num(s[i])} fits the rule ({rule})") for i in others]
    add(tid, concept, "term", f"Find the wrong number in the series: {show(s)}", num(bad), cands, f"Rule: {rule}. The term {num(bad)} should be {num(t[k])}.", dict(spec=spec, n=n, shown=[str(x) for x in s], mode="wrong"))

def O(a, *ops): return dict(kind="ops", a=a, ops=[list(o) for o in ops])
def Fn(f, start): return dict(kind="fn", f=f, start=start)

def build(add):
    nxt(add, "E1", "Constant difference", O(7, *[("+", 12)] * 5), 6, "add 12 each time")
    nxt(add, "E1", "Constant difference", O(104, *[("-", 13)] * 5), 6, "subtract 13 each time")
    nxt(add, "E2", "Constant ratio", O(3, *[("*", 4)] * 4), 5, "multiply by 4")
    nxt(add, "E2", "Constant ratio", O(2187, *[("/", 3)] * 4), 5, "divide by 3")
    nxt(add, "E3", "Squares with an offset", Fn("n**2+1", 1), 6, "n² + 1")
    nxt(add, "E3", "Squares with an offset", Fn("n**2-1", 3), 6, "n² − 1 for n = 3, 4, …")
    nxt(add, "E4", "Cubes", Fn("n**3", 2), 5, "n³ for n = 2, 3, …")
    nxt(add, "E4", "Cubes", Fn("n**3+1", 1), 6, "n³ + 1")
    nxt(add, "E5", "Alternate add and subtract", O(15, ("+", 7), ("-", 4), ("+", 7), ("-", 4), ("+", 7), ("-", 4)), 7, "+7, −4 alternately")
    nxt(add, "E5", "Alternate add and subtract", O(40, ("-", 5), ("+", 10), ("-", 5), ("+", 10), ("-", 5), ("+", 10)), 7, "−5, +10 alternately")
    # ---------------- medium: wrong term ----------------
    wrong(add, "M1", "×2 + 1", O(5, *[("*", 2), ("+", 1)] * 0, *[("*", 2)] * 0) if False else dict(kind="ops", a=5, ops=[]), 1, 0, 0, "") if False else None
    for a, m, c, k, bad, n in [(5, 2, 1, 4, 97, 7), (2, 3, -1, 3, 43, 6)]:
        t = [a]
        for _ in range(n - 1): t.append(t[-1] * m + c)
        spec = dict(kind="fn2", a=a, m=m, c=c)
        spec = O(a, *[("*", m), ("+", c)] * 0) if False else spec
        ops = []
        for _ in range(n - 1): ops += [("*", m), ("+", c) if c > 0 else ("-", -c)]
        # build with explicit two-step ops then keep every second term
        tt = regen(O(a, *ops), 2 * n - 1)[::2]
        wrong(add, "M1", f"×{m} {'+' if c > 0 else '−'} {abs(c)}", dict(kind="lin", a=a, m=m, c=c), n, k, bad, f"each term = previous × {m} {'+' if c > 0 else '−'} {abs(c)}")
    wrong(add, "M2", "Differences grow by 2", O(6, ("+", 3), ("+", 5), ("+", 7), ("+", 9), ("+", 11), ("+", 13)), 7, 4, 31, "differences 3, 5, 7, 9, …")
    wrong(add, "M2", "Differences grow by 2", O(11, ("+", 2), ("+", 4), ("+", 6), ("+", 8), ("+", 10), ("+", 12)), 7, 3, 25, "differences 2, 4, 6, 8, …")
    wrong(add, "M3", "n² + k", Fn("n**2+3", 1), 7, 4, 29, "n² + 3")
    wrong(add, "M3", "n² − n", Fn("n**2-n", 2), 7, 5, 44, "n² − n for n = 2, 3, …")
    wrong(add, "M4", "Multiply by 1, 2, 3, …", O(3, ("*", 1), ("*", 2), ("*", 3), ("*", 4), ("*", 5), ("*", 6)), 7, 4, 76, "×1, ×2, ×3, …")
    wrong(add, "M4", "Multiply by 2, 3, 4, …", O(2, ("*", 2), ("*", 3), ("*", 4), ("*", 5), ("*", 6)), 6, 3, 46, "×2, ×3, ×4, …")
    wrong(add, "M5", "Divide by 2, 3, 4, …", O(5040, ("/", 2), ("/", 3), ("/", 4), ("/", 5), ("/", 6)), 6, 3, 200, "÷2, ÷3, ÷4, ÷5, ÷6")
    wrong(add, "M5", "Divide by 2 and 3 alternately", O(7776, ("/", 2), ("/", 3), ("/", 2), ("/", 3), ("/", 2)), 6, 2, 1300, "÷2, ÷3 alternately")
    wrong(add, "M6", "n³ − 1", Fn("n**3-1", 2), 6, 3, 126, "n³ − 1 for n = 2, 3, …")
    wrong(add, "M6", "n³ + n", Fn("n**3+n", 1), 6, 3, 66, "n³ + n")
    wrong(add, "M7", "Sum of previous two", dict(kind="fib", a=3, b=4), 7, 4, 19, "each term = sum of the previous two")
    wrong(add, "M7", "Sum of previous two", dict(kind="fib", a=2, b=5), 7, 5, 32, "each term = sum of the previous two")
    wrong(add, "M8", "×2 and +3 alternately", O(4, ("*", 2), ("+", 3), ("*", 2), ("+", 3), ("*", 2), ("+", 3)), 7, 4, 26, "×2, +3 alternately")
    wrong(add, "M8", "×3 and −2 alternately", O(2, ("*", 3), ("-", 2), ("*", 3), ("-", 2), ("*", 3), ("-", 2)), 7, 3, 14, "×3, −2 alternately")
    wrong(add, "M9", "Differences double", O(5, ("+", 1), ("+", 2), ("+", 4), ("+", 8), ("+", 16), ("+", 32)), 7, 4, 22, "differences 1, 2, 4, 8, …")
    wrong(add, "M9", "Differences triple", O(2, ("+", 1), ("+", 3), ("+", 9), ("+", 27), ("+", 81)), 6, 4, 40, "differences 1, 3, 9, 27, …")
    wrong(add, "M10", "Squares of primes", dict(kind="list", L=[4, 9, 25, 49, 121, 169, 289]), 7, 4, 125, "squares of the primes 2, 3, 5, 7, 11, 13, 17")
    wrong(add, "M10", "Consecutive primes", dict(kind="list", L=[11, 13, 17, 19, 23, 29, 31]), 7, 4, 25, "consecutive prime numbers")
    # ---------------- medium: missing term ----------------
    mid(add, "M11", "×2 + 2", dict(kind="lin", a=3, m=2, c=2), 6, 4, "each term = previous × 2 + 2")
    mid(add, "M11", "×2 + 1", dict(kind="lin", a=4, m=2, c=1), 6, 4, "each term = previous × 2 + 1")
    nxt(add, "M12", "Differences are squares", O(2, ("+", 1), ("+", 4), ("+", 9), ("+", 16), ("+", 25)), 6, "differences 1², 2², 3², …")
    nxt(add, "M12", "Differences are cubes", O(1, ("+", 1), ("+", 8), ("+", 27), ("+", 64), ("+", 125)), 6, "differences 1³, 2³, 3³, …")
    nxt(add, "M13", "Square then +1", dict(kind="sq", a=2, c=1), 4, "each term = (previous)² + 1")
    nxt(add, "M13", "Square then −1", dict(kind="sq", a=2, c=-1), 5, "each term = (previous)² − 1")
    mid(add, "M14", "Ratio 1.5", O(16, *[("*", "1.5")] * 5), 6, 4, "multiply by 1.5")
    nxt(add, "M14", "Ratio 2.5", O(8, *[("*", "2.5")] * 4), 5, "multiply by 2.5")
    nxt(add, "M15", "×n + n", O(1, ("*", 1), ("+", 1), ("*", 2), ("+", 2), ("*", 3), ("+", 3), ("*", 4), ("+", 4), ("*", 5), ("+", 5)), 11, "×1 + 1, ×2 + 2, ×3 + 3, …") if False else None
    for a, sign in [(1, 1), (5, -1)]:
        nxt(add, "M15", "×n ± n", dict(kind="mn", a=a, s=sign), 6, f"×1 {'+' if sign > 0 else '−'} 1, ×2 {'+' if sign > 0 else '−'} 2, ×3 {'+' if sign > 0 else '−'} 3, …")
    nxt(add, "M16", "Decimal steps", O("1.5", *[("*", 2), ("+", "0.5")] * 0, ("+", 2), ("+", 4), ("+", 8), ("+", 16)), 5, "differences 2, 4, 8, 16")
    nxt(add, "M16", "Decimal ratio", O("2.4", *[("*", "1.5")] * 4), 5, "multiply by 1.5")
    nxt(add, "M17", "n³ + n²", Fn("n**3+n**2", 1), 6, "n³ + n²")
    nxt(add, "M17", "n³ − n²", Fn("n**3-n**2", 1), 6, "n³ − n²")
    nxt(add, "M18", "×2, ×3 alternately", O(2, ("*", 2), ("*", 3), ("*", 2), ("*", 3), ("*", 2)), 6, "×2, ×3 alternately")
    nxt(add, "M18", "+3, ×2 alternately", O(1, ("+", 3), ("*", 2), ("+", 3), ("*", 2), ("+", 3)), 6, "+3, ×2 alternately")
    nxt(add, "M19", "Shrinking differences", O(100, ("-", 10), ("-", 8), ("-", 6), ("-", 4), ("-", 2)), 6, "subtract 10, 8, 6, 4, 2")
    nxt(add, "M19", "Shrinking differences", O(200, ("-", 15), ("-", 13), ("-", 11), ("-", 9), ("-", 7)), 6, "subtract 15, 13, 11, 9, 7")
    nxt(add, "M20", "Prime differences", O(3, ("+", 2), ("+", 3), ("+", 5), ("+", 7), ("+", 11), ("+", 13)), 7, "differences are primes 2, 3, 5, 7, 11, 13")
    nxt(add, "M20", "Prime differences", O(10, ("+", 2), ("+", 3), ("+", 5), ("+", 7), ("+", 11)), 6, "differences are primes 2, 3, 5, 7, 11")
    # ---------------- difficult ----------------
    wrong(add, "D1", "Two interleaved series", dict(kind="inter", s1=O(2, *[("*", 2)] * 4), s2=O(30, *[("-", 3)] * 3)), 9, 6, 18, "odd places ×2 (2, 4, 8, …), even places −3 (30, 27, 24, …)")
    wrong(add, "D1", "Two interleaved series", dict(kind="inter", s1=Fn("n**2", 1), s2=O(100, *[("-", 10)] * 3)), 9, 7, 72, "odd places are squares (1, 4, 9, …), even places −10 (100, 90, 80, …)")
    nxt(add, "D2", "Second differences double", O(1, ("+", 2), ("+", 3), ("+", 5), ("+", 9), ("+", 17), ("+", 33)), 7, "differences 2, 3, 5, 9, 17, 33 (their differences 1, 2, 4, 8, 16)")
    nxt(add, "D2", "Second differences triple", O(5, ("+", 3), ("+", 4), ("+", 7), ("+", 16), ("+", 43), ("+", 124)), 7, "differences 3, 4, 7, 16, 43, 124 (their differences 1, 3, 9, 27, 81)")
    nxt(add, "D3", "×2 + 1, +2, +3, …", O(1, ("*", 2), ("+", 1), ("*", 2), ("+", 2), ("*", 2), ("+", 3), ("*", 2), ("+", 4), ("*", 2), ("+", 5), ("*", 2), ("+", 6)), 13, "") if False else None
    nxt(add, "D3", "×2 + growing number", dict(kind="mk", a=1, m=2, s=1), 7, "×2 + 1, ×2 + 2, ×2 + 3, …")
    nxt(add, "D3", "×3 − growing number", dict(kind="mk", a=2, m=3, s=-1), 6, "×3 − 1, ×3 − 2, ×3 − 3, …")
    for spec, n, rule in [(dict(kind="fr_fib"), 6, "numerators and denominators follow Fibonacci numbers: next = (previous numerator + denominator)…"), (dict(kind="fr_ap", a=2, b=3, da=3, db=4), 5, "numerators +3, denominators +4")]:
        t = regen2(spec, n); s = t[:-1]; ans = t[-1]
        cands = [(fr(F(s[-1].numerator + s[-2].numerator, s[-1].denominator + s[-2].denominator) if spec["kind"] == "fr_ap" else F(ans.numerator + 1, ans.denominator)), "slipped the numerator"),
                 (fr(F(ans.numerator, ans.denominator + 1)), "slipped the denominator"), (fr(F(ans.denominator, ans.numerator)), "inverted the fraction"), (fr(F(ans.numerator - 1, ans.denominator)), "numerator one short"),
                 (fr(F(s[-1].numerator * 2, s[-1].denominator * 2 + 1)), "doubled the last term's parts")]
        add("D4", "Fraction series", "fraction", f"What comes next in the series {', '.join(f'{x.numerator}/{x.denominator}' for x in s)}, ?", f"{ans.numerator}/{ans.denominator}", cands, f"Rule: {rule} Next = {ans.numerator}/{ans.denominator}.", dict(spec=spec, n=n, mode="frac"))
    wrong(add, "D5", "Prime gaps (trap: odd gaps)", O(5, ("+", 5), ("+", 7), ("+", 11), ("+", 13), ("+", 17)), 6, 5, 60, "differences are primes 5, 7, 11, 13, 17 (not odd numbers 5, 7, 9, 11, …)")
    wrong(add, "D5", "Prime gaps (trap: +1 gaps)", O(2, ("+", 2), ("+", 3), ("+", 5), ("+", 7), ("+", 11), ("+", 13)), 7, 6, 45, "differences are primes 2, 3, 5, 7, 11, 13 (not 2, 3, 4, 5, …)")

# extra kinds used above (generator side)
_old = regen
def regen(spec, n):
    k = spec["kind"]
    if k == "lin":
        t = [F(spec["a"])]
        while len(t) < n: t.append(t[-1] * spec["m"] + spec["c"])
        return t
    if k == "list": return [F(x) for x in spec["L"][:n]]
    if k == "sq":
        t = [F(spec["a"])]
        while len(t) < n: t.append(t[-1] ** 2 + spec["c"])
        return t
    if k == "mn":
        t = [F(spec["a"])]
        while len(t) < n: i = len(t); t.append(t[-1] * i + spec["s"] * i)
        return t
    if k == "mk":
        t = [F(spec["a"])]
        while len(t) < n: i = len(t); t.append(t[-1] * spec["m"] + spec["s"] * i)
        return t
    if k == "inter":
        a, b = regen(spec["s1"], (n + 1) // 2), regen(spec["s2"], n // 2)
        return [a[i // 2] if i % 2 == 0 else b[i // 2] for i in range(n)]
    return _old(spec, n)
def regen2(spec, n):
    if spec["kind"] == "fr_fib":
        f = [1, 2]
        while len(f) < n + 2: f.append(f[-1] + f[-2])
        return [F(f[i], f[i + 1]) if False else _Fr(f[i], f[i + 1]) for i in range(n)]
    return [_Fr(spec["a"] + i * spec["da"], spec["b"] + i * spec["db"]) for i in range(n)]
class _Fr:
    def __init__(s, a, b): s.numerator, s.denominator = a, b

# ---------- independent re-solve ----------
def _terms(spec, n):
    k = spec["kind"]
    if k == "ops":
        out = [F(spec["a"])]
        for op, v in spec["ops"][:n - 1]:
            v = F(v); x = out[-1]
            out.append(x + v if op == "+" else x - v if op == "-" else x * v if op == "*" else x / v)
        return out
    if k == "fn": return [F(eval(spec["f"], {"n": i})) for i in range(spec["start"], spec["start"] + n)]
    if k == "fib":
        out = [F(spec["a"]), F(spec["b"])]
        for _ in range(n - 2): out.append(out[-2] + out[-1])
        return out[:n]
    if k == "lin":
        out = [F(spec["a"])]
        for _ in range(n - 1): out.append(spec["m"] * out[-1] + spec["c"])
        return out
    if k == "list":
        ps = [p for p in range(2, 400) if all(p % d for d in range(2, p))]
        if spec["L"][0] == 4: return [F(p * p) for p in ps][:n]
        st = ps.index(spec["L"][0]); return [F(p) for p in ps[st:st + n]]
    if k == "sq":
        out = [F(spec["a"])]
        for _ in range(n - 1): out.append(out[-1] * out[-1] + spec["c"])
        return out
    if k in ("mn", "mk"):
        out = [F(spec["a"])]
        for i in range(1, n): out.append(out[-1] * (i if k == "mn" else spec["m"]) + spec["s"] * i)
        return out
    if k == "inter":
        a = _terms(spec["s1"], (n + 1) // 2); b = _terms(spec["s2"], n // 2); out = []
        for i in range(n): out.append(a[i // 2] if i % 2 == 0 else b[i // 2])
        return out
def _solve(p):
    if p["mode"] == "frac":
        s = p["spec"]; n = p["n"]
        if s["kind"] == "fr_fib":
            a, b = 1, 2
            for _ in range(n - 1): a, b = b, a + b
            return f"{a}/{b}"
        return f"{s['a'] + (n - 1) * s['da']}/{s['b'] + (n - 1) * s['db']}"
    t = _terms(p["spec"], p["n"])
    if p["mode"] == "next": return t[-1]
    if p["mode"] == "mid": return t[p["k"]]
    bad = [F(x) for i, x in enumerate(p["shown"]) if F(x) != t[i]]; assert len(bad) == 1; return bad[0]
SOLVE = {t: _solve for t in ["E1", "E2", "E3", "E4", "E5"] + [f"M{i}" for i in range(1, 21)] + [f"D{i}" for i in range(1, 6)]}
