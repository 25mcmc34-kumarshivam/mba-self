from qengine import *
NAME, SHORT = "Algebra", "algebra"
PATTERN = ("PYQ Q22 and Q39 (1–2 marks): a number put through operations (double, add, treble) equal to a value, and a two-item "
           "purchase ax + by = total with whole-number counts. Medium questions use linear equations in one and two variables, "
           "positive-integer solutions, consecutive numbers, digit problems, simple quadratics and sum/product of roots.")
def bf(cond, lo=-200, hi=2000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    add = with_slips(add)
    for a, b in [(7, 45), (9, 58)]:
        x = F(b - a, 3) if False else None
    for k, c, r in [(4, 7, 43), (6, 5, 71)]:
        x = F(r - c, k)
        add("E1", "One-step linear equation", "number", f"Solve for x: {k}x + {c} = {r}.", num(x),
            [(num(F(r + c, k)), "added instead of subtracting"), (num(r - c), "forgot to divide"), (num(F(r, k)), "ignored the constant"), (num(x + 1), "slipped by 1")],
            f"{k}x = {r} − {c} = {r - c} → x = {num(x)}.", dict(k=k, c=c, r=r))
    for a, b in [(5, 3), (8, 6)]:
        add("E2", "Value of an expression", "number", f"If x = {a} and y = {b}, what is x² − y²?", num(a * a - b * b),
            [(num((a - b) ** 2), "squared the difference"), (num(a * a + b * b), "added the squares"), (num(a - b), "forgot to square"), (num(2 * a - 2 * b), "doubled instead of squaring")],
            f"{a}² − {b}² = {a * a} − {b * b} = {a * a - b * b}.", dict(a=a, b=b))
    for s, d in [(30, 6), (44, 10)]:
        big = F(s + d, 2)
        add("E3", "Sum and difference", "number", f"The sum of two numbers is {s} and their difference is {d}. What is the larger number?", num(big),
            [(num(F(s - d, 2)), "gave the smaller"), (num(s - d), "subtracted"), (num(F(s, 2)), "halved the sum"), (num(s + d), "forgot to halve")],
            f"Larger = ({s} + {d})/2 = {num(big)}.", dict(s=s, d=d))
    for a, b in [(3, 4), (2, 5)]:
        add("E4", "Expand a square", "text", f"Expand ({a}x + {b})².", f"{a * a}x² + {2 * a * b}x + {b * b}",
            [(f"{a * a}x² + {b * b}", "dropped the middle term"), (f"{a * a}x² + {a * b}x + {b * b}", "forgot the 2 in the middle term"), (f"{a}x² + {2 * a * b}x + {b}", "did not square the coefficients"), (f"{a * a}x² − {2 * a * b}x + {b * b}", "used a minus sign")],
            f"(a + b)² = a² + 2ab + b² → {a * a}x² + {2 * a * b}x + {b * b}.", dict(a=a, b=b))
    for n, s in [(3, 72), (3, 96)]:
        f = F(s, n) - 1
        add("E5", "Consecutive integers", "number", f"The sum of three consecutive integers is {s}. What is the smallest?", num(f),
            [(num(F(s, n)), "gave the middle number"), (num(F(s, n) + 1), "gave the largest"), (num(F(s, n) - 2), "took two away"), (num(F(s - 3, 3) - 1), "subtracted twice")],
            f"x + (x + 1) + (x + 2) = {s} → 3x = {s - 3} → x = {num(f)}.", dict(s=s))
    # ---------------- medium ----------------
    for m1, sub1, m2, res in [(4, 8, 2, 18), (5, 6, 3, 23)]:
        x = F(res * m2 + sub1, m1)
        add("M1", "Undo a chain of operations", "number", f"Four times a certain number, reduced by {sub1} and then divided by {m2}, leaves {res}. Find the number." if m1 == 4 else f"Take five times a number, subtract {sub1}, and split the result into {m2} equal parts; each part is {res}. What was the number?", num(x),
            [(num(F(res * m2 - sub1, m1)), "subtracted when undoing"), (num(F(res + sub1, m1) * m2), "divided before adding back"), (num(F(res * m2, m1)), "ignored the subtraction"), (num(res * m2 + sub1), "forgot to divide by the multiplier")],
            f"Work backwards: {res} × {m2} = {res * m2}; + {sub1} = {res * m2 + sub1}; ÷ {m1} = {num(x)}.", dict(m1=m1, sub1=sub1, m2=m2, res=res))
    for p, q, T, ask in [(9, 4, 47, 0), (8, 5, 49, 1)]:
        sols = [(a, (T - p * a) // q) for a in range(1, T // p + 1) if (T - p * a) % q == 0 and (T - p * a) > 0]
        a, b = sols[0]; val = a if ask == 0 else b
        add("M2", "Whole-number purchase", "number", f"A notebook costs Rs {p} and a pen costs Rs {q}. Meena buys at least one of each and spends exactly Rs {T}. How many {'notebooks' if ask == 0 else 'pens'} does she buy?", num(val),
            [(num(b if ask == 0 else a), "gave the other item"), (num(F(T, p + q)), "split the money equally"), (num(a + b), "gave the total items"), (num(val + 2), "slipped by 2")],
            f"{p}x + {q}y = {T} with x, y ≥ 1 has the single solution x = {a}, y = {b}.", dict(p=p, q=q, T=T, ask=ask))
    for a1, b1, c1, a2, b2, c2 in [(2, 3, 13, 3, -1, 3), (4, 1, 14, 1, -2, -1)]:
        det = a1 * b2 - a2 * b1; x = F(c1 * b2 - c2 * b1, det); y = F(a1 * c2 - a2 * c1, det)
        def eq(a, b, c): return f"{a}x {'+' if b > 0 else '−'} {abs(b) if abs(b) != 1 else ''}y = {num(c)}"
        add("M3", "Two equations", "text", f"Solve: {eq(a1, b1, c1)} and {eq(a2, b2, c2)}.", f"x = {num(x)}, y = {num(y)}",
            [(f"x = {num(y)}, y = {num(x)}", "swapped x and y"), (f"x = {num(x)}, y = {num(y + 1)}", "slipped in y"), (f"x = {num(x + 1)}, y = {num(y)}", "slipped in x"), (f"x = {num(-x)}, y = {num(y)}", "lost a sign")],
            f"Eliminate one variable: x = {num(x)}, then y = {num(y)}.", dict(e=[a1, b1, c1, a2, b2, c2]))
    for r1, r2 in [(3, 5), (-2, 7)]:
        b = -(r1 + r2); c = r1 * r2
        poly = f"x² {'−' if b < 0 else '+'} {abs(b)}x {'+' if c > 0 else '−'} {abs(c)} = 0"
        add("M4", "Roots of a quadratic", "text", f"What are the roots of {poly}?", f"{min(r1, r2)} and {max(r1, r2)}",
            [(f"{-max(r1, r2)} and {-min(r1, r2)}", "changed both signs"), (f"{min(r1, r2) - 1} and {max(r1, r2) + 1}", "slipped by 1"), (f"1 and {c}" if c > 0 else f"−1 and {abs(c)}", "factored the constant wrongly"), (f"{abs(b)} and {abs(c)}", "read off the coefficients")],
            f"Factor: (x {'−' if r1 > 0 else '+'} {abs(r1)})(x {'−' if r2 > 0 else '+'} {abs(r2)}) = 0 → x = {r1}, {r2}.", dict(r=[r1, r2]))
    for a, b, c in [(2, -7, 3), (3, 5, -2)]:
        add("M5", "Sum and product of roots", "text", f"For {a}x² {'−' if b < 0 else '+'} {abs(b)}x {'+' if c > 0 else '−'} {abs(c)} = 0, what are the sum and product of the roots?", f"sum {fr(F(-b, a))}, product {fr(F(c, a))}",
            [(f"sum {fr(F(c, a))}, product {fr(F(-b, a))}", "swapped them"), (f"sum {-b}, product {c}", "did not divide by a"), (f"sum {fr(F(-b, a))}, product {c}", "divided only the sum by a"), (f"sum {-b}, product {fr(F(c, a))}", "divided only the product by a"), (f"sum {fr(F(-2 * b, a))}, product {fr(F(c, a))}", "doubled the sum")],
            f"Sum = −b/a = {fr(F(-b, a))}; product = c/a = {fr(F(c, a))}.", dict(a=a, b=b, c=c))
    for d, s in [(4, 10), (3, 11)]:
        # two-digit number: tens digit is 'd' more than units; sum digits s → number
        u = F(s - d, 2); t = u + d
        add("M6", "Digits of a number", "number", f"In a two-digit number the tens digit is {d} more than the units digit, and the digits add up to {s}. What is the number?", num(10 * t + u),
            [(num(10 * u + t), "reversed the digits"), (num(t + u), "gave the digit sum"), (num(10 * t + u + 9), "slipped by 9"), (num(t * u), "multiplied the digits")],
            f"u + (u + {d}) = {s} → u = {num(u)}, tens {num(t)} → {num(10 * t + u)}.", dict(d=d, s=s))
    for n, k in [(47, 27), (85, 27)]:
        # number with digits a b; reversing reduces by k → given digit sum? Use: digit sum and reversal difference
        a, b = divmod(n, 10); ssum = a + b; diff = 9 * (a - b)
        add("M7", "Reversed digits", "number", f"The digits of a two-digit number add up to {ssum}. Reversing the digits {'increases' if diff < 0 else 'decreases'} the number by {abs(diff)}. What is the number?", num(n),
            [(num(10 * b + a), "gave the reversed number"), (num(ssum * 10), "multiplied the sum by 10"), (num(n + 9), "slipped by 9"), (num(abs(diff)), "gave the change")],
            f"Tens − units = {abs(diff)}/9 = {abs(a - b)}, tens + units = {ssum} → {n}.", dict(n=n))
    for a, b, k in [(3, 5, 4), (2, 7, 3)]:
        # 3x - 5 < k(x... use inequality ax - b > ... : smallest integer satisfying a(x) - b > k·... simple: ax + b > c
        c = a * k + b
        add("M8", "Smallest integer in an inequality", "number", f"What is the smallest integer x for which {a}x + {b} > {c}?", num(k + 1),
            [(num(k), "allowed equality"), (num(k - 1), "slipped downwards"), (num(F(c, a)), "ignored the constant"), (num(c - b), "forgot to divide")],
            f"{a}x > {c - b} → x > {k} → smallest integer {k + 1}.", dict(a=a, b=b, c=c))
    for s, p in [(10, 21), (13, 40)]:
        v = s * s - 2 * p
        add("M9", "Sum of squares from sum and product", "number", f"If x + y = {s} and xy = {p}, what is x² + y²?", num(v),
            [(num(s * s), "squared the sum only"), (num(s * s + 2 * p), "added 2xy"), (num(s * s - p), "subtracted xy once"), (num(2 * p), "gave 2xy")],
            f"x² + y² = (x + y)² − 2xy = {s * s} − {2 * p} = {v}.", dict(s=s, p=p))
    for d, p in [(3, 10), (4, 21)]:
        v = d * d + 4 * p
        add("M10", "(x + y)² from x − y and xy", "number", f"If x − y = {d} and xy = {p}, what is (x + y)²?", num(v),
            [(num(d * d), "squared the difference only"), (num(d * d + 2 * p), "added 2xy"), (num(d * d - 4 * p) if d * d > 4 * p else num(4 * p - d * d), "subtracted 4xy"), (num(4 * p), "gave 4xy")],
            f"(x + y)² = (x − y)² + 4xy = {d * d} + {4 * p} = {v}.", dict(d=d, p=p))
    for a, k in [(2, 5), (3, 4)]:
        v = a ** k
        add("M11", "Value of x from a power", "number", f"If {a}^(x − 1) = {a ** (k - 1)}, what is x?", num(k),
            [(num(k - 1), "forgot to add 1"), (num(k - 2), "subtracted 1"), (num(a ** (k - 1)), "gave the value"), (num(k + 1), "added 2")],
            f"{a ** (k - 1)} = {a}^{k - 1} → x − 1 = {k - 1} → x = {k}.", dict(a=a, k=k))
    for t, h, legs in [(30, None, 84), (40, None, 110)]:
        c = F(legs - 2 * t, 2); hens = t - c
        add("M12", "Heads and legs", "number", f"A farm has hens and goats, {t} heads and {legs} legs in all. How many goats are there?", num(c),
            [(num(hens), "gave the hens"), (num(F(legs, 4)), "divided the legs by 4"), (num(F(legs, 2) - t + 2), "slipped by 2"), (num(t - F(legs, 4)), "mixed the counts")],
            f"Extra legs over 2 each = {legs} − {2 * t} = {legs - 2 * t}; each goat adds 2 → {num(c)} goats.", dict(t=t, legs=legs))
    for x, f_add, f_sub in [(12, 3, 6), (15, 5, 3)]:
        # one-third of a number plus a = one-half of it minus b
        pass
    for a, b, c, d in [(3, 4, 2, 6), (5, 2, 4, 5)]:
        # x/a + b = x/c - d → x
        x = F(b + d) / (F(1, c) - F(1, a))
        add("M13", "Fractions of a number", "number", f"A third of a number plus {b} equals half of it minus {d}. What is the number?" if (a, c) == (3, 2) else f"A fifth of a number plus {b} equals a quarter of it minus {d}. What is the number?", num(x),
            [(num(F(d - b) / (F(1, c) - F(1, a))) if d != b else num(x * 2), "subtracted the constants"), (num((b + d) * a), "used only the first fraction"), (num((b + d) * c), "used only the second fraction"), (num(x / 2), "halved")],
            f"x/{c} − x/{a} = {b} + {d} = {b + d} → x × {fr(F(1, c) - F(1, a))} = {b + d} → x = {num(x)}.", dict(a=a, b=b, c=c, d=d))
    for n, s in [(4, 68), (5, 100)]:
        # n consecutive even numbers sum s → largest
        first = F(s - n * (n - 1), n); last = first + 2 * (n - 1)
        add("M14", "Consecutive even numbers", "number", f"The sum of {n} consecutive even numbers is {s}. What is the largest of them?", num(last),
            [(num(first), "gave the smallest"), (num(F(s, n)), "gave the average"), (num(last + 2), "went one step too far"), (num(first + n - 1), "stepped by 1")],
            f"Average {num(F(s, n))}; numbers {', '.join(num(first + 2 * i) for i in range(n))} → largest {num(last)}.", dict(n=n, s=s))
    for c1, n1, c2, n2, T in [(50, None, 20, None, 1360), (10, None, 5, None, 145)]:
        # coins: 50-paise and 20-paise? use rupee-notes: 50 and 20 rupee notes, total notes N
        N = 35 if c1 == 50 else 20
        a = bf(lambda a: c1 * a + c2 * (N - a) == T, 0, N + 1)
        add("M15", "Notes of two kinds", "number", f"A wallet has {N} notes of Rs {c1} and Rs {c2}, worth Rs {T} in all. How many Rs {c1} notes are there?", num(a),
            [(num(N - a), "gave the other notes"), (num(F(T, c1 + c2)), "split the money equally"), (num(F(T, c1)), "used only one note"), (num(a + 3), "slipped by 3")],
            f"{c1}a + {c2}({N} − a) = {T} → {c1 - c2}a = {T - c2 * N} → a = {a}.", dict(c1=c1, c2=c2, T=T, N=N))
    for a, b in [(3, 2), (5, 3)]:
        v = a ** 3 - b ** 3
        add("M16", "Difference of cubes", "number", f"If x = {a} and y = {b}, what is (x − y)(x² + xy + y²)?", num(v),
            [(num((a - b) ** 3), "cubed the difference"), (num(a ** 3 + b ** 3), "added the cubes"), (num(a * a + a * b + b * b), "dropped (x − y)"), (num(v + a * b), "added xy")],
            f"It equals x³ − y³ = {a ** 3} − {b ** 3} = {v}.", dict(a=a, b=b))
    for f1, f2, r in [((2, 3), (1, 4), 15), ((3, 5), (1, 3), 12)]:
        # spends f1 of money, then f2 of rest; left r → original
        left = (1 - F(*f1)) * (1 - F(*f2)); x = r / left
        add("M17", "Money left after spending fractions", "amount", f"Ravi spends {f1[0]}/{f1[1]} of his money, then {f2[0]}/{f2[1]} of what remains, and is left with Rs {r}. How much did he start with?", inr(x),
            [(inr(r / (1 - F(*f1) - F(*f2))), "took both fractions of the original"), (inr(r / (1 - F(*f1))), "ignored the second spend"), (inr(r / (1 - F(*f2))), "ignored the first spend"), (inr(x / 2), "halved")],
            f"Left = {fr(1 - F(*f1))} × {fr(1 - F(*f2))} = {fr(left)} of the money = {r} → {inr(x)}.", dict(f1=list(f1), f2=list(f2), r=r))
    for k in [(6,), (8,)]:
        k = k[0]
        # x + 1/x = k → x² + 1/x² = k² − 2
        add("M18", "x + 1/x", "number", f"If x + 1/x = {k}, what is x² + 1/x²?", num(k * k - 2),
            [(num(k * k), "squared without the middle term"), (num(k * k + 2), "added 2"), (num(2 * k), "doubled"), (num(k * k - 1), "subtracted 1")],
            f"(x + 1/x)² = x² + 2 + 1/x² → x² + 1/x² = {k * k} − 2 = {k * k - 2}.", dict(k=k))
    for r, s in [(4, 6), (3, 9)]:
        # f(x) = r x - s; f(f(2))?
        v = r * (r * 2 - s) - s
        add("M19", "Function of a function", "number", f"If f(x) = {r}x − {s}, what is f(f(2))?", num(v),
            [(num(r * 2 - s), "applied f once"), (num((r * 2 - s) ** 2), "squared f(2)"), (num(r * r * 2 - s), "forgot the second −" + str(s)), (num(v + 2 * s), "added instead")],
            f"f(2) = {r * 2 - s}; f({r * 2 - s}) = {r} × {r * 2 - s} − {s} = {v}.", dict(r=r, s=s))
    for a, b in [(5, 3), (7, 4)]:
        k = 2 if a == 5 else 3; P = a * b * k * k
        add("M20", "Numbers from ratio and product", "number", f"Two positive integers whose ratio is {a} : {b} multiply to give {P}. By how much does the larger exceed the smaller?", num((a - b) * k),
            [(num(a - b), "used the ratio terms"), (num((a - b) * k * k), "used k² instead of k"), (num((a + b) * k), "gave the sum"), (num(a * k), "gave the larger number")],
            f"{a}k × {b}k = {a * b}k² = {P} → k = {k}; difference = {a - b} × {k} = {(a - b) * k}.", dict(a=a, b=b, P=P))
    # ---------------- difficult ----------------
    for p, q, T in [(7, 5, 59), (4, 7, 100)]:
        sols = [(a, (T - p * a) // q) for a in range(1, T // p + 1) if (T - p * a) % q == 0 and (T - p * a) > 0]
        n = len(sols)
        add("D1", "Count whole-number purchases", "number", f"Tickets cost Rs {p} and Rs {q}. In how many ways can a group spend exactly Rs {T} if it buys at least one of each kind?", num(n),
            [(num(n + 1), "counted a zero purchase"), (num(n - 1) if n > 1 else num(n + 2), "missed a solution"), (num(F(T, p + q)), "divided the total"), (num(2 * n), "doubled")],
            f"Solutions of {p}x + {q}y = {T} with x, y ≥ 1: {', '.join(f'({a}, {b})' for a, b in sols)} → {n}.", dict(p=p, q=q, T=T))
    for r1, r2 in [(2, 5), (3, 4)]:
        # quadratic with roots r1, r2; find new quadratic with roots doubled? ask: value of 1/r1 + 1/r2 from coefficients
        b = -(r1 + r2); c = r1 * r2
        add("D2", "Reciprocals of roots", "fraction", f"If α and β are the roots of x² {'−' if b < 0 else '+'} {abs(b)}x + {c} = 0, what is 1/α + 1/β?", fr(F(r1 + r2, c)),
            [(fr(F(c, r1 + r2)), "inverted"), (fr(F(-(r1 + r2), c)), "lost the sign"), (fr(F(1, r1 + r2)), "took the reciprocal of the sum"), (fr(F(r1 + r2, c * c)), "squared the product"), (fr(F((r1 + r2) ** 2 - 2 * c, c * c)), "gave 1/α² + 1/β²"), (fr(F(r1 + r2, 2 * c)), "halved")],
            f"1/α + 1/β = (α + β)/(αβ) = {r1 + r2}/{c} = {fr(F(r1 + r2, c))}.", dict(r=[r1, r2]))
    for a, s, prod_shift in [(3, 22, 2), (4, 28, 3)]:
        # Two numbers: one is a times other plus prod_shift? Ask: numbers sum s, larger = a·smaller + prod_shift? smaller = (s - shift)/(a+1)
        sm = F(s - prod_shift, a + 1); lg = s - sm
        add("D3", "Two numbers, two conditions (product asked)", "number", f"Two numbers add up to {s}. The larger is {prod_shift} more than {a} times the smaller. What is their product?", num(sm * lg),
            [(num(sm + lg), "gave the sum"), (num(lg - sm), "gave the difference"), (num(sm * (lg - prod_shift)), "dropped the extra"), (num(lg * lg), "squared the larger")],
            f"x + ({a}x + {prod_shift}) = {s} → x = {num(sm)}, larger {num(lg)}; product = {num(sm * lg)}.", dict(a=a, s=s, prod_shift=prod_shift))
    for k, v in [(2, 3), (3, 2)]:
        # x + y = k*? choose: x/y + y/x given x+y, xy
        s, p = (7, 12) if k == 2 else (9, 20)
        val = F(s * s - 2 * p, p)
        add("D4", "x/y + y/x", "fraction", f"If x + y = {s} and xy = {p}, what is x/y + y/x?", fr(val),
            [(fr(F(s * s, p)), "forgot the −2xy"), (fr(F(s * s + 2 * p, p)), "added 2xy"), (fr(F(s, p)), "used x + y over xy"), (fr(F(p, s * s - 2 * p)), "inverted")],
            f"x/y + y/x = (x² + y²)/xy = ({s * s} − {2 * p})/{p} = {fr(val)}.", dict(s=s, p=p))
    for c in [9, 16]:
        add("D5", "Square root of both sides (trap)", "text", f"How many real values of x satisfy x² = {c}?", "Two",
            [("One", "kept only the positive root"), ("None", "thought a square cannot be solved"), ("Four", "counted ± twice"), ("Infinitely many", "guessed")],
            f"x = ±{isqrt(c)}, so two real values.", dict(c=c))

def _sols(p, q, T): return [(a, (T - p * a) // q) for a in range(1, T) if T - p * a > 0 and (T - p * a) % q == 0]
SOLVE = {
    "E1": lambda p: F(p["r"] - p["c"], p["k"]),
    "E2": lambda p: p["a"] ** 2 - p["b"] ** 2,
    "E3": lambda p: bf(lambda x: x + (x - p["d"]) == p["s"], 0, 1000),
    "E4": lambda p: f"{p['a'] ** 2}x² + {2 * p['a'] * p['b']}x + {p['b'] ** 2}",
    "E5": lambda p: bf(lambda x: 3 * x + 3 == p["s"], -100, 1000),
    "M1": lambda p: bf(lambda x: F(p["m1"] * x - p["sub1"], p["m2"]) == p["res"]),
    "M2": lambda p: _sols(p["p"], p["q"], p["T"])[0][p["ask"]] if len(_sols(p["p"], p["q"], p["T"])) == 1 else None,
    "M3": lambda p: next(f"x = {x}, y = {y}" for x in range(-50, 50) for y in range(-50, 50) if p["e"][0] * x + p["e"][1] * y == p["e"][2] and p["e"][3] * x + p["e"][4] * y == p["e"][5]),
    "M4": lambda p: (lambda r: f"{r[0]} and {r[1]}")(sorted(x for x in range(-50, 50) if x * x - (p["r"][0] + p["r"][1]) * x + p["r"][0] * p["r"][1] == 0)),
    "M5": lambda p: f"sum {fr(F(-p['b'], p['a']))}, product {fr(F(p['c'], p['a']))}",
    "M6": lambda p: next(n for n in range(10, 100) if n // 10 - n % 10 == p["d"] and n // 10 + n % 10 == p["s"]),
    "M7": lambda p: next(n for n in range(10, 100) if n // 10 + n % 10 == sum(divmod(p["n"], 10)) and n - (10 * (n % 10) + n // 10) == 9 * (p["n"] // 10 - p["n"] % 10)),
    "M8": lambda p: next(x for x in range(-100, 100) if p["a"] * x + p["b"] > p["c"]),
    "M9": lambda p: next(x * x + y * y for x in range(-50, 50) for y in range(-50, 50) if x + y == p["s"] and x * y == p["p"]),
    "M10": lambda p: next((x + y) ** 2 for x in range(-50, 50) for y in range(-50, 50) if x - y == p["d"] and x * y == p["p"]),
    "M11": lambda p: bf(lambda x: p["a"] ** (x - 1) == p["a"] ** (p["k"] - 1), 1, 30),
    "M12": lambda p: bf(lambda g: 4 * g + 2 * (p["t"] - g) == p["legs"], 0, p["t"] + 1),
    "M13": lambda p: bf(lambda x: F(x, p["a"]) + p["b"] == F(x, p["c"]) - p["d"], -1000, 2000),
    "M14": lambda p: next(a + 2 * (p["n"] - 1) for a in range(-100, 200, 2) if sum(a + 2 * i for i in range(p["n"])) == p["s"]),
    "M15": lambda p: bf(lambda a: p["c1"] * a + p["c2"] * (p["N"] - a) == p["T"], 0, p["N"] + 1),
    "M16": lambda p: (p["a"] - p["b"]) * (p["a"] ** 2 + p["a"] * p["b"] + p["b"] ** 2),
    "M17": lambda p: inr(bf(lambda x: x * (1 - F(*p["f1"])) * (1 - F(*p["f2"])) == p["r"], 1, 10000)),
    "M18": lambda p: p["k"] ** 2 - 2,
    "M19": lambda p: (lambda f: f(f(2)))(lambda x: p["r"] * x - p["s"]),
    "M20": lambda p: next(p["a"] * k - p["b"] * k for k in range(1, 100) if p["a"] * k * p["b"] * k == p["P"]),
    "D1": lambda p: len(_sols(p["p"], p["q"], p["T"])),
    "D2": lambda p: fr(F(p["r"][0] + p["r"][1], p["r"][0] * p["r"][1])),
    "D3": lambda p: next(x * (p["s"] - x) for x in range(-100, 200) if p["s"] - x == p["a"] * x + p["prod_shift"]),
    "D4": lambda p: fr(next(F(x * x + y * y, x * y) for x in range(1, 50) for y in range(1, 50) if x + y == p["s"] and x * y == p["p"])),
    "D5": lambda p: "Two" if isqrt(p["c"]) ** 2 == p["c"] else "?",
}
