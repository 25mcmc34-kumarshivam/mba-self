"""Generate the 60-question Number System set (10 easy / 40 medium / 10 difficult).
Every answer is computed here; every wrong option is a named error. Writes <out>/_work/ns_set.json.
usage: python gen_number_system.py <topic_folder> [seed]"""
import sys, os, json, random
from math import gcd, comb, prod
from fractions import Fraction as F

def lcm(*a):
    r = 1
    for x in a: r = r * x // gcd(r, x)
    return r
def hcf(*a):
    r = 0
    for x in a: r = gcd(r, x)
    return r
def ndiv(n): return sum(1 for d in range(1, n+1) if n % d == 0)
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n**.5)+1))
def legendre(n, p):
    c, q = 0, p
    while q <= n: c += n // q; q *= p
    return c

def pick(correct, cands, k=4):
    """first k distinct wrong options (value, reason), none equal to the correct one"""
    out, seen = [], {str(correct)}
    for v, why in cands:
        if str(v) not in seen and v is not None:
            seen.add(str(v)); out.append((str(v), why))
        if len(out) == k: return out
    raise ValueError(f"not enough distractors for {correct}: {cands}")

Qs = []
def add(tid, diff, concept, fmt, scenario, stem, correct, wrong, method, data=None):
    Qs.append(dict(tid=tid, diff=diff, concept=concept, fmt=fmt, scenario=scenario, stem=stem,
                   correct=str(correct), wrong=wrong, method=method, data=data or {}))

