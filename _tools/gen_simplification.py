from qengine import *
import re as _re
NAME, SHORT = "Simplification", "simplification"
PATTERN = ("PYQ Q17, Q25, Q33 (3 marks): find-the-missing-term with 4-digit numbers, a decimal word problem (cloth cut into pieces) and "
           "a product with a power (112 × 5⁴). Medium questions use BODMAS, roots, powers, fractions, recurring decimals and algebraic "
           "identities in new structures; options are close whole numbers.")

def E(expr):   # exact evaluation of an arithmetic expression with fractions (independent of the stem text)
    def root(x):
        x = F(x); r = F(isqrt(x.numerator), isqrt(x.denominator)); assert r * r == x, x; return r
    return eval(_re.sub(r"(\d+(?:\.\d+)?)", r"F('\1')", expr), {"F": F, "isqrt": root})

def build(add):
    for a, b, c in [(4587, 2369, 1874), (7036, 1958, 3477)]:
        v = a + b - c
        add("E1", "Add and subtract", "number", f"{a} + {b} − {c} = ?", num(v),
            [(num(a - b + c), "swapped the signs"), (num(a + b + c), "added all three"), (num(v + 100), "carried a hundred wrongly"), (num(v - 10), "borrowed a ten wrongly"), (num(a - b - c if a - b - c > 0 else v + 1000), "subtracted both")],
            f"{a} + {b} = {a + b}; {a + b} − {c} = {v}.", dict(expr=f"{a}+{b}-{c}"))
    for a, b, k in [(96, 5, 3), (48, 25, 2)]:
        v = a * b ** k
        add("E2", "Product with a power", "number", f"Evaluate {a} × {b}^{{{k}}}.", num(v),
            [(num(a * b * k), "multiplied by the exponent"), (num(a * b ** (k - 1)), "used one power less"), (num(a * b ** (k + 1)), "used one power more"), (num((a * b) ** k if (a * b) ** k < 10**7 else v * 10), "raised the whole product"),
             (num(v // 10), "dropped a zero")], f"{b}^{{{k}}} = {b ** k}; {a} × {b ** k} = {v}.", dict(expr=f"{a}*{b}**{k}"))
    for p, n in [(15, 640), (35, 860)]:
        add("E3", "Percentage of a number", "number", f"{p}% of {n} = ?", num(F(p * n, 100)),
            [(num(F(p * n, 10)), "divided by 10 instead of 100"), (num(n - F(p * n, 100)), "gave the remainder"), (num(F(n, p)), "divided by the percentage"), (num(F(p * n, 100) + p), "added the rate"),
             (num(F((p + 5) * n, 100)), "used " + str(p + 5) + "%")], f"{p}/100 × {n} = {num(F(p * n, 100))}.", dict(expr=f"{p}*{n}/100"))
    for (a, b), (c, d), n in [((3, 8), (1, 5), 1600), ((5, 6), (2, 7), 2520)]:
        v = F(a, b) * F(c, d) * n
        add("E4", "Fraction of a fraction", "number", f"What is {a}/{b} of {c}/{d} of {n}?", num(v),
            [(num(F(a, b) * n), "skipped the second fraction"), (num(F(c, d) * n), "skipped the first fraction"), (num((F(a, b) + F(c, d)) * n), "added the fractions"), (num(F(a, d) * F(c, b) * n * 2), "swapped and doubled"),
             (num(v * 2), "doubled the result")], f"{a}/{b} × {c}/{d} × {n} = {num(v)}.", dict(expr=f"{a}/{b}*{c}/{d}*{n}"))
    for a, b in [("4.8", "0.06"), ("0.144", "0.012")]:
        v = F(a) / F(b)
        add("E5", "Decimal division", "number", f"{a} ÷ {b} = ?", num(v),
            [(num(v / 10), "misplaced the decimal one place"), (num(v * 10), "misplaced the decimal the other way"), (num(v / 100), "misplaced it two places"), (num(F(b) / F(a)), "divided the wrong way"),
             (num(v + 10 if v > 10 else v + 1), "slipped by one unit")], f"Shift both decimals: {a} ÷ {b} = {num(F(a) * 1000)} ÷ {num(F(b) * 1000)} = {num(v)}.", dict(expr=f"{a}/{b}"))
    # ---------------- medium ----------------
    for a, b, c in [(2456, 1789, 4321), (3678, 2914, 5205)]:
        q = c - a + b
        add("M1", "Missing first term", "number", f"? + {a} − {b} = {c}", num(q),
            [(num(c - a - b), "subtracted both terms"), (num(c + a - b), "added the wrong term"), (num(c + a + b), "added both terms"), (num(q + 10), "slipped a ten"), (num(q - 100), "slipped a hundred")],
            f"? = {c} − {a} + {b} = {q}.", dict(expr=f"{c}-{a}+{b}"))
    for a, b, c, d, e in [(48, 6, 4, 18, 3), (72, 8, 3, 25, 4)]:
        v = F(a, b) * c + d - e ** 2
        add("M2", "BODMAS", "number", f"{a} ÷ {b} × {c} + {d} − {e}^{{2}} = ?", num(v),
            [(num(F(a, b * c) + d - e * e), "multiplied before dividing"), (num(F(a, b) * c + d - 2 * e), "doubled instead of squaring"), (num(F(a, b) * (c + d) - e * e), "added before multiplying"),
             (num(F(a, b) * c + d + e * e), "added the square"), (num(v + 2 * e * e), "subtracted the square twice")], f"{a} ÷ {b} = {num(F(a, b))}; × {c} = {num(F(a, b) * c)}; + {d} − {e * e} = {num(v)}.", dict(expr=f"{a}/{b}*{c}+{d}-{e}**2"))
    for a, b in [(1764, 729), (2209, 1296)]:
        v = isqrt(a) + isqrt(b)
        add("M3", "Square roots", "number", f"√{a} + √{b} = ?", num(v),
            [(num(isqrt(a + b) if isqrt(a + b) ** 2 == a + b else isqrt(a) - isqrt(b)), "subtracted the roots"), (num(isqrt(a) * 2), "doubled the first root"), (num(v + 2), "misjudged a root by 2"), (num(v - 1), "misjudged a root by 1"),
             (num(isqrt(a) + isqrt(b) * 2), "doubled the second root")], f"√{a} = {isqrt(a)}, √{b} = {isqrt(b)}; sum {v}.", dict(expr=f"isqrt({a})+isqrt({b})"))
    for a, b in [(2744, 125), (3375, 216)]:
        ra, rb = round(a ** (1 / 3)), round(b ** (1 / 3)); v = ra * rb
        add("M4", "Cube roots", "number", f"∛{a} × ∛{b} = ?", num(v),
            [(num(ra + rb), "added the roots"), (num(ra * rb * 2), "doubled the product"), (num((ra + 1) * rb), "took the next cube root"), (num(ra * (rb + 1)), "took the next cube root for the second"), (num(ra * rb - rb), "took the previous root")],
            f"∛{a} = {ra}, ∛{b} = {rb}; product {v}.", dict(expr=f"{ra}*{rb}", ra=ra, rb=rb, a=a, b=b))
    for L, cm in [("22.5", 75), ("16.8", 35)]:
        v = F(L) * 100 / cm
        add("M5", "Cutting into pieces", "number", f"A ribbon {L} m long is cut into pieces of {cm} cm each. How many pieces are obtained?", num(v),
            [(num(F(L) * 10 / cm * 10 + 1), "counted one extra piece"), (num(F(L) * 10 / cm), "converted metres to decimetres"), (num(v * 10), "used 1 m = 1000 cm"), (num(v - 1), "counted cuts, not pieces"), (num(v * 2), "halved the piece length")],
            f"{L} m = {num(F(L) * 100)} cm; {num(F(L) * 100)} ÷ {cm} = {num(v)} pieces.", dict(expr=f"{L}*100/{cm}"))
    for a, b, c, d in [(24, 450, 36, 250), (45, 320, 28, 750)]:
        v = F(a * b + c * d, 100)
        add("M6", "Sum of percentages", "number", f"{a}% of {b} + {c}% of {d} = ?", num(v),
            [(num(F((a + c) * (b + d), 100)), "added the rates and the numbers"), (num(F(a * d + c * b, 100)), "paired the rates wrongly"), (num(F(a * b, 100)), "left out the second term"), (num(F(a * b + c * d, 10)), "divided by 10"),
             (num(abs(F(a * b - c * d, 100))), "subtracted the second term"), (num(v + 10), "slipped a ten"), (num(v * 2), "doubled")], f"{num(F(a * b, 100))} + {num(F(c * d, 100))} = {num(v)}.", dict(expr=f"{a}*{b}/100+{c}*{d}/100"))
    for (a, b), (c, d), (e, f) in [((3, 4), (5, 6), (7, 12)), ((2, 3), (1, 6), (5, 9))]:
        v = (F(a, b) + F(c, d)) / F(e, f)
        add("M7", "Fractions with division", "fraction", f"({a}/{b} + {c}/{d}) ÷ {e}/{f} = ?", fr(v),
            [(fr((F(a, b) + F(c, d)) * F(e, f)), "multiplied instead of dividing"), (fr(F(a + c, b + d) / F(e, f)), "added tops and bottoms"), (fr(F(a, b) + F(c, d) / F(e, f)), "divided only the second fraction"),
             (fr(F(e, f) / (F(a, b) + F(c, d))), "divided the wrong way"), (fr(v + 1), "added 1")], f"{a}/{b} + {c}/{d} = {fr(F(a, b) + F(c, d))}; ÷ {e}/{f} = {fr(v)}.", dict(expr=f"({a}/{b}+{c}/{d})/({e}/{f})"))
    for a, x, b, y, k in [(2, 10, 5, 7, 6), (4, 6, 25, 5, 8)]:
        v = F(a ** x * b ** y, 10 ** k)
        add("M8", "Powers of 2 and 5", "number", f"2^{{{x if a == 2 else 2 * x}}} × 5^{{{y if b == 5 else 2 * y}}} ÷ 10^{{{k}}} = ?", num(v),
            [(num(v * 10), "dropped one power of 10"), (num(v / 10), "added one power of 10"), (num(F(2 ** (x if a == 2 else 2 * x), 10 ** k) * 5), "used 5 to the first power"), (num(v * 2), "kept an extra factor 2"),
             (num(v / 2 if (v / 2).denominator == 1 else v + 5), "lost a factor 2")], "Pair each 2 with a 5 to make 10s, then divide by the power of 10.", dict(expr=f"{a}**{x}*{b}**{y}/10**{k}"))
    for a, b, c in [(18, 1296, 4), (24, 2880, 5)]:
        v = F(b, c) / a
        add("M9", "Missing factor", "number", f"? × {a} = {b} ÷ {c}", num(v),
            [(num(F(b, a * c) * c * c), "multiplied by " + str(c) + " instead of dividing"), (num(F(b, a)), "ignored ÷ " + str(c)), (num(F(b, c)), "ignored × " + str(a)), (num(v + 1), "rounded up"), (num(v * 2), "doubled")],
            f"{b} ÷ {c} = {num(F(b, c))}; ÷ {a} = {num(v)}.", dict(expr=f"{b}/{c}/{a}"))
    for a, b, c, d in [("0.25", "0.04", "1.2", "0.006"), ("0.5", "0.36", "0.9", "0.027")]:
        v = F(a) * F(b) * F(c) / F(d)
        add("M10", "Decimal product and quotient", "number", f"({a} × {b} × {c}) ÷ {d} = ?", num(v),
            [(num(v / 10), "misplaced the decimal"), (num(v * 10), "misplaced the decimal the other way"), (num(v / 100), "misplaced two places"), (num(F(a) * F(b) * F(c) * F(d) * 10**5), "multiplied by the divisor"), (num(v * 2), "doubled")],
            f"Numerator = {num(F(a) * F(b) * F(c))}; ÷ {d} = {num(v)}.", dict(expr=f"{a}*{b}*{c}/{d}"))
    for p, q, n in [(40, 25, 960), (15, 60, 2400)]:
        v = F(p * q * n, 10000)
        add("M11", "Percentage of a percentage", "number", f"{p}% of {q}% of {n} = ?", num(v),
            [(num(F((p + q) * n, 100)), "added the percentages"), (num(F(p * n, 100)), "used only " + str(p) + "%"), (num(F(q * n, 100)), "used only " + str(q) + "%"), (num(v * 10), "divided by 1000 instead of 10000"),
             (num(F(abs(p - q) * n, 100)), "used the difference of the rates")], f"{p}/100 × {q}/100 × {n} = {num(v)}.", dict(expr=f"{p}/100*{q}/100*{n}"))
    for whole, rep, nonrep in [(0, "36", ""), (1, "7", "2")]:
        if nonrep: v = whole + F(int(nonrep + rep) - int(nonrep), 90); txt = f"{whole}.{nonrep}{rep}{rep}{rep}…"
        else: v = F(int(rep), 99); txt = f"0.{rep * 3}…"
        add("M12", "Recurring decimal to fraction", "fraction", f"Express the recurring decimal {txt} as a fraction in its lowest terms.", fr(v),
            [(fr(F(int(rep), 100) if not nonrep else whole + F(int(nonrep + rep), 100)), "used 100 instead of 99 or 90"), (fr(F(int(rep), 9) if not nonrep else whole + F(int(nonrep + rep), 99)), "used the wrong 9s"),
             (fr(v + F(1, 9)), "added an extra ninth"), (fr(1 - v if v < 1 else v - 1), "took the complement"), (fr(F(int(rep), 999) if not nonrep else whole + F(int(rep), 9)), "ignored the non-repeating digit")],
            "Recurring part over 9s (one 9 per repeating digit, one 0 per non-repeating digit after the point).", dict(expr=f"{v.numerator}/{v.denominator}", whole=whole, rep=rep, nonrep=nonrep))
    for a, b in [(85, 75), (63, 37)]:
        v = a * a - b * b
        add("M13", "Difference of squares", "number", f"{a}^{{2}} − {b}^{{2}} = ?", num(v),
            [(num((a - b) ** 2), "squared the difference"), (num(a + b), "gave a + b"), (num(2 * (a - b) * (a + b)), "doubled"), (num(v - 100), "slipped a hundred"), (num((a - b) * (a + b) // 2), "halved")],
            f"(a − b)(a + b) = {a - b} × {a + b} = {v}.", dict(expr=f"{a}**2-{b}**2"))
    for a, b in [(67, 33), (58, 42)]:
        v = 4 * a * b
        add("M14", "Identity (a + b)² − (a − b)²", "number", f"({a} + {b})^{{2}} − ({a} − {b})^{{2}} = ?", num(v),
            [(num(2 * a * b), "used 2ab"), (num((a + b) ** 2), "dropped the second square"), (num(4 * (a + b)), "multiplied 4 by the sum"), (num(v - 4 * b), "slipped one term"), (num(2 * (a * a + b * b)), "used the sum identity")],
            f"(a + b)² − (a − b)² = 4ab = 4 × {a} × {b} = {v}.", dict(expr=f"({a}+{b})**2-({a}-{b})**2"))
    for L, ml in [("37.5", 250), ("22.5", 300)]:
        v = F(L) * 1000 / ml
        add("M15", "Filling bottles", "number", f"How many bottles of {ml} ml each can be filled from {L} litres of juice?", num(v),
            [(num(v / 10), "used 1 litre = 100 ml"), (num(v * 10), "used 1 litre = 10000 ml"), (num(F(L) * ml), "multiplied"), (num(v + 1), "counted one more"), (num(v * 2), "halved the bottle size")],
            f"{L} L = {num(F(L) * 1000)} ml; ÷ {ml} = {num(v)} bottles.", dict(expr=f"{L}*1000/{ml}"))
    for (a, b), (c, d), left in [((1, 3), (1, 4), 9000), ((2, 5), (1, 3), 12000)]:
        rem = (1 - F(a, b)) * (1 - F(c, d)); S = left / rem
        add("M16", "Fractions of what remains", "amount", f"A man spends {a}/{b} of his salary on rent and {c}/{d} of the remainder on food. He is left with {inr(left)}. What is his salary?", inr(S),
            [(inr(left / (1 - F(a, b) - F(c, d))), "took both fractions of the whole salary"), (inr(left / (1 - F(a, b))), "ignored the food"), (inr(left / (1 - F(c, d))), "ignored the rent"), (inr(S / 2), "halved"),
             (inr(left * (1 + F(a, b) + F(c, d))), "added the fractions to the remainder")], f"Left = (1 − {a}/{b})(1 − {c}/{d}) = {fr(rem)} of salary; salary = {left} ÷ {fr(rem)} = {inr(S)}.", dict(expr=f"{left}/((1-{a}/{b})*(1-{c}/{d}))"))
    for a, b, c, d, e in [(120, 48, 12, 2, 3), (95, 84, 15, 3, 2)]:
        v = a - F(b, c - d * e)
        add("M17", "Nested brackets", "number", f"{a} − [{b} ÷ {{{c} − ({d} × {e})}}] = ?", num(v),
            [(num(a - F(b, c) + d * e), "dropped the brackets"), (num(F(a - b, c - d * e)), "subtracted first"), (num(a - F(b, c - d - e)), "added inside instead of multiplying"), (num(a + F(b, c - d * e)), "added the bracket"), (num(v - 2), "slipped by 2")],
            f"({d} × {e}) = {d * e}; {c} − {d * e} = {c - d * e}; {b} ÷ {c - d * e} = {num(F(b, c - d * e))}; {a} − {num(F(b, c - d * e))} = {num(v)}.", dict(expr=f"{a}-{b}/({c}-{d}*{e})"))
    for base, mult, total in [(5, 25, 3125), (3, 27, 6561)]:
        x = next(x for x in range(20) if base ** x * mult == total)
        add("M18", "Missing exponent", "number", f"{base}^{{?}} × {mult} = {total}. Find ?.", num(x),
            [(num(x + 2), "added the exponent of " + str(mult)), (num(x + 1), "counted one power more"), (num(x - 1), "counted one power less"), (num(F(total, mult)), "gave the quotient, not the power"), (num(2 * x), "doubled")],
            f"{total} ÷ {mult} = {total // mult} = {base}^{{{x}}}.", dict(expr=f"{x}", base=base, mult=mult, total=total))
    for n in [9, 14]:
        v = F(n, n + 1)
        add("M19", "Telescoping sum", "fraction", f"1/(1 × 2) + 1/(2 × 3) + 1/(3 × 4) + … + 1/({n} × {n + 1}) = ?", fr(v),
            [(fr(F(1, n + 1)), "kept only the last term"), (fr(F(n - 1, n)), "stopped one term early"), (fr(F(n + 1, n + 2)), "went one term further"), (fr(F(1, 2)), "kept only the first term"), (fr(F(n, n + 2)), "used the wrong denominator")],
            f"1/(k(k + 1)) = 1/k − 1/(k + 1); the sum telescopes to 1 − 1/{n + 1} = {fr(v)}.", dict(expr=f"{n}/{n + 1}", n=n))
    for a, m in [(4567, 99), (3829, 999)]:
        v = a * m
        add("M20", "Multiply by 99 / 999", "number", f"Find the product {a} × {m}.", num(v),
            [(num(a * (m + 1)), "multiplied by " + str(m + 1)), (num(a * (m + 1) + a), "added instead of subtracting"), (num(v - 10), "slipped a ten"), (num(v + 1000), "slipped a thousand"), (num(a * (m - 1)), "used " + str(m - 1))],
            f"{a} × {m} = {a} × {m + 1} − {a} = {a * (m + 1)} − {a} = {v}.", dict(expr=f"{a}*{m}"))
    # ---------------- difficult ----------------
    for a, b, c, d in [(42, 38, 116, 25), (56, 53, 117, 16)]:
        v = isqrt(a + isqrt(b + isqrt(c + isqrt(d))))
        add("D1", "Nested square roots", "number", f"√({a} + √({b} + √({c} + √{d}))) = ?", num(v),
            [(num(isqrt(a + b) if isqrt(a + b) ** 2 == a + b else v + 1), "added the outer numbers first"), (num(v * v), "forgot the last root"), (num(v - 1), "slipped by 1"), (num(isqrt(c + isqrt(d))), "stopped at the inner root"),
             (num(isqrt(b + isqrt(c + isqrt(d)))), "stopped one root early")], "Work from the inside: " + f"√{d} = {isqrt(d)}, √{c + isqrt(d)} = {isqrt(c + isqrt(d))}, √{b + isqrt(c + isqrt(d))} = {isqrt(b + isqrt(c + isqrt(d)))}, √{a + isqrt(b + isqrt(c + isqrt(d)))} = {v}.",
            dict(expr=f"isqrt({a}+isqrt({b}+isqrt({c}+isqrt({d}))))"))
    for x, y in [(47, 23), (39, 26)]:
        v = x + y
        add("D2", "Sum-of-cubes identity", "number", f"({x}^{{3}} + {y}^{{3}}) ÷ ({x}^{{2}} − {x} × {y} + {y}^{{2}}) = ?", num(v),
            [(num(x - y), "used the difference identity"), (num(x * y), "multiplied"), (num(v * v), "squared"), (num(x + y + 1), "slipped by 1"), (num(2 * (x + y)), "doubled")],
            f"a³ + b³ = (a + b)(a² − ab + b²), so the quotient is a + b = {v}.", dict(expr=f"({x}**3+{y}**3)/({x}**2-{x}*{y}+{y}**2)"))
    for n, plus in [(50, False), (20, True)]:
        v = F(n + 1, 2) if plus else F(1, n)
        sg = "+" if plus else "−"
        add("D3", "Telescoping product", "fraction", f"(1 {sg} 1/2)(1 {sg} 1/3)(1 {sg} 1/4) … (1 {sg} 1/{n}) = ?", fr(v),
            [(fr(F(1, n - 1) if not plus else F(n, 2)), "stopped one factor early"), (fr(F(1, n + 1) if not plus else F(n + 2, 2)), "went one factor further"), (fr(F(n - 1, n) if not plus else F(n + 1, n)), "kept only the last factor"),
             (fr(F(1, 2)), "kept only the first factor"), (fr(F(2, n) if not plus else n + 1), "lost the factor 2")], f"Each factor is k {'+' if plus else '−'} 1 over k; everything cancels except {'(n + 1)/2' if plus else '1/n'} = {fr(v)}.", dict(expr=f"{v.numerator}/{v.denominator}", n=n, plus=plus))
    for (a, b), (c, d), add_, (e, f) in [((3, 5), (2, 3), 120, (1, 2)), ((4, 5), (3, 4), 210, (3, 5))]:
        cap = add_ / (F(e, f) - F(a, b) * (1 - F(c, d)))
        add("D4", "Tank in fractions", "litres", f"A tank is {a}/{b} full. {c}/{d} of the water in it is used, and then {add_} litres are added; the tank is now {e}/{f} full. What is the capacity of the tank?", unit(cap, "litres"),
            [(unit(add_ / (F(e, f) - F(a, b) + F(c, d)), "litres"), "subtracted the fraction of the tank, not of the water"), (unit(add_ / F(e, f), "litres"), "ignored the water left"), (unit(add_ / (F(a, b) - F(e, f)) if F(a, b) != F(e, f) else 1, "litres"), "compared the two fullness levels"),
             (unit(cap / 2, "litres"), "halved"), (unit(cap + add_, "litres"), "added the litres again"), (unit(cap * 2, "litres"), "doubled"), (unit(cap - add_, "litres"), "subtracted the litres")], f"Water left = {a}/{b} × {fr(1 - F(c, d))} = {fr(F(a, b) * (1 - F(c, d)))} of the tank; {add_} L fills {fr(F(e, f) - F(a, b) * (1 - F(c, d)))} of it → capacity {num(cap)} L.",
            dict(expr=f"{add_}/({e}/{f}-{a}/{b}*(1-{c}/{d}))"))
    for a in [999, 888]:
        b = a - 1 if a == 888 else a
        v = a * b + a
        add("D5", "Factor out the common term", "number", f"{a} × {b} + {a} = ?", num(v),
            [(num(a * b), "left out the last term"), (num(a * (b + 2)), "added 2 in the bracket"), (num(a * b + a * 10), "added a ten-times term"), (num(v - a), "subtracted instead"), (num(v + 1), "slipped by 1")],
            f"{a} × {b} + {a} = {a} × ({b} + 1) = {a} × {b + 1} = {v}.", dict(expr=f"{a}*{b}+{a}"))

SOLVE = {t: (lambda p: E(p["expr"])) for t in ["E1", "E2", "E3", "E4", "E5", "M1", "M2", "M3", "M5", "M6", "M8", "M9", "M10", "M11", "M13", "M14", "M15", "M17", "M20", "D1", "D2", "D5"]}
SOLVE.update({
    "M4": lambda p: next(x for x in range(1, 50) if x ** 3 == p["a"]) * next(x for x in range(1, 50) if x ** 3 == p["b"]),
    "M7": lambda p: fr(E(p["expr"])),
    "M12": lambda p: fr(F(p["whole"]) + (F(int(p["nonrep"] + p["rep"]) - int(p["nonrep"] or 0), (10 ** len(p["rep"]) - 1) * 10 ** len(p["nonrep"])))),
    "M16": lambda p: inr(E(p["expr"])),
    "M18": lambda p: next(x for x in range(20) if p["base"] ** x * p["mult"] == p["total"]),
    "M19": lambda p: fr(sum(F(1, k * (k + 1)) for k in range(1, p["n"] + 1))),
    "D3": lambda p: fr(__import__("math").prod([(1 + F(1, k)) if p["plus"] else (1 - F(1, k)) for k in range(2, p["n"] + 1)])),
    "D4": lambda p: unit(E(p["expr"]), "litres"),
})
