from qengine import *
NAME, SHORT = "Simple Interest", "si"
PATTERN = ("PYQ Q36 (2 marks): present worth of a sum due after some years at simple interest. Medium questions use present worth / "
           "true discount in new structures plus the core SI relations: amount after two periods, rate changes, doubling time, "
           "split investments and instalments.")
def bf(cond, lo=1, hi=200000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def si(P, r, t): return F(P) * F(r) * F(t) / 100

def build(add):
    for P, r, t in [(4500, 8, 3), (12000, 7, 5)]:
        v = si(P, r, t)
        add("E1", "SI formula", "amount", f"How much interest does a deposit of {inr(P)} earn in {t} years if the bank pays {r}% a year, simple?", inr(v),
            [(inr(P + v), "gave the amount"), (inr(si(P, r, 1)), "used one year"), (inr(si(P, r, t + 1)), "used one year too many"), (inr(si(P, r + 1, t)), "used " + str(r + 1) + "%"), (inr(v * 2), "doubled")],
            f"{P} × {r} × {t}/100 = {inr(v)}.", dict(P=P, r=r, t=t))
    for P, r, t in [(6000, 9, 4), (8500, 6, 3)]:
        v = P + si(P, r, t)
        add("E2", "Amount", "amount", f"{inr(P)} is deposited for {t} years with {r}% yearly simple interest. What does the depositor receive at the end?", inr(v),
            [(inr(si(P, r, t)), "gave only the interest"), (inr(P + si(P, r, 1)), "used one year"), (inr(P * F(100 + r, 100) ** t), "used compound interest"), (inr(v + 100), "slipped by 100"), (inr(v - 100), "slipped by 100")],
            f"SI = {num(si(P, r, t))}; amount = {inr(v)}.", dict(P=P, r=r, t=t))
    for P, I, t in [(5000, 1200, 3), (7500, 2250, 5)]:
        v = F(I * 100, P * t)
        add("E3", "Rate", "percentage", f"A sum of {inr(P)} earns {inr(I)} as simple interest in {t} years. What is the rate per annum?", pct(v),
            [(pct(F(I * 100, P)), "forgot the time"), (pct(v * t), "multiplied by the time"), (pct(F(I, t * 10)), "divided by 10"), (pct(v + 1), "slipped by 1"), (pct(v - 1), "slipped by 1")],
            f"r = {I} × 100/({P} × {t}) = {num(v)}%.", dict(P=P, I=I, t=t))
    for P, r, I in [(3200, 5, 800), (4000, 8, 1280)]:
        v = F(I * 100, P * r)
        add("E4", "Time", "years", f"In how many years will {inr(P)} earn {inr(I)} as simple interest at {r}% per annum?", yrs(v),
            [(yrs(F(I * 100, P)), "forgot the rate"), (yrs(v + 1), "slipped by 1"), (yrs(v - 1), "slipped by 1"), (yrs(v * 2), "doubled"), (yrs(F(I, P) * r), "multiplied by the rate")],
            f"t = {I} × 100/({P} × {r}) = {num(v)} years.", dict(P=P, r=r, I=I))
    for I, r, t in [(900, 6, 3), (1680, 7, 4)]:
        v = F(I * 100, r * t)
        add("E5", "Principal", "amount", f"What sum earns {inr(I)} as simple interest in {t} years at {r}% per annum?", inr(v),
            [(inr(F(I * 100, r)), "forgot the time"), (inr(F(I * 100, t)), "forgot the rate"), (inr(v + I), "gave the amount"), (inr(v + 500), "slipped by 500"), (inr(v - 500), "slipped by 500")],
            f"P = {I} × 100/({r} × {t}) = {inr(v)}.", dict(I=I, r=r, t=t))
    # ---------------- medium ----------------
    for A, r, t in [(1210, 5, 2), (2508, 7, 2)]:
        v = F(A * 100, 100 + r * t)
        add("M1", "Present worth", "amount", f"A debt of {inr(A)} is to be paid {t} years from now. If money earns {r}% simple interest per annum, what sum paid today settles the debt?", inr(v),
            [(inr(A - si(A, r, t)), "took interest on the debt itself"), (inr(A * F(100, 100 + r) ** t), "discounted at compound interest"), (inr(F(A * 100, 100 + r)), "used one year"), (inr(A - v), "gave the discount"), (inr(v + 20), "slipped by 20"), (inr(v - 20), "slipped by 20"), (inr(v + 50), "slipped by 50")],
            f"PW = {A} × 100/(100 + {r} × {t}) = {inr(v)}.", dict(A=A, r=r, t=t))
    for A, r, t in [(1320, 5, 2), (2950, 6, 3)]:
        pw = F(A * 100, 100 + r * t); v = A - pw
        add("M2", "True discount", "amount", f"A payment of {inr(A)} is due {t} years from now, and money earns {r}% a year simple. By how much is today's value of the payment less than {inr(A)} (the true discount)?", inr(v),
            [(inr(si(A, r, t)), "took interest on the bill"), (inr(pw), "gave the present worth"), (inr(si(A, r, 1)), "used one year"), (inr(v * 2), "doubled"), (inr(v + 10), "slipped by 10")],
            f"PW = {num(pw)}; TD = {A} − {num(pw)} = {inr(v)}.", dict(A=A, r=r, t=t))
    for A1, t1, A2, t2 in [(8640, 3, 9600, 5), (5520, 2, 6600, 5)]:
        I = F(A2 - A1, t2 - t1); P = A1 - I * t1
        add("M3", "Principal from two amounts", "amount", f"A sum at simple interest amounts to {inr(A1)} in {t1} years and to {inr(A2)} in {t2} years. What is the sum?", inr(P),
            [(inr(A1 - (A2 - A1)), "took the whole gap as one year"), (inr(A1 - I), "subtracted one year's interest"), (inr(A2 - I * t1), "used the wrong amount"), (inr(P + I), "added a year"), (inr(I * 10), "scaled one year's interest"), (inr(A1 - I * t2), "used the later time"), (inr(P - I), "subtracted an extra year")],
            f"Interest per year = ({A2} − {A1})/{t2 - t1} = {num(I)}; sum = {A1} − {t1} × {num(I)} = {inr(P)}.", dict(A1=A1, t1=t1, A2=A2, t2=t2))
    for A1, t1, A2, t2 in [(6840, 2, 7680, 4), (4464, 3, 5328, 6)]:
        I = F(A2 - A1, t2 - t1); P = A1 - I * t1; v = I * 100 / P
        add("M4", "Rate from two amounts", "percentage", f"A sum lent at simple interest becomes {inr(A1)} after {t1} years and {inr(A2)} after {t2} years. What is the rate of interest?", pct(v),
            [(pct(F(A2 - A1, A1) * 100), "took the gap over the first amount"), (pct(I * 100 / A1), "used the amount as the base"), (pct(v + 1), "slipped by 1"), (pct(v * 2), "doubled"), (pct(F(A2 - A1, P) * 100), "used the whole gap")],
            f"Yearly interest {num(I)}; sum {num(P)}; rate = {num(I)}/{num(P)} × 100 = {num(v)}%.", dict(A1=A1, t1=t1, A2=A2, t2=t2))
    for k, t in [(2, 8), (3, 10)]:
        v = F((k - 1) * 100, t)
        add("M5", "Becomes k times", "percentage", f"At what rate of simple interest does a sum become {k} times itself in {t} years?", pct(v),
            [(pct(F(k * 100, t)), "used k instead of k − 1"), (pct(F(100, t)), "used 1 instead of k − 1"), (pct(v + 5), "slipped by 5"), (pct(F(v, 2)), "halved"), (pct(k * t), "multiplied"), (pct(F((k + 1) * 100, t)), "used k + 1"), (pct(v - 5), "slipped by 5")],
            f"Interest = {k - 1} × P = P × r × {t}/100 → r = {num(v)}%.", dict(k=k, t=t))
    for k1, t1, k2 in [(2, 6, 4), (3, 5, 5)]:
        v = F(t1 * (k2 - 1), k1 - 1)
        add("M6", "From doubling to quadrupling", "years", f"A sum becomes {k1} times itself in {t1} years at simple interest. In how many years will it become {k2} times itself?", yrs(v),
            [(yrs(F(t1 * k2, k1)), "scaled by the multiples"), (yrs(t1 * 2), "doubled the time"), (yrs(v - t1), "gave the extra time"), (yrs(v + 2), "slipped by 2"), (yrs(F(t1 * (k2 - 1), k1)), "mixed the multiples"), (yrs(t1 * k2), "multiplied by the new multiple"), (yrs(v + 4), "slipped by 4")],
            f"{k1 - 1}P in {t1} yrs → {k2 - 1}P in {t1} × {k2 - 1}/{k1 - 1} = {num(v)} years.", dict(k1=k1, t1=t1, k2=k2))
    for P, r1, r2, t in [(8000, 6, 8, 3), (15000, 5, 7, 4)]:
        v = si(P, r2 - r1, t)
        add("M7", "Extra interest from a rate rise", "amount", f"How much more simple interest does {inr(P)} earn in {t} years at {r2}% than at {r1}% per annum?", inr(v),
            [(inr(si(P, r2 - r1, 1)), "used one year"), (inr(si(P, r2, t)), "gave the higher interest"), (inr(si(P, r1 + r2, t)), "added the rates"), (inr(v + 60), "slipped by 60"), (inr(v * 2), "doubled")],
            f"{P} × {r2 - r1} × {t}/100 = {inr(v)}.", dict(P=P, r1=r1, r2=r2, t=t))
    for T, r1, r2, I in [(12000, 8, 10, 1100), (20000, 6, 9, 1440)]:
        a = bf(lambda a: a * r1 + (T - a) * r2 == I * 100, 1, T)
        add("M8", "Split investment", "amount", f"{inr(T)} is split into two parts lent at {r1}% and {r2}% simple interest. The total yearly interest is {inr(I)}. What is the part lent at {r1}%?", inr(a),
            [(inr(T - a), "gave the other part"), (inr(F(T, 2)), "split equally"), (inr(F(I * 100, r1)), "used one rate only"), (inr(a + 1000), "slipped by 1000"), (inr(a - 1000), "slipped by 1000")],
            f"{r1}% × a + {r2}% × ({T} − a) = {I} → a = {inr(a)}.", dict(T=T, r1=r1, r2=r2, I=I))
    for P, r, t1, t2 in [(5000, 6, 2, 3), (8000, 5, 3, 2)]:
        v = si(P, r, t1) + si(P + si(P, r, t1), r, t2) if False else si(P, r, t1 + t2)
        add("M9", "SI over a mixed period", "amount", f"{inr(P)} is lent at {r}% simple interest for {t1} years and the same sum is then kept for {t2} more years at the same rate (interest is not added to the principal). What is the total interest?", inr(v),
            [(inr(si(P, r, t1)), "counted the first period only"), (inr(si(P + si(P, r, t1), r, t2) + si(P, r, t1)), "added interest to the principal"), (inr(si(P, r, t1 * t2)), "multiplied the periods"), (inr(v + 100), "slipped by 100"), (inr(P + v), "gave the amount")],
            f"Simple interest stays on {P}: {P} × {r} × {t1 + t2}/100 = {inr(v)}.", dict(P=P, r=r, t1=t1, t2=t2))
    for P, rs in [(10000, ((2, 6), (3, 8))), (6000, ((3, 5), (2, 9)))]:
        v = sum(si(P, r, t) for t, r in rs)
        add("M10", "Rate changes over time", "amount", f"A sum of {inr(P)} is lent at {rs[0][1]}% simple interest for the first {rs[0][0]} years and {rs[1][1]}% for the next {rs[1][0]} years. What is the total interest?", inr(v),
            [(inr(si(P, rs[0][1], rs[0][0] + rs[1][0])), "used the first rate throughout"), (inr(si(P, rs[1][1], rs[0][0] + rs[1][0])), "used the second rate throughout"), (inr(si(P, F(rs[0][1] + rs[1][1], 2), rs[0][0] + rs[1][0])), "averaged the rates"),
             (inr(v + 200), "slipped by 200"), (inr(P + v), "gave the amount")], f"{num(si(P, rs[0][1], rs[0][0]))} + {num(si(P, rs[1][1], rs[1][0]))} = {inr(v)}.", dict(P=P, rs=[list(x) for x in rs]))
    for P1, r1, P2, r2, t in [(4000, 8, 5000, 6, 3), (6000, 5, 4500, 8, 2)]:
        v = si(P1, r1, t) + si(P2, r2, t)
        add("M11", "Two loans", "amount", f"A man borrows {inr(P1)} at {r1}% and {inr(P2)} at {r2}% simple interest. What total interest does he pay after {t} years?", inr(v),
            [(inr(si(P1 + P2, r1, t)), "used one rate for both"), (inr(si(P1 + P2, F(r1 + r2, 2), t)), "averaged the rates"), (inr(si(P1, r1, t)), "counted one loan"), (inr(v + 100), "slipped by 100"), (inr(P1 + P2 + v), "gave the total repayment")],
            f"{num(si(P1, r1, t))} + {num(si(P2, r2, t))} = {inr(v)}.", dict(P1=P1, r1=r1, P2=P2, r2=r2, t=t))
    for P, frac, t in [(2000, (3, 5), 5), (6000, (2, 5), 4)]:
        I = P * F(*frac); r = I * 100 / (P * t)
        add("M12", "Interest as a fraction of the sum", "percentage", f"The simple interest on a sum is {frac[0]}/{frac[1]} of the sum after {t} years. What is the rate per annum?", pct(r),
            [(pct(F(*frac) * 100), "forgot the time"), (pct(F(*frac) * t), "multiplied by the time"), (pct(r + 2), "slipped by 2"), (pct(r * 2), "doubled"), (pct(F(frac[1], frac[0]) * t), "inverted the fraction")],
            f"{frac[0]}/{frac[1]} × 100/{t} = {num(r)}%.", dict(frac=list(frac), t=t))
    for r in [(8,), (12,)]:
        rr = r[0]; v = F(100 * 100, rr * 100) if False else F(100, rr) * F(100, 100)
        add("M13", "Interest equals principal", "years", f"In how many years does a sum lent at {rr}% simple interest earn interest equal to the sum itself?", yrs(F(100, rr)),
            [(yrs(rr), "gave the rate"), (yrs(F(200, rr)), "used twice the sum"), (yrs(F(100, rr) + 2), "slipped by 2"), (yrs(F(50, rr)), "used half the sum"), (yrs(F(100, rr) - 2), "slipped by 2")],
            f"P × {rr} × t/100 = P → t = 100/{rr} = {num(F(100, rr))} years.", dict(r=rr))
    for P, r, t, dif in [(5000, None, 4, 400), (8000, None, 3, 360)]:
        dr = F(dif * 100, P * t)
        add("M14", "Rate difference from interest difference", "percentage", f"If a sum of {inr(P)} were lent for {t} years at a slightly higher rate of simple interest, it would earn {inr(dif)} more. By how many percentage points was the rate higher?", pct(dr),
            [(pct(F(dif * 100, P)), "forgot the time"), (pct(dr * t), "multiplied by the time"), (pct(dr + 1), "slipped by 1"), (pct(F(dif, 100)), "divided by 100"), (pct(dr * 2), "doubled"), (pct(dr + 3), "slipped by 3"), (pct(dr + 5), "slipped by 5")],
            f"{dif} = {P} × d × {t}/100 → d = {num(dr)}%.", dict(P=P, t=t, dif=dif))
    for A, r, t in [(6440, 5, 3), (9720, 4, 5)]:
        P = F(A * 100, 100 + r * t)
        add("M15", "Principal from amount", "amount", f"A sum of money amounts to {inr(A)} in {t} years at {r}% simple interest per annum. What is the sum?", inr(P),
            [(inr(A - si(A, r, t)), "took interest on the amount"), (inr(F(A * 100, 100 + r)), "used one year"), (inr(A * F(100, 100 + r) ** t), "used compound interest"), (inr(P + 200), "slipped by 200"), (inr(A - P), "gave the interest"), (inr(P - 200), "slipped by 200"), (inr(P + 400), "slipped by 400")],
            f"P = {A} × 100/(100 + {r} × {t}) = {inr(P)}.", dict(A=A, r=r, t=t))
    for P1, t1, P2, t2 in [(5000, 4, 4000, 5), (3000, 6, 4500, 2)]:
        I = 1 * 0; v = rat(P1 * t1, P2 * t2)
        add("M16", "Ratio of interests", "ratio", f"At the same simple interest rate, what is the ratio of the interest on {inr(P1)} for {t1} years to the interest on {inr(P2)} for {t2} years?", v,
            [(rat(P1, P2), "ignored the times"), (rat(t1, t2), "ignored the sums"), (rat(P1 * t2, P2 * t1), "crossed the times"), (rat(P2 * t2, P1 * t1), "inverted"), (rat(P1 + t1, P2 + t2), "added")],
            f"SI ∝ P × t: {P1} × {t1} : {P2} × {t2} = {v}.", dict(P1=P1, t1=t1, P2=P2, t2=t2))
    for T, r in [(2050, 5), (1750, 10)]:
        x = F(T * (100 + 2 * r), 200 + r)
        add("M17", "Equal instalments (SI)", "amount", f"A loan of {inr(T)} at {r}% simple interest per annum is cleared by two equal instalments, paid at the end of the first and the second year. Using simple interest throughout, what is each instalment?", inr(x),
            [(inr(F(T, 2)), "ignored interest"), (inr(F(T * (100 + 2 * r), 200)), "split the amount at 2 years equally"), (inr(F(T * (100 + r), 200)), "used one year's interest"), (inr(x + 20), "slipped by 20"), (inr(x - 20), "slipped by 20"), (inr(x + 50), "slipped by 50")],
            f"Amount due after 2 years = {num(T * F(100 + 2 * r, 100))}; x + x(1 + {r}/100) = that → x = {inr(x)}.", dict(T=T, r=r))
    for P, r, extra in [(5000, 8, 3), (9000, 6, 2)]:
        t = bf(lambda t: si(P, r, t) * 0 == 0 and si(P, r, t + extra) - si(P, r, t) == si(P, r, extra), 1, 2) if False else None
        v = si(P, r, extra)
        add("M18", "Interest for extra years", "amount", f"A deposit of {inr(P)} at {r}% simple interest is left for {extra} more years than planned. How much extra interest does it earn?", inr(v),
            [(inr(si(P, r, 1)), "counted one year"), (inr(P * (F(100 + r, 100) ** extra - 1)), "used compound interest"), (inr(v + P), "added the principal"), (inr(v * 2), "doubled"), (inr(v + 100), "slipped by 100")],
            f"{P} × {r} × {extra}/100 = {inr(v)}.", dict(P=P, r=r, extra=extra))
    for P, r, months in [(7300, 5, (73, 365)), (12000, 9, (8, 12))]:
        v = si(P, r, F(*months))
        lab = f"{months[0]} days" if months[1] == 365 else f"{months[0]} months"
        add("M19", "Part-year interest", "amount", f"Find the simple interest on {inr(P)} at {r}% per annum for {lab}.", inr(v),
            [(inr(si(P, r, 1)), "used a full year"), (inr(si(P, r, months[0])), "used the count as years"), (inr(si(P, r, F(months[0], 360 if months[1] == 365 else 10))), "used the wrong year length"), (inr(v * 2), "doubled"), (inr(v + 10), "slipped by 10")],
            f"{P} × {r}/100 × {months[0]}/{months[1]} = {inr(v)}.", dict(P=P, r=r, months=list(months)))
    for P, r, t in [(1500, 4, 5), (2400, 5, 6)]:
        v = si(P, r, t)
        add("M20", "Interest equal for two sums", "amount", f"What sum lent at {r * 2}% simple interest for {t} years earns the same interest as {inr(P)} at {r}% for {t * 2} years?", inr(P),
            [(inr(P * 2), "doubled the sum"), (inr(F(P, 2)), "halved the sum"), (inr(P * 4), "doubled twice"), (inr(P + v), "gave the amount"), (inr(P + 100), "slipped by 100")],
            f"{r * 2} × {t} = {r} × {t * 2}, so the sums are equal: {inr(P)}.", dict(P=P, r=r, t=t))
    # ---------------- difficult ----------------
    for A1, t1, A2, t2, Q in [(1320, 2, 1440, 4, 2000), (2800, 2, 3250, 5, 5000)]:
        I = F(A2 - A1, t2 - t1); P = A1 - I * t1; r = I * 100 / P; v = si(Q, r, 3)
        add("D1", "Rate from two amounts, then apply", "amount", f"A sum at simple interest becomes {inr(A1)} in {t1} years and {inr(A2)} in {t2} years. At the same rate, what interest will {inr(Q)} earn in 3 years?", inr(v),
            [(inr(si(Q, F(A2 - A1, A1) * 100 / (t2 - t1), 3)), "took the rate over the first amount"), (inr(I * 3), "used the first sum's yearly interest"), (inr(si(Q, r, 1)), "used one year"), (inr(v + 100), "slipped by 100"), (inr(Q + v), "gave the amount")],
            f"Yearly interest {num(I)}, sum {num(P)}, rate {num(r)}%; {Q} × {num(r)} × 3/100 = {inr(v)}.", dict(A1=A1, t1=t1, A2=A2, t2=t2, Q=Q))
    for P, rA, rB, gap in [(None, 8, 10, 3), (None, 6, 9, 2)]:
        # A lends X at rA for 3 yrs; B lends same at rB for 2 yrs; interest equal? choose: find ratio of times for equal interest
        v = rat(rB, rA)
        add("D2", "Equal interest, different rates", "ratio", f"Two equal sums are lent at {rA}% and {rB}% simple interest. For the interests to be equal, in what ratio must the times be?", v,
            [(rat(rA, rB), "kept the rate order"), (rat(rA + rB, rB), "added"), (rat(rB - rA, rA), "used the difference"), (rat(rB * 2, rA), "doubled"), (rat(rA * rA, rB * rB), "squared the rates")],
            f"rA × tA = rB × tB → tA : tB = {rB} : {rA} = {v}.", dict(rA=rA, rB=rB))
    for T, a, b in [((2, 3), 6, 4), ((3, 4), 5, 6)]:
        # Divide sum so that simple interest on two parts after a yrs and b yrs at same rate are equal: parts ratio b : a
        S = 7800 if a == 6 else 11000
        p1 = F(S * b, a + b)
        add("D3", "Split so interests match", "amount", f"{inr(S)} is split into two parts. The simple interest on the first part for {a} years equals the interest on the second for {b} years, at the same rate. What is the first part?", inr(p1),
            [(inr(F(S * a, a + b)), "used the times as the ratio"), (inr(F(S, 2)), "split equally"), (inr(S - p1), "gave the second part"), (inr(p1 + 600), "slipped by 600"), (inr(p1 - 600), "slipped by 600")],
            f"First × {a} = Second × {b} → parts {b} : {a}; first = {b}/{a + b} × {S} = {inr(p1)}.", dict(S=S, a=a, b=b))
    for A, r, t in [(2200, 5, 2), (3360, 10, 4)]:
        pw = F(A * 100, 100 + r * t); td = A - pw; bd = si(A, r, t)
        add("D4", "Banker's gain (trap)", "amount", f"A bill of {inr(A)} is due in {t} years at {r}% simple interest. What is the difference between the interest on the bill (banker's discount) and the true discount?", inr(bd - td),
            [(inr(td), "gave the true discount"), (inr(bd), "gave the banker's discount"), ("Rs 0", "assumed they are equal"), (inr((bd - td) * 2), "doubled"), (inr(bd - td + 10), "slipped by 10")],
            f"BD = {num(bd)}; TD = {num(td)}; gap = {inr(bd - td)} (= SI on the TD).", dict(A=A, r=r, t=t))
    for r, t in [(10, 10), (12.5, 8)]:
        rr = F(r).limit_denominator(10)
        add("D5", "Doubling claim (trap)", "years", f"A sum doubles in {t} years at {num(rr)}% simple interest. How long will it take to triple at the same rate?", yrs(2 * t),
            [(yrs(F(3 * t, 2)), "scaled by 3/2"), (yrs(3 * t), "tripled the time"), (yrs(t * 2 + 2), "slipped by 2"), (yrs(t), "kept the time"), (yrs(F(5 * t, 2)), "added half")],
            f"Doubling = interest of 1 × P in {t} yrs; tripling needs 2 × P → {2 * t} years.", dict(rr=float(rr), t=t))

SOLVE = {
    "E1": lambda p: inr(si(p["P"], p["r"], p["t"])),
    "E2": lambda p: inr(p["P"] + si(p["P"], p["r"], p["t"])),
    "E3": lambda p: pct(F(p["I"] * 100, p["P"] * p["t"])),
    "E4": lambda p: yrs(bf(lambda t: si(p["P"], p["r"], t) == p["I"], 1, 100)),
    "E5": lambda p: inr(bf(lambda P: si(P, p["r"], p["t"]) == p["I"], 1, 10**5)),
    "M1": lambda p: inr(bf(lambda P: P + si(P, p["r"], p["t"]) == p["A"], 1, 10**5)),
    "M2": lambda p: inr(p["A"] - bf(lambda P: P + si(P, p["r"], p["t"]) == p["A"], 1, 10**5)),
    "M3": lambda p: inr(next(P for P in range(1, 10**5) for r in [F(p["A2"] - P, P * p["t2"]) * 100] if P + si(P, r, p["t1"]) == p["A1"])),
    "M4": lambda p: pct(next(F(p["A2"] - P, P * p["t2"]) * 100 for P in range(1, 10**5) if P + si(P, F(p["A2"] - P, P * p["t2"]) * 100, p["t1"]) == p["A1"])),
    "M5": lambda p: pct(F(p["k"] - 1, p["t"]) * 100),
    "M6": lambda p: yrs(F(p["k2"] - 1, F(p["k1"] - 1, p["t1"]))),
    "M7": lambda p: inr(si(p["P"], p["r2"], p["t"]) - si(p["P"], p["r1"], p["t"])),
    "M8": lambda p: inr(bf(lambda a: si(a, p["r1"], 1) + si(p["T"] - a, p["r2"], 1) == p["I"], 1, p["T"])),
    "M9": lambda p: inr(si(p["P"], p["r"], p["t1"]) + si(p["P"], p["r"], p["t2"])),
    "M10": lambda p: inr(sum(si(p["P"], r, t) for t, r in p["rs"])),
    "M11": lambda p: inr(si(p["P1"], p["r1"], p["t"]) + si(p["P2"], p["r2"], p["t"])),
    "M12": lambda p: pct(F(*p["frac"]) * 100 / p["t"]),
    "M13": lambda p: yrs(F(100, p["r"])),
    "M14": lambda p: pct(F(p["dif"] * 100, p["P"] * p["t"])),
    "M15": lambda p: inr(bf(lambda P: P + si(P, p["r"], p["t"]) == p["A"], 1, 10**5)),
    "M16": lambda p: (si(p["P1"], 1, p["t1"]), si(p["P2"], 1, p["t2"])),
    "M17": lambda p: inr(bf(lambda x: x + x + si(x, p["r"], 1) == p["T"] + si(p["T"], p["r"], 2), 1, 10**4)),
    "M18": lambda p: inr(si(p["P"], p["r"], p["extra"])),
    "M19": lambda p: inr(si(p["P"], p["r"], F(*p["months"]))),
    "M20": lambda p: inr(si(p["P"], p["r"], 2 * p["t"]) / (F(p["r"] * 2) * p["t"] / 100)),
    "D1": lambda p: inr(next(si(p["Q"], F(p["A2"] - P, P * p["t2"]) * 100, 3) for P in range(1, 10**5) if P + si(P, F(p["A2"] - P, P * p["t2"]) * 100, p["t1"]) == p["A1"])),
    "D2": lambda p: (p["rB"], p["rA"]),
    "D3": lambda p: inr(bf(lambda a: si(a, 1, p["a"]) == si(p["S"] - a, 1, p["b"]), 1, p["S"])),
    "D4": lambda p: inr(si(p["A"], p["r"], p["t"]) - (p["A"] - bf(lambda P: P + si(P, p["r"], p["t"]) == p["A"], 1, 10**5))),
    "D5": lambda p: yrs(p["t"] * 2),
}