# ======================= EASY (10) =======================
def E1(a, b):
    L, H = lcm(a, b), hcf(a, b)
    add("E1", "easy", "LCM", "number", "pure", f"What is the least number that is exactly divisible by both {a} and {b}?", L,
        pick(L, [(H, "HCF found instead of LCM"), (a*b, "product of the two numbers (common factor counted twice)"),
                 (2*L, "a common multiple, but not the least one"), (L//H if L//H not in (a, b) else L+H, "LCM divided by the HCF again")]),
        f"{a} = {H} × {a//H}, {b} = {H} × {b//H}. LCM = {H} × {a//H} × {b//H} = {L}.", dict(a=a, b=b))
def E2(h, p, q):
    a, b = h*p, h*q
    add("E2", "easy", "HCF", "number", "pure", f"What is the largest number that divides both {a} and {b} exactly?", h,
        pick(h, [(lcm(a, b), "LCM found instead of HCF"), (h//2 if h % 2 == 0 else h//3, "a common divisor, but not the greatest"),
                 (2*h, "double the HCF; it does not divide both numbers"), (b-a, "difference of the numbers; it need not divide them")]),
        f"{a} = {h} × {p} and {b} = {h} × {q}; {p} and {q} have no common factor, so HCF = {h}.", dict(a=a, b=b))
def E3(digs):   # digs with '*' ; smallest digit for divisibility by 9
    s = sum(int(c) for c in digs if c != "*"); d = (-s) % 9
    num = digs.replace("*", "<b>*</b>")
    add("E3", "easy", "Divisibility by 9", "number", "missing digit",
        f"What is the smallest digit that can replace * in {num} so that the number is divisible by 9?", d,
        pick(d, [((d+3) % 9, "makes the number divisible by 3 only, not by 9"), ((d+6) % 9, "makes the number divisible by 3 only, not by 9"),
                 (s % 9, "took the remainder of the digit sum instead of the shortfall"), (d+1, "miscounted the digit sum by one"),
                 (d-1, "miscounted the digit sum by one")]),
        f"Sum of the known digits = {s}. The next multiple of 9 is {s+d}, so * = {d}.", dict(digs=digs))
def E4(n):
    s = sum(map(int, str(n))); r = n % 9
    add("E4", "easy", "Remainder by 9", "number", "pure", f"What is the remainder when {n} is divided by 9?", r,
        pick(r, [(n % 3 if n % 3 != r else None, "remainder on division by 3"), (s, "stopped at the digit sum without reducing it"),
                 (9-r, "gave the shortfall to the next multiple instead of the remainder"), (n % 10, "took the last digit"),
                 (s % 10, "last digit of the digit sum")]),
        f"Remainder by 9 = remainder of the digit sum. Digit sum = {s}; {s} ÷ 9 leaves {r}.", dict(n=n))
def E5(b, e):
    cyc = [pow(b, k, 10) for k in range(1, 5)]; u = pow(b, e, 10); i = (e-1) % 4
    add("E5", "easy", "Unit digit of a power", "number", "pure", f"What is the unit digit of {b}^{{{e}}}?", u,
        pick(u, [(cyc[(i+1) % 4], "position in the 4-cycle off by one"), (cyc[(i-1) % 4], "position in the 4-cycle off by one"),
                 ((b*e) % 10, "multiplied base by exponent"), (1, "assumed every long power ends in 1"), (cyc[(i+2) % 4], "used exponent ÷ 2")]),
        f"Unit digits of powers of {b} repeat every 4: {', '.join(map(str, cyc))}. {e} = 4 × {e//4} + {e % 4}, so the unit digit is that of {b}^{{{e % 4 or 4}}} = {u}.",
        dict(b=b, e=e))
def E6(n, fac):
    t = ndiv(n); ex = list(fac.values())
    add("E6", "easy", "Number of divisors", "number", "pure", f"How many positive divisors does {n} have?", t,
        pick(t, [(prod(ex), "multiplied the exponents without adding 1"), (sum(ex)+1, "added the exponents"),
                 (t-2, "left out 1 and the number itself"), (t//2, "counted divisor pairs instead of divisors"), (t+1, "counted 1 twice")]),
        f"{n} = " + " × ".join(f"{p}^{{{k}}}" if k > 1 else str(p) for p, k in fac.items()) +
        f". Number of divisors = " + " × ".join(f"({k}+1)" for k in ex) + f" = {t}.", dict(n=n))
def E7(h, x, y):
    P, L = h*x*h*y, h*x*y
    add("E7", "easy", "HCF × LCM = product", "number", "pure",
        f"The product of two numbers is {P} and their HCF is {h}. What is their LCM?", L,
        pick(L, [(P*h, "multiplied by the HCF instead of dividing"), (P//(h*h), "divided by the HCF twice"),
                 (h, "gave the HCF"), (P//(2*h), "halved the product first")]),
        f"HCF × LCM = product of the two numbers, so LCM = {P} ÷ {h} = {L}.", dict(P=P, h=h))
def E8(N, d):
    c = N // d
    add("E8", "easy", "Count of multiples", "number", "pure", f"How many integers from 1 to {N} are divisible by {d}?", c,
        pick(c, [(c+1, "rounded {N}/{d} up".format(N=N, d=d)), (c-1, "left out the last multiple"),
                 (N-c, "counted the numbers NOT divisible"), (N//(d+1), "divided by the wrong number")]),
        f"Multiples of {d} up to {N}: ⌊{N} ÷ {d}⌋ = {c}.", dict(N=N, d=d))
def E9(d, q, r, ctx):
    n = d*q + r
    add("E9", "easy", "Dividend = divisor × quotient + remainder", "number", ctx,
        f"On dividing a number by {d}, the quotient is {q} and the remainder is {r}. What is the number?", n,
        pick(n, [(d*q, "forgot to add the remainder"), (d*q-r, "subtracted the remainder"),
                 (d*(q+r), "added the remainder to the quotient"), (q*r+d, "mixed up divisor and remainder")]),
        f"Number = {d} × {q} + {r} = {d*q} + {r} = {n}.", dict(d=d, q=q, r=r))
def E10(prime, comps):
    add("E10", "easy", "Prime check", "which-number", "pure", "Only one of the following numbers has exactly two factors (1 and itself). Which one?", prime,
        [(str(c), f"composite: {c} = {w}") for c, w in comps],
        f"Test divisibility by primes up to √{prime} ≈ {int(prime**.5)}: none divides {prime}, so it is prime. Each other option has a factor (shown below).",
        dict())

# ======================= MEDIUM (40) =======================
def tstr(m):  # minutes after midnight -> clock string
    h, mm = divmod(m % (24*60), 60); ap = "a.m." if h < 12 else "p.m."; h12 = h % 12 or 12
    return f"{h12}:{mm:02d} {ap}"
def M1(iv, start, subject, verb):
    L = lcm(*iv); s = start
    add("M1", "medium", "LCM (next meeting time)", "clock time", "word",
        f"{subject} {verb} at intervals of {', '.join(map(str, iv[:-1]))} and {iv[-1]} minutes respectively. "
        f"If they {verb} together at {tstr(s)}, at what time will they next {verb} together?",
        tstr(s+L),
        pick(tstr(s+L), [(tstr(s+sum(iv)), "added the intervals instead of taking their LCM"), (tstr(s+lcm(*iv[:2])), "took the LCM of the first two intervals only"),
                         (tstr(s+2*L), "second meeting, not the next one"), (tstr(s+hcf(*iv)), "used the HCF of the intervals"),
                         (tstr(s+prod(iv)//hcf(*iv)), "product of intervals divided by HCF")]),
        f"They meet again after LCM({', '.join(map(str, iv))}) = {L} minutes = {L//60} h {L%60} min. {tstr(s)} + {L} min = {tstr(s+L)}",
        dict(iv=iv, start=s))
def M2(dv, r, ctx):
    L = lcm(*dv); n = L + r
    stem = (f"Find the least number which, when divided by {', '.join(map(str, dv[:-1]))} and {dv[-1]}, leaves a remainder of {r} in each case."
            if ctx == "pure" else
            f"A shopkeeper has a stock of sweets. If he packs them in boxes of {', '.join(map(str, dv[:-1]))} or {dv[-1]}, exactly {r} sweets are left over each time. What is the least possible number of sweets?")
    add("M2", "medium", "LCM + same remainder", "number", ctx, stem, n,
        pick(n, [(L, "forgot to add the remainder"), (L-r, "subtracted the remainder"), (2*L+r, "not the least such number"),
                 (L+r*len(dv), "added the remainder once for every divisor")]),
        f"The number minus {r} is divisible by every divisor, so it is a multiple of LCM = {L}. Least number = {L} + {r} = {n}.", dict(dv=dv, r=r))
def M3(h, r, ks):
    xs = [h*k + r for k in ks]; d = sorted(xs); H = hcf(d[1]-d[0], d[2]-d[1])
    assert H == h
    add("M3", "medium", "HCF of differences", "number", "pure",
        f"Find the greatest number which divides {xs[0]}, {xs[1]} and {xs[2]} leaving the same remainder in each case.", h,
        pick(h, [(hcf(*xs), "HCF of the numbers themselves, not of their differences"), (r, "gave the common remainder"),
                 (d[1]-d[0], "took one difference only"), (h//2 if h % 2 == 0 else h//3, "a common divisor of the differences, not the greatest"),
                 (2*h, "double the HCF")]),
        f"Same remainder ⇒ the divisor divides every difference: {d[1]}−{d[0]} = {d[1]-d[0]}, {d[2]}−{d[1]} = {d[2]-d[1]}. HCF = {h}.",
        dict(xs=xs))
def M4(h, a, b, r1, r2):
    x, y = h*a + r1, h*b + r2
    add("M4", "medium", "HCF with different remainders", "number", "pure",
        f"What is the greatest number that divides {x} and {y} leaving remainders {r1} and {r2} respectively?", h,
        pick(h, [(hcf(x, y), "HCF of the original numbers"), (hcf(x-r1, y-r1), "subtracted the same remainder from both"),
                 ((y-r2)-(x-r1), "difference of the adjusted numbers"), (2*h, "double the HCF"),
                 (h//2 if h % 2 == 0 else h//3, "a common divisor, not the greatest")]),
        f"Subtract the remainders: {x}−{r1} = {x-r1} and {y}−{r2} = {y-r2}. HCF({x-r1}, {y-r2}) = {h}.", dict(x=x, y=y, r1=r1, r2=r2))
def M5a(rat, h):
    L = h*lcm(*rat)
    add("M5a", "medium", "Ratio + HCF → LCM", "number", "pure",
        f"The HCF of three numbers is {h} and the numbers are proportional to {rat[0]}, {rat[1]} and {rat[2]}. What is their least common multiple?", L,
        pick(L, [(h*prod(rat), "multiplied the ratio terms instead of taking their LCM"), (lcm(*rat), "forgot to multiply by the HCF"),
                 (h*sum(rat), "added the ratio terms"), (h*max(rat), "gave the largest number only")]),
        f"Numbers = {h}×{rat[0]}, {h}×{rat[1]}, {h}×{rat[2]} = {', '.join(str(h*k) for k in rat)}. LCM = {h} × LCM({', '.join(map(str, rat))}) = {h} × {lcm(*rat)} = {L}.",
        dict(rat=rat, h=h))
def M5b(a, b, k):
    L = k*a*b
    add("M5b", "medium", "Ratio + LCM → numbers", "number", "word",
        f"Two rods have lengths in the proportion {a} to {b}. The shortest length that can be measured exactly with either rod (laid end to end) is {L} cm. What is the total length of the two rods, in cm?", k*(a+b),
        pick(k*(a+b), [(k, "gave the HCF"), (k*(b-a), "found the difference"), (L//(a+b), "divided the LCM by the sum of ratio terms"),
                       (k*b, "gave only the larger number"), (L//a + L//b + k, "added the HCF to the sum")]),
        f"Numbers = {a}k and {b}k with LCM {a}×{b}×k = {L}, so k = {k}. Sum = {a+b}k = {k*(a+b)}.", dict(a=a, b=b, L=L))
def M6(h, x, y):
    L, n = h*x*y, h*x
    add("M6", "medium", "HCF × LCM = product (find other)", "number", "pure",
        f"The HCF and LCM of two numbers are {h} and {L}. If one of the numbers is {n}, find the other.", h*y,
        pick(h*y, [(L//n, "forgot to multiply by the HCF"), (L//h, "divided the LCM by the HCF"), (L-n, "subtracted the given number"),
                   (h*y*2, "doubled the answer"), (n*h, "multiplied the given number by the HCF")]),
        f"Other number = HCF × LCM ÷ given number = {h} × {L} ÷ {n} = {h*y}.", dict(h=h, L=L, n=n))
def M7a():
    add("M7a", "medium", "abcabc = abc × 1001", "'only' vs combined", "general",
        "A six-digit number is formed by writing any three-digit number twice (for example, 418418). Every such number is always divisible by",
        "7, 11 and 13", [("7 only", "true but incomplete: 11 and 13 also always divide"), ("11 only", "true but incomplete: 7 and 13 also always divide"),
                         ("7 and 13 only", "misses 11"), ("9 and 11", "9 need not divide (e.g. 100100 has digit sum 2)")],
        "abcabc = abc × 1000 + abc = abc × 1001 = abc × 7 × 11 × 13. So 7, 11 and 13 always divide it.")
def M7b():
    add("M7b", "medium", "abab = ab × 101", "'only' vs combined", "general",
        "A four-digit number has the form abab, where ab is a two-digit number (for example, 3737). Every such number is always divisible by",
        "101 only", [("11 only", "11 divides abab only when it divides ab"), ("11 and 101", "11 is not always a factor (e.g. 3737 = 37 × 101)"),
                     ("7, 11 and 13", "that rule is for abcabc numbers"), ("1001", "abab = ab × 101, not ab × 1001")],
        "abab = ab × 100 + ab = ab × 101. Only 101 (among the options) divides every such number.")
def M8(tmpl, D):
    sols = [(x, y) for x in range(10) for y in range(10)
            if (tmpl[0] != "x" or x) and int(tmpl.replace("x", str(x)).replace("y", str(y))) % D == 0]
    assert len(sols) == 1, (tmpl, sols)
    x, y = sols[0]; f1, f2 = (8, 9) if D == 72 else (8, 11)
    only = lambda f: sorted({a+b for a in range(10) for b in range(10) if int(tmpl.replace("x", str(a)).replace("y", str(b))) % f == 0 and
                             int(tmpl.replace("x", str(a)).replace("y", str(b))) % D})
    cand = [(v, f"x + y for a number divisible by {f1} but not {D}") for v in only(f1)] + \
           [(v, f"x + y for a number divisible by {f2} but not {D}") for v in only(f2)]
    cand = [(x*y, "gave x × y instead of x + y"), (abs(x-y), "gave x − y instead of x + y")] + cand
    shown = tmpl.replace("x", "<i>x</i>").replace("y", "<i>y</i>")
    add("M8", "medium", f"Divisibility by {D} = {f1} × {f2}", "number", "missing digits",
        f"The number {shown} is divisible by {D}, where <i>x</i> and <i>y</i> are digits. What is the value of <i>x</i> + <i>y</i>?", x+y,
        pick(x+y, cand),
        f"{D} = {f1} × {f2} (co-prime), so test both. Only x = {x}, y = {y} works: {tmpl.replace('x', str(x)).replace('y', str(y))} ÷ {D} = "
        f"{int(tmpl.replace('x', str(x)).replace('y', str(y)))//D}. x + y = {x+y}.", dict(tmpl=tmpl, D=D))
def M9a(good, bads):
    add("M9a", "medium", "Divisibility by 11", "which-number", "pure", "Exactly one of the numbers below leaves no remainder on division by 11. Identify it.", good,
        [(str(v), w) for v, w in bads],
        f"Rule for 11: (sum of digits in odd places) − (sum in even places) must be 0 or a multiple of 11. For {good} this difference is 0 or ±11.")
def M9b(good, bads):
    add("M9b", "medium", "Divisibility by 12 = 3 × 4", "which-number", "pure", "Eggs are packed in cartons of 12. For exactly one of the egg counts below, every carton is full and no egg is left over. Which count is it?", good,
        [(str(v), w) for v, w in bads],
        f"12 = 3 × 4: the digit sum must be divisible by 3 AND the last two digits by 4. {good}: digit sum {sum(map(int, str(good)))}, last two digits {str(good)[-2:]}.")
def M10(b, e, m):
    r = pow(b, e, m); cyc = []
    for k in range(1, m+1):
        v = pow(b, k, m)
        if v in cyc: break
        cyc.append(v)
    L = len(cyc)
    add("M10", "medium", "Remainder of a power (cycle)", "number", "pure", f"What is the remainder when {b}^{{{e}}} is divided by {m}?", r,
        pick(r, [(cyc[(e % L) % L], "position in the cycle off by one"), (e % m, "divided the exponent by the divisor"),
                 (0, "assumed the power is a multiple of the divisor"), (m-1, "took divisor − 1"), (b % m, "ignored the exponent")] +
                [(c, "picked the wrong element of the cycle") for c in cyc] + [(1, "assumed the power leaves 1")]),
        f"Powers of {b} mod {m} repeat with cycle {', '.join(map(str, cyc))} (length {L}). {e} = {L} × {e//L} + {e % L}, so the remainder is "
        f"{cyc[(e % L) - 1] if e % L else cyc[-1]}.", dict(b=b, e=e, m=m))
def M11(d1, r1, d2, ctx):
    assert d1 % d2 == 0
    r = r1 % d2
    stem = (f"A number, when divided by {d1}, leaves a remainder of {r1}. What will be the remainder when the same number is divided by {d2}?"
            if ctx == "pure" else
            f"Some students are seated in rows of {d1}; the last row has only {r1} students. If the same students are seated in rows of {d2}, how many students will be in the last (incomplete) row?")
    add("M11", "medium", "Remainder transfer (d2 divides d1)", "number", ctx, stem, r,
        pick(r, [(r1, "kept the old remainder"), (r1-d2, "subtracted the new divisor only once"), (d2-r, "gave divisor − remainder"),
                 (d1 % d2, "remainder of the old divisor"), (r1 // d2, "gave the quotient")]),
        f"N = {d1}k + {r1}. Since {d2} divides {d1}, N ÷ {d2} leaves the same remainder as {r1} ÷ {d2} = {r}.", dict(d1=d1, r1=r1, d2=d2))
def M12(terms):
    u = prod(pow(b, e, 10) for b, e in terms) % 10
    def wrong_pos():
        return prod(pow(b, e+1, 10) if b not in (5, 6, 1, 0) else b for b, e in terms) % 10
    add("M12", "medium", "Unit digit of a product of powers", "number", "pure",
        "What is the unit digit of " + " × ".join(f"{b}^{{{e}}}" for b, e in terms) + "?", u,
        pick(u, [(sum(pow(b, e, 10) for b, e in terms) % 10, "added the unit digits instead of multiplying"),
                 (wrong_pos(), "cycle position off by one for each base"),
                 (prod(b for b, e in terms) % 10, "ignored the exponents"),
                 (prod(pow(b, e, 10) for b, e in terms if b != 6) % 10, "dropped the 6-term (6 to any power ends in 6)"),
                 (1, "assumed each power ends in 1"), (0, "assumed an even × 5 product")]),
        "Unit digits: " + "; ".join(f"{b}^{{{e}}} → {pow(b, e, 10)}" for b, e in terms) + f". Product of these ends in {u}.",
        dict(terms=terms))
def M13(N, k):
    ok = [n for n in range(1, N+1) if (n*n) % 10 == k]; pc = F(100*len(ok), N)
    ends = sorted({n % 10 for n in ok}); one = [n for n in range(1, N+1) if n % 10 == ends[0]]
    add("M13", "medium", "Unit digit of squares (count %)", "percentage", "pure",
        f"A number n is picked from the integers 1 to {N}. For what percentage of the possible choices does n^{{2}} + {(10-k) % 10} end in the digit 0?", f"{pc}%",
        pick(f"{pc}%", [(f"{F(100*len(one), N)}%", f"counted only numbers ending in {ends[0]}"), (f"{len(ok)}%", "gave the count, not the percentage"),
                        (f"{F(100*sum(1 for n in range(1, N+1) if n*n <= N and (n*n) % 10 == k), N)}%", f"counted only perfect squares up to {N} ending in {k}"),
                        (f"{F(100*(len(ok)+len([n for n in range(1, N+1) if n % 10 == k])), N)}%", f"also counted numbers ending in {k}")]),
        f"n^{{2}} + {(10-k) % 10} ends in 0 ⇔ n^{{2}} ends in {k}. A square ends in {k} only when the number ends in {' or '.join(map(str, ends))}. There are {len(ok)} such numbers in 1–{N}: {len(ok)}/{N} = {pc}%.",
        dict(N=N, k=k))
def M14(N, a, b):
    c = N//a + N//b - N//lcm(a, b)
    add("M14", "medium", "Inclusion–exclusion (or)", "number", "pure", f"How many integers from 1 to {N} are divisible by {a} or {b}?", c,
        pick(c, [(N//a + N//b, "did not subtract the common multiples"), (N//a + N//b - N//(a*b), f"used {a}×{b} instead of LCM {lcm(a, b)} for 'both'"),
                 (N//lcm(a, b), "counted 'both' only"), (N - c, "counted numbers divisible by neither")]),
        f"⌊{N}/{a}⌋ + ⌊{N}/{b}⌋ − ⌊{N}/{lcm(a, b)}⌋ = {N//a} + {N//b} − {N//lcm(a, b)} = {c} (LCM of {a} and {b} is {lcm(a, b)}).", dict(N=N, a=a, b=b))
def M15(n):
    z = legendre(n, 5)
    add("M15", "medium", "Trailing zeros of n!", "number", "pure", f"How many zeros are there at the end of {n}! (factorial {n})?", z,
        pick(z, [(n//5, "counted only multiples of 5"), (n//5 + n//25, "missed the extra 5 in multiples of 125"), (n//10, "counted only multiples of 10"),
                 (z+1, "counted the number 10 twice"), (legendre(n, 2), "counted factors of 2 instead of 5")]),
        f"Zeros = number of 5s in {n}!: " + " + ".join(f"⌊{n}/{5**i}⌋" for i in range(1, 6) if 5**i <= n) + f" = {z}.", dict(n=n))
def M16(N, d, mode):
    r = N % d; ans = d - r if mode == "add" else r
    add("M16", "medium", f"Least number to be {'added' if mode == 'add' else 'subtracted'}", "number", "pure",
        f"What is the least number that must be {'added to' if mode == 'add' else 'subtracted from'} {N} so that the result is exactly divisible by {d}?", ans,
        pick(ans, [(r if mode == "add" else d-r, "this is the number to be " + ("subtracted" if mode == "add" else "added")), (N//d, "gave the quotient"),
                   (d, "gave the divisor"), (ans + d, "not the least")]),
        f"{N} = {d} × {N//d} + {r}. " + (f"Add {d} − {r} = {d-r}." if mode == "add" else f"Subtract the remainder {r}."), dict(N=N, d=d, mode=mode))
def M17(dv, mode):
    L = lcm(*dv)
    if mode == "largest4": ans = 9999 - 9999 % L; P = prod(dv); w = 9999 - 9999 % P
    else: ans = 10000 + (-10000) % L; P = prod(dv); w = 10000 + (-10000) % P
    add("M17", "medium", "Largest/smallest n-digit multiple of an LCM", "number", "pure",
        f"What is the {'largest four-digit' if mode == 'largest4' else 'smallest five-digit'} number exactly divisible by {', '.join(map(str, dv[:-1]))} and {dv[-1]}?", ans,
        pick(ans, [(w, "used the product of the divisors instead of their LCM"),
                   (ans - L if mode == "largest4" else ans + L, "a multiple, but not the " + ("largest" if mode == "largest4" else "smallest")),
                   (9999 - 9999 % L + L - 9999 % L if mode == "largest4" else 10000 - 10000 % L, "rounded the wrong way past the limit"),
                   ((9999 // L) * L - dv[0] if mode == "largest4" else 10000 + 10000 % L, "adjusted by the remainder incorrectly"),
                   (9999 - 9999 % dv[-1] if mode == "largest4" else 10000 + (-10000) % dv[-1], f"divisible by {dv[-1]} only")]),
        f"LCM({', '.join(map(str, dv))}) = {L}. " + (f"9999 = {L} × {9999//L} + {9999 % L}, so the answer is 9999 − {9999 % L} = {ans}." if mode == "largest4"
                                                    else f"10000 = {L} × {10000//L} + {10000 % L}, so the answer is 10000 + ({L} − {10000 % L}) = {ans}."),
        dict(dv=dv, mode=mode))
def M18a(n, fac):
    t = ndiv(n); odd = ndiv(n // 2**fac[2]); ev = t - odd
    add("M18a", "medium", "Number of even divisors", "number", "pure", f"How many even divisors does {n} have?", ev,
        pick(ev, [(t, "counted all divisors"), (odd, "counted the odd divisors"), (fac[2]*prod(v+1 for p, v in fac.items() if p != 2) + 1, "added 1 to the count"),
                  ((fac[2]+1)*prod(v for p, v in fac.items() if p != 2), "forgot +1 for the other primes")]),
        f"{n} = " + " × ".join(f"{p}^{{{v}}}" if v > 1 else str(p) for p, v in fac.items()) +
        f". An even divisor needs at least one 2: {fac[2]} choices for the power of 2 × " +
        " × ".join(f"({v}+1)" for p, v in fac.items() if p != 2) + f" = {ev}.", dict(n=n))
def M18b(n, fac):
    s = prod((p**(v+1)-1)//(p-1) for p, v in fac.items())
    add("M18b", "medium", "Sum of divisors", "number", "pure", f"What is the sum of all the divisors of {n}?", s,
        pick(s, [(s-n, "left out the number itself"), (s-1, "left out 1"), (ndiv(n), "gave the number of divisors"), (s-n-1, "left out 1 and the number")]),
        f"{n} = " + " × ".join(f"{p}^{{{v}}}" for p, v in fac.items()) + ". Sum = " +
        " × ".join("(" + " + ".join(str(p**i) for i in range(v+1)) + ")" for p, v in fac.items()) + f" = {s}.", dict(n=n))
def M19(fr, mode):
    nums, dens = [f.numerator for f in fr], [f.denominator for f in fr]
    fmt = lambda a, b: f"<frac>{a}/{b}</frac>" if b != 1 else str(a)
    if mode == "hcf": a, b = hcf(*nums), lcm(*dens); wa, wb = lcm(*nums), hcf(*dens)
    else: a, b = lcm(*nums), hcf(*dens); wa, wb = hcf(*nums), lcm(*dens)
    g = gcd(a, b); a, b = a//g, b//g
    add("M19", "medium", f"{mode.upper()} of fractions", "fraction", "pure",
        f"What is the {mode.upper()} of " + ", ".join(fmt(f.numerator, f.denominator) for f in fr[:-1]) + f" and {fmt(fr[-1].numerator, fr[-1].denominator)}?",
        fmt(a, b),
        pick(fmt(a, b), [(fmt(*(lambda x: (x.numerator, x.denominator))(F(wa, wb))), f"used the {'LCM' if mode == 'hcf' else 'HCF'} formula"),
                         (fmt(*(lambda x: (x.numerator, x.denominator))(F(hcf(*nums) if mode == 'hcf' else lcm(*nums), hcf(*dens) if mode == 'hcf' else lcm(*dens)))),
                          "took the same operation on numerators and denominators"),
                         (fmt(*(lambda x: (x.numerator, x.denominator))(F(a, b*2))), "halved the result"),
                         (fmt(*(lambda x: (x.numerator, x.denominator))(F(a*2, b))), "doubled the numerator")]),
        f"{mode.upper()} of fractions = {'HCF' if mode == 'hcf' else 'LCM'} of numerators ÷ {'LCM' if mode == 'hcf' else 'HCF'} of denominators = "
        f"{hcf(*nums) if mode == 'hcf' else lcm(*nums)} / {lcm(*dens) if mode == 'hcf' else hcf(*dens)} = {fmt(a, b)}.", dict(fr=[str(f) for f in fr], mode=mode))
def M20a(n, fac):
    m = prod(p for p, v in fac.items() if v % 2)
    add("M20a", "medium", "Least multiplier for a perfect square", "number", "pure",
        f"What is the least number by which {n} must be multiplied to make it a perfect square?", m,
        pick(m, [(min(p for p, v in fac.items() if v % 2), "fixed only one odd power"), (max(p for p, v in fac.items() if v % 2), "fixed only one odd power"),
                 (m*m, "squared the multiplier"), (max(fac), "multiplied by the largest prime factor"), (n // m, "divided instead")]),
        f"{n} = " + " × ".join(f"{p}^{{{v}}}" if v > 1 else str(p) for p, v in fac.items()) + f". Primes with odd powers: "
        f"{', '.join(str(p) for p, v in fac.items() if v % 2)}. Multiply by {m}: {n} × {m} = {n*m} = {int((n*m)**.5)}^{{2}}.", dict(n=n))
def M20b(n, fac):
    m = prod(p**(v % 3) for p, v in fac.items())
    add("M20b", "medium", "Least divisor for a perfect cube", "number", "pure",
        f"What is the least number by which {n} must be divided so that the quotient is a perfect cube?", m,
        pick(m, [(prod(p**((3 - v % 3) % 3) for p, v in fac.items()), "found the multiplier, not the divisor"),
                 (prod(p for p, v in fac.items() if v % 3), "removed only one factor of each extra prime"),
                 (prod(p**(v % 2) for p, v in fac.items()), "worked for a perfect square instead"), (m*2, "removed an extra 2")]),
        f"{n} = " + " × ".join(f"{p}^{{{v}}}" if v > 1 else str(p) for p, v in fac.items()) +
        f". Remove the powers left over after multiples of 3: divide by {m}; {n} ÷ {m} = {n//m} = {round((n//m)**(1/3))}^{{3}}.", dict(n=n))
def M21(lo, hi, a, b):
    c = sum(1 for k in range(lo+1, hi) if k % a == 0 and k % b == 0); w = sum(1 for k in range(lo+1, hi) if k % (a*b) == 0)
    add("M21", "medium", "Divisible by both = divisible by LCM", "number", "pure",
        f"How many numbers between {lo} and {hi} are divisible by both {a} and {b}?", c,
        pick(c, [(w, f"used {a} × {b} = {a*b} instead of LCM {lcm(a, b)}"),
                 (sum(1 for k in range(lo+1, hi) if k % a == 0 or k % b == 0), "counted 'either' instead of 'both'"),
                 (c+1, "included a multiple outside the range"), (c-1, "left out an end multiple"), ((hi-lo)//lcm(a, b) + 2, "rounded up twice")]),
        f"Divisible by both ⇔ divisible by LCM({a}, {b}) = {lcm(a, b)}. Multiples of {lcm(a, b)} between {lo} and {hi}: "
        f"{(lo//lcm(a, b)+1)*lcm(a, b)} to {((hi-1)//lcm(a, b))*lcm(a, b)} → {c} numbers.", dict(lo=lo, hi=hi, a=a, b=b))

# ======================= DIFFICULT (10) =======================
def D1(dv, short, extra=None):
    L = lcm(*dv); rs = [d - short for d in dv]
    if extra is None: ans = L - short; tail = ""
    else:
        ans = next(L*k - short for k in range(1, 1000) if (L*k - short) % extra == 0); tail = f" and is also divisible by {extra}"
    add("D1", "difficult", "Constant shortfall (LCM − k)" + (" + extra divisibility" if extra else ""), "number", "pure",
        f"Find the least number which, when divided by {', '.join(map(str, dv[:-1]))} and {dv[-1]}, leaves remainders "
        f"{', '.join(map(str, rs[:-1]))} and {rs[-1]} respectively{tail}.", ans,
        pick(ans, [(L + rs[0], "added the first remainder to the LCM"), (L + short, "added the common difference instead of subtracting"),
                   (L - short if extra else 2*L - short, "ignored the extra divisibility condition" if extra else "not the least"),
                   (L, "ignored the remainders"), (prod(dv) - short, "used the product instead of the LCM")]),
        f"Each remainder is {short} less than its divisor, so N + {short} is a multiple of LCM({', '.join(map(str, dv))}) = {L}: N = {L}k − {short}."
        + (f" Least such N divisible by {extra}: try k = 1, 2, … → k = {(ans+short)//L}, N = {ans}." if extra else f" Least N = {ans}."),
        dict(dv=dv, rs=rs, extra=extra))
def D2(d1, r1, d2, kind):
    v = r1 % d2
    if kind == "square": ans = (v*v) % d2; expr = "N^{2}"; wrong_full = (r1*r1) % d1; w2 = v*v
    else: ans = (kind*v) % d2; expr = f"{kind}N"; wrong_full = (kind*r1) % d1; w2 = kind*v
    add("D2", "difficult", "Remainder transfer + operation", "number", "pure",
        f"When a number N is divided by {d1}, the remainder is {r1}. What is the remainder when {expr} is divided by {d2}?", ans,
        pick(ans, [(v, "forgot to apply the operation"), (wrong_full, f"worked with the old divisor {d1}"),
                   (w2 if w2 != ans else None, "did not reduce the final result"), (d2 - ans, "gave divisor − remainder"), (r1 % d2 + 1, "off by one")]),
        f"{d2} divides {d1}, so N leaves {r1} mod {d2} = {v}. Then {expr} leaves " +
        (f"{v}² = {v*v} → {ans}." if kind == "square" else f"{kind} × {v} = {kind*v} → {ans}."), dict(d1=d1, r1=r1, d2=d2, kind=kind))
def D3(N, a, b, c):
    s = [n for n in range(1, N+1) if (n % a == 0 or n % b == 0) and n % c]
    u = N//a + N//b - N//lcm(a, b)
    add("D3", "difficult", "Inclusion–exclusion with exclusion", "number", "pure",
        f"How many integers from 1 to {N} are divisible by {a} or {b} but not by {c}?", len(s),
        pick(len(s), [(u, f"ignored 'not by {c}'"), (u - N//lcm(a, c) - N//lcm(b, c), f"did not add back multiples of {lcm(a, b, c)}"),
                      (N//a + N//b - N//lcm(a, c) - N//lcm(b, c), "did not remove the common multiples of {a} and {b}".format(a=a, b=b)),
                      (len(s) + N//lcm(a, b, c), f"added back multiples of {lcm(a, b, c)} twice"),
                      (u - N//c, f"subtracted all multiples of {c}")]),
        f"|{a} or {b}| = {N//a} + {N//b} − {N//lcm(a, b)} = {u}. Of these, divisible by {c}: ⌊{N}/{lcm(a, c)}⌋ + ⌊{N}/{lcm(b, c)}⌋ − ⌊{N}/{lcm(a, b, c)}⌋ = "
        f"{N//lcm(a, c)} + {N//lcm(b, c)} − {N//lcm(a, b, c)} = {u-len(s)}. Answer = {u} − {u-len(s)} = {len(s)}.", dict(N=N, a=a, b=b, c=c))
def D4(n, base, fac):
    pw = min(legendre(n, p)//k for p, k in fac.items())
    parts = "; ".join(f"{p}s in {n}! = {legendre(n, p)} → {legendre(n, p)}÷{k} = {legendre(n, p)//k}" for p, k in fac.items())
    big = max(fac)
    add("D4", "difficult", "Highest power of a composite in n!", "number", "pure",
        f"What is the highest power of {base} that divides {n}! exactly?", pw,
        pick(pw, [(n//base, f"divided {n} by {base} once"), (n//base + n//base**2, f"used Legendre's formula directly with {base} (not a prime)"),
                  (legendre(n, big), f"count of {big}s without dividing by its power"), (max(legendre(n, p)//k for p, k in fac.items()), "took the larger count, not the smaller"),
                  (legendre(n, min(fac)), f"count of {min(fac)}s only"),
                  (sum(legendre(n, p)//k for p, k in fac.items()), "added the two limits instead of taking the smaller"), (pw+1, "off by one")]),
        f"{base} = " + " × ".join(f"{p}^{{{k}}}" if k > 1 else str(p) for p, k in fac.items()) + f". {parts}. The smaller value limits: {pw}.",
        dict(n=n, base=base))
def D5(h, total, mode):
    m = total // (h*h) if mode == "product" else total // h
    if mode == "sum":
        good = [(a, m-a) for a in range(1, m//2+1) if a < m-a and gcd(a, m-a) == 1]; allp = [(a, m-a) for a in range(1, m//2+1) if a < m-a]
        stem = f"The sum of two numbers is {total} and their HCF is {h}. How many such pairs of numbers are possible?"
        how = f"Numbers = {h}a and {h}b with a + b = {m} and HCF(a, b) = 1: " + ", ".join(f"({a}, {b})" for a, b in good)
    else:
        good = [(a, m//a) for a in range(1, int(m**.5)+1) if m % a == 0 and a < m//a and gcd(a, m//a) == 1]
        allp = [(a, m//a) for a in range(1, int(m**.5)+1) if m % a == 0 and a < m//a]
        stem = f"The product of two numbers is {total} and their HCF is {h}. How many such pairs of numbers are possible?"
        how = f"Numbers = {h}a and {h}b with ab = {total}/{h*h} = {m} and HCF(a, b) = 1: " + ", ".join(f"({a}, {b})" for a, b in good)
    c = len(good)
    add("D5", "difficult", f"Pairs with given HCF and {mode}", "number", "pure", stem, c,
        pick(c, [(len(allp), "did not require a and b to be co-prime"), (2*c, "counted ordered pairs"), (m, f"gave {total} ÷ {h if mode == 'sum' else h*h}"),
                 (c+1, "included a pair with a common factor"), (c-1 if c > 1 else 3, "missed a pair")]),
        how + f" → {c} pair(s).", dict(h=h, total=total, mode=mode))

# ---------------- instances (blueprint) ----------------
E1(84, 126); E2(36, 13, 21); E3("52*847"); E4(735421); E5(7, 38); E6(360, {2: 3, 3: 2, 5: 1}); E7(14, 3, 5); E8(500, 7)
E9(47, 236, 29, "pure")
E10(211, [(221, "13 × 17"), (187, "11 × 17"), (209, "11 × 19"), (161, "7 × 23")])

M1([15, 20, 36], 7*60+45, "Three church bells", "ring"); M1([18, 24, 40], 6*60, "Three traffic signals at a junction", "change")
M2([12, 15, 20], 7, "pure"); M2([16, 18, 30], 9, "word")
M3(16, 5, [81, 290, 431]); M3(23, 11, [42, 75, 101])
M4(127, 13, 16, 6, 5); M4(64, 13, 29, 5, 9)
M5a([2, 3, 4], 12); M5b(5, 7, 30)
M6(16, 7, 12); M6(13, 9, 14)
M7a(); M7b()
M8("958x7y", 72); M8("873x1y", 88)
M9a(918082, [(91719, "a palindrome of odd length; that does not guarantee 11"), (918400, "used the plain digit sum (22), not the alternating sum"),
             (911011, "ends in 11, which is not the test"), (918183, "alternating difference is 20, not a multiple of 11")])
M9b(735432, [(735438, "digit sum divisible by 3 but last two digits (38) not by 4"), (735436, "last two digits divisible by 4 but digit sum not by 3"),
             (735414, "divisible by 6 but not by 4"), (735442, "even but neither test holds")])
M10(2, 100, 7); M10(5, 40, 9)
M11(342, 47, 18, "pure"); M11(364, 61, 13, "word")
M12([(3, 65), (6, 59), (7, 71)]); M12([(2, 43), (9, 26), (3, 37)])
M13(40, 9)
M14(300, 4, 6); M14(500, 6, 10)
M15(250); M15(120)
M16(8765, 39, "add"); M16(59876, 46, "sub")
M17([12, 15, 18], "largest4"); M17([16, 24, 36], "smallest5")
M18a(720, {2: 4, 3: 2, 5: 1}); M18b(72, {2: 3, 3: 2})
M19([F(2, 3), F(8, 9), F(16, 81)], "hcf"); M19([F(3, 4), F(5, 6), F(9, 10)], "lcm")
M20a(1176, {2: 3, 3: 1, 7: 2}); M20b(12960, {2: 5, 3: 4, 5: 1})
M21(100, 400, 6, 8)

D1([12, 16, 18], 7); D1([10, 15, 20], 3, extra=11)
D2(357, 39, 17, "square"); D2(221, 50, 13, 4)
D3(500, 3, 5, 7); D3(600, 4, 6, 9)
D4(50, 12, {2: 2, 3: 1}); D4(80, 6, {2: 1, 3: 1})
D5(48, 384, "sum"); D5(6, 2592, "product")

# ---------------- checks, ordering, key plan ----------------
assert [sum(q["diff"] == d for q in Qs) for d in ("easy", "medium", "difficult")] == [10, 40, 10], \
    [sum(q["diff"] == d for q in Qs) for d in ("easy", "medium", "difficult")]
for q in Qs:
    vals = [q["correct"]] + [w for w, _ in q["wrong"]]
    assert len(q["wrong"]) == 4 and len(set(vals)) == 5, (q["tid"], vals)

seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2024
rng = random.Random(seed)
order = []
for d in ("easy", "medium", "difficult"):
    grp = [q for q in Qs if q["diff"] == d]; rng.shuffle(grp)
    # keep the two instances of a template apart
    for _ in range(200):
        if all(grp[i]["tid"] != grp[i+1]["tid"] for i in range(len(grp)-1)): break
        rng.shuffle(grp)
    order += grp

def key_plan(n, rng):
    while True:
        seq = list("ABCDE" * (n // 5)); rng.shuffle(seq)
        if all(not (seq[i] == seq[i+1] == seq[i+2]) for i in range(n-2)) and \
           sum(seq[i] == seq[i+1] for i in range(n-1)) <= 4: return seq
keys = key_plan(60, rng)
for i, (q, k) in enumerate(zip(order, keys), 1):
    q["no"] = i; q["key"] = k
    wrong = q["wrong"][:]; rng.shuffle(wrong)
    letters = [L for L in "ABCDE" if L != k]
    q["options"] = {k: q["correct"]}; q["why"] = {}
    for L, (v, why) in zip(letters, wrong): q["options"][L] = v; q["why"][L] = why
    q["options"] = dict(sorted(q["options"].items()))
    q["time"] = {"easy": 30, "medium": 50, "difficult": 80}[q["diff"]]
    q["method"] = q["method"].replace("<b>*</b>", "*")

out = sys.argv[1]; os.makedirs(os.path.join(out, "_work"), exist_ok=True)
json.dump(order, open(os.path.join(out, "_work", "ns_set.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print("written", len(order), Counter(q["key"] for q in order), Counter(q["tid"] for q in order).most_common(3))
