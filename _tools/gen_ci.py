from qengine import *
NAME, SHORT = "Compound Interest", "ci"
PATTERN = ("PYQ Q3 (2 marks): compound interest for a part-year period with quarterly compounding (rate per quarter, number of quarters). "
           "Medium questions use half-yearly/quarterly compounding, CI − SI gaps, amounts after two periods, rate from growth and "
           "equal instalments, with clean powers.")
def bf(cond, lo=1, hi=200000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def amt(P, r, n): return F(P) * (1 + F(r) / 100) ** n

def build(add):
    for P, r, n in [(10000, 10, 2), (8000, 5, 3)]:
        v = amt(P, r, n) - P
        add("E1", "CI, annual", "amount", f"A bank pays {r}% a year, added to the account once a year. How much interest does a deposit of {inr(P)} collect over {n} years?", inr(v),
            [(inr(F(P * r * n, 100)), "used simple interest"), (inr(amt(P, r, n)), "gave the amount"), (inr(amt(P, r, n - 1) - P), "used one year less"), (inr(v + 100), "slipped by 100"), (inr(amt(P, r, n + 1) - P), "used one year more")],
            f"A = {P} × (1 + {r}/100)^{{{n}}} = {num(amt(P, r, n))}; CI = {inr(v)}.", dict(P=P, r=r, n=n))
    for P, r, n in [(5000, 20, 2), (12500, 4, 2)]:
        v = amt(P, r, n)
        add("E2", "Amount", "amount", f"What will {inr(P)} amount to in {n} years at {r}% per annum compound interest?", inr(v),
            [(inr(P + F(P * r * n, 100)), "used simple interest"), (inr(v - P), "gave only the interest"), (inr(amt(P, r, 1)), "used one year"), (inr(v + 50), "slipped by 50"), (inr(amt(P, r, n + 1)), "used one year more")],
            f"{P} × (1 + {r}/100)^{{{n}}} = {inr(v)}.", dict(P=P, r=r, n=n))
    for P, r in [(6000, 10), (2500, 8)]:
        v = F(P * r * r, 10000)
        add("E3", "CI − SI for 2 years", "amount", f"What is the difference between compound and simple interest on {inr(P)} for 2 years at {r}% per annum?", inr(v),
            [(inr(F(P * r, 100)), "gave one year's interest"), (inr(F(P * r * 2, 100)), "gave the SI"), (inr(v * 2), "doubled"), (inr(F(P * r * r, 1000)), "divided by 1000"), (inr(v + 10), "slipped by 10")],
            f"Gap = P(r/100)² = {P} × ({r}/100)² = {inr(v)}.", dict(P=P, r=r))
    for P, r, n in [(16000, 10, 1), (20000, 20, 1)]:
        v = amt(P, F(r, 2), 2 * n) - P
        add("E4", "Half-yearly", "amount", f"A deposit of {inr(P)} earns {r}% a year, with interest credited every six months. What interest has it earned after {n} year{'s' if n > 1 else ''}?", inr(v),
            [(inr(amt(P, r, n) - P), "compounded yearly"), (inr(F(P * r * n, 100)), "used simple interest"), (inr(amt(P, F(r, 2), n) - P), "halved the rate but not the time"), (inr(v + 20), "slipped by 20"), (inr(amt(P, r, 2 * n) - P), "doubled the time but kept the rate")],
            f"Rate {num(F(r, 2))}% per half-year, {2 * n} periods: {P} × (1 + {num(F(r, 2))}/100)^{{{2 * n}}} − {P} = {inr(v)}.", dict(P=P, r=r, n=n))
    for r, n in [(10, 2), (20, 2)]:
        v = (amt(100, r, n) - 100)
        add("E5", "Effective rate", "percentage", f"A sum grows at {r}% per annum compound interest. By what percentage does it grow over {n} years?", pct(v),
            [(pct(r * n), "used simple growth"), (pct(r), "gave one year"), (pct(v + 1), "slipped by 1"), (pct(r * n + r), "added a year"), (pct(v * 2), "doubled")],
            f"(1 + {r}/100)^{{{n}}} − 1 = {num(v / 100)} → {num(v)}%.", dict(r=r, n=n))
    # ---------------- medium ----------------
    for P, r, months in [(32000, 20, 9), (40000, 12, 6)]:
        q = months // 3; v = amt(P, F(r, 4), q) - P
        add("M1", "Quarterly, part-year", "amount", f"A deposit of {inr(P)} earns {r}% a year, compounded every quarter. How much interest does it earn in {months} months?", inr(v),
            [(inr(F(P * r * months, 1200)), "used simple interest"), (inr(amt(P, r, F(months, 12)) if False else amt(P, F(r, 2), q // 1) - P if F(r, 2) != F(r, 4) else v + 10), "used a half-yearly rate"), (inr(amt(P, r, 1) - P), "used a full year"), (inr(amt(P, F(r, 4), q + 1) - P), "counted one quarter too many"),
             (inr(v + 100), "slipped by 100")], f"Rate per quarter {num(F(r, 4))}%, {q} quarters: {P} × (1 + {num(F(r, 4))}/100)^{{{q}}} − {P} = {inr(v)}.", dict(P=P, r=r, months=months))
    for P, r in [(8000, 15), (12000, 10)]:
        v = F(P * r * r * (300 + r), 1000000)
        add("M2", "CI − SI for 3 years", "amount", f"Over 3 years at {r}% a year, how much more does {inr(P)} earn when interest is compounded annually than when it is simple?", inr(v),
            [(inr(F(P * r * r, 10000)), "used the 2-year formula"), (inr(F(P * r * r * 3, 10000)), "tripled the 2-year gap"), (inr(amt(P, r, 3) - P), "gave the CI"), (inr(v + 20), "slipped by 20"), (inr(F(P * r * 3, 100)), "gave the SI")],
            f"Gap = P(r/100)²(3 + r/100) = {inr(v)}.", dict(P=P, r=r))
    for gap, r in [(64, 8), (150, 5)]:
        P = F(gap * 10000, r * r)
        add("M3", "Sum from the 2-year gap", "amount", f"The difference between compound and simple interest on a sum for 2 years at {r}% per annum is {inr(gap)}. What is the sum?", inr(P),
            [(inr(F(gap * 100, r)), "divided by r once"), (inr(F(gap * 100, r * 2)), "used the SI formula"), (inr(P * 2), "doubled"), (inr(P + 1000), "slipped by 1000"), (inr(F(P, 2)), "halved")],
            f"P = gap × (100/r)² = {gap} × {num(F(100, r))}² = {inr(P)}.", dict(gap=gap, r=r))
    for A1, A2 in [(4840, 5324), (6050, 6655)]:
        r = F(A2 - A1, A1) * 100; P = F(A1) / (1 + r / 100) ** 2
        add("M4", "Rate from two amounts", "percentage", f"A sum at compound interest amounts to {inr(A1)} in 2 years and {inr(A2)} in 3 years. What is the rate?", pct(r),
            [(pct(F(A2 - A1, A2) * 100), "used the later amount as base"), (pct(r / 2), "halved"), (pct(r + 2), "slipped by 2"), (pct(F(A2 - A1, 100)), "divided the gap by 100"), (pct(r * 2), "doubled")],
            f"The 3rd year's interest {A2 - A1} is on {A1}: rate = {num(r)}%.", dict(A1=A1, A2=A2))
    for A1, A2 in [(4840, 5324), (2205, 2315.25)]:
        r = F(A2 - A1, A1) * 100 if isinstance(A2, int) else F(str(A2)) / A1 * 100 - 100
        A2f = F(str(A2)); r = (A2f - A1) / A1 * 100; P = F(A1) / (1 + r / 100) ** 2
        add("M5", "Principal from two amounts", "amount", f"A sum at compound interest becomes {inr(A1)} after 2 years and {inr(A2f)} after 3 years. What is the sum?", inr(P),
            [(inr(F(A1) / (1 + r / 100)), "went back one year only"), (inr(A1 - 2 * (A2f - A1)), "took two equal yearly interests"), (inr(P + 500), "slipped by 500"), (inr(P - 500), "slipped by 500"), (inr(F(A1) * (1 - r / 100) ** 2), "subtracted the rate each year")],
            f"Rate = {num(r)}%; P = {A1} ÷ (1 + {num(r)}/100)² = {inr(P)}.", dict(A1=A1, A2=str(A2)))
    for n, k in [(3, 3), (4, 3)]:
        add("M6", "Doubles in n years", "years", f"A sum doubles itself in {n} years at compound interest. In how many years will it become {2 ** k} times itself?", yrs(n * k),
            [(yrs(n * 2 ** (k - 1)), "scaled the time by the multiple"), (yrs(n * (2 ** k - 1)), "used simple interest logic"), (yrs(n * k + n), "added an extra period"), (yrs(n + k), "added"), (yrs(n * 2 ** k), "multiplied by the multiple")],
            f"{2 ** k} = 2^{{{k}}} → {k} doubling periods = {n * k} years.", dict(n=n, k=k))
    for P, rs in [(10000, (10, 20)), (5000, (20, 10, 5))]:
        v = F(P)
        for r in rs: v *= 1 + F(r, 100)
        add("M7", "Different rates each year", "amount", f"{inr(P)} is invested at compound interest: {', '.join(f'{r}% in year {i + 1}' for i, r in enumerate(rs))}. What is the amount at the end?", inr(v),
            [(inr(P * (1 + F(sum(rs), 100))), "added the rates"), (inr(amt(P, F(sum(rs), len(rs)), len(rs))), "averaged the rates"), (inr(v - P), "gave only the interest"), (inr(v + 100), "slipped by 100"), (inr(amt(P, rs[0], len(rs))), "used the first rate throughout")],
            f"{P} × {' × '.join(num(1 + F(r, 100)) for r in rs)} = {inr(v)}.", dict(P=P, rs=list(rs)))
    for P, r in [(2100, 10), (4100, 5)]:
        x = F(P) / (1 / (1 + F(r, 100)) + 1 / (1 + F(r, 100)) ** 2)
        add("M8", "Two equal instalments", "amount", f"A loan of {inr(P)} at {r}% compound interest per annum is repaid in two equal annual instalments. What is each instalment?", inr(x),
            [(inr(F(P, 2)), "ignored interest"), (inr(amt(P, r, 2) / 2), "split the 2-year amount"), (inr(F(P, 2) * (1 + F(r, 100))), "added one year's interest to half"), (inr(x + 50), "slipped by 50"), (inr(x - 50), "slipped by 50"), (inr(x + 100), "slipped by 100")],
            f"x/(1 + {r}/100) + x/(1 + {r}/100)² = {P} → x = {inr(x)}.", dict(P=P, r=r))
    for P, r in [(25000, 8), (40000, 5)]:
        v = amt(P, r, 2) - amt(P, r, 1)
        add("M9", "Second year's interest", "amount", f"{inr(P)} is invested at {r}% compound interest. How much interest is earned in the second year alone?", inr(v),
            [(inr(F(P * r, 100)), "gave the first year's interest"), (inr(amt(P, r, 2) - P), "gave two years' interest"), (inr(F(P * r * 2, 100)), "doubled the first year"), (inr(v + 20), "slipped by 20"), (inr(F(P * r * r, 10000)), "gave only the interest on interest")],
            f"Year 2 interest = {r}% of {num(amt(P, r, 1))} = {inr(v)}.", dict(P=P, r=r))
    for SI, r in [(1200, 10), (2400, 5)]:
        P = F(SI * 100, r * 2); v = amt(P, r, 2) - P
        add("M10", "From SI to CI", "amount", f"The simple interest on a sum for 2 years at {r}% per annum is {inr(SI)}. What is the compound interest on the same sum at the same rate for 2 years?", inr(v),
            [(inr(SI), "assumed CI = SI"), (inr(SI + F(SI, 2)), "added half the SI"), (inr(amt(P, r, 2)), "gave the amount"), (inr(v + 20), "slipped by 20"), (inr(SI * 2), "doubled")],
            f"Sum = {num(P)}; CI = {num(P)} × [(1 + {r}/100)² − 1] = {inr(v)}.", dict(SI=SI, r=r))
    for P, r, frac in [(10000, 10, (1, 2)), (64000, 25, (1, 2))]:
        whole = amt(P, r, 2); v = whole * (1 + F(r, 100) * F(*frac)) - P
        add("M11", "Fractional year", "amount", f"{inr(P)} is lent for two and a half years at {r}% a year. Interest is compounded at each year end, and simple interest is used for the last half-year. What is the total interest?", inr(v),
            [(inr(amt(P, r, 2) - P), "ignored the half-year"), (inr(amt(P, r, 3) - P), "rounded up to 3 years"), (inr(F(P * r * 5, 200)), "used simple interest"), (inr(v + 100), "slipped by 100"), (inr(amt(P, F(r, 2), 5) - P), "compounded half-yearly")],
            f"After 2 years: {num(whole)}; half-year at {num(F(r, 2))}% → {num(whole * (1 + F(r, 200)))}; CI = {inr(v)}.", dict(P=P, r=r))
    for P, r in [(15000, 10), (50000, 20)]:
        a = amt(P, r, 3)
        add("M12", "Three-year amount", "amount", f"A fixed deposit of {inr(P)} grows at {r}% a year, compounded annually. What is its maturity value after 3 years?", inr(a),
            [(inr(P + F(P * r * 3, 100)), "used simple interest"), (inr(amt(P, r, 2)), "used 2 years"), (inr(a - P), "gave only the interest"), (inr(a + 100), "slipped by 100"), (inr(a - 100), "slipped by 100")],
            f"{P} × (1 + {r}/100)³ = {inr(a)}.", dict(P=P, r=r))
    for k, n in [(4, 2), (8, 3)]:
        r = (F(k) ** F(1, n) if False else {(4, 2): 2, (8, 3): 2}[(k, n)]) - 1
        add("M13", "Rate from growth multiple", "percentage", f"At what compound rate per annum does a sum become {k} times itself in {n} years?", pct(r * 100),
            [(pct(F((k - 1) * 100, n)), "used simple interest"), (pct(F(k * 100, n)), "divided k by n"), (pct(50), "halved"), (pct(r * 100 + 10), "slipped by 10"), (pct(r * 200), "doubled")],
            f"(1 + r)^{{{n}}} = {k} → 1 + r = 2 → r = 100%.", dict(k=k, n=n))
    for P, r in [(31250, 8), (10000, 20)]:
        v = amt(P, F(r, 2), 2) - amt(P, r, 1)
        add("M14", "Half-yearly vs yearly", "amount", f"How much more interest does {inr(P)} earn in one year at {r}% per annum when interest is compounded half-yearly instead of yearly?", inr(v),
            [("Rs 0", "assumed no difference"), (inr(F(P * r, 100)), "gave the yearly interest"), (inr(amt(P, F(r, 2), 2) - P), "gave the half-yearly interest"), (inr(v * 2), "doubled"), (inr(v + 10), "slipped by 10")],
            f"Gap = P × (r/200)² = {P} × ({num(F(r, 2))}/100)² = {inr(v)}.", dict(P=P, r=r))
    for P, r, n in [(40000, 10, 3), (125000, 20, 3)]:
        v = P * (1 - F(r, 100)) ** n
        add("M15", "Depreciation", "amount", f"A car worth {inr(P)} depreciates by {r}% every year. What will it be worth after {n} years?", inr(v),
            [(inr(P * (1 - F(r * n, 100))), "used simple depreciation"), (inr(P * (1 - F(r, 100)) ** (n - 1)), "used one year less"), (inr(P - v), "gave the loss"), (inr(amt(P, r, n)), "increased instead"), (inr(v + 100), "slipped by 100")],
            f"{P} × (1 − {r}/100)^{{{n}}} = {inr(v)}.", dict(P=P, r=r, n=n))
    for CI, r in [(4641, 10), (1261, 5)]:
        n = 4 if r == 10 else 2
        P = F(CI) / ((1 + F(r, 100)) ** n - 1) if False else F(CI) / ((1 + F(r, 100)) ** {10: 4, 5: 3}[r] - 1)
        nn = {10: 4, 5: 3}[r]
        add("M16", "Sum from CI", "amount", f"Money invested at {r}% a year, compounded annually, earns {inr(CI)} of interest in {nn} years. How much was invested?", inr(P),
            [(inr(F(CI * 100, r * nn)), "used simple interest"), (inr(F(CI) / (1 + F(r, 100)) ** nn), "discounted the interest"), (inr(P + CI), "gave the amount"), (inr(P + 1000), "slipped by 1000"), (inr(P - 1000), "slipped by 1000"), (inr(P + 2000), "slipped by 2000")],
            f"(1 + {r}/100)^{{{nn}}} − 1 = {num((1 + F(r, 100)) ** nn - 1)}; sum = {CI}/{num((1 + F(r, 100)) ** nn - 1)} = {inr(P)}.", dict(CI=CI, r=r, n=nn))
    for P, r, months in [(20000, 8, 6), (80000, 20, 3)]:
        q = months // 3; v = amt(P, F(r, 4), q)
        add("M17", "Quarterly amount", "amount", f"Interest of {r}% a year is credited every three months on a deposit of {inr(P)}. What is the balance after {months} months?", inr(v),
            [(inr(P + F(P * r * months, 1200)), "used simple interest"), (inr(amt(P, r, q)), "used the annual rate each quarter"), (inr(v - P), "gave only the interest"), (inr(v + 50), "slipped by 50"), (inr(amt(P, F(r, 4), q + 1)), "counted one quarter too many")],
            f"{P} × (1 + {num(F(r, 4))}/100)^{{{q}}} = {inr(v)}.", dict(P=P, r=r, months=months))
    for r, n in [(10, 2), (20, 2)]:
        v = rat(*[(1 + F(r, 100)) ** n - 1, F(r * n, 100)])
        add("M18", "Ratio CI : SI", "ratio", f"What is the ratio of compound interest to simple interest on the same sum for {n} years at {r}% per annum?", v,
            [("1 : 1", "assumed they are equal"), (rat(F(r * n, 100), (1 + F(r, 100)) ** n - 1), "inverted"), (rat((1 + F(r, 100)) ** n, F(r * n, 100)), "used the amount"), (rat(n + 1, n), "used the period count"), (rat(200 + r, 100), "doubled the rate term")],
            f"CI = {num((1 + F(r, 100)) ** n - 1)}P, SI = {num(F(r * n, 100))}P → {v}.", dict(r=r, n=n))
    for P, r, n in [(12000, 10, 2), (6250, 4, 2)]:
        a = amt(P, r, n); v = a - P - F(P * r * n, 100)
        add("M19", "Interest on interest", "amount", f"On {inr(P)} at {r}% per annum compounded yearly for {n} years, how much of the compound interest is interest earned on earlier interest?", inr(v),
            [(inr(a - P), "gave the whole CI"), (inr(F(P * r * n, 100)), "gave the SI"), (inr(F(P * r, 100)), "gave one year's interest"), (inr(v * 2), "doubled"), (inr(v + 10), "slipped by 10")],
            f"CI {num(a - P)} − SI {num(F(P * r * n, 100))} = {inr(v)}.", dict(P=P, r=r, n=n))
    for P, r in [(1000, 10), (5000, 20)]:
        n = bf(lambda n: amt(P, r, n) > 2 * P and amt(P, r, n - 1) <= 2 * P, 1, 50)
        add("M20", "First year above double", "years", f"After how many full years does {inr(P)} at {r}% compound interest first exceed {inr(2 * P)}?", yrs(n),
            [(yrs(F(100, r)), "used simple interest"), (yrs(n - 1), "stopped one year early"), (yrs(n + 1), "went one year too far"), (yrs(n + 3), "slipped by 3"), (yrs(n + 2), "slipped by 2")],
            f"Compute year by year: the amount first exceeds {2 * P} after {n} years.", dict(P=P, r=r))
    # ---------------- difficult ----------------
    for P, r, months, ci_type in [(125000, 8, 9, "q"), (16000, 10, 18, "h")]:
        per = 4 if ci_type == "q" else 2; k = months * per // 12; rr = F(r, per)
        v = amt(P, rr, k) - P - F(P * r * months, 1200)
        add("D1", "CI (sub-annual) minus SI", "amount", f"On {inr(P)} at {r}% per annum for {months} months, what is the difference between compound interest (compounded {'quarterly' if ci_type == 'q' else 'half-yearly'}) and simple interest?", inr(v),
            [(inr(amt(P, rr, k) - P), "gave the CI"), (inr(F(P * r * months, 1200)), "gave the SI"), (inr(amt(P, r, F(months, 12)) - P if False else F(P * r * r, 10000)), "used the 2-year yearly formula"), (inr(v * 2), "doubled"), (inr(v + 10), "slipped by 10")],
            f"CI = {num(amt(P, rr, k) - P)}, SI = {num(F(P * r * months, 1200))}; gap = {inr(v)}.", dict(P=P, r=r, months=months, per=per))
    for T, r, n1, n2 in [(13010, 4, 2, 4), (16820, 5, 2, 4)]:
        # Split T between A (n1 yrs) and B (n2 yrs) so that their amounts are equal
        a = T / (1 + 1 / (1 + F(r, 100)) ** (n2 - n1)); a = a
        add("D2", "Split so amounts match", "amount", f"{inr(T)} is divided between A and B so that A's share after {n1} years equals B's share after {n2} years, at {r}% compound interest. What is A's share?", inr(a),
            [(inr(T - a), "gave B's share"), (inr(F(T, 2)), "split equally"), (inr(F(T * n2, n1 + n2)), "split in the ratio of the years"), (inr(a + 200), "slipped by 200"), (inr(a - 200), "slipped by 200")],
            f"A/B = (1 + {r}/100)^{{{n2 - n1}}} = {num((1 + F(r, 100)) ** (n2 - n1))} → A = {inr(a)}.", dict(T=T, r=r, n1=n1, n2=n2))
    for P, r in [(6620, 10), (3640, 20)]:
        x = F(P) / sum(1 / (1 + F(r, 100)) ** k for k in (1, 2, 3))
        add("D3", "Three equal instalments", "amount", f"A loan of {inr(P)} at {r}% compound interest is repaid in three equal annual instalments. What is each instalment (?", inr(x),
            [(inr(F(P, 3)), "ignored interest"), (inr(amt(P, r, 3) / 3), "split the 3-year amount"), (inr(F(P, 3) * (1 + F(r, 100))), "added one year's interest"), (inr(x + 30), "slipped by 30"), (inr(x - 30), "slipped by 30"), (inr(x + 100), "slipped by 100"), (inr(x - 100), "slipped by 100")],
            f"x/q + x/q² + x/q³ = {P} with q = {num(1 + F(r, 100))} → x = {inr(x)}.", dict(P=P, r=r))
    for n, k in [(5, 3), (4, 2)]:
        add("D4", "Tripling (trap)", "years", f"A sum becomes {k} times itself in {n} years at compound interest. In how many years will it become {k ** 3} times itself?", yrs(3 * n),
            [(yrs(n * k ** 2), "scaled by the multiple"), (yrs(n * (k ** 3 - 1)), "used simple interest logic"), (yrs(n * k), "multiplied by k"), (yrs(3 * n + n), "added a period"), (yrs(n * 3 * k), "mixed both"), (yrs(n * k ** 3), "multiplied by the new multiple"), (yrs(n * 2), "counted two periods")],
            f"{k ** 3} = {k}³ → 3 periods of {n} years = {3 * n} years.", dict(n=n, k=k))
    for P, r in [(4000, 10), (10000, 20)]:
        v = F(P * r * r * (300 + r), 1000000) - F(P * r * r, 10000)
        add("D5", "Third-year CI − SI (trap)", "amount", f"On {inr(P)} at {r}% per annum, by how much does the gap between compound and simple interest grow from the end of year 2 to the end of year 3?", inr(v),
            [(inr(F(P * r * r, 10000)), "gave the 2-year gap"), (inr(F(P * r * r * (300 + r), 1000000)), "gave the 3-year gap"), (inr(v * 2), "doubled"), ("Rs 0", "assumed the gap stays fixed"), (inr(v + 10), "slipped by 10")],
            f"3-year gap {num(F(P * r * r * (300 + r), 1000000))} − 2-year gap {num(F(P * r * r, 10000))} = {inr(v)}.", dict(P=P, r=r))

def _A(P, r, n):
    v = F(P)
    for _ in range(int(n)): v = v + v * F(r) / 100
    return v
SOLVE = {
    "E1": lambda p: inr(_A(p["P"], p["r"], p["n"]) - p["P"]),
    "E2": lambda p: inr(_A(p["P"], p["r"], p["n"])),
    "E3": lambda p: inr(_A(p["P"], p["r"], 2) - p["P"] - F(p["P"] * p["r"] * 2, 100)),
    "E4": lambda p: inr(_A(p["P"], F(p["r"], 2), 2 * p["n"]) - p["P"]),
    "E5": lambda p: pct(_A(100, p["r"], p["n"]) - 100),
    "M1": lambda p: inr(_A(p["P"], F(p["r"], 4), p["months"] // 3) - p["P"]),
    "M2": lambda p: inr(_A(p["P"], p["r"], 3) - p["P"] - F(p["P"] * p["r"] * 3, 100)),
    "M3": lambda p: inr(bf(lambda P: _A(P, p["r"], 2) - P - F(P * p["r"] * 2, 100) == p["gap"], 1, 10**5)),
    "M4": lambda p: pct(next(F(x, 10) for x in range(1, 1000) if p["A1"] * (1 + F(x, 1000)) == p["A2"])),
    "M5": lambda p: inr(next(P for P in range(1, 10**5) for r in [(F(p["A2"]) - p["A1"]) / p["A1"] * 100] if _A(P, r, 2) == p["A1"])),
    "M6": lambda p: yrs(p["n"] * next(m for m in range(1, 20) if 2 ** m == 2 ** p["k"])),
    "M7": lambda p: inr(__import__("functools").reduce(lambda v, r: v + v * F(r, 100), p["rs"], F(p["P"]))),
    "M8": lambda p: inr(bf(lambda x: (F(p["P"]) * (1 + F(p["r"], 100)) - x) * (1 + F(p["r"], 100)) == x, 1, p["P"])),
    "M9": lambda p: inr(_A(p["P"], p["r"], 1) * F(p["r"], 100)),
    "M10": lambda p: inr((lambda P: _A(P, p["r"], 2) - P)(F(p["SI"] * 100, p["r"] * 2))),
    "M11": lambda p: inr(_A(p["P"], p["r"], 2) * (1 + F(p["r"], 200)) - p["P"]),
    "M12": lambda p: inr(_A(p["P"], p["r"], 3)),
    "M13": lambda p: pct(next(x for x in range(1, 500) if (1 + F(x, 100)) ** p["n"] == p["k"])),
    "M14": lambda p: inr(_A(p["P"], F(p["r"], 2), 2) - _A(p["P"], p["r"], 1)),
    "M15": lambda p: inr(__import__("functools").reduce(lambda v, _: v - v * F(p["r"], 100), range(p["n"]), F(p["P"]))),
    "M16": lambda p: inr(bf(lambda P: _A(P, p["r"], p["n"]) - P == p["CI"], 1, 10**5)),
    "M17": lambda p: inr(_A(p["P"], F(p["r"], 4), p["months"] // 3)),
    "M18": lambda p: (_A(100, p["r"], p["n"]) - 100, F(p["r"] * p["n"])),
    "M19": lambda p: inr(_A(p["P"], p["r"], p["n"]) - p["P"] - F(p["P"] * p["r"] * p["n"], 100)),
    "M20": lambda p: yrs(next(n for n in range(1, 50) if _A(p["P"], p["r"], n) > 2 * p["P"])),
    "D1": lambda p: inr(_A(p["P"], F(p["r"], p["per"]), p["months"] * p["per"] // 12) - p["P"] - F(p["P"] * p["r"] * p["months"], 1200)),
    "D2": lambda p: inr(bf(lambda a: _A(a, p["r"], p["n1"]) == _A(p["T"] - a, p["r"], p["n2"]), 1, p["T"])),
    "D3": lambda p: inr(bf(lambda x: ((F(p["P"]) * F(100 + p["r"], 100) - x) * F(100 + p["r"], 100) - x) * F(100 + p["r"], 100) == x, 1, p["P"])),
    "D4": lambda p: yrs(p["n"] * next(m for m in range(1, 10) if p["k"] ** m == p["k"] ** 3)),
    "D5": lambda p: inr((_A(p["P"], p["r"], 3) - p["P"] - F(p["P"] * p["r"] * 3, 100)) - (_A(p["P"], p["r"], 2) - p["P"] - F(p["P"] * p["r"] * 2, 100))),
}
