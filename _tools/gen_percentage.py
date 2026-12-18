from qengine import *
NAME, SHORT = "Percentage", "percentage"
PATTERN = ("PYQ Q7 and Q8 (2 marks): 'a number exceeds p% of itself by k' and an expression whose value is matched to options written as "
           "'x percent of y'. Medium questions use base changes, successive changes, elections, pass marks, consumption and error questions; "
           "options are numbers, percentages and 'x percent of y'.")
def bf(cond, lo=1, hi=200000, step=1):
    s = [x for x in range(lo, hi, step) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def pof(a, b): return f"{num(a)} percent of {num(b)}"

def build(add):
    for p, n in [(18, 750), (64, 425)]:
        v = F(p * n, 100)
        add("E1", "p% of a number", "number", f"Find {p}% of {n}.", num(v),
            [(num(F(p * n, 10)), "divided by 10"), (num(n - v), "gave the rest"), (num(v + p), "added the rate"), (num(F(n, p) * 10 if F(n, p) * 10 != v else n // 2), "divided by the rate"), (num(F((p + 2) * n, 100)), "used " + str(p + 2) + "%"),
             (num(F((p - 2) * n, 100)), "used " + str(p - 2) + "%"), (num(F(p * n, 50)), "doubled"), (num(F((p + 10) * n, 100)), "used " + str(p + 10) + "%")], f"{p}/100 × {n} = {num(v)}.", dict(p=p, n=n))
    for a, b in [(80, 28), (250, 45)]:
        add("E2", "What percent", "percentage", f"{b} is what percentage of {a}?", pct(F(b * 100, a)),
            [(pct(F(a * 100, b)), "inverted"), (pct(F(a - b, a) * 100), "gave the rest"), (pct(b), "read the number as a percentage"), (pct(F(b * 10, a)), "multiplied by 10 only"), (pct(F(b * 100, a + b)), "used the sum as the base")],
            f"{b}/{a} × 100 = {num(F(b * 100, a))}%.", dict(a=a, b=b))
    for n, p in [(640, 15), (1250, 24)]:
        v = F(n * (100 + p), 100)
        add("E3", "Increase by p%", "number", f"What is {n} increased by {p}%?", num(v),
            [(num(n + p), "added the rate"), (num(F(n * p, 100)), "gave only the increase"), (num(F(n * (100 - p), 100)), "decreased instead"), (num(n * F(100, 100 - p)), "divided by (100 − p)%"), (num(v + 10), "slipped by 10")],
            f"{n} × {100 + p}/100 = {num(v)}.", dict(n=n, p=p))
    for n, p in [(850, 12), (2400, 35)]:
        v = F(n * (100 - p), 100)
        add("E4", "Decrease by p%", "number", f"What is {n} decreased by {p}%?", num(v),
            [(num(n - p), "subtracted the rate"), (num(F(n * p, 100)), "gave only the decrease"), (num(F(n * (100 + p), 100)), "increased instead"), (num(v - 10), "slipped by 10"), (num(v + 10), "slipped by 10")],
            f"{n} × {100 - p}/100 = {num(v)}.", dict(n=n, p=p))
    for a, b in [(3, 8), (7, 16)]:
        add("E5", "Fraction to percent", "percentage", f"Express {a}/{b} as a percentage.", pct(F(a * 100, b)),
            [(pct(F(b * 100, a)), "inverted"), (pct(F(a * 10, b)), "multiplied by 10"), (pct(a * 10 + b), "joined the digits"), (pct(F((b - a) * 100, b)), "gave the rest"), (pct(F(a * 100, b) + 5), "slipped by 5")],
            f"{a}/{b} × 100 = {num(F(a * 100, b))}%.", dict(a=a, b=b))
    # ---------------- medium ----------------
    for p, k in [(28, 108), (35, 91)]:
        x = F(k * 100, 100 - p)
        add("M1", "Number from a remainder", "number", f"When {p}% of a number is taken away from the number, {k} remains. What is the number?", num(x),
            [(num(F(k * 100, p)), "took " + str(k) + " as the " + str(p) + "%"), (num(F(k * (100 + p), 100)), "added " + str(p) + "% to " + str(k)), (num(k + p), "added the rate"), (num(x - F(k * p, 100)), "removed " + str(p) + "% of " + str(k)), (num(x * 2), "doubled"), (num(x + k), "added the remainder"), (num(k * 2), "doubled the remainder")],
            f"{100 - p}% of the number = {k} → number = {k} × 100/{100 - p} = {num(x)}.", dict(p=p, k=k))
    for a, b, c, d in [(15, 40, 40, 15), (25, 60, 30, 50)]:
        v = F(a * b + c * d, 100)
        opts = [pof(30, 40) if v == 12 else pof(40, 75), pof(v, 100), pof(v * 2, 50) if (v * 2) <= 100 else pof(v, 100)]
        cands = [(pof(20, 50), "worth 10"), (pof(10, 100), "worth 10"), (pof(25, 40), "worth 10"), (pof(15, 100), "worth 15"), (pof(5, 200), "worth 10"), (pof(30, 50), "worth 15")]
        right = pof(20, 60) if v == 12 else pof(30, 100)
        add("M2", "Match the value", "x percent of y", f"{a}% of {b} + {c}% of {d} is equal to which of the following?", right,
            [(x, f"{x} = {num(eval(x.replace(' percent of ', '*'), {}) / 100)}, not {num(v)}") for x, _ in cands], f"{a}% of {b} = {num(F(a * b, 100))}; {c}% of {d} = {num(F(c * d, 100))}; total {num(v)} = {right}.", dict(v=float(v)))
    for a, b in [(20, 20), (25, 10)]:
        net = (100 + a) * (100 - b) / F(100) - 100
        add("M3", "Increase then decrease", "percentage", f"A price is raised by {a}% and the new price is then cut by {b}%. What is the net change?", f"{num(abs(net))}% {'decrease' if net < 0 else 'increase'}" if net else "No change",
            [("No change", "assumed the changes cancel"), (f"{num(abs(a - b))}% {'increase' if a > b else 'decrease'}" if a != b else f"{num(abs(net) * 2)}% decrease", "subtracted the rates"), (f"{num(abs(net))}% {'increase' if net < 0 else 'decrease'}", "got the direction wrong"),
             (f"{num(F(a * b, 100))}% increase", "added a·b/100"), (f"{num(abs(net) + 1)}% decrease", "slipped by 1")], f"Net = {a} − {b} − {a} × {b}/100 = {num(net)}%.", dict(a=a, b=b))
    for P, r, yrs_ in [(25000, 8, 2), (64000, 5, 3)]:
        v = P * F(100 + r, 100) ** yrs_
        add("M4", "Growth over years", "number", f"A town's population of {ind(P)} grows by {r}% every year. What will it be after {yrs_} years?", ind(v),
            [(ind(P * F(100 + r * yrs_, 100)), "added simple growth"), (ind(P * F(100 + r, 100)), "stopped after one year"), (ind(v - P), "gave only the increase"), (ind(P * F(100 + r, 100) ** (yrs_ + 1)), "counted one year too many"),
             (ind(P * F(100 - r, 100) ** yrs_), "decreased instead")], f"{P} × (1 + {r}/100)^{{{yrs_}}} = {num(v)}.", dict(P=P, r=r, yrs_=yrs_))
    for r in [25, 20]:
        v = F(r * 100, 100 + r)
        add("M5", "Cut consumption to hold spending", "percentage", f"The price of cooking oil rises by {r}%. By what percentage must a family reduce its consumption so that its spending on oil does not change?", pct(v),
            [(pct(r), "cut by the same rate"), (pct(F(r * 100, 100 - r)), "divided by (100 − r)"), (pct(F(r, 2)), "halved the rate"), (pct(v + 5), "slipped by 5"), (pct(100 - v), "gave the remaining consumption")],
            f"Cut = r/(100 + r) × 100 = {r}/{100 + r} × 100 = {num(v)}%.", dict(r=r))
    for p in [25, 50]:
        v = F(p * 100, 100 + p)
        add("M6", "More than vs less than", "percentage", f"A earns {p}% more than B. By what percentage is B's income less than A's?", pct(v),
            [(pct(p), "used the same percentage"), (pct(F(p * 100, 100 - p)), "used (100 − p) as the base"), (pct(F(p, 2)), "halved"), (pct(100 - v), "gave B as a percentage of A"), (pct(v + 5), "slipped by 5")],
            f"Less = p/(100 + p) × 100 = {p}/{100 + p} × 100 = {num(v)}%.", dict(p=p))
    for p, m in [(58, 2400), (62, 4800)]:
        T = F(m * 100, 2 * p - 100)
        add("M7", "Election margin", "number", f"In a two-candidate election the winner got {p}% of the votes and won by {ind(m)} votes. How many votes were cast in all?", ind(T),
            [(ind(F(m * 100, p)), "took the margin as the winner's share"), (ind(F(m * 100, 100 - p)), "took the margin as the loser's share"), (ind(T * p / 100), "gave the winner's votes"), (ind(T / 2), "halved"), (ind(m * 10), "multiplied the margin by 10"), (ind(m * 5), "multiplied the margin by 5"), (ind(T + m), "added the margin")],
            f"Margin = {p}% − {100 - p}% = {2 * p - 100}% of the votes = {m} → total = {num(T)}.", dict(p=p, m=m))
    for p1, short, p2, over in [(30, 12, 42, 24), (25, 30, 40, 15)]:
        M = F(short + over, p2 - p1) * 100; pas = M * p1 / 100 + short
        add("M8", "Pass marks from two students", "number", f"A student who scores {p1}% of the maximum marks fails by {short} marks. Another who scores {p2}% gets {over} marks more than the pass mark. What are the maximum marks?", num(M),
            [(num(pas), "gave the pass mark"), (num(F(over - short, p2 - p1) * 100), "subtracted the gaps"), (num(F(short + over, p2 + p1) * 100), "added the percentages"), (num(M / 2), "halved"), (num(short + over), "added the marks only")],
            f"({p2} − {p1})% of max = {short} + {over} = {short + over} → max = {num(M)}.", dict(p1=p1, short=short, p2=p2, over=over))
    for x, y in [(40, 30), (25, 60)]:
        add("M9", "Equal percentages to ratio", "ratio", f"If {x}% of A equals {y}% of B, what is A : B?", rat(y, x),
            [(rat(x, y), "kept the order of the percentages"), (rat(x + y, y), "added"), (rat(y, x + y), "used the total"), (rat(100 - x, 100 - y), "used the complements"), (rat(y * 2, x), "doubled")],
            f"{x}A = {y}B → A : B = {y} : {x} = {rat(y, x)}.", dict(x=x, y=y))
    for a, b, left in [(30, 25, 21000), (20, 40, 36000)]:
        B = F(left) / ((1 - F(a, 100)) * (1 - F(b, 100)))
        add("M10", "Percent of the remainder", "amount", f"A family spends {a}% of its income on rent and {b}% of the remainder on food, and is left with {inr(left)}. What is its income?", inr(B),
            [(inr(F(left * 100, 100 - a - b)), "took both percentages of the whole income"), (inr(F(left * 100, 100 - a)), "ignored food"), (inr(F(left * 100, 100 - b)), "ignored rent"), (inr(B * 2), "doubled"), (inr(B - left), "gave the spending")],
            f"Left = {100 - a}% × {100 - b}% = {num((1 - F(a, 100)) * (1 - F(b, 100)) * 100)}% of income → income = {inr(B)}.", dict(a=a, b=b, left=left))
    for w, r in [((3, 5), (5, 3)), ((4, 5), (5, 4))]:
        e = (1 - F(*w) / F(*r)) * 100
        add("M11", "Error from a wrong multiplier", "percentage", f"A number had to be multiplied by {r[0]}/{r[1]} but was multiplied by {w[0]}/{w[1]} by mistake. What is the percentage error?", pct(e),
            [(pct((F(*r) / F(*w) - 1) * 100), "used the wrong result as the base"), (pct((F(*r) - F(*w)) * 100), "subtracted the fractions"), (pct(100 - e), "gave the wrong result as a percentage"), (pct(e / 2), "halved"), (pct(e + 4), "slipped by 4")],
            f"Wrong/Right = ({w[0]}/{w[1]}) ÷ ({r[0]}/{r[1]}) = {fr(F(*w) / F(*r))}; error = {num(e)}%.", dict(w=list(w), r=list(r)))
    for a, b in [(20, -10), (30, -20)]:
        net = (100 + a) * (100 + b) / F(100) - 100
        add("M12", "Area after two changes", "percentage", f"The length of a rectangle is increased by {a}% and its breadth decreased by {-b}%. By what percentage does the area change?", f"{num(abs(net))}% {'increase' if net > 0 else 'decrease'}",
            [(f"{num(a + b)}% increase", "added the rates"), (f"{num(abs(net))}% {'decrease' if net > 0 else 'increase'}", "got the direction wrong"), (f"{num(a - b)}% increase", "added the sizes of the changes"), (f"{num(abs(net) + 2)}% increase", "slipped by 2"),
             ("No change", "assumed the changes cancel")], f"Net = {a} + ({b}) + {a} × ({b})/100 = {num(net)}%.", dict(a=a, b=b))
    for c in [20, 10]:
        net = (1 + F(c, 100)) * (1 - F(c, 100)) * 100 - 100
        add("M13", "Same rate up and down", "percentage", f"A salary is cut by {c}% and the new salary is later raised by {c}%. What is the overall change?", f"{num(-net)}% decrease",
            [("No change", "assumed the changes cancel"), (f"{num(-net)}% increase", "got the direction wrong"), (f"{num(2 * c)}% decrease", "added the rates"), (f"{c}% decrease", "kept one change"), (f"{num(-net * 2)}% decrease", "doubled")],
            f"Net = −{c} + {c} − {c}²/100 = −{num(-net)}%.", dict(c=c))
    for V, r, n in [(50000, 10, 3), (80000, 15, 2)]:
        v = V * F(100 - r, 100) ** n
        add("M14", "Depreciation", "amount", f"A machine worth {inr(V)} loses {r}% of its value every year. What will it be worth after {n} years?", inr(v),
            [(inr(V * F(100 - r * n, 100)), "used simple depreciation"), (inr(V * F(100 - r, 100)), "stopped after one year"), (inr(V - v), "gave the loss"), (inr(V * F(100 + r, 100) ** n), "increased instead"),
             (inr(V * F(100 - r, 100) ** (n - 1)), "counted one year less")], f"{V} × (1 − {r}/100)^{{{n}}} = {inr(v)}.", dict(V=V, r=r, n=n))
    for r, extra, money in [(20, 5, 400), (25, 4, 480)]:
        newp = F(money * r, 100 * extra); old = newp * 100 / (100 - r)
        add("M15", "Price fall, more quantity", "amount", f"A fall of {r}% in the price of sugar lets a buyer get {extra} kg more for {inr(money)}. What was the original price per kg?", inr(old),
            [(inr(newp), "gave the reduced price"), (inr(F(money, extra)), "divided the money by the extra kg"), (inr(newp * (100 + r) / 100), "added " + str(r) + "% to the new price"), (inr(old + newp), "added both prices"), (inr(old * 2), "doubled")],
            f"Saving = {r}% of {money} = {num(F(money * r, 100))}, which buys {extra} kg → new price {num(newp)}; original = {num(newp)} × 100/{100 - r} = {inr(old)}.", dict(r=r, extra=extra, money=money))
    for sp, ii, ie in [(75, 20, 10), (80, 15, 10)]:
        S0 = 100 - sp; S1 = 100 * (1 + F(ii, 100)) - sp * (1 + F(ie, 100)); ch = (S1 - S0) / S0 * 100
        add("M16", "Change in savings", "percentage", f"A man spends {sp}% of his income. His income rises by {ii}% and his spending by {ie}%. By what percentage do his savings rise?", pct(ch),
            [(pct(ii - ie), "subtracted the rates"), (pct(ii), "used the income rise"), (pct(F(ii + ie, 2)), "averaged the rates"), (pct(S1 - S0), "gave the rise in points of income"), (pct(ch / 2), "halved")],
            f"Take income 100: savings {S0}. New income {num(100 + ii)}, spending {num(sp * (1 + F(ie, 100)))}, savings {num(S1)}; rise = {num(ch)}%.", dict(sp=sp, ii=ii, ie=ie))
    for a, b in [(50, 25), (20, 60)]:
        v = F(100 + a, 100 + b) * 100
        add("M17", "Compare two to a third", "percentage", f"Two numbers are {a}% and {b}% more than a third number. The first number is what percentage of the second?", pct(v),
            [(pct(F(a * 100, b)), "compared the rates"), (pct(100 + a - b), "subtracted the rates"), (pct(F(100 + b, 100 + a) * 100), "inverted"), (pct(v - 100 if v > 100 else 100 - v), "gave only the difference"), (pct(v + 5), "slipped by 5")],
            f"(100 + {a}) / (100 + {b}) × 100 = {num(v)}%.", dict(a=a, b=b))
    for e, m, both in [(30, 25, 10), (35, 40, 15)]:
        v = 100 - (e + m - both)
        add("M18", "Failed in subjects", "percentage", f"In an exam {e}% of the candidates failed in English, {m}% failed in Maths and {both}% failed in both. What percentage passed in both subjects?", pct(v),
            [(pct(100 - e - m), "did not add back the 'both' group"), (pct(e + m - both), "gave those who failed in at least one"), (pct(100 - e - m - both), "subtracted the 'both' group"), (pct(both), "gave those who failed in both"), (pct(v + 5), "slipped by 5")],
            f"Failed in at least one = {e} + {m} − {both} = {e + m - both}%; passed both = {v}%.", dict(e=e, m=m, both=both))
    for r in [25, 60]:
        v = F(r * 100, 100 + r)
        add("M19", "Back to the original price", "percentage", f"After a price is raised by {r}%, by what percentage must the new price be lowered to bring it back to the original?", pct(v),
            [(pct(r), "used the same rate"), (pct(F(r * 100, 100 - r)) if r < 100 else pct(r * 2), "used 100 − r as base"), (pct(F(r, 2)), "halved"), (pct(100 - v), "gave the remaining fraction"), (pct(v - 5), "slipped by 5")],
            f"Lower by r/(100 + r) × 100 = {num(v)}%.", dict(r=r))
    for a, b in [(25, 20), (20, 25)]:
        v = F(100 - a, 100) * F(100 + b, 100) * 100
        add("M20", "Chain of comparisons", "percentage", f"P's income is {a}% less than Q's, and Q's income is {b}% more than R's. P's income is what percentage of R's?", pct(v),
            [(pct(100 - a + b), "added the rates"), (pct(100 - a - b), "subtracted both"), (pct(F(100 + a, 100) * F(100 - b, 100) * 100), "swapped the directions"), (pct(100), "assumed they cancel"), (pct(v + 5), "slipped by 5"), (pct(100 - a), "ignored the Q-to-R step"), (pct(100 + b), "ignored the P-to-Q step")],
            f"P = {num(F(100 - a, 100))} × {num(F(100 + b, 100))} R = {num(v / 100)} R → {num(v)}%.", dict(a=a, b=b))
    # ---------------- difficult ----------------
    for ch, final in [((20, -25, 10), 1980), ((-10, 20, -15), 9180)]:
        f = 1
        for c in ch: f *= F(100 + c, 100)
        o = F(final) / f
        add("D1", "Original from three changes", "amount", f"A price goes through three changes: {', then '.join(f'{abs(c)}% {chr(8593) if False else ('up' if c > 0 else 'down')}' for c in ch)}. The final price is {inr(final)}. What was the original price?", inr(o),
            [(inr(final * F(100 - sum(ch), 100)), "added the rates"), (inr(final * F(100, 100 + sum(ch))), "used the net of the rates"), (inr(final), "assumed no net change"), (inr(o * 2), "doubled"), (inr(final * f), "applied the changes again"), (inr(o + 100), "slipped by 100"), (inr(o - 100), "slipped by 100")],
            f"Final = original × {' × '.join(num(F(100 + c, 100)) for c in ch)} = original × {num(f)} → original = {inr(o)}.", dict(ch=list(ch), final=final))
    for inv, p, m in [(10, 55, 1800), (20, 60, 2400)]:
        T = F(m * 100 * 100, (2 * p - 100) * (100 - inv))
        add("D2", "Election with invalid votes", "number", f"In an election {inv}% of the votes were invalid. Of the valid votes, the winner got {p}% and won by {ind(m)} votes. How many votes were cast?", ind(T),
            [(ind(F(m * 100, 2 * p - 100)), "forgot the invalid votes"), (ind(F(m * 100, 2 * p - 100) * F(100 + inv, 100)), "added " + str(inv) + "% instead of dividing"), (ind(F(m * 100, p)), "took the margin as the winner's share"),
             (ind(T * (100 - inv) / 100), "gave the valid votes"), (ind(T / 2), "halved"), (ind(T + m), "added the margin"), (ind(m * 10), "multiplied the margin by 10")], f"Margin = ({2 * p - 100}% of valid) = {m} → valid = {num(F(m * 100, 2 * p - 100))}; total = valid ÷ {num(F(100 - inv, 100))} = {num(T)}.", dict(inv=inv, p=p, m=m))
    for pm, A, Ash, B in [(40, 28, 24, 52), (35, 23, 36, 45)]:
        M = bf(lambda M: M * A % 100 == 0 and M * pm % 100 == 0 and M * pm // 100 - M * A // 100 == Ash, 1, 5000)
        add("D3", "Pass mark and another score", "number", f"The pass mark in a test is {pm}%. A student who scores {A}% fails by {Ash} marks. How many marks does a student who scores {B}% get?", num(M * B // 100),
            [(num(M), "gave the maximum marks"), (num(M * pm // 100), "gave the pass mark"), (num(M * B // 100 - Ash), "subtracted the shortfall"), (num(B * Ash // (pm - A)), "scaled the shortfall wrongly"), (num(M * B // 100 + Ash), "added the shortfall"), (num(M * A // 100), "gave the first student's marks"), (num(M * (B - pm) // 100), "gave only the marks above the pass mark")],
            f"({pm} − {A})% of max = {Ash} → max = {M}; {B}% of {M} = {M * B // 100}.", dict(pm=pm, A=A, Ash=Ash, B=B))
    for W, wf, wd in [(100, 80, 20), (60, 90, 10)]:
        d = F(W * (100 - wf), 100 - wd)
        add("D4", "Water content (hidden trap)", "kg", f"Fresh grapes contain {wf}% water and dried grapes contain {wd}% water. How many kg of dried grapes can be made from {W} kg of fresh grapes?", unit(d, "kg"),
            [(unit(F(W * wd, 100), "kg"), "kept " + str(wd) + "% of the weight"), (unit(F(W * (100 - wf), 100), "kg"), "gave the dry matter only"), (unit(W - F(W * (wf - wd), 100), "kg"), "subtracted the drop in water percentage"),
             (unit(d * 2, "kg"), "doubled"), (unit(F(W * wd, wf), "kg"), "scaled by the water percentages"), (unit(W * F(100 - wd, 100), "kg"), "kept " + str(100 - wd) + "% of the weight"), (unit(F(W, 10), "kg"), "kept one-tenth")], f"Pulp stays: {100 - wf}% of {W} = {num(F(W * (100 - wf), 100))} kg = {100 - wd}% of the dried grapes → {num(d)} kg.", dict(W=W, wf=wf, wd=wd))
    for a in [10, 50]:
        net = F((100 + a) * (100 - a), 100) - 100
        add("D5", "Up and down by the same rate (trap)", "percentage", f"A share price rises {a}% one day and falls {a}% the next. What is the net change over the two days?", f"{num(-net)}% loss",
            [("No change", "assumed the changes cancel"), (f"{num(-net)}% gain", "got the direction wrong"), (f"{a}% loss", "kept one change"), (f"{num(-2 * net)}% loss", "doubled"), (f"{num(2 * a)}% loss", "added the rates")],
            f"Net = (1 + {a}/100)(1 − {a}/100) − 1 = −{num(-net)}%.", dict(a=a))

def _net(*rates):
    v = F(1)
    for r in rates: v *= F(100 + r, 100)
    return (v - 1) * 100
def _chg(net, word=("increase", "decrease")):
    return "No change" if net == 0 else f"{num(abs(net))}% {word[0] if net > 0 else word[1]}"
SOLVE = {
    "E1": lambda p: F(p["p"] * p["n"], 100),
    "E2": lambda p: pct(F(p["b"], p["a"]) * 100),
    "E3": lambda p: p["n"] + F(p["n"] * p["p"], 100),
    "E4": lambda p: p["n"] - F(p["n"] * p["p"], 100),
    "E5": lambda p: pct(F(p["a"], p["b"]) * 100),
    "M1": lambda p: bf(lambda x: x * (100 - p["p"]) == p["k"] * 100),
    "M2": lambda p: {"pctof": F(p["v"]).limit_denominator(1000)},
    "M3": lambda p: _chg(_net(p["a"], -p["b"])),
    "M4": lambda p: ind(p["P"] * (1 + F(p["r"], 100)) ** p["yrs_"]),
    "M5": lambda p: pct((1 - 1 / (1 + F(p["r"], 100))) * 100),
    "M6": lambda p: pct((1 - F(100, 100 + p["p"])) * 100),
    "M7": lambda p: ind(bf(lambda T: T * (2 * p["p"] - 100) == p["m"] * 100, 1, 10**6)),
    "M8": lambda p: bf(lambda M: M * (p["p2"] - p["p1"]) == 100 * (p["short"] + p["over"]), 1, 5000),
    "M9": lambda p: next((a, b) for a in range(1, 100) for b in range(1, 100) if a * p["x"] == b * p["y"] and gcd(a, b) == 1),
    "M10": lambda p: inr(F(p["left"]) / (F(100 - p["a"], 100) * F(100 - p["b"], 100))),
    "M11": lambda p: pct((F(*p["r"]) - F(*p["w"])) / F(*p["r"]) * 100),
    "M12": lambda p: _chg(_net(p["a"], p["b"])),
    "M13": lambda p: _chg(_net(-p["c"], p["c"])),
    "M14": lambda p: inr(p["V"] * F(100 - p["r"], 100) ** p["n"]),
    "M15": lambda p: inr(next(F(o, 100) for o in range(1, 100000) if F(p["money"] * 100, o) * 100 / (100 - p["r"]) - F(p["money"] * 100, o) == p["extra"])),
    "M16": lambda p: pct(((100 * (1 + F(p["ii"], 100)) - p["sp"] * (1 + F(p["ie"], 100))) / (100 - p["sp"]) - 1) * 100),
    "M17": lambda p: pct(F(100 + p["a"], 100 + p["b"]) * 100),
    "M18": lambda p: pct(100 - p["e"] - p["m"] + p["both"]),
    "M19": lambda p: pct(F(p["r"], 100 + p["r"]) * 100),
    "M20": lambda p: pct(F(100 - p["a"], 100) * F(100 + p["b"], 100) * 100),
    "D1": lambda p: inr(F(p["final"]) / (1 + _net(*p["ch"]) / 100)),
    "D2": lambda p: ind(bf(lambda T: T * (100 - p["inv"]) * (2 * p["p"] - 100) == p["m"] * 100 * 100, 1, 10**6)),
    "D3": lambda p: (lambda M: M * p["B"] // 100)(bf(lambda M: M * (p["pm"] - p["A"]) == 100 * p["Ash"], 1, 5000)),
    "D4": lambda p: unit(F(p["W"] * (100 - p["wf"]), 100) * 100 / (100 - p["wd"]), "kg"),
    "D5": lambda p: f"{num(-_net(p['a'], -p['a']))}% loss",
}
