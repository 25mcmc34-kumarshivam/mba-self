from qengine import *
NAME, SHORT = "Ratio & Proportion", "ratio"
PATTERN = ("PYQ Q4 and Q13 (2 marks): money divided in a three-term ratio and then re-divided, and a pass : fail ratio that changes when some "
           "candidates move; options are amounts and ratios. Medium questions use ratio combining, proportionals, income/expenditure, "
           "coins, componendo–dividendo and changes to both terms.")
def bf(cond, lo=1, hi=5000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    for r, T in [((3, 5, 7), 9000), ((2, 3, 4), 6300)]:
        k = T // sum(r); L = max(r) * k
        add("E1", "Divide in a ratio", "amount", f"{inr(T)} is divided among three people in the ratio {' : '.join(map(str, r))}. What is the largest share?", inr(L),
            [(inr(min(r) * k), "gave the smallest share"), (inr(sorted(r)[1] * k), "gave the middle share"), (inr(T // 3), "split equally"), (inr(k), "gave one part"), (inr(T * max(r) // (sum(r) - max(r))), "divided by the other parts only")],
            f"One part = {T}/{sum(r)} = {k}; largest = {max(r)} × {k} = {inr(L)}.", dict(r=list(r), T=T))
    for a, b, c, d in [(2, 3, 5, 7), (4, 9, 3, 8)]:
        add("E2", "Compound ratio", "ratio", f"What is the compound ratio of {a} : {b} and {c} : {d}?", rat(a * c, b * d),
            [(rat(a + c, b + d), "added the terms"), (rat(a * d, b * c), "cross-multiplied"), (rat(b * d, a * c), "inverted"), (rat(a * c, b + d), "mixed the operations"), (rat(a * a, b * b), "squared the first ratio")],
            f"Multiply: ({a} × {c}) : ({b} × {d}) = {rat(a * c, b * d)}.", dict(a=a, b=b, c=c, d=d))
    for a, b, c in [(6, 9, 14), (8, 12, 18)]:
        add("E3", "Fourth proportional", "number", f"What is the fourth proportional to {a}, {b} and {c}?", num(F(b * c, a)),
            [(num(F(a * c, b)), "swapped the first two"), (num(F(a * b, c)), "used the third as divisor"), (num(c + (b - a)), "added the difference"), (num(b * c), "forgot to divide"), (num(F(b * c, a) + a), "added the first term"), (num(a + b + c), "added the three numbers"), (num(2 * c), "doubled the third number")],
            f"a : b = c : x → x = bc/a = {b} × {c}/{a} = {num(F(b * c, a))}.", dict(a=a, b=b, c=c))
    for a, b in [(9, 25), (16, 36)]:
        add("E4", "Mean proportional", "number", f"What is the mean proportional between {a} and {b}?", num(isqrt(a * b)),
            [(num(F(a + b, 2)), "took the average"), (num(a * b), "forgot the square root"), (num(b - a), "took the difference"), (num(isqrt(a) + isqrt(b)), "added the roots"), (num(F(b * b, a)), "gave the third proportional")],
            f"x² = {a} × {b} = {a * b} → x = {isqrt(a * b)}.", dict(a=a, b=b))
    for a, b in [(4, 10), (9, 12)]:
        add("E5", "Third proportional", "number", f"What is the third proportional to {a} and {b}?", num(F(b * b, a)),
            [(num(isqrt(a * b) if isqrt(a * b) ** 2 == a * b else F(a + b, 2)), "gave the mean proportional"), (num(F(a * a, b)), "squared the first"), (num(2 * b - a), "continued the difference"), (num(b * b), "forgot to divide"),
             (num(a * b), "multiplied"), (num(a + b), "added the two numbers"), (num(2 * b), "doubled the second number")], f"a : b = b : x → x = b²/a = {b * b}/{a} = {num(F(b * b, a))}.", dict(a=a, b=b))
    # ---------------- medium ----------------
    for T, r, frac, r2 in [(14400, (3, 4, 5), (1, 4), (5, 4)), (21000, (2, 5, 7), (1, 5), (3, 1))]:
        k = T // sum(r); C = r[2] * k; rest = C - C * frac[0] // frac[1]; child = rest * r2[0] // sum(r2)
        add("M1", "Share, give away, re-divide", "amount", f"{inr(T)} is shared by three brothers in the ratio {' : '.join(map(str, r))}. The youngest (who gets the largest share) gives {frac[0]}/{frac[1]} of his share to charity and divides the rest between his two children in the ratio {r2[0]} : {r2[1]}. How much does the first child get?",
            inr(child), [(inr(C * r2[0] // sum(r2)), "skipped the charity"), (inr(rest * r2[1] // sum(r2)), "gave the second child's amount"), (inr(rest), "gave the amount left"), (inr(C), "gave the youngest's share"),
                         (inr((C - C // frac[1]) * r2[0] // (sum(r2) + 1)), "added a part")], f"Youngest = {r[2]}/{sum(r)} × {T} = {C}; after charity {rest}; first child = {r2[0]}/{sum(r2)} × {rest} = {inr(child)}.", dict(T=T, r=list(r), frac=list(frac), r2=list(r2)))
    for b, g, N, mv in [(7, 5, 96, 6), (5, 3, 120, 10)]:
        k = N // (b + g); B, G = b * k - mv, g * k + mv
        add("M2", "Ratio after some move", "ratio", f"In a class of {N} the ratio of boys to girls is {b} : {g}. If {mv} boys leave and {mv} girls join, what is the new ratio of boys to girls?", rat(B, G),
            [(rat(b * k - mv, g * k), "only removed the boys"), (rat(b * k, g * k + mv), "only added the girls"), (rat(b - 1, g + 1) if rat(b - 1, g + 1) != rat(B, G) else rat(b + 1, g - 1), "moved one ratio part"), (rat(G, B), "inverted"),
             (rat(b * k + mv, g * k - mv), "moved the other way")], f"Boys {b * k}, girls {g * k}; after the move {B} : {G} = {rat(B, G)}.", dict(b=b, g=g, N=N, mv=mv))
    for a, b, c, d in [(2, 3, 4, 5), (5, 6, 9, 10)]:
        add("M3", "Combine a : b and b : c", "ratio", f"If A : B = {a} : {b} and B : C = {c} : {d}, what is A : C?", rat(a * c, b * d),
            [(rat(a, d), "joined the outer terms directly"), (rat(a * d, b * c), "cross-multiplied"), (rat(b * d, a * c), "inverted"), (rat(a + c, b + d), "added the terms"), (rat(a * b, c * d), "multiplied the wrong pair")],
            f"Make B equal: A : B = {a * c} : {b * c}, B : C = {b * c} : {b * d} → A : C = {rat(a * c, b * d)}.", dict(a=a, b=b, c=c, d=d))
    for a, b, c, d in [(3, 4, 6, 7), (2, 5, 3, 4)]:
        add("M4", "Three-term ratio", "ratio", f"If P : Q = {a} : {b} and Q : R = {c} : {d}, what is P : Q : R?", rat(a * c, b * c, b * d),
            [(rat(a, b, d), "wrote the terms side by side"), (rat(a, b * c, d), "matched Q wrongly"), (rat(a * d, b * d, b * c), "scaled the wrong ratio"), (rat(b * d, b * c, a * c), "reversed"), (rat(a + c, b + c, b + d), "added")],
            f"Q must match: P : Q : R = {a * c} : {b * c} : {b * d} = {rat(a * c, b * c, b * d)}.", dict(a=a, b=b, c=c, d=d))
    for nums in [(15, 28, 20, 38), (23, 30, 57, 78)]:
        x = bf(lambda x: (nums[0] - x) * (nums[3] - x) == (nums[1] - x) * (nums[2] - x), 0, 20)
        add("M5", "Subtract to make proportional", "number", f"What number must be subtracted from each of {', '.join(map(str, nums))} so that the remainders are in proportion?", num(x),
            [(num(x + 1), "slipped by 1"), (num(x - 1), "slipped by 1"), (num(2 * x), "doubled"), (num(nums[1] - nums[0] - x if nums[1] - nums[0] - x != x else x + 3), "used the first difference"), (num(x + 4), "slipped by 4")],
            f"({nums[0]} − x)({nums[3]} − x) = ({nums[1]} − x)({nums[2]} − x) → x = {x}.", dict(nums=list(nums)))
    for r, val, ask in [((5, 6, 8), 210, 1), ((2, 3, 4), 180, 2)]:
        unitv = [F(1), F(1, 2), F(1, 4)]; k = F(val) / sum(F(a) * u for a, u in zip(r, unitv)); n = r[ask] * k
        names = ["one-rupee coins", "50-paise coins", "25-paise coins"]
        add("M6", "Coins in a ratio", "number", f"A bag has one-rupee, 50-paise and 25-paise coins in the ratio {' : '.join(map(str, r))}, worth Rs {val} in all. How many {names[ask]} are there?", num(n),
            [(num(F(val * r[ask], sum(r))), "divided the value by the number ratio"), (num(r[(ask + 1) % 3] * k), "counted another coin"), (num(k), "gave one part"), (num(n / 2), "used the value of the coins"),
             (num(n * 2), "doubled"), (num(r[0] * k), "counted the one-rupee coins"), (num(r[1] * k), "counted the 50-paise coins"), (num(val * 4), "converted the whole value to 25-paise coins")], f"Value of one 'part' set = {r[0]} × 1 + {r[1]} × 0.5 + {r[2]} × 0.25 = {num(sum(F(a) * u for a, u in zip(r, unitv)))}; parts = {val}/{num(sum(F(a) * u for a, u in zip(r, unitv)))} = {num(k)}; {names[ask]} = {num(n)}.",
            dict(r=list(r), val=val, ask=ask))
    for ri, re_, S in [((3, 2), (5, 3), 2000), ((4, 3), (3, 2), 6000)]:
        x = bf(lambda x: (ri[0] * x - S) * re_[1] == (ri[1] * x - S) * re_[0], 1, 100000); I1 = ri[0] * x
        add("M7", "Incomes and expenditures", "amount", f"The incomes of X and Y are in the ratio {ri[0]} : {ri[1]} and their expenditures in the ratio {re_[0]} : {re_[1]}. Each saves {inr(S)}. What is X's income?", inr(I1),
            [(inr(ri[1] * x), "gave Y's income"), (inr(I1 - S), "gave X's expenditure"), (inr(S * ri[0]), "multiplied the saving by the ratio term"), (inr(I1 + S), "added the saving"), (inr(x), "gave one part"), (inr(ri[0] * x * 2), "doubled"), (inr(S * (ri[0] + ri[1])), "multiplied the saving by the sum of the terms")],
            f"({ri[0]}x − {S}) : ({ri[1]}x − {S}) = {re_[0]} : {re_[1]} → x = {x}; X = {inr(I1)}.", dict(ri=list(ri), re_=list(re_), S=S))
    for r, inc, nr in [((3, 5), 2000, (7, 11)), ((4, 7), 6000, (5, 8))]:
        x = bf(lambda x: (r[0] * x + inc) * nr[1] == (r[1] * x + inc) * nr[0], 1, 100000)
        add("M8", "Both raised by the same amount", "amount", f"The salaries of A and B are in the ratio {r[0]} : {r[1]}. If each gets a raise of {inr(inc)}, the ratio becomes {nr[0]} : {nr[1]}. What is B's present salary?", inr(r[1] * x),
            [(inr(r[0] * x), "gave A's salary"), (inr(r[1] * x + inc), "gave B's new salary"), (inr(inc * r[1]), "multiplied the raise by the term"), (inr(x), "gave one part"), (inr(r[1] * x - inc), "subtracted the raise")],
            f"({r[0]}x + {inc}) : ({r[1]}x + {inc}) = {nr[0]} : {nr[1]} → x = {x}; B = {inr(r[1] * x)}.", dict(r=list(r), inc=inc, nr=list(nr)))
    for rs in [((2, 3), (4, 5), (6, 7)), ((3, 4), (5, 6), (7, 8))]:
        n = rs[0][0] * rs[1][0] * rs[2][0]; d = rs[0][1] * rs[1][1] * rs[2][1]
        add("M9", "Chain of ratios", "ratio", f"If A : B = {rs[0][0]} : {rs[0][1]}, B : C = {rs[1][0]} : {rs[1][1]} and C : D = {rs[2][0]} : {rs[2][1]}, what is A : D?", rat(n, d),
            [(rat(rs[0][0], rs[2][1]), "joined the outer terms"), (rat(rs[0][0] + rs[1][0] + rs[2][0], rs[0][1] + rs[1][1] + rs[2][1]), "added the terms"), (rat(d, n), "inverted"), (rat(rs[0][0] * rs[2][0], rs[0][1] * rs[2][1]), "skipped B : C"),
             (rat(n, d + 1), "slipped a term")], f"A : D = ({rs[0][0]} × {rs[1][0]} × {rs[2][0]}) : ({rs[0][1]} × {rs[1][1]} × {rs[2][1]}) = {rat(n, d)}.", dict(rs=[list(x) for x in rs]))
    for m1, d1, v, m2, d2, unit_ in [(15, 6, 9000, 20, 5, "earn Rs"), (12, 8, 960, 9, 10, "make")]:
        v2 = F(v * m2 * d2, m1 * d1)
        txt = (f"15 workers earn {inr(v)} in 6 days. At the same daily rate, how much will 20 workers earn in 5 days?" if unit_ == "earn Rs" else
               f"12 machines working 8 hours make {v} parts. How many parts will 9 such machines make in 10 hours?")
        add("M10", "Direct proportion with two factors", "number" if unit_ == "make" else "amount", txt, num(v2) if unit_ == "make" else inr(v2),
            [(f(F(v * m2, m1)) if False else (num if unit_ == "make" else inr)(F(v * m2, m1)), "ignored the change in time"), ((num if unit_ == "make" else inr)(F(v * d2, d1)), "ignored the change in workers"),
             ((num if unit_ == "make" else inr)(F(v * m1 * d1, m2 * d2)), "used inverse proportion"), ((num if unit_ == "make" else inr)(v2 + v2 / 10), "added 10%"), ((num if unit_ == "make" else inr)(v), "kept the same output")],
            f"Output ∝ workers × time: {v} × ({m2} × {d2})/({m1} × {d1}) = {num(v2)}.", dict(m1=m1, d1=d1, v=v, m2=m2, d2=d2))
    for fs, T, ask in [(((1, 2), (1, 3), (1, 4)), 1170, 0), (((1, 3), (1, 4), (1, 6)), 1080, 2)]:
        w = [F(*f) for f in fs]; part = T * w[ask] / sum(w)
        add("M11", "Ratio of fractions", "number", f"Divide {T} in the ratio {' : '.join(f'{a}/{b}' for a, b in fs)}. What is the {['first', 'second', 'third'][ask]} part?", num(part),
            [(num(F(T * fs[ask][1], sum(b for _, b in fs))), "used the denominators as the ratio"), (num(T * w[ask]), "took the fraction of the whole"), (num(T // 3), "split equally"), (num(T * w[(ask + 1) % 3] / sum(w)), "gave another part"),
             (num(part * 2), "doubled"), (num(T - part), "gave the other two parts together"), (num(T * w[(ask + 2) % 3] / sum(w)), "gave the remaining part")], f"Ratio = {rat(*w)}; {['first', 'second', 'third'][ask]} part = {num(part)}.", dict(fs=[list(f) for f in fs], T=T, ask=ask))
    for r, i, j, D in [((3, 5, 7), 2, 0, 1600), ((2, 5, 9), 2, 1, 1200)]:
        k = D // (r[i] - r[j]); T = k * sum(r)
        add("M12", "Total from a difference", "amount", f"A sum is shared by A, B and C in the ratio {' : '.join(map(str, r))}. C gets {inr(D)} more than {'AB'[j]}. What is the total sum?", inr(T),
            [(inr(k * r[i]), "gave C's share"), (inr(D * sum(r) // r[i]), "divided by C's term"), (inr(D * 3), "tripled the gap"), (inr(T - D), "subtracted the gap"), (inr(k * (sum(r) - r[j])), "left out " + "AB"[j])],
            f"Gap = {r[i] - r[j]} parts = {D} → part = {k}; total = {sum(r)} parts = {inr(T)}.", dict(r=list(r), i=i, j=j, D=D))
    for r, k, nr, sgn in [((5, 7), 9, (7, 10), -1), ((3, 4), 6, (4, 5), 1)]:
        x = bf(lambda x: (r[0] * x + sgn * k) * nr[1] == (r[1] * x + sgn * k) * nr[0], 1, 1000)
        add("M13", "Ratio after adding/subtracting", "number", f"Two numbers are in the ratio {r[0]} : {r[1]}. If {k} is {'subtracted from' if sgn < 0 else 'added to'} each, the ratio becomes {nr[0]} : {nr[1]}. What is the larger number?", num(r[1] * x),
            [(num(r[0] * x), "gave the smaller"), (num(r[1] * x + sgn * k), "gave the changed number"), (num(x), "gave one part"), (num(r[1] * k), "multiplied the change by the term"), (num(r[1] * x * 2), "doubled")],
            f"({r[0]}x {'−' if sgn < 0 else '+'} {k}) : ({r[1]}x {'−' if sgn < 0 else '+'} {k}) = {nr[0]} : {nr[1]} → x = {x}; larger = {r[1] * x}.", dict(r=list(r), k=k, nr=list(nr), sgn=sgn))
    for a, b, p in [(5, 7, 2), (2, 3, 3)]:
        add("M14", "Duplicate / triplicate ratio", "ratio", f"What is the {'duplicate' if p == 2 else 'triplicate'} ratio of {a} : {b}?", rat(a ** p, b ** p),
            [(rat(2 * a, 2 * b) if False else f"{2 * a} : {2 * b}", "doubled the terms"), (rat(a ** (5 - p), b ** (5 - p)), "used the other power"), (rat(b ** p, a ** p), "inverted"), (f"{a * p} : {b * p}", "multiplied by the power"),
             (rat(a ** p, b), "raised only the first term")], f"{'Duplicate' if p == 2 else 'Triplicate'} ratio = {a}^{{{p}}} : {b}^{{{p}}} = {rat(a ** p, b ** p)}.", dict(a=a, b=b, p=p))
    for r, T, nr in [((4, 1), 25, (2, 1)), ((3, 2), 40, (2, 3))]:
        m, w = T * r[0] // sum(r), T * r[1] // sum(r); need = F(m * nr[1], nr[0]) - w
        add("M15", "Add water to change a ratio", "litres", f"A {T}-litre mixture has milk and water in the ratio {r[0]} : {r[1]}. How much water must be added to make the ratio {nr[0]} : {nr[1]}?", unit(need, "litres"),
            [(unit(F(m * nr[1], nr[0]), "litres"), "gave the total water needed"), (unit(need + w, "litres"), "added the old water again"), (unit(F(T * nr[1], sum(nr)) - w, "litres"), "used the old total"), (unit(need / 2, "litres"), "halved"),
             (unit(need * 2, "litres"), "doubled"), (unit(m - w, "litres"), "gave milk minus water"), (unit(m, "litres"), "gave the milk"), (unit(T * nr[1] // nr[0], "litres"), "applied the new ratio to the whole mixture")], f"Milk {m} L, water {w} L. Water needed = {m} × {nr[1]}/{nr[0]} = {num(F(m * nr[1], nr[0]))} L; add {num(need)} L.", dict(r=list(r), T=T, nr=list(nr)))
    for r, S, ask in [((3, 4), 400, "product"), ((5, 12), 676, "difference")]:
        k = isqrt(S // (r[0] ** 2 + r[1] ** 2)); a, b = r[0] * k, r[1] * k; v = a * b if ask == "product" else b - a
        add("M16", "Ratio with sum of squares", "number", f"Two numbers are in the ratio {r[0]} : {r[1]} and the sum of their squares is {S}. What is their {ask}?", num(v),
            [(num(r[0] * r[1] * k), "multiplied by k once"), (num(a + b), "gave the sum"), (num(b - a if ask == "product" else a * b), "gave the other quantity"), (num(v * 2), "doubled"), (num(r[0] * r[1] if ask == "product" else r[1] - r[0]), "used the ratio terms")],
            f"({r[0]}k)² + ({r[1]}k)² = {r[0] ** 2 + r[1] ** 2}k² = {S} → k = {k}; numbers {a}, {b}; {ask} = {v}.", dict(r=list(r), S=S, ask=ask))
    for d, coef in [((3, 4, 5), (1, 1, 1)), ((2, 3, 4), (2, 3, 0))]:
        v = F(sum(c * x for c, x in zip(coef, d)), d[2])
        expr = "(a + b + c) ÷ c" if coef == (1, 1, 1) else "(2a + 3b) ÷ c"
        add("M17", "Equal fractions", "fraction", f"If a/{d[0]} = b/{d[1]} = c/{d[2]}, what is the value of {expr}?", fr(v),
            [(fr(F(sum(d), d[0])), "divided by a"), (fr(1 / v), "inverted"), (fr(F(sum(d), sum(d)) if coef == (1, 1, 1) else F(d[0] + d[1], d[2])), "dropped the coefficients"), (fr(v + 1), "added 1"), (fr(F(d[0] * d[1], d[2])), "multiplied the terms")],
            f"Let a = {d[0]}k, b = {d[1]}k, c = {d[2]}k; value = {fr(v)}.", dict(d=list(d), coef=list(coef)))
    for r, pb, pg in [((3, 2), 20, 25), ((3, 1), 40, 20)]:
        tot = sum(r); v = 100 - F(r[0] * pb + r[1] * pg, tot)
        add("M18", "Weighted percentage from a ratio", "percentage", f"Boys and girls in a school are in the ratio {r[0]} : {r[1]}. {pb}% of the boys and {pg}% of the girls hold scholarships. What percentage of the students do not hold scholarships?", pct(v),
            [(pct(100 - F(pb + pg, 2)), "averaged the percentages"), (pct(F(r[0] * pb + r[1] * pg, tot)), "gave the scholarship holders"), (pct(100 - pb - pg), "subtracted both percentages"), (pct(100 - F(r[1] * pb + r[0] * pg, tot)), "swapped the weights"),
             (pct(v - 5), "slipped by 5")], f"Per {tot} students: holders = {r[0]} × {pb}% + {r[1]} × {pg}% = {num(F(r[0] * pb + r[1] * pg, 100))}; non-holders = {pct(v)}.", dict(r=list(r), pb=pb, pg=pg))
    for r, extra in [((3, 4), 30), ((5, 6), 12)]:
        tA = r[1] * extra // (r[1] - r[0])
        add("M19", "Inverse ratio of times", "min", f"The speeds of A and B are in the ratio {r[0]} : {r[1]}. A takes {extra} minutes more than B to cover the same distance. How long does A take?", unit(tA, "minutes"),
            [(unit(tA - extra, "minutes"), "gave B's time"), (unit(r[0] * extra, "minutes"), "used A's speed term"), (unit(extra * (r[0] + r[1]), "minutes"), "added the terms"), (unit(tA + extra, "minutes"), "added the gap again"), (unit(tA * 2, "minutes"), "doubled")],
            f"Time ratio = {r[1]} : {r[0]} (inverse); the gap of 1 part = {extra} min; A = {r[1]} × {extra} = {tA} min.", dict(r=list(r), extra=extra))
    for p, q in [(7, 3), (9, 5)]:
        add("M20", "Componendo–dividendo", "ratio", f"If (a + b) : (a − b) = {p} : {q}, what is a : b?", rat(p + q, p - q),
            [(rat(p - q, p + q), "inverted"), (f"{p} : {q}", "kept the given ratio"), (rat(p + q, q), "divided by b's term"), (rat(p, p - q), "used only one side"), (rat(p + q, 2 * (p - q)), "halved the second term")],
            f"a/b = (p + q)/(p − q) = {p + q}/{p - q} = {rat(p + q, p - q)}.", dict(p=p, q=q))
    # ---------------- difficult ----------------
    for co, T, ask in [((4, 5, 6), 7400, 0), ((2, 3, 4), 6500, 2)]:
        w = [F(1, c) for c in co]; v = T * w[ask] / sum(w)
        add("D1", "4A = 5B = 6C", "amount", f"{inr(T)} is divided among A, B and C so that {co[0]} × A's share = {co[1]} × B's share = {co[2]} × C's share. What is {'ABC'[ask]}'s share?", inr(v),
            [(inr(F(T * co[ask], sum(co))), "used the multipliers as the ratio"), (inr(F(T, 3)), "split equally"), (inr(T * w[(ask + 1) % 3] / sum(w)), "gave another share"), (inr(T * w[2 - ask] / sum(w)), "reversed the order"), (inr(v * 2), "doubled"), (inr(T * w[1] / sum(w)), "gave B's share"), (inr(T - v), "gave the other two together"), (inr(v * 3), "tripled")],
            f"Shares ∝ 1/{co[0]} : 1/{co[1]} : 1/{co[2]} = {rat(*w)}; {'ABC'[ask]} = {inr(v)}.", dict(co=list(co), T=T, ask=ask))
    for r, mv, fr_, nr in [((4, 5), 10, 2, (6, 5)), ((7, 9), 8, 1, (5, 7))]:
        x = bf(lambda x: ((r[0] * x + mv) * nr[1] == (r[1] * x - mv) * nr[0]) if fr_ == 2 else ((r[0] * x - mv) * nr[1] == (r[1] * x + mv) * nr[0]), 1, 1000); T = sum(r) * x
        add("D2", "Transfer between two groups", "number", f"Two sections have students in the ratio {r[0]} : {r[1]}. If {mv} students move from the {'second' if fr_ == 2 else 'first'} section to the {'first' if fr_ == 2 else 'second'}, the ratio becomes {nr[0]} : {nr[1]}. How many students are there in all?", num(T),
            [(num(r[0] * x), "gave the first section"), (num(r[1] * x), "gave the second section"), (num(T + mv), "added the movers"), (num(x), "gave one part"), (num(T - 2 * mv), "subtracted the movers twice")],
            f"Solve ({r[0]}x {'+' if fr_ == 2 else '−'} {mv}) : ({r[1]}x {'−' if fr_ == 2 else '+'} {mv}) = {nr[0]} : {nr[1]} → x = {x}; total = {T}.", dict(r=list(r), mv=mv, fr_=fr_, nr=list(nr)))
    for c1, c2, r, val, ch in [((25, 50), None, (3, 2), 70, 20), ((100, 50), None, (5, 4), 210, -20)]:
        k = F(val * 100) / (r[0] * c1[0] + r[1] * c1[1]); n1, n2 = r[0] * k, r[1] * k
        new = (n1, n2 + ch) if ch > 0 else (n1 + ch, n2)
        lab = ["25-paise", "50-paise"] if c1[0] == 25 else ["one-rupee", "50-paise"]
        add("D3", "Coins, then a change", "ratio", f"A purse has {lab[0]} and {lab[1]} coins in the ratio {r[0]} : {r[1]}, worth Rs {val} in all. If {abs(ch)} {lab[1] if ch > 0 else lab[0]} coins are {'added' if ch > 0 else 'taken out'}, what is the new ratio of {lab[0]} to {lab[1]} coins?", rat(*new),
            [(rat(*r), "kept the old ratio"), (rat(r[0], r[1] + 1) if ch > 0 else rat(r[0] - 1, r[1]), "changed one ratio part"), (rat(new[1], new[0]), "inverted"), (rat(n1 * c1[0], (n2 + ch) * c1[1]) if ch > 0 else rat((n1 + ch) * c1[0], n2 * c1[1]), "compared values, not counts"),
             (rat(n1 + abs(ch), n2) if ch > 0 else rat(n1, n2 - ch), "changed the wrong coin")], f"One set of {r[0]} + {r[1]} coins is worth {num(F(r[0] * c1[0] + r[1] * c1[1], 100))}; sets = {num(k)}; coins {num(n1)} and {num(n2)}; after the change {rat(*new)}.",
            dict(c1=list(c1), r=list(r), val=val, ch=ch))
    for r, T, g1, g2 in [((2, 3, 5), 20000, ((1, 3), 1, 0), ((1, 5), 2, 1)), ((1, 2, 3), 36000, ((1, 6), 2, 0), ((1, 4), 1, 2))]:
        k = T // sum(r); s = [x * k for x in r]
        (f1, frm1, to1), (f2, frm2, to2) = g1, g2
        amt = s[frm1] * f1[0] // f1[1]; s[frm1] -= amt; s[to1] += amt
        amt = s[frm2] * f2[0] // f2[1]; s[frm2] -= amt; s[to2] += amt
        add("D4", "Two hand-overs", "ratio", f"{inr(T)} is shared by A, B and C in the ratio {' : '.join(map(str, r))}. Then {'ABC'[frm1]} gives {f1[0]}/{f1[1]} of his share to {'ABC'[to1]}, and after that {'ABC'[frm2]} gives {f2[0]}/{f2[1]} of what he now has to {'ABC'[to2]}. What is the final ratio A : B : C?", rat(*s),
            [(rat(*r), "ignored the hand-overs"), (rat(*[x for x in s][::-1]), "reversed the order"), (rat(*(lambda t: t)([s[0], s[1] + 1000, s[2] - 1000])), "applied the second gift to the original share"), (rat(s[0] + 500, s[1], s[2] - 500), "used the wrong fraction"),
             (rat(s[0], s[2], s[1]), "swapped B and C")], f"Shares {', '.join(str(x * k) for x in r)}; after both hand-overs {', '.join(map(str, s))} → {rat(*s)}.", dict(r=list(r), T=T, g1=[list(g1[0]), g1[1], g1[2]], g2=[list(g2[0]), g2[1], g2[2]]))
    for r, how in [((3, 5), "each is increased by 10%"), ((4, 7), "each is doubled")]:
        add("D5", "Equal scaling (hidden trap)", "ratio", f"Two numbers are in the ratio {r[0]} : {r[1]}. If {how}, what is the new ratio?", rat(*r),
            [(rat(r[0] + 1, r[1] + 1), "added 1 to each term"), (rat(r[0] * 11 + 10, r[1] * 11 + 10) if "10%" in how else rat(r[0] + 2, r[1] + 2), "added instead of scaling"), (rat(r[1], r[0]), "inverted"),
             (rat(r[0] * 2, r[1]) if "doubled" in how else rat(r[0] * 11, r[1] * 10), "scaled one term only"), (rat(r[0] + 10, r[1] + 10), "added 10 to each term")],
            "Multiplying both terms by the same number leaves a ratio unchanged.", dict(r=list(r), how=how))

SOLVE = {
    "E1": lambda p: inr(max(next((a, b, c) for k in range(1, 5000) for a, b, c in [tuple(x * k for x in p["r"])] if a + b + c == p["T"]))),
    "E2": lambda p: (p["a"] * p["c"], p["b"] * p["d"]),
    "E3": lambda p: F(p["b"] * p["c"], p["a"]),
    "E4": lambda p: bf(lambda x: x * x == p["a"] * p["b"], 1, 1000),
    "E5": lambda p: F(p["b"] ** 2, p["a"]),
    "M1": lambda p: inr(F(p["T"]) * p["r"][2] / sum(p["r"]) * (1 - F(*p["frac"])) * p["r2"][0] / sum(p["r2"])),
    "M2": lambda p: (p["N"] * p["b"] // (p["b"] + p["g"]) - p["mv"], p["N"] * p["g"] // (p["b"] + p["g"]) + p["mv"]),
    "M3": lambda p: (F(p["a"], p["b"]) * F(p["c"], p["d"]), 1),
    "M4": lambda p: (F(p["a"], p["b"]) * p["c"], p["c"], p["d"]),
    "M5": lambda p: bf(lambda x: (p["nums"][0] - x) * (p["nums"][3] - x) == (p["nums"][1] - x) * (p["nums"][2] - x), 0, 30),
    "M6": lambda p: next(k * p["r"][p["ask"]] for k in range(1, 1000) if k * (p["r"][0] * 100 + p["r"][1] * 50 + p["r"][2] * 25) == p["val"] * 100),
    "M7": lambda p: inr(p["ri"][0] * bf(lambda x: (p["ri"][0] * x - p["S"]) * p["re_"][1] == (p["ri"][1] * x - p["S"]) * p["re_"][0], 1, 100000)),
    "M8": lambda p: inr(p["r"][1] * bf(lambda x: (p["r"][0] * x + p["inc"]) * p["nr"][1] == (p["r"][1] * x + p["inc"]) * p["nr"][0], 1, 100000)),
    "M9": lambda p: (__import__("math").prod(x[0] for x in p["rs"]), __import__("math").prod(x[1] for x in p["rs"])),
    "M10": lambda p: F(p["v"]) / (p["m1"] * p["d1"]) * p["m2"] * p["d2"],
    "M11": lambda p: F(p["T"]) * F(*p["fs"][p["ask"]]) / sum(F(*f) for f in p["fs"]),
    "M12": lambda p: inr(next(k * sum(p["r"]) for k in range(1, 10000) if k * (p["r"][p["i"]] - p["r"][p["j"]]) == p["D"])),
    "M13": lambda p: p["r"][1] * bf(lambda x: (p["r"][0] * x + p["sgn"] * p["k"]) * p["nr"][1] == (p["r"][1] * x + p["sgn"] * p["k"]) * p["nr"][0], 1, 1000),
    "M14": lambda p: (p["a"] ** p["p"], p["b"] ** p["p"]),
    "M15": lambda p: unit(next(F(x, 2) for x in range(0, 400) if (F(p["T"] * p["r"][0], sum(p["r"]))) * p["nr"][1] == (F(p["T"] * p["r"][1], sum(p["r"])) + F(x, 2)) * p["nr"][0]), "litres"),
    "M16": lambda p: (lambda a, b: a * b if p["ask"] == "product" else b - a)(*next((p["r"][0] * k, p["r"][1] * k) for k in range(1, 100) if (p["r"][0] * k) ** 2 + (p["r"][1] * k) ** 2 == p["S"])),
    "M17": lambda p: fr(F(sum(c * x for c, x in zip(p["coef"], p["d"])), p["d"][2])),
    "M18": lambda p: pct(F(100 * sum(p["r"]) * 100 - p["r"][0] * 100 * p["pb"] - p["r"][1] * 100 * p["pg"], sum(p["r"]) * 100)),
    "M19": lambda p: unit(next(t for t in range(1, 1000) if t * p["r"][0] * (p["r"][1] - p["r"][0]) == (t - p["extra"]) * p["r"][1] * (p["r"][1] - p["r"][0]) and t > p["extra"]), "minutes"),
    "M20": lambda p: next((a, b) for a in range(1, 50) for b in range(1, 50) if (a + b) * p["q"] == (a - b) * p["p"] and gcd(a, b) == 1),
    "D1": lambda p: inr(next(v for v in [F(p["T"]) * F(1, p["co"][p["ask"]]) / sum(F(1, c) for c in p["co"])])),
    "D2": lambda p: sum(p["r"]) * bf(lambda x: ((p["r"][0] * x + p["mv"]) * p["nr"][1] == (p["r"][1] * x - p["mv"]) * p["nr"][0]) if p["fr_"] == 2 else ((p["r"][0] * x - p["mv"]) * p["nr"][1] == (p["r"][1] * x + p["mv"]) * p["nr"][0]), 1, 1000),
    "D3": lambda p: (lambda n1, n2: (n1, n2 + p["ch"]) if p["ch"] > 0 else (n1 + p["ch"], n2))(*next((p["r"][0] * k, p["r"][1] * k) for k in range(1, 1000) if k * (p["r"][0] * p["c1"][0] + p["r"][1] * p["c1"][1]) == p["val"] * 100)),
    "D4": lambda p: (lambda s: tuple(s))(_handover(p)),
    "D5": lambda p: tuple(p["r"]),
}
def _handover(p):
    s = [F(p["T"]) * x / sum(p["r"]) for x in p["r"]]
    for (f, a, b) in (p["g1"], p["g2"]):
        m = s[a] * F(*f); s[a] -= m; s[b] += m
    return s
