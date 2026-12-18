from qengine import *
NAME, SHORT = "Discount", "discount"
PATTERN = ("No pattern in this paper: 2024 Slot 1 QA has no discount question. This set follows the syllabus and the usual CET level: "
           "marked price, single and successive discounts, mark-up with discount, 'buy x get y free' and the discount that still leaves a profit.")
def bf(cond, lo=1, hi=100000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    for m, d in [(1250, 12), (2400, 15)]:
        v = F(m * (100 - d), 100)
        add("E1", "SP after a discount", "amount", f"A jacket is marked at {inr(m)} and sold at a {d}% discount. What is its selling price?", inr(v),
            [(inr(m - d), "subtracted the rate as rupees"), (inr(F(m * d, 100)), "gave the discount"), (inr(F(m * (100 + d), 100)), "added instead"), (inr(v + 50), "slipped by 50"), (inr(v - 50), "slipped by 50")],
            f"{m} × {100 - d}/100 = {inr(v)}.", dict(m=m, d=d))
    for m, s in [(800, 680), (1500, 1260)]:
        v = F(m - s, m) * 100
        add("E2", "Discount rate", "percentage", f"An article marked at {inr(m)} is sold for {inr(s)}. What is the rate of discount?", pct(v),
            [(pct(F(m - s, s) * 100), "used the SP as the base"), (pct(F(s, m) * 100), "gave the SP as % of MP"), (pct(F(m - s, 10)), "divided the discount by 10"), (pct(v + 5), "slipped by 5"), (pct(v - 5), "slipped by 5")],
            f"Discount {m - s} on {m} = {num(v)}%.", dict(m=m, s=s))
    for s, d in [(720, 10), (1530, 15)]:
        v = F(s * 100, 100 - d)
        add("E3", "MP from SP", "amount", f"After a {d}% discount a lamp sells for {inr(s)}. What is its marked price?", inr(v),
            [(inr(F(s * (100 + d), 100)), "added " + str(d) + "% to the SP"), (inr(s + d), "added the rate as rupees"), (inr(F(s * (100 - d), 100)), "took " + str(d) + "% off again"), (inr(v + 100), "slipped by 100"), (inr(v - 100), "slipped by 100"), (inr(v + 200), "slipped by 200"), (inr(s + s * d // 100 // 10 * 10), "added " + str(d) + "% of the SP, rounded")],
            f"MP = {s} × 100/{100 - d} = {inr(v)}.", dict(s=s, d=d))
    for a, b in [(20, 10), (25, 20)]:
        v = a + b - F(a * b, 100)
        add("E4", "Two successive discounts", "percentage", f"What single discount is equal to successive discounts of {a}% and {b}%?", pct(v),
            [(pct(a + b), "added the rates"), (pct(a + b + F(a * b, 100)), "added the product term"), (pct(F(a + b, 2)), "averaged"), (pct(a * b // 10), "multiplied the rates"), (pct(v - 1), "slipped by 1")],
            f"{a} + {b} − {a} × {b}/100 = {num(v)}%.", dict(a=a, b=b))
    for x, y in [(3, 1), (4, 1)]:
        v = F(y * 100, x + y)
        add("E5", "Buy x get y free", "percentage", f"A shop offers 'buy {x}, get {y} free'. What is the effective discount?", pct(v),
            [(pct(F(y * 100, x)), "divided by the items paid for"), (pct(y * 10), "took 10% per free item"), (pct(F(x * 100, x + y)), "gave the paid share"), (pct(v + 5), "slipped by 5"), (pct(v * 2), "doubled")],
            f"{y} free out of {x + y} items → {num(v)}%.", dict(x=x, y=y))
    # ---------------- medium ----------------
    for c, mu, d in [(800, 25, 10), (1200, 40, 20)]:
        s = c * F(100 + mu, 100) * F(100 - d, 100); v = (s - c) / c * 100
        add("M1", "Mark up then discount", "percentage", f"A trader marks his goods {mu}% above cost and allows a {d}% discount. What is his profit percentage?", pct(v),
            [(pct(mu - d), "subtracted the rates"), (pct(mu - d + F(mu * d, 100)), "added the product term"), (pct(v * 2), "doubled"), (pct(mu - F(d, 2)), "halved the discount"), (pct(v + 2), "slipped by 2"), (pct(mu + d), "added the rates")],
            f"Take cost 100: MP {100 + mu}, SP {num(F((100 + mu) * (100 - d), 100))}; profit {num(v)}%.", dict(c=c, mu=mu, d=d))
    for d, g in [(10, 17), (20, 20)]:
        v = F(100 + g, 100 - d) * 100 - 100
        add("M2", "How much to mark up", "percentage", f"A shopkeeper wants a {g}% profit after giving a {d}% discount. By what percentage above cost should he mark his goods?", pct(v),
            [(pct(g + d), "added the rates"), (pct(g + d + F(g * d, 100)), "added the product term"), (pct(F(100 + g, 100 + d) * 100 - 100), "divided by (100 + d)"), (pct(v + 5), "slipped by 5"), (pct(g), "used the profit only")],
            f"MP × {num(F(100 - d, 100))} = {num(F(100 + g, 100))} × cost → MP = {num(F(100 + g, 100 - d))} × cost; mark up {num(v)}%.", dict(d=d, g=g))
    for m, a, b, c in [(5000, 20, 10, 5), (8000, 25, 20, 10)]:
        v = m * F(100 - a, 100) * F(100 - b, 100) * F(100 - c, 100)
        add("M3", "Three successive discounts", "amount", f"A TV marked at {inr(m)} is sold after successive discounts of {a}%, {b}% and {c}%. What is the selling price?", inr(v),
            [(inr(m * F(100 - a - b - c, 100)), "added the discounts"), (inr(m * F(100 - a, 100) * F(100 - b, 100)), "missed the last discount"), (inr(m - v), "gave the total discount"), (inr(v + 100), "slipped by 100"), (inr(v - 100), "slipped by 100")],
            f"{m} × {num(F(100 - a, 100))} × {num(F(100 - b, 100))} × {num(F(100 - c, 100))} = {inr(v)}.", dict(m=m, a=a, b=b, c=c))
    for c, d, g in [(450, 10, 20), (600, 25, 20)]:
        m = c * F(100 + g, 100 - d)
        add("M4", "MP from cost, discount and gain", "amount", f"An article costs {inr(c)}. What must be its marked price so that after a {d}% discount there is still a {g}% profit?", inr(m),
            [(inr(c * F(100 + g + d, 100)), "added the rates"), (inr(c * F(100 + g, 100)), "ignored the discount"), (inr(c * F(100 + g, 100) * F(100 + d, 100)), "added " + str(d) + "% on top"), (inr(m + 50), "slipped by 50"), (inr(m - 50), "slipped by 50")],
            f"SP = {num(c * F(100 + g, 100))}; MP = SP × 100/{100 - d} = {inr(m)}.", dict(c=c, d=d, g=g))
    for m, a, b in [(2000, 10, 15), (6000, 20, 10)]:
        v1 = m * F(100 - a - b, 100); v2 = m * F(100 - a, 100) * F(100 - b, 100)
        add("M5", "Single vs successive", "amount", f"On a bill of {inr(m)}, how much more does a customer pay with successive discounts of {a}% and {b}% than with a single discount of {a + b}%?", inr(v2 - v1),
            [(inr(F(m * (a + b), 100)), "gave the single discount"), ("Rs 0", "assumed they are equal"), (inr(F(m * a * b, 100)), "forgot one factor of 100"), (inr((v2 - v1) * 2), "doubled"), (inr(v2 - v1 + 10), "slipped by 10")],
            f"Gap = {a} × {b}/100 = {num(F(a * b, 100))}% of {m} = {inr(v2 - v1)}.", dict(m=m, a=a, b=b))
    for d, g in [(20, 28), (10, 26)]:
        v = F(100 + g, 100 - d) * 100 - 100
        add("M6", "Cost as % of marked price", "percentage", f"After a {d}% discount on the marked price, a seller still gains {g}%. By what percentage is the marked price above the cost?", pct(v),
            [(pct(g + d), "added the rates"), (pct(F(100 - d, 100 + g) * 100), "inverted the ratio"), (pct(v - 10), "slipped by 10"), (pct(g), "gave the gain"), (pct(F(g + d, 2)), "averaged")],
            f"MP/CP = {num(F(100 + g, 100))}/{num(F(100 - d, 100))} = {num(F(100 + g, 100 - d))} → {num(v)}% above cost.", dict(d=d, g=g))
    for m, s in [(1000, 720), (2500, 1800)]:
        b = bf(lambda b: m * (100 - 10) * (100 - b) == s * 10000, 1, 100)
        add("M7", "Missing second discount", "percentage", f"A bag marked at {inr(m)} is sold for {inr(s)} after two successive discounts. The first is 10%. What is the second?", pct(b),
            [(pct(F(m - s, m) * 100 - 10), "subtracted the first from the total"), (pct(F(m - s, m) * 100), "gave the total discount"), (pct(b + 2), "slipped by 2"), (pct(b * 2), "doubled"), (pct(10), "repeated the first")],
            f"After 10%: {num(m * F(9, 10))}; second discount = {num(m * F(9, 10) - s)}/{num(m * F(9, 10))} = {b}%.", dict(m=m, s=s))
    for x, y, pay in [(5, 1, 750), (3, 2, 1200)]:
        each = F(pay, x)
        add("M8", "Free items: price per item", "amount", f"Under a 'buy {x}, get {y} free' offer, a customer pays {inr(pay)} and takes home {x + y} identical shirts. What is the effective price per shirt?", inr(F(pay, x + y)),
            [(inr(each), "divided by the shirts paid for"), (inr(F(pay, y)), "divided by the free shirts"), (inr(F(pay, x + y) + 10), "slipped by 10"), (inr(pay), "gave the bill"), (inr(F(pay, x + y) - 10), "slipped by 10")],
            f"{inr(pay)} ÷ {x + y} shirts = {inr(F(pay, x + y))}.", dict(x=x, y=y, pay=pay))
    for c, mu, s in [(500, 40, 630), (1200, 50, 1530)]:
        m = c * F(100 + mu, 100); d = (m - s) / m * 100
        add("M9", "Discount from cost, mark-up and SP", "percentage", f"An item costs {inr(c)} and is marked {mu}% above cost. It is sold for {inr(s)}. What discount was given?", pct(d),
            [(pct((m - s) / c * 100), "used cost as the base"), (pct(mu - F(s - c, c) * 100), "subtracted the rates"), (pct(F(m - s, s) * 100), "used SP as the base"), (pct(d + 5), "slipped by 5"), (pct(d - 5), "slipped by 5")],
            f"MP = {num(m)}; discount {num(m - s)} on {num(m)} = {num(d)}%.", dict(c=c, mu=mu, s=s))
    for d1, d2 in [(20, 25), (20, 40)]:
        v = (1 - F(100 - d2, 100 - d1)) * 100 if False else F(d2 - d1, 100 - d1) * 100
        add("M10", "Raising an existing discount", "percentage", f"A shop raises its discount from {d1}% to {d2}%. By what percentage does the selling price fall?", pct(v),
            [(pct(d2 - d1), "subtracted the rates"), (pct(F(d2 - d1, d2) * 100), "used the new discount as base"), (pct(F(d2 - d1, 100 - d2) * 100), "used the new price as base"), (pct(v + 2), "slipped by 2"), (pct(v * 2), "doubled")],
            f"SP falls from {100 - d1} to {100 - d2}: {d2 - d1}/{100 - d1} = {num(v)}%.", dict(d1=d1, d2=d2))
    for mu, l in [(50, 10), (40, 16)]:
        d = (1 - F(100 - l, 100 + mu)) * 100
        add("M11", "Discount that gives a loss", "percentage", f"Goods are marked {mu}% above cost. What discount on the marked price would cause a {l}% loss?", pct(d),
            [(pct(mu + l), "added the rates"), (pct(F(mu + l, 100 + l) * 100), "used (100 + l) as base"), (pct(mu), "removed only the mark-up"), (pct(d + 5), "slipped by 5"), (pct(d - 5), "slipped by 5")],
            f"MP {100 + mu}, SP {100 - l} → discount {mu + l}/{100 + mu} = {num(d)}%.", dict(mu=mu, l=l))
    for m, a, b, extra in [(4000, 10, 20, 5), (5000, 20, 10, 4)]:
        v = m * F(100 - a, 100) * F(100 - b, 100) * F(100 - extra, 100)
        add("M12", "Festival offer on top", "amount", f"A phone is marked at {inr(m)}. The shop gives {a}% off, then a further {b}% off, and a {extra}% cash discount on the result. What does a cash buyer pay?", inr(v),
            [(inr(m * F(100 - a - b - extra, 100)), "added all the discounts"), (inr(m * F(100 - a, 100) * F(100 - b, 100)), "forgot the cash discount"), (inr(v + 100), "slipped by 100"), (inr(m - v), "gave the total discount"), (inr(v - 100), "slipped by 100")],
            f"{m} × {num(F(100 - a, 100))} × {num(F(100 - b, 100))} × {num(F(100 - extra, 100))} = {inr(v)}.", dict(m=m, a=a, b=b, extra=extra))
    for g in [(10, 20), (20, 25)]:
        v = (1 - F(100 - g[0], 100) * F(100 - g[1], 100)) * 100
        add("M13", "Equivalent single discount from a series", "percentage", f"A wholesaler gives a retailer a trade discount of {g[0]}% and then a {g[1]}% quantity discount. What is the overall discount?", pct(v),
            [(pct(sum(g)), "added the rates"), (pct(sum(g) + F(g[0] * g[1], 100)), "added the product term"), (pct(F(100 - g[0], 100) * F(100 - g[1], 100) * 100), "gave the price left"), (pct(v - 2), "slipped by 2"), (pct(v + 3), "slipped by 3")],
            f"{g[0]} + {g[1]} − {g[0]} × {g[1]}/100 = {num(v)}%.", dict(g=list(g)))
    for c, mu, d in [(640, 25, 12), (900, 20, 15)]:
        m = c * F(100 + mu, 100); s = m * F(100 - d, 100)
        add("M14", "Profit in rupees", "amount", f"A watch costs a dealer {inr(c)}. He marks it {mu}% above cost and gives a {d}% discount. How much profit does he make?", inr(s - c),
            [(inr(c * F(mu - d, 100)), "subtracted the rates"), (inr(m - c), "ignored the discount"), (inr(s), "gave the SP"), (inr(m - s), "gave the discount"), (inr(s - c + 10), "slipped by 10")],
            f"MP {num(m)}; SP {num(s)}; profit {inr(s - c)}.", dict(c=c, mu=mu, d=d))
    for m, d, g in [(1600, 25, 20), (1350, 20, 20)]:
        s = m * F(100 - d, 100); c = s * F(100, 100 + g)
        add("M15", "Cost from MP, discount and gain", "amount", f"A suitcase marked {inr(m)} is sold at a {d}% discount, which still gives a {g}% profit. What did it cost?", inr(c),
            [(inr(s * F(100 - g, 100)), "took " + str(g) + "% off the SP"), (inr(m * F(100 - d - g, 100)), "took both rates off the MP"), (inr(s), "gave the SP"), (inr(c + 50), "slipped by 50"), (inr(c - 50), "slipped by 50")],
            f"SP = {num(s)}; cost = {num(s)} × 100/{100 + g} = {inr(c)}.", dict(m=m, d=d, g=g))
    for x, y, mu in [(4, 1, 40), (3, 1, 60)]:
        v = F(100 + mu, 100) * F(x, x + y) * 100 - 100
        add("M16", "Free item with a mark-up", "percentage", f"A shop marks goods {mu}% above cost and runs a 'buy {x}, get {y} free' offer. What is its profit percentage on such a sale?", pct(v),
            [(pct(mu - F(y * 100, x + y)), "subtracted the discount from the mark-up"), (pct(mu - F(y * 100, x)), "used the paid items as the base"), (pct(mu), "ignored the free item"), (pct(v + 4), "slipped by 4"), (pct(v - 4), "slipped by 4")],
            f"For {x + y} items costing {x + y} × 100, he gets {x} × {100 + mu} = {x * (100 + mu)}; profit {num(v)}%.", dict(x=x, y=y, mu=mu))
    for m, s1, s2 in [(2000, 1600, 1400), (3000, 2400, 2250)]:
        v = F(s1 - s2, s1) * 100
        add("M17", "Second sale price cut", "percentage", f"A coat marked {inr(m)} was first sold at {inr(s1)} and later at {inr(s2)}. By what percentage was the first sale price cut?", pct(v),
            [(pct(F(s1 - s2, m) * 100), "used the MP as base"), (pct(F(s1 - s2, s2) * 100), "used the new price as base"), (pct(F(m - s2, m) * 100), "gave the total discount"), (pct(v + 2), "slipped by 2"), (pct(v * 2), "doubled")],
            f"Cut {s1 - s2} on {s1} = {num(v)}%.", dict(m=m, s1=s1, s2=s2))
    for d, mu in [(15, 20), (25, 20)]:
        v = F(100 + mu, 100) * F(100 - d, 100) * 100 - 100
        add("M18", "Profit or loss after discount", "percentage", f"A seller marks a chair {mu}% above cost and allows a {d}% discount. What is the result?", (f"{num(abs(v))}% {'profit' if v > 0 else 'loss'}" if v else "No profit, no loss"),
            [(f"{num(abs(mu - d))}% {'profit' if mu > d else 'loss'}" if mu != d else "No profit, no loss", "subtracted the rates"), (f"{num(abs(v))}% {'loss' if v > 0 else 'profit'}", "got the direction wrong"), (f"{num(F(mu * d, 100))}% loss", "kept only the product term"),
             (f"{num(abs(v) + 2)}% {'profit' if v > 0 else 'loss'}", "slipped by 2"), (f"{num(abs(v) * 2)}% {'profit' if v > 0 else 'loss'}", "doubled")],
            f"{mu} − {d} − {mu} × {d}/100 = {num(v)}%.", dict(d=d, mu=mu))
    for m1, d1, m2, d2 in [(1200, 25, 1000, 8), (2500, 30, 2000, 12)]:
        a, b = m1 * F(100 - d1, 100), m2 * F(100 - d2, 100)
        add("M19", "Compare two offers", "amount", f"Shop A sells a mixer marked {inr(m1)} at {d1}% off; shop B sells the same mixer marked {inr(m2)} at {d2}% off. How much cheaper is the better offer?", inr(abs(a - b)),
            [(inr(abs(m1 - m2)), "compared marked prices"), (inr(abs(F(m1 * d1 - m2 * d2, 100))), "compared the discounts"), (inr(min(a, b)), "gave the better price"), (inr(abs(a - b) + 20), "slipped by 20"), (inr(abs(a - b) * 2), "doubled")],
            f"A: {num(a)}; B: {num(b)}; gap {inr(abs(a - b))}.", dict(m1=m1, d1=d1, m2=m2, d2=d2))
    for g in [20, 25]:
        d = F(g * 100, 100 + g)
        add("M20", "Discount that wipes out a mark-up", "percentage", f"A shopkeeper marks goods {g}% above cost. What discount will make him sell at cost price?", pct(d),
            [(pct(g), "used the same rate"), (pct(F(g * 100, 100 - g)), "used (100 − g) as base"), (pct(F(g, 2)), "halved"), (pct(d + 4), "slipped by 4"), (pct(100 - d), "gave the SP as % of MP")],
            f"Discount = {g}/{100 + g} × 100 = {num(d)}%.", dict(g=g))
    # ---------------- difficult ----------------
    for d1, d2, gap in [(10, 20, 150), (15, 25, 240)]:
        m = F(gap * 100, d2 - d1)
        add("D1", "MP from the gap between two discounts", "amount", f"Selling a cycle at a {d1}% discount brings {inr(gap)} more than selling it at a {d2}% discount. What is its marked price?", inr(m),
            [(inr(F(gap * 100, d2 + d1)), "added the rates"), (inr(F(gap * 100, d1)), "used one rate"), (inr(m * F(100 - d1, 100)), "gave the first SP"), (inr(m + 100), "slipped by 100"), (inr(m * 2), "doubled")],
            f"({d2} − {d1})% of MP = {gap} → MP = {inr(m)}.", dict(d1=d1, d2=d2, gap=gap))
    for c, mu, d, ga in [(1000, 30, 10, 0), (800, 50, 20, 0)]:
        s1 = c * F(100 + mu, 100) * F(100 - d, 100); g1 = (s1 - c) / c * 100
        extra = 5
        s2 = c * F(100 + mu, 100) * F(100 - d - extra, 100); g2 = (s2 - c) / c * 100
        add("D2", "Effect of a bigger discount on profit", "percentage", f"A trader marks goods {mu}% above cost and gives {d}% off. If he raises the discount to {d + extra}%, by how many percentage points does his profit rate fall?", num(g1 - g2),
            [(num(extra), "assumed a point-for-point drop"), (num(F(extra * (100 + mu), 100) + 1), "slipped by 1"), (num(g1), "gave the old profit"), (num(g2), "gave the new profit"), (num((g1 - g2) * 2), "doubled")],
            f"Each 1% of MP = {num(F(100 + mu, 100))}% of cost; {extra} points × {num(F(100 + mu, 100))} = {num(g1 - g2)} points.", dict(c=c, mu=mu, d=d, extra=extra))
    for x, y, d in [(3, 1, 10), (4, 1, 5)]:
        v = (1 - F(x, x + y) * F(100 - d, 100)) * 100
        add("D3", "Free item plus a further discount", "percentage", f"A store gives 'buy {x}, get {y} free' and also {d}% off the bill. What is the effective discount on the total marked price?", pct(v),
            [(pct(F(y * 100, x + y) + d), "added the discounts"), (pct(F(y * 100, x) + d), "used the paid items as base"), (pct(F(y * 100, x + y)), "ignored the extra " + str(d) + "%"), (pct(v + 3), "slipped by 3"), (pct(v - 3), "slipped by 3")],
            f"Pays {x} × MP × {num(F(100 - d, 100))} for {x + y} items → {num(F(x, x + y) * F(100 - d, 100) * 100)}% of MP; discount {num(v)}%.", dict(x=x, y=y, d=d))
    for d, g, sp in [(20, 25, 1600), (10, 20, 2700)]:
        m = F(sp * 100, 100 - d); c = F(sp * 100, 100 + g)
        add("D4", "Mark-up from discount and gain", "percentage", f"A watch sold for {inr(sp)} after a {d}% discount gives a {g}% profit. By what percentage was the watch marked above its cost?", pct((m - c) / c * 100),
            [(pct(g + d), "added the rates"), (pct((m - sp) / sp * 100), "compared MP with SP"), (pct(g), "gave the profit"), (pct((m - c) / m * 100), "used MP as the base"), (pct((m - c) / c * 100 + 5), "slipped by 5")],
            f"MP = {num(m)}, cost = {num(c)}; mark-up = {num(m - c)}/{num(c)} = {num((m - c) / c * 100)}%.", dict(d=d, g=g, sp=sp))
    for d1 in [(20, 20), (10, 10)]:
        v = 100 - F(100 - d1[0], 100) * F(100 - d1[1], 100) * 100
        add("D5", "Equal successive discounts (trap)", "percentage", f"A price is cut by {d1[0]}% and the new price is cut again by {d1[1]}%. What is the total discount on the original price?", pct(v),
            [(pct(2 * d1[0]), "added the rates"), (pct(d1[0]), "assumed the second cut changes nothing"), (pct(100 - v), "gave the price left"), (pct(2 * d1[0] + F(d1[0] ** 2, 100)), "added the square term"), (pct(v - 1), "slipped by 1")],
            f"{d1[0]} + {d1[1]} − {d1[0]} × {d1[1]}/100 = {num(v)}%.", dict(d1=list(d1)))

def _after(m, *ds):
    v = F(m)
    for d in ds: v *= F(100 - d, 100)
    return v
SOLVE = {
    "E1": lambda p: inr(_after(p["m"], p["d"])),
    "E2": lambda p: pct(100 - F(p["s"] * 100, p["m"])),
    "E3": lambda p: inr(bf(lambda m: m * (100 - p["d"]) == p["s"] * 100, 1, 10**5)),
    "E4": lambda p: pct(100 - _after(100, p["a"], p["b"])),
    "E5": lambda p: pct(F(p["y"] * 100, p["x"] + p["y"])),
    "M1": lambda p: pct(_after(100 + p["mu"], p["d"]) - 100),
    "M2": lambda p: pct(next(F(x, 100) for x in range(0, 20000) if _after(100 + F(x, 100), p["d"]) == 100 + p["g"])),
    "M3": lambda p: inr(_after(p["m"], p["a"], p["b"], p["c"])),
    "M4": lambda p: inr(F(p["c"] * (100 + p["g"]), 100) / F(100 - p["d"], 100)),
    "M5": lambda p: inr(_after(p["m"], p["a"], p["b"]) - _after(p["m"], p["a"] + p["b"])),
    "M6": lambda p: pct(F(100 + p["g"], 100 - p["d"]) * 100 - 100),
    "M7": lambda p: pct(bf(lambda b: _after(p["m"], 10, b) == p["s"], 1, 100)),
    "M8": lambda p: inr(F(p["pay"], p["x"] + p["y"])),
    "M9": lambda p: pct(100 - F(p["s"] * 100, 1) / (p["c"] * F(100 + p["mu"], 100))),
    "M10": lambda p: pct(100 - F(100 - p["d2"], 100 - p["d1"]) * 100),
    "M11": lambda p: pct(100 - F(100 - p["l"], 100 + p["mu"]) * 100),
    "M12": lambda p: inr(_after(p["m"], p["a"], p["b"], p["extra"])),
    "M13": lambda p: pct(100 - _after(100, *p["g"])),
    "M14": lambda p: inr(_after(p["c"] * F(100 + p["mu"], 100), p["d"]) - p["c"]),
    "M15": lambda p: inr(_after(p["m"], p["d"]) * 100 / (100 + p["g"])),
    "M16": lambda p: pct(F(p["x"] * (100 + p["mu"]), p["x"] + p["y"]) - 100),
    "M17": lambda p: pct(100 - F(p["s2"] * 100, p["s1"])),
    "M18": lambda p: (lambda v: f"{num(abs(v))}% {'profit' if v > 0 else 'loss'}" if v else "No profit, no loss")(_after(100 + p["mu"], p["d"]) - 100),
    "M19": lambda p: inr(abs(_after(p["m1"], p["d1"]) - _after(p["m2"], p["d2"]))),
    "M20": lambda p: pct(100 - F(100 * 100, 100 + p["g"])),
    "D1": lambda p: inr(bf(lambda m: m * (p["d2"] - p["d1"]) == p["gap"] * 100, 1, 10**5)),
    "D2": lambda p: (_after(100 + p["mu"], p["d"]) - _after(100 + p["mu"], p["d"] + p["extra"])),
    "D3": lambda p: pct(100 - _after(F(p["x"] * 100, p["x"] + p["y"]), p["d"])),
    "D4": lambda p: pct(F(p["sp"] * 100, 100 - p["d"]) / F(p["sp"] * 100, 100 + p["g"]) * 100 - 100),
    "D5": lambda p: pct(100 - _after(100, *p["d1"])),
}
