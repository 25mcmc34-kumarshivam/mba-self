from qengine import *
NAME, SHORT = "Profit & Loss", "profit_loss"
PATTERN = ("PYQ Q9, Q15, Q26 (3 marks): overall profit % when lots are sold at different margins, 'sell n items for Rs a at a loss — how many "
           "for Rs b to gain', and 'two buying rates, one selling rate, total gain → quantity'. Medium questions use these ideas in new "
           "structures plus false weights, equal selling prices, price gaps and chains of resale.")
def bf(cond, lo=1, hi=100000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    for c, s in [(640, 752), (1250, 1100)]:
        v = F(s - c, c) * 100
        add("E1", "Profit or loss %", "percentage", f"An article bought for {inr(c)} is sold for {inr(s)}. What is the {'profit' if s > c else 'loss'} percentage?", pct(abs(v)),
            [(pct(abs(F(s - c, s)) * 100), "used the selling price as the base"), (pct(abs(s - c) // 10), "divided the gain by 10"), (pct(F(s, c) * 100), "gave SP as % of CP"), (pct(abs(v) + 2), "slipped by 2"), (pct(abs(v) * 2), "doubled")],
            f"{'Profit' if s > c else 'Loss'} = {abs(s - c)}; {abs(s - c)}/{c} × 100 = {num(abs(v))}%.", dict(c=c, s=s))
    for c, p in [(450, 24), (1600, 15)]:
        v = F(c * (100 + p), 100)
        add("E2", "Selling price from profit %", "amount", f"A trader buys a lamp for {inr(c)} and wants a profit of {p}%. At what price should he sell it?", inr(v),
            [(inr(c + p), "added the rate as rupees"), (inr(F(c * p, 100)), "gave only the profit"), (inr(F(c * 100, 100 - p)), "divided by (100 − p)%"), (inr(F(c * (100 - p), 100)), "took a loss instead"), (inr(v + 10), "slipped by 10")],
            f"{c} × {100 + p}/100 = {inr(v)}.", dict(c=c, p=p))
    for s, l in [(855, 5), (1360, 15)]:
        v = F(s * 100, 100 - l)
        add("E3", "Cost price from loss %", "amount", f"A chair is sold for {inr(s)} at a loss of {l}%. What was its cost price?", inr(v),
            [(inr(F(s * (100 + l), 100)), "added " + str(l) + "% to the SP"), (inr(F(s * (100 - l), 100)), "took " + str(l) + "% off the SP"), (inr(s + l), "added the rate as rupees"), (inr(v - F(s * l, 100)), "mixed the bases"), (inr(v + 20), "slipped by 20"), (inr(s + F(s * l, 100) // 10 * 10), "added " + str(l) + "% of the SP, rounded"), (inr(v - 60), "slipped by 60"), (inr(v + 50), "slipped by 50")],
            f"CP = {s} × 100/{100 - l} = {inr(v)}.", dict(s=s, l=l))
    for g in [20, 25]:
        v = F(g * 100, 100 - g)
        add("E4", "Profit on SP to profit on CP", "percentage", f"A shopkeeper's profit is {g}% of the selling price. What is his profit as a percentage of the cost price?", pct(v),
            [(pct(g), "kept the same percentage"), (pct(F(g * 100, 100 + g)), "used (100 + g) as the base"), (pct(100 - g), "gave the cost as % of SP"), (pct(g * 2), "doubled"), (pct(v + 5), "slipped by 5")],
            f"SP 100 → profit {g}, CP {100 - g}; profit % = {g}/{100 - g} × 100 = {num(v)}%.", dict(g=g))
    for x, y in [(20, 16), (15, 18)]:
        v = F(x - y, y) * 100
        add("E5", "CP of x = SP of y", "percentage", f"The cost price of {x} pens equals the selling price of {y} pens. What is the {'profit' if x > y else 'loss'} percentage?", pct(abs(v)),
            [(pct(abs(F(x - y, x)) * 100), "divided by the wrong count"), (pct(abs(x - y)), "gave the difference in pens"), (pct(F(y, x) * 100), "gave the ratio as a percentage"), (pct(abs(v) * 2), "doubled"), (pct(abs(v) + 5), "slipped by 5")],
            f"Gain/loss = {abs(x - y)} pens on {y} pens → {num(abs(v))}%.", dict(x=x, y=y))
    # ---------------- medium ----------------
    for kg, rate, a, pa, pb in [(50, 40, 20, 25, -5), (80, 30, 30, 20, 4)]:
        cost = kg * rate; sp = a * rate * F(100 + pa, 100) + (kg - a) * rate * F(100 + pb, 100); v = (sp - cost) / cost * 100
        add("M1", "Lots at different margins", "percentage", f"A grocer buys {kg} kg of rice at {inr(rate)} per kg. He sells {a} kg at {pa}% profit and the rest at {'a ' + str(abs(pb)) + '% loss' if pb < 0 else str(pb) + '% profit'}. What is his overall profit percentage?", pct(v),
            [(pct(F(pa + pb, 2)), "averaged the rates"), (pct(F(a * pa + (kg - a) * pb, kg) + 1), "weighted the rates but slipped by 1"), (pct(pa + pb), "added the rates"), (pct(F(a * pb + (kg - a) * pa, kg)), "swapped the quantities"), (pct(v * 2), "doubled")],
            f"Cost {cost}; sales {num(sp)}; profit {num(sp - cost)} = {num(v)}%.", dict(kg=kg, rate=rate, a=a, pa=pa, pb=pb))
    for b, bp, s, sp in [(6, 10, 4, 8), (5, 12, 3, 9)]:
        v = (F(sp, s) - F(bp, b)) / F(bp, b) * 100
        add("M2", "Bought at n for Rs a, sold at m for Rs b", "percentage", f"Pens are bought at {b} for {inr(bp)} and sold at {s} for {inr(sp)}. What is the profit percentage?", pct(v),
            [(pct(F(sp - bp, bp) * 100), "compared the bundle prices"), (pct((F(bp, b) - F(sp, s)) / F(sp, s) * -100), "used SP as the base"), (pct(F(b - s, s) * 100), "compared the counts"), (pct(v / 2), "halved"), (pct(v + 10), "slipped by 10")],
            f"CP per pen {num(F(bp, b))}, SP per pen {num(F(sp, s))}; profit = {num(v)}%.", dict(b=b, bp=bp, s=s, sp=sp))
    for r1, r2, sr, gain in [(30, 26, 31, 150), (45, 39, 40, -100)]:
        n = bf(lambda n: n * 2 * sr - n * (r1 + r2) == gain, 1, 1000)
        add("M3", "Two buying rates, one selling rate", "kg", f"A dealer buys equal quantities of two grades of sugar at {inr(r1)} and {inr(r2)} per kg, mixes them and sells the whole lot at {inr(sr)} per kg. His total {'gain' if gain > 0 else 'loss'} is {inr(abs(gain))}. How many kg did he buy in all?", unit(2 * n, "kg"),
            [(unit(n, "kg"), "gave one grade only"), (unit(4 * n, "kg"), "doubled the total"), (unit(F(abs(gain), abs(sr - r1)), "kg"), "used only the first rate"), (unit(F(abs(gain), abs(sr - r2)), "kg"), "used only the second rate"), (unit(2 * n + 10, "kg"), "slipped by 10")],
            f"Average cost = {num(F(r1 + r2, 2))}; {'gain' if gain > 0 else 'loss'} per kg = {num(abs(sr - F(r1 + r2, 2)))}; quantity = {abs(gain)}/{num(abs(sr - F(r1 + r2, 2)))} = {2 * n} kg.", dict(r1=r1, r2=r2, sr=sr, gain=gain))
    for w in [900, 800]:
        v = F(1000 - w, w) * 100
        add("M4", "False weight", "percentage", f"A dealer claims to sell at cost price but uses a weight of {w} g for 1 kg. What is his gain percentage?", pct(v),
            [(pct(F(1000 - w, 10)), "took the shortfall over 1000"), (pct(F(1000 - w, 1000) * 100 + 1), "used 1000 g as the base and slipped"), (pct(F(w, 1000 - w)), "inverted"), (pct(v * 2), "doubled"), (pct(1000 - w), "gave the grams")],
            f"Gain = {1000 - w} g on {w} g = {num(v)}%.", dict(w=w))
    for p in [10, 20]:
        v = F(p * p, 100)
        add("M5", "Same SP, gain and loss", "percentage", f"Two cycles are sold for the same price, one at {p}% profit and the other at {p}% loss. What is the overall result?", f"{num(v)}% loss",
            [("No profit, no loss", "assumed the rates cancel"), (f"{num(v)}% gain", "got the direction wrong"), (f"{p}% loss", "kept one rate"), (f"{num(2 * v)}% loss", "doubled"), (f"{num(F(p, 2))}% loss", "halved the rate")],
            f"Same SP with ±{p}% always gives a loss of {p}²/100 = {num(v)}%.", dict(p=p))
    for k in [3, 4]:
        v = F(100, k - 2)
        add("M6", "Doubling the SP", "percentage", f"If the selling price of an article is doubled, the profit becomes {k} times. What is the present profit percentage?", pct(v),
            [(pct(100 * (k - 1)), "used k − 1"), (pct(F(100, k)), "divided by k"), (pct(F(100, k - 1)), "used k − 1 as divisor"), (pct(100 * k), "multiplied by k"), (pct(v / 2), "halved")],
            f"2S − C = {k}(S − C) → S = {num(F(k - 1, k - 2))}C → profit = {num(v)}%.", dict(k=k))
    for a, b in [(1060, 940), (1734, 1466)]:
        add("M7", "Equal profit and loss", "amount", f"The profit made by selling a bag for {inr(a)} equals the loss made by selling it for {inr(b)}. What is the cost price?", inr(F(a + b, 2)),
            [(inr(a - b), "gave the difference"), (inr(F(a - b, 2)), "gave the profit"), (inr(a + b), "gave the sum"), (inr(F(a + b, 2) + 10), "slipped by 10"), (inr(F(a + b, 2) - 20), "slipped by 20")],
            f"C − {b} = {a} − C → C = ({a} + {b})/2 = {inr(F(a + b, 2))}.", dict(a=a, b=b))
    for s, l, g in [(2160, 10, 15), (3500, 30, 20)]:
        c = F(s * 100, 100 - l); v = c * (100 + g) / 100
        add("M8", "From a loss to a gain", "amount", f"A trader takes a {l}% loss when a radio goes for {inr(s)}. What selling price would instead give him a {g}% profit?", inr(v),
            [(inr(F(s * (100 + g + l), 100)), "added both rates to the SP"), (inr(c), "gave the cost price"), (inr(F(s * (100 + g), 100)), "applied the gain to the SP"), (inr(v - F(s * l, 100)), "mixed the bases"), (inr(v + 100), "slipped by 100")],
            f"CP = {s} × 100/{100 - l} = {num(c)}; SP = {num(c)} × {100 + g}/100 = {inr(v)}.", dict(s=s, l=l, g=g))
    for p1, p2, paid in [(20, 25, 1500), (10, -20, 1320)]:
        c = F(paid) / (F(100 + p1, 100) * F(100 + p2, 100))
        add("M9", "Chain of resale", "amount", f"A sells a watch to B at {p1}% profit; B sells it to C at {'a ' + str(abs(p2)) + '% loss' if p2 < 0 else str(p2) + '% profit'}. C pays {inr(paid)}. What did the watch cost A?", inr(c),
            [(inr(F(paid * 100, 100 + p1 + p2)), "added the rates"), (inr(F(paid * 100, 100 + p2)), "undid only B's margin"), (inr(F(paid * 100, 100 + p1)), "undid only A's margin"), (inr(paid), "gave C's price"), (inr(c + 100), "slipped by 100")],
            f"{paid} ÷ {num(F(100 + p1, 100))} ÷ {num(F(100 + p2, 100))} = {inr(c)}.", dict(p1=p1, p2=p2, paid=paid))
    for c, rep, s in [(4500, 500, 5800), (11000, 1000, 13800)]:
        v = F(s - c - rep, c + rep) * 100
        add("M10", "Overheads in the cost", "percentage", f"A used scooter is bought for {inr(c)} and {inr(rep)} is spent on repairs. It is sold for {inr(s)}. What is the profit percentage?", pct(v),
            [(pct(F(s - c, c) * 100), "ignored the repairs"), (pct(F(s - c - rep, c) * 100), "left repairs out of the base"), (pct(F(s - c - rep, s) * 100), "used SP as the base"), (pct(v + 2), "slipped by 2"), (pct(F(s - c + rep, c + rep) * 100), "added the repairs to the profit")],
            f"Total cost {c + rep}; profit {s - c - rep}; {num(v)}%.", dict(c=c, rep=rep, s=s))
    for a, b in [(4, 5), (8, 7)]:
        v = F(b - a, a) * 100
        add("M11", "From CP : SP", "percentage", f"The cost price and the selling price of an article are in the ratio {a} : {b}. What is the {'profit' if b > a else 'loss'} percentage?", pct(abs(v)),
            [(pct(abs(F(b - a, b)) * 100), "used SP as the base"), (pct(F(b, a) * 100), "gave SP as % of CP"), (pct(abs(b - a) * 10), "multiplied the gap by 10"), (pct(abs(v) + 5), "slipped by 5"), (pct(abs(v) * 2), "doubled")],
            f"Take CP {a}, SP {b}: {'profit' if b > a else 'loss'} {abs(b - a)}/{a} = {num(abs(v))}%.", dict(a=a, b=b))
    for l, more, g in [(10, 90, 5), (8, 280, 6)]:
        c = F(more * 100, l + g)
        add("M12", "A little more turns loss to gain", "amount", f"A fan is sold at a loss of {l}%. Had it been sold for {inr(more)} more, there would have been a gain of {g}%. What is the cost price?", inr(c),
            [(inr(F(more * 100, g - l if g > l else l - g)), "subtracted the rates"), (inr(F(more * 100, g)), "used only the gain"), (inr(F(more * 100, l)), "used only the loss"), (inr(c * (100 - l) / 100), "gave the first SP"), (inr(c * 2), "doubled")],
            f"The gap of {l} + {g} = {l + g}% of CP = {more} → CP = {inr(c)}.", dict(l=l, more=more, g=g))
    for n, rate, broke, sp in [(120, 5, 20, 7), (200, 4, 30, 6)]:
        v = F((n - broke) * sp - n * rate, n * rate) * 100
        add("M13", "Some goods spoilt", "percentage", f"A vendor buys {n} eggs at {inr(rate)} each. {broke} eggs break, and he sells the rest at {inr(sp)} each. What is his profit percentage?", pct(v),
            [(pct(F(sp - rate, rate) * 100), "ignored the broken eggs"), (pct(F((n - broke) * sp - n * rate, (n - broke) * sp) * 100), "used sales as the base"), (pct(F((n - broke) * (sp - rate), n * rate) * 100), "charged cost only on eggs sold"), (pct(v + 5), "slipped by 5"), (pct(v / 2), "halved")],
            f"Cost {n * rate}; sales {(n - broke) * sp}; profit {(n - broke) * sp - n * rate} = {num(v)}%.", dict(n=n, rate=rate, broke=broke, sp=sp))
    for f1, p1, p2 in [((1, 4), 24, -4), ((2, 5), 30, -5)]:
        v = F(*f1) * p1 + (1 - F(*f1)) * p2
        add("M14", "Fractions sold at different rates", "percentage", f"A trader sells {f1[0]}/{f1[1]} of his stock at {p1}% profit and the rest at a {abs(p2)}% loss. What is his overall {'profit' if v > 0 else 'loss'} percentage?", pct(abs(v)),
            [(pct(F(p1 + p2, 2)), "averaged the rates"), (pct(p1 + p2), "added the rates"), (pct(abs(F(*f1) * p2 + (1 - F(*f1)) * p1)), "swapped the fractions"), (pct(abs(v) + 2), "slipped by 2"), (pct(abs(v) * 2), "doubled")],
            f"{fr(F(*f1))} × {p1} + {fr(1 - F(*f1))} × ({p2}) = {num(v)}%.", dict(f1=list(f1), p1=p1, p2=p2))
    for s, g1, g2 in [(720, 20, 30), (1380, 15, 25)]:
        c = F(s * 100, 100 + g1); v = c * (100 + g2) / 100
        add("M15", "New price for a new margin", "amount", f"Selling a jacket for {inr(s)} gives a {g1}% profit. At what price should it be sold for a {g2}% profit?", inr(v),
            [(inr(F(s * (100 + g2 - g1), 100)), "added the extra rate to the SP"), (inr(F(s * (100 + g2), 100)), "applied " + str(g2) + "% to the SP"), (inr(c), "gave the cost"), (inr(v + 20), "slipped by 20"), (inr(s + g2 - g1), "added the rates as rupees")],
            f"CP = {s} × 100/{100 + g1} = {num(c)}; SP = {num(c)} × {100 + g2}/100 = {inr(v)}.", dict(s=s, g1=g1, g2=g2))
    for T, p, q in [(3000, 20, 10), (4500, 25, 20)]:
        a = bf(lambda a: a * p == (T - a) * q, 1, T)
        add("M16", "No profit, no loss overall", "amount", f"Two items together cost {inr(T)}. One is sold at {p}% profit and the other at {q}% loss, and overall there is neither profit nor loss. What is the cost of the first item?", inr(a),
            [(inr(T - a), "gave the second item"), (inr(F(T, 2)), "split equally"), (inr(F(T * p, p + q)), "used the rates the wrong way"), (inr(a + 100), "slipped by 100"), (inr(F(T * q, p)), "divided by one rate only"), (inr(a - 100), "slipped by 100"), (inr(a + 200), "slipped by 200")],
            f"{p}% of A = {q}% of B with A + B = {T} → A : B = {q} : {p} → A = {inr(a)}.", dict(T=T, p=p, q=q))
    for sold, gained in [(40, 5), (30, 6)]:
        v = F(gained, sold) * 100
        add("M17", "Gain equals cost of some units", "percentage", f"By selling {sold} metres of cloth a shopkeeper gains the cost price of {gained} metres. What is his gain percentage?", pct(v),
            [(pct(F(gained, sold - gained) * 100), "treated the gain as the SP of the metres"), (pct(gained), "gave the metres"), (pct(F(gained, sold + gained) * 100), "added the counts"), (pct(v * 2), "doubled"), (pct(v + 3), "slipped by 3")],
            f"Gain = CP of {gained} m on a cost of CP of {sold} m → {gained}/{sold} × 100 = {num(v)}%.", dict(sold=sold, gained=gained))
    for sold, lostsp in [(36, 4), (45, 5)]:
        v = F(lostsp, sold + lostsp) * 100
        add("M18", "Loss equals SP of some units", "percentage", f"By selling {sold} toys a man loses the selling price of {lostsp} toys. What is his loss percentage?", pct(v),
            [(pct(F(lostsp, sold) * 100), "used the count sold as base"), (pct(F(lostsp, sold - lostsp) * 100), "subtracted the counts"), (pct(lostsp), "gave the toys"), (pct(v * 2), "doubled"), (pct(v + 2), "slipped by 2")],
            f"CP of {sold} = SP of {sold + lostsp}; loss = {lostsp}/{sold + lostsp} = {num(v)}%.", dict(sold=sold, lostsp=lostsp))
    for g, l, d in [(12, 8, 600), (15, 5, 1000)]:
        c = F(d * 100, g + l)
        add("M19", "Price gap between gain and loss", "amount", f"The difference between selling a table at {g}% gain and at {l}% loss is {inr(d)}. What is its cost price?", inr(c),
            [(inr(F(d * 100, g - l)), "subtracted the rates"), (inr(F(d * 100, g)), "used the gain only"), (inr(c * (100 + g) / 100), "gave the higher SP"), (inr(c / 2), "halved"), (inr(c + d), "added the gap")],
            f"({g} + {l})% of CP = {d} → CP = {inr(c)}.", dict(g=g, l=l, d=d))
    for got, paid in [(48, 40), (50, 45)]:
        v = F(got - paid, paid) * 100
        add("M20", "More items for the price of fewer", "percentage", f"A retailer gets {got} pens for the marked price of {paid} pens and sells all of them at the marked price. What is his profit percentage?", pct(v),
            [(pct(F(got - paid, got) * 100), "used the pens received as base"), (pct(got - paid), "gave the free pens"), (pct(F(got, paid) * 100), "gave the ratio as %"), (pct(v + 5), "slipped by 5"), (pct(v / 2), "halved")],
            f"Cost = MP of {paid}; sales = MP of {got}; profit = {got - paid}/{paid} = {num(v)}%.", dict(got=got, paid=paid))
    # ---------------- difficult ----------------
    for g1, less, red, g2 in [(20, 20, 75, 25), (20, 10, 18, 25)]:
        c = bf(lambda c: c * (100 + g1) * 100 - red * 10000 == c * (100 - less) * (100 + g2), 1, 10000)
        add("D1", "Buy cheaper, sell cheaper", "amount", f"A man sells an article at {g1}% profit. Had he bought it at {less}% less and sold it for {inr(red)} less, he would have gained {g2}%. What is the cost price?", inr(c),
            [(inr(F(red * 100, g2 - g1 + less)), "added the rates"), (inr(F(red * 100, less)), "used only the cheaper buying"), (inr(c * (100 + g1) // 100), "gave the selling price"), (inr(c * (100 - less) // 100), "gave the new cost"), (inr(c * 2), "doubled"), (inr(c + 25), "slipped by 25"), (inr(c - 50), "slipped by 50")],
            f"{num(F(100 + g1, 100))}C − {red} = {num(F(100 + g2, 100))} × {num(F(100 - less, 100))}C → C = {inr(c)}.", dict(g1=g1, less=less, red=red, g2=g2))
    for l, w in [(10, 800), (-20, 900)]:
        v = (F(100 - l, 100) * 1000 / w - 1) * 100
        add("D2", "False weight with a margin", "percentage", f"A dealer sells at {'a loss of ' + str(l) + '%' if l > 0 else 'a profit of ' + str(-l) + '%'} on cost but uses a {w} g weight for 1 kg. What is his actual profit percentage?", pct(v),
            [(pct(F(1000 - w, w) * 100 - l), "added the rates"), (pct(F(1000 - w, w) * 100), "ignored the stated margin"), (pct(F(1000 - w, 10) - l), "used 1000 g as base"), (pct(v + 5), "slipped by 5"), (pct(v * 2), "doubled")],
            f"Gets {num(F(100 - l, 100))} × cost of 1000 g for goods costing {w} g → {num(F(100 - l, 100) * 1000 / w)} → profit {num(v)}%.", dict(l=l, w=w))
    for s, p in [(1980, 10), (2400, 20)]:
        c1, c2 = F(s * 100, 100 + p), F(s * 100, 100 - p); loss = c1 + c2 - 2 * s
        add("D3", "Same SP, find the loss amount", "amount", f"Two phones are sold for {inr(s)} each, one at {p}% gain and the other at {p}% loss. How much is lost overall?", inr(loss),
            [("Rs 0", "assumed no loss"), (inr(F(s * p, 100)), "took " + str(p) + "% of one SP"), (inr(F(2 * s * p * p, 10000)), "took the % loss of the SP total"), (inr(loss * 2), "doubled"), (inr(c2 - c1), "gave the cost difference")],
            f"Costs {num(c1)} and {num(c2)}, total {num(c1 + c2)}; sales {2 * s}; loss {inr(loss)}.", dict(s=s, p=p))
    for (b1, r1), (b2, r2), (s, sr) in [((4, 2), (2, 3), (5, 6)), ((3, 2), (6, 2), (5, 2))]:
        cp = (F(r1, b1) + F(r2, b2)) / 2; v = (F(sr, s) - cp) / cp * 100
        add("D4", "Two buying rates, one selling rate (%)", "percentage", f"Oranges are bought at {b1} for {inr(r1)} and an equal number at {b2} for {inr(r2)}. All are sold at {s} for {inr(sr)}. What is the {'gain' if v > 0 else 'loss'} percentage?", pct(abs(v)),
            [(pct(abs((F(sr, s) - F(r1 + r2, b1 + b2)) / F(r1 + r2, b1 + b2) * 100)), "pooled the bundles"), (pct(abs((F(sr, s) - F(r1, b1)) / F(r1, b1) * 100)), "used only the first rate"), (pct(abs((F(sr, s) - F(r2, b2)) / F(r2, b2) * 100)), "used only the second rate"),
             (pct(abs(v) * 2), "doubled"), (pct(abs(v) + 5), "slipped by 5"), (pct(abs(v) + 10), "slipped by 10"), (pct(abs(v) - 5), "slipped by 5")], f"Average cost per orange = ({num(F(r1, b1))} + {num(F(r2, b2))})/2 = {num(cp)}; SP {num(F(sr, s))}; {num(v)}%.", dict(b=[b1, r1, b2, r2, s, sr]))
    for p, q in [(100, 50), (50, 25)]:
        net = (2 - F(100, 100 + p) - F(100, 100 - q)) / (F(100, 100 + p) + F(100, 100 - q)) * 100
        add("D5", "Same SP, different rates (trap)", "percentage", f"Two chairs are sold at the same price, one at {p}% profit and the other at {q}% loss. What is the overall profit or loss percentage?", ("No profit, no loss" if net == 0 else f"{num(abs(net))}% {'loss' if net < 0 else 'profit'}"),
            [(f"{num(F(p - q, 2))}% profit", "averaged the rates"), (f"{num(p - q)}% profit", "subtracted the rates"), (f"{num(abs(net))}% {'profit' if net < 0 else 'loss'}" if net else f"{num(F(q, 2))}% loss", "got the direction wrong" if net else "halved the loss rate"), ("No profit, no loss", "assumed balance"), (f"{num(abs(net) * 2)}% loss" if net else f"{num(F(p * q, 100))}% loss", "doubled" if net else "used the pq/100 rule"), (f"{num(F(p * q, 100))}% loss", "used the pq/100 rule for equal rates"), (f"{num(F(q * 100, 100 + p))}% loss", "compared the loss to the first cost"), (f"{num(F(p - q, 2) * 2)}% profit" if net else f"{num(p - q)}% profit", "subtracted the rates")],
            f"Take SP = 100 each: costs 100 × 100/{100 + p} and 100 × 100/{100 - q}; compare their total with 200.", dict(p=p, q=q))

SOLVE = {
    "E1": lambda p: pct(abs(F(p["s"] - p["c"]) / p["c"] * 100)),
    "E2": lambda p: inr(p["c"] + F(p["c"] * p["p"], 100)),
    "E3": lambda p: inr(bf(lambda c: c * (100 - p["l"]) == p["s"] * 100, 1, 10**5)) if p["s"] * 100 % (100 - p["l"]) == 0 else inr(F(p["s"] * 100, 100 - p["l"])),
    "E4": lambda p: pct(F(p["g"], 100 - p["g"]) * 100),
    "E5": lambda p: pct(abs(F(p["x"] - p["y"], p["y"])) * 100),
    "M1": lambda p: pct((sum([p["rate"] * F(100 + p["pa"], 100)] * p["a"] + [p["rate"] * F(100 + p["pb"], 100)] * (p["kg"] - p["a"])) - p["kg"] * p["rate"]) / (p["kg"] * p["rate"]) * 100),
    "M2": lambda p: pct((F(p["sp"], p["s"]) / F(p["bp"], p["b"]) - 1) * 100),
    "M3": lambda p: unit(2 * bf(lambda n: n * (2 * p["sr"] - p["r1"] - p["r2"]) == p["gain"], 1, 2000), "kg"),
    "M4": lambda p: pct(F(1000, p["w"]) * 100 - 100),
    "M5": lambda p: f"{num(F(p['p'] ** 2, 100))}% loss",
    "M6": lambda p: pct(next(F(x, 10) for x in range(1, 100000) if 2 * (100 + F(x, 10)) - 100 == p["k"] * F(x, 10))),
    "M7": lambda p: inr(bf(lambda c: c - p["b"] == p["a"] - c, 1, 10**5)),
    "M8": lambda p: inr(F(p["s"] * 100, 100 - p["l"]) * F(100 + p["g"], 100)),
    "M9": lambda p: inr(F(p["paid"]) * 100 / (100 + p["p1"]) * 100 / (100 + p["p2"])),
    "M10": lambda p: pct(F(p["s"], p["c"] + p["rep"]) * 100 - 100),
    "M11": lambda p: pct(abs(F(p["b"], p["a"]) - 1) * 100),
    "M12": lambda p: inr(bf(lambda c: c * (100 + p["g"]) - c * (100 - p["l"]) == p["more"] * 100, 1, 10**5)),
    "M13": lambda p: pct(F((p["n"] - p["broke"]) * p["sp"], p["n"] * p["rate"]) * 100 - 100),
    "M14": lambda p: pct(abs(F(*p["f1"]) * (100 + p["p1"]) + (1 - F(*p["f1"])) * (100 + p["p2"]) - 100)),
    "M15": lambda p: inr(F(p["s"] * (100 + p["g2"]), 100 + p["g1"])),
    "M16": lambda p: inr(bf(lambda a: a * p["p"] == (p["T"] - a) * p["q"], 1, p["T"])),
    "M17": lambda p: pct(F(p["gained"] * 100, p["sold"])),
    "M18": lambda p: pct(F(p["lostsp"], p["sold"] + p["lostsp"]) * 100),
    "M19": lambda p: inr(bf(lambda c: c * (p["g"] + p["l"]) == p["d"] * 100, 1, 10**5)),
    "M20": lambda p: pct(F(p["got"], p["paid"]) * 100 - 100),
    "D1": lambda p: inr(bf(lambda c: c * (100 + p["g1"]) * 100 - p["red"] * 10000 == c * (100 - p["less"]) * (100 + p["g2"]), 1, 10000)),
    "D2": lambda p: pct(F(100 - p["l"], p["w"]) * 1000 - 100),
    "D3": lambda p: inr(F(p["s"] * 100, 100 + p["p"]) + F(p["s"] * 100, 100 - p["p"]) - 2 * p["s"]),
    "D4": lambda p: (lambda b: pct(abs(F(b[5], b[4]) / ((F(b[1], b[0]) + F(b[3], b[2])) / 2) * 100 - 100)))(p["b"]),
    "D5": lambda p: (lambda c: f"{num(abs(c))}% {'loss' if c < 0 else 'profit'}" if c else "No profit, no loss")((2 / (F(100, 100 + p["p"]) + F(100, 100 - p["q"])) - 1) * 100),
}
