from qengine import *
NAME, SHORT = "Mixture & Alligation", "mixture"
PATTERN = ("PYQ Q24 (2 marks): two grades mixed and the mixture sold at a price that includes a profit; find the mixing ratio "
           "(remove the profit first, then alligate). Medium questions use alligation of prices, concentrations and speeds, "
           "replacement (draw-and-refill), and mixing two mixtures.")
def bf(cond, lo=1, hi=100000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]

def build(add):
    for a, b, m in [(40, 55, 45), (120, 160, 150)]:
        add("E1", "Alligation ratio", "ratio", f"Rice at {inr(a)} per kg is mixed with rice at {inr(b)} per kg to get a mixture worth {inr(m)} per kg. In what ratio are they mixed?", rat(b - m, m - a),
            [(rat(m - a, b - m), "inverted the ratio"), (rat(a, b), "used the prices"), (rat(b, a), "inverted the prices"), (rat(b - a, m - a), "used the full gap"), (rat(m, b - a), "mixed the terms")],
            f"Cheaper : dearer = ({b} − {m}) : ({m} − {a}) = {rat(b - m, m - a)}.", dict(a=a, b=b, m=m))
    for a, b, r in [(30, 50, (3, 2)), (80, 100, (1, 4))]:
        v = F(a * r[0] + b * r[1], sum(r))
        add("E2", "Price of a mixture", "amount", f"Two kinds of pulses costing {inr(a)} and {inr(b)} per kg are mixed in the ratio {r[0]} : {r[1]}. What is the cost of the mixture per kg?", inr(v),
            [(inr(F(a + b, 2)), "took the simple average"), (inr(F(a * r[1] + b * r[0], sum(r))), "swapped the weights"), (inr(v + 2), "slipped by 2"), (inr(v - 2), "slipped by 2"), (inr(a * r[0] + b * r[1]), "forgot to divide")],
            f"({a} × {r[0]} + {b} × {r[1]})/{sum(r)} = {inr(v)}.", dict(a=a, b=b, r=list(r)))
    for T, m, w in [(60, 3, 2), (45, 4, 1)]:
        v = F(T * w, m + w)
        add("E3", "Quantity of water in a mixture", "litres", f"A {T}-litre mixture contains milk and water in the ratio {m} : {w}. How much water does it contain?", unit(v, "litres"),
            [(unit(F(T * m, m + w), "litres"), "gave the milk"), (unit(F(T * w, m), "litres"), "divided by the milk term"), (unit(F(T, 2), "litres"), "split equally"), (unit(v + 5, "litres"), "slipped by 5"), (unit(v * 2, "litres"), "doubled"), (unit(v - 3, "litres"), "slipped by 3"), (unit(F(T, m + w) * m, "litres"), "gave the milk")],
            f"Water = {w}/{m + w} × {T} = {num(v)} L.", dict(T=T, m=m, w=w))
    for p1, p2, m in [(20, 50, 30), (10, 40, 25)]:
        add("E4", "Concentrations", "ratio", f"A {p1}% acid solution is mixed with a {p2}% acid solution to make a {m}% solution. In what ratio are they mixed?", rat(p2 - m, m - p1),
            [(rat(m - p1, p2 - m), "inverted"), (rat(p1, p2), "used the strengths"), (rat(p2 - p1, m), "mixed the terms"), (rat(p2, m), "compared the strong one with the mix"), (rat(m, p1), "compared the mix with the weak one")],
            f"Weak : strong = ({p2} − {m}) : ({m} − {p1}) = {rat(p2 - m, m - p1)}.", dict(p1=p1, p2=p2, m=m))
    for n, a, k, b in [(20, 30, 30, 40), (15, 60, 25, 80)]:
        v = F(n * a + k * b, n + k)
        add("E5", "Mean of two groups", "number", f"In a class, {n} students have an average of {a} marks and {k} students have an average of {b}. What is the average of the whole class?", num(v),
            [(num(F(a + b, 2)), "took the simple average"), (num(F(n * b + k * a, n + k)), "swapped the weights"), (num(v + 2), "slipped by 2"), (num(v - 2), "slipped by 2"), (num(n * a + k * b), "forgot to divide")],
            f"({n} × {a} + {k} × {b})/{n + k} = {num(v)}.", dict(n=n, a=a, k=k, b=b))
    # ---------------- medium ----------------
    for a, b, sp, g in [(84, 104, 99, 10), (150, 180, 192, 20)]:
        m = F(sp * 100, 100 + g)
        add("M1", "Mixing ratio from SP with profit", "ratio", f"A grocer mixes dal costing {inr(a)} and {inr(b)} per kg and sells the mixture at {inr(sp)} per kg, making a {g}% profit. In what ratio did he mix them?", rat(b - m, m - a),
            [(rat(b - sp, sp - a), "did not remove the profit"), (rat(m - a, b - m), "inverted"), (rat(b - sp * F(100 - g, 100), sp * F(100 - g, 100) - a), "took " + str(g) + "% off the SP"), (rat(a, b), "used the prices"), (rat(b - m + 1, m - a), "slipped by 1")],
            f"Cost of mixture = {sp} × 100/{100 + g} = {num(m)}; ratio = ({b} − {num(m)}) : ({num(m)} − {a}) = {rat(b - m, m - a)}.", dict(a=a, b=b, sp=sp, g=g))
    for T, frac, k in [(80, 10, 2), (64, 8, 2)]:
        v = T * (1 - F(frac, T)) ** k
        add("M2", "Repeated replacement", "litres", f"A vessel holds {T} litres of pure milk. {frac} litres are taken out and replaced with water, and this is done {k} times in all. How much milk is left?", unit(v, "litres"),
            [(unit(T - frac * k, "litres"), "subtracted the draws"), (unit(T * (1 - F(frac, T)), "litres"), "did it once"), (unit(T - v, "litres"), "gave the water"), (unit(v + 2, "litres"), "slipped by 2"), (unit(T * (1 - F(frac * k, T)), "litres"), "combined the draws")],
            f"{T} × (1 − {frac}/{T})^{{{k}}} = {num(v)} L.", dict(T=T, frac=frac, k=k))
    for T, r, nr in [(40, (3, 1), (2, 1)), (60, (5, 1), (5, 2))]:
        m = F(T * r[0], sum(r)); w = F(T * r[1], sum(r)); add_w = m * F(nr[1], nr[0]) - w
        add("M3", "Water to add for a new ratio", "litres", f"A {T}-litre mixture has milk and water in the ratio {r[0]} : {r[1]}. How much water must be added to make the ratio {nr[0]} : {nr[1]}?", unit(add_w, "litres"),
            [(unit(m * F(nr[1], nr[0]), "litres"), "gave the total water"), (unit(F(T * nr[1], sum(nr)) - w, "litres"), "used the old total"), (unit(add_w * 2, "litres"), "doubled"), (unit(add_w + 3, "litres"), "slipped by 3"), (unit(w, "litres"), "gave the water present"), (unit(add_w + 6, "litres"), "slipped by 6"), (unit(m - w, "litres"), "gave milk minus water")],
            f"Milk {num(m)} L stays; water needed {num(m * F(nr[1], nr[0]))} L; add {num(add_w)} L.", dict(T=T, r=list(r), nr=list(nr)))
    for r1, r2, q in [((2, 3), (3, 7), (1, 1)), ((4, 1), (1, 1), (2, 3))]:
        a = F(r1[0], sum(r1)) * q[0] + F(r2[0], sum(r2)) * q[1]; b = F(r1[1], sum(r1)) * q[0] + F(r2[1], sum(r2)) * q[1]
        add("M4", "Mixing two mixtures", "ratio", f"Vessel P has milk and water in the ratio {r1[0]} : {r1[1]} and vessel Q in the ratio {r2[0]} : {r2[1]}. If the contents are mixed in the ratio {q[0]} : {q[1]} by volume, what is the ratio of milk to water in the result?", rat(a, b),
            [(rat(r1[0] + r2[0], r1[1] + r2[1]), "added the ratio terms"), (rat(b, a), "inverted"), (rat(r1[0] * q[0] + r2[0] * q[1], r1[1] * q[0] + r2[1] * q[1]), "weighted the terms without fractions"), (rat(r1[0] * r2[0], r1[1] * r2[1]), "multiplied"), (rat(a + b, b), "used the total")],
            f"Milk = {fr(F(r1[0], sum(r1)))} × {q[0]} + {fr(F(r2[0], sum(r2)))} × {q[1]}, water likewise → {rat(a, b)}.", dict(r1=list(r1), r2=list(r2), q=list(q)))
    for w, p in [(10, 20), (20, 25)]:
        # x% water added to milk: profit % for milkman selling at cost price
        add("M5", "Water in milk sold at cost", "percentage", f"A milkman mixes {w} litres of water with every {100 - w if w == 10 else 80} litres of pure milk and sells the mixture at the cost price of milk. What is his profit percentage?", pct(F(w * 100, 100 - w if w == 10 else 80)),
            [(pct(w), "took the water share of the whole"), (pct(F(w * 100, (100 - w if w == 10 else 80) + w)), "used the mixture as base"), (pct(F(w * 100, (100 - w if w == 10 else 80)) + 5), "slipped by 5"), (pct(w * 2), "doubled"), (pct(F(w, 2)), "halved")],
            f"Gain = water {w} L sold as milk, on {100 - w if w == 10 else 80} L bought → {num(F(w * 100, 100 - w if w == 10 else 80))}%.", dict(w=w, milk=100 - w if w == 10 else 80))
    for T, a, b, m in [(50, 20, 45, 30), (80, 15, 35, 30)]:
        x = F(T * (b - m), b - a)
        add("M6", "Quantity of the cheaper grade", "kg", f"How many kg of sugar at {inr(a)}/kg must be mixed with sugar at {inr(b)}/kg to make {T} kg of a mixture worth {inr(m)}/kg?", unit(x, "kg"),
            [(unit(T - x, "kg"), "gave the dearer grade"), (unit(F(T, 2), "kg"), "split equally"), (unit(F(T * (m - a), b - a), "kg"), "inverted the ratio"), (unit(x + 5, "kg"), "slipped by 5"), (unit(x - 5, "kg"), "slipped by 5"), (unit(x + 10, "kg"), "slipped by 10")],
            f"Ratio cheap : dear = ({b} − {m}) : ({m} − {a}); cheap = {num(x)} kg.", dict(T=T, a=a, b=b, m=m))
    for n, avg_all, avgA, avgB in [(60, 52, 48, 58), (40, 70, 64, 72)]:
        k = bf(lambda k: avgA * k + avgB * (n - k) == avg_all * n, 1, n)
        add("M7", "Number in a group from averages", "number", f"The average weight of {n} people is {avg_all} kg. The men average {avgB} kg and the women {avgA} kg. How many women are there?", num(k),
            [(num(n - k), "gave the men"), (num(F(n, 2)), "split equally"), (num(F(n * (avg_all - avgA), avgB - avgA)), "inverted the ratio"), (num(k + 4), "slipped by 4"), (num(k - 4), "slipped by 4")],
            f"Women : men = ({avgB} − {avg_all}) : ({avg_all} − {avgA}); women = {k}.", dict(n=n, avg_all=avg_all, avgA=avgA, avgB=avgB))
    for T, c, d in [(40, 20, 10), (60, 25, 10)]:
        x = F(T * (c - d), 100 - c)
        add("M8", "Add pure to raise strength", "litres", f"A {T}-litre solution is {d}% alcohol. How much pure alcohol must be added to make it {c}% alcohol?", unit(x, "litres"),
            [(unit(F(T * (c - d), 100), "litres"), "took the percentage gap of the volume"), (unit(F(T * (c - d), 100 - d), "litres"), "used the old strength"), (unit(x * 2, "litres"), "doubled"), (unit(x + 1, "litres"), "slipped by 1"), (unit(F(T * c, 100), "litres"), "gave the alcohol in a " + str(c) + "% solution")],
            f"Water stays: {100 - d}% of {T} = {100 - c}% of new → add {num(x)} L.", dict(T=T, c=c, d=d))
    for T, c, d in [(40, 30, 20), (60, 25, 15)]:
        x = F(T * (c - d), d)
        add("M9", "Add water to dilute", "litres", f"How much water must be added to {T} litres of a {c}% salt solution to bring it down to {d}%?", unit(x, "litres"),
            [(unit(F(T * (c - d), c), "litres"), "used the old strength"), (unit(F(T * (c - d), 100), "litres"), "took the percentage gap of the volume"), (unit(x * 2, "litres"), "doubled"), (unit(x + 5, "litres"), "slipped by 5"), (unit(T + x, "litres"), "gave the new volume")],
            f"Salt {num(F(T * c, 100))} L = {d}% of new volume {num(F(T * c, d))} → add {num(x)} L.", dict(T=T, c=c, d=d))
    for T, s, a, b in [(84, 10, 6, 12), (150, 12, 10, 16)]:
        t1 = bf(lambda t: t * a + (T // s - t) * b == T if False else F(t * a + (F(T, s) - t) * b) == T, 0, 100) if False else None
        # A trip of D km in H hours partly at a km/h and partly at b km/h → time at speed a
        H = s; D = T
        ta = F(b * H - D, b - a)
        add("M10", "Alligation on speeds", "hours", f"A man covers {D} km in {H} hours, partly walking at {a} km/h and partly cycling at {b} km/h. For how long did he walk?", unit(ta, "hours"),
            [(unit(H - ta, "hours"), "gave the cycling time"), (unit(F(H, 2), "hours"), "split the time equally"), (unit(F(D, a + b), "hours"), "added the speeds"), (unit(ta + 1, "hours"), "slipped by 1"), (unit(ta - 1, "hours"), "slipped by 1"), (unit(ta + 2, "hours"), "slipped by 2"), (unit(F(D * (b - F(D, H)), (b - a) * a), "hours"), "used distances in the alligation")],
            f"Average speed {num(F(D, H))}; time ratio walk : cycle = ({b} − {num(F(D, H))}) : ({num(F(D, H))} − {a}) → walk {num(ta)} h.", dict(D=D, H=H, a=a, b=b))
    for T, p1, p2, total_int in [(5000, 8, 12, 480), (12000, 5, 10, 840)]:
        x = bf(lambda x: x * p1 + (T - x) * p2 == total_int * 100, 1, T)
        add("M11", "Alligation on interest rates", "amount", f"{inr(T)} is lent partly at {p1}% and partly at {p2}% simple interest. The total yearly interest is {inr(total_int)}. How much is lent at {p1}%?", inr(x),
            [(inr(T - x), "gave the other part"), (inr(F(T, 2)), "split equally"), (inr(F(total_int * 100, p1)), "used one rate"), (inr(x + 500), "slipped by 500"), (inr(x - 500), "slipped by 500")],
            f"Average rate = {num(F(total_int * 100, T))}%; ratio = ({p2} − {num(F(total_int * 100, T))}) : ({num(F(total_int * 100, T))} − {p1}) → {inr(x)}.", dict(T=T, p1=p1, p2=p2, total_int=total_int))
    for c1, c2, ratio in [(60, 90, (1, 2)), (40, 70, (2, 1))]:
        v = F(c1 * ratio[0] + c2 * ratio[1], sum(ratio))
        add("M12", "Strength of a blend", "percentage", f"Two alloys contain {c1}% and {c2}% copper. They are melted together in the ratio {ratio[0]} : {ratio[1]} by weight. What percentage of copper does the new alloy contain?", pct(v),
            [(pct(F(c1 + c2, 2)), "took the simple average"), (pct(F(c1 * ratio[1] + c2 * ratio[0], sum(ratio))), "swapped the weights"), (pct(v + 5), "slipped by 5"), (pct(v - 5), "slipped by 5"), (pct(c1 + c2 - 100 if c1 + c2 > 100 else c2 - c1), "subtracted")],
            f"({c1} × {ratio[0]} + {c2} × {ratio[1]})/{sum(ratio)} = {num(v)}%.", dict(c1=c1, c2=c2, ratio=list(ratio)))
    for T, r, frac in [(9, (4, 5), F(1, 3)), (20, (3, 2), F(1, 4))]:
        pass
    for v0, w0, d, k in [(75, 25, 20, 1), (60, 40, 25, 1)]:
        T = v0 + w0; mk = F(v0) - d * F(v0, T); wt = F(w0) - d * F(w0, T) + d
        add("M13", "Draw and refill a mixture", "ratio", f"A can has {v0} litres of milk and {w0} litres of water. {d} litres of the mixture are drawn off and replaced with water. What is the new ratio of milk to water?", rat(mk, wt),
            [(rat(v0 - d, w0 + d), "drew off only milk"), (rat(v0, w0 + d), "did not draw off any milk"), (rat(mk, wt - d), "forgot to add the water"), (rat(wt, mk), "inverted"), (rat(v0, w0), "kept the old ratio")],
            f"Milk left = {v0} × (1 − {d}/{T}) = {num(mk)}; water = {num(wt)} → {rat(mk, wt)}.", dict(v0=v0, w0=w0, d=d))
    for a, b, m in [(18, 24, 22), (12, 20, 15)]:
        add("M14", "Alligation on rates per item", "ratio", f"A shop blends two teas costing {inr(a)} and {inr(b)} per 100 g so that the blend costs {inr(m)} per 100 g. In what ratio are the teas used?", rat(b - m, m - a),
            [(rat(m - a, b - m), "inverted"), (rat(a, b), "used the prices"), (rat(b - a, m), "mixed the terms"), (rat(b - m, b - a), "used the full gap"), (rat(m - a, m), "compared with the blend")],
            f"Cheaper : dearer = ({b} − {m}) : ({m} − {a}) = {rat(b - m, m - a)}.", dict(a=a, b=b, m=m))
    for v1, s1, v2, s2 in [(30, 40, 20, 15), (25, 60, 75, 20)]:
        v = F(v1 * s1 + v2 * s2, v1 + v2)
        add("M15", "Mixing two solutions", "percentage", f"{v1} litres of a {s1}% sugar syrup are mixed with {v2} litres of a {s2}% syrup. What is the strength of the mixture?", pct(v),
            [(pct(F(s1 + s2, 2)), "took the simple average"), (pct(F(v1 * s2 + v2 * s1, v1 + v2)), "swapped the volumes"), (pct(v + 2), "slipped by 2"), (pct(v - 2), "slipped by 2"), (pct(s1 + s2), "added the strengths")],
            f"Sugar = {num(F(v1 * s1 + v2 * s2, 100))} L in {v1 + v2} L → {num(v)}%.", dict(v1=v1, s1=s1, v2=v2, s2=s2))
    for T, tot_pass, pb, pg in [(600, 70, 75, 60), (800, 65, 70, 50)]:
        g = F(T * (pb - tot_pass), pb - pg)
        add("M16", "Pass rates of two groups", "number", f"In an exam {tot_pass}% of {T} candidates passed. {pb}% of the boys and {pg}% of the girls passed. How many girls took the exam?", num(g),
            [(num(T - g), "gave the boys"), (num(F(T, 2)), "split equally"), (num(F(T * (tot_pass - pg), pb - pg)), "inverted the ratio"), (num(g + 20), "slipped by 20"), (num(g * pg / 100), "gave the girls who passed")],
            f"Girls : boys = ({pb} − {tot_pass}) : ({tot_pass} − {pg}) → girls = {num(g)}.", dict(T=T, tot_pass=tot_pass, pb=pb, pg=pg))
    for cp, sp_mix, g in [(40, 36, 20), (50, 48, 20)]:
        # pure at cp per litre; how much water per litre of milk so that selling mix at sp_mix gives g% gain? With water free
        need_cp = F(sp_mix * 100, 100 + g); w = F(cp, need_cp) - 1
        add("M17", "Water to add for a target gain", "ratio", f"Milk costs {inr(cp)} per litre. A vendor adds water (free) and sells the mixture at {inr(sp_mix)} per litre to gain {g}%. What is the ratio of water to milk?", rat(w, 1),
            [(rat(g, 100), "used the gain as the water share"), (rat(sp_mix - cp, cp), "used the price gap"), (rat(1, w), "inverted"), (rat(sp_mix - need_cp, need_cp), "compared the wrong prices"), (rat(w * 2, 1), "doubled")],
            f"Cost of mixture must be {sp_mix} × 100/{100 + g} = {num(need_cp)}; milk : mixture = {num(need_cp)} : {cp} → water : milk = {rat(w, 1)}.", dict(cp=cp, sp_mix=sp_mix, g=g))
    for a, b, wa in [(25, 40, 3), (60, 90, 2)]:
        m = F(a * wa + b, wa + 1)
        add("M18", "Mean price, ratio with 1", "amount", f"For every 1 kg of coffee at {inr(b)}/kg, a seller adds {wa} kg at {inr(a)}/kg. What is the cost per kg of the blend?", inr(m),
            [(inr(F(a + b, 2)), "took the simple average"), (inr(F(b * wa + a, wa + 1)), "swapped the weights"), (inr(m + 2), "slipped by 2"), (inr(m - 2), "slipped by 2"), (inr(a * wa + b), "forgot to divide")],
            f"({wa} × {a} + {b})/{wa + 1} = {inr(m)}.", dict(a=a, b=b, wa=wa))
    for T, d in [(50, 10), (40, 8)]:
        k = 2; v = T * (1 - F(d, T)) ** k
        add("M19", "Wine taken out twice", "litres", f"A cask holds {T} litres of wine. {d} litres are drawn and replaced with water; then {d} litres of the mixture are drawn and replaced with water again. How much water is in the cask now?", unit(T - v, "litres"),
            [(unit(2 * d, "litres"), "added the draws"), (unit(v, "litres"), "gave the wine"), (unit(d, "litres"), "counted one draw"), (unit(T - v + 2, "litres"), "slipped by 2"), (unit(T - v - 2, "litres"), "slipped by 2")],
            f"Wine left = {T} × (1 − {d}/{T})² = {num(v)} L; water = {num(T - v)} L.", dict(T=T, d=d))
    for r1, r2 in [((5, 3), (3, 1)), ((2, 1), (7, 2))]:
        # in what ratio must the two mixtures be mixed to get milk:water = target? choose target as midpoint concentration
        c1, c2 = F(r1[0], sum(r1)), F(r2[0], sum(r2)); tgt = (c1 + c2) / 2 + (c2 - c1) / 6
        q = rat(c2 - tgt, tgt - c1)
        add("M20", "Ratio of two mixtures for a target", "ratio", f"Mixture A has milk and water in the ratio {r1[0]} : {r1[1]} and mixture B in the ratio {r2[0]} : {r2[1]}. In what ratio must A and B be mixed so that milk forms {fr(tgt)} of the result?", q,
            [(rat(tgt - c1, c2 - tgt), "inverted"), (rat(r1[0], r2[0]), "used the milk terms"), (rat(sum(r1), sum(r2)), "used the totals"), ("1 : 1", "assumed equal parts"), (rat(c2, c1), "compared the strengths")],
            f"Milk fractions {fr(c1)} and {fr(c2)}; A : B = ({fr(c2)} − {fr(tgt)}) : ({fr(tgt)} − {fr(c1)}) = {q}.", dict(r1=list(r1), r2=list(r2), tgt=[tgt.numerator, tgt.denominator]))
    # ---------------- difficult ----------------
    for a, b, c, m in [(30, 40, 60, 45), (20, 35, 50, 40)]:
        # three grades; first two in ratio 1:1 combined then alligate with third
        ab = F(a + b, 2); x = rat(c - m, m - ab)
        add("D1", "Three grades, two in fixed ratio", "ratio", f"Grades costing {inr(a)}, {inr(b)} and {inr(c)} per kg are blended to cost {inr(m)} per kg. The first two are always used in equal amounts. In what ratio is (first + second) used against the third?", x,
            [(rat(m - ab, c - m), "inverted"), (rat(c - m, m - a), "used only the first grade"), (rat(c - m, m - b), "used only the second grade"), (rat(2, 1), "assumed two parts to one"), (rat(c, a + b), "used the prices")],
            f"First + second average {num(ab)}; ({c} − {m}) : ({m} − {num(ab)}) = {x}.", dict(a=a, b=b, c=c, m=m))
    for T, d, left in [(60, 12, None), (100, 20, None)]:
        k = 3; v = T * (1 - F(d, T)) ** k
        add("D2", "Three replacements", "ratio", f"From {T} litres of pure juice, {d} litres are removed and replaced with water three times in all. What is the final ratio of juice to water?", rat(v, T - v),
            [(rat(T - 3 * d, 3 * d), "subtracted the draws"), (rat(T * (1 - F(d, T)) ** 2, T - T * (1 - F(d, T)) ** 2), "did it twice"), (rat(T - v, v), "inverted"), (rat(T - d, d), "did it once"), (rat(v, T), "used the total")],
            f"Juice = {T} × (1 − {d}/{T})³ = {num(v)} L; water = {num(T - v)} L → {rat(v, T - v)}.", dict(T=T, d=d))
    for a, b, sp, g, other in [(36, 48, 50, 25, 40), (120, 150, 154, 10, 150)]:
        m = F(sp * 100, 100 + g)
        add("D3", "Profit with alligation (trap)", "ratio", f"Wheat costing {inr(a)}/kg and {inr(b)}/kg is mixed and sold at {inr(sp)}/kg at a {g}% profit. In what ratio are the two kinds mixed?", rat(b - m, m - a),
            [(rat(b - sp, sp - a) if sp < b else rat(sp - a, sp - b), "did not remove the profit"), (rat(m - a, b - m), "inverted"), (rat(b - sp * F(100 - g, 100), sp * F(100 - g, 100) - a), "took " + str(g) + "% off the SP"), (rat(a, b), "used the prices"), ("1 : 1", "assumed equal parts")],
            f"Cost of mixture = {sp} × 100/{100 + g} = {num(m)}; ratio = ({b} − {num(m)}) : ({num(m)} − {a}) = {rat(b - m, m - a)}.", dict(a=a, b=b, sp=sp, g=g))
    for T, r, nr, sw in [(60, (7, 5), (7, 9), 9), (80, (3, 1), (3, 2), 0)]:
        # remove x litres of mixture and add x litres of water to change ratio r -> nr
        m0 = F(T * r[0], sum(r))
        x = bf(lambda x: (m0 - F(x * r[0], sum(r))) * nr[1] == (T - m0 - F(x * r[1], sum(r)) + x) * nr[0], 1, T)
        add("D4", "Draw off to reach a ratio", "litres", f"A {T}-litre mixture has milk and water in the ratio {r[0]} : {r[1]}. How many litres of the mixture must be replaced with water to make the ratio {nr[0]} : {nr[1]}?", unit(x, "litres"),
            [(unit(F(T * r[0], sum(r)) - F(T * nr[0], sum(nr)), "litres"), "compared milk shares of the old volume"), (unit(x * 2, "litres"), "doubled"), (unit(x + 3, "litres"), "slipped by 3"), (unit(F(x, 2), "litres"), "halved"), (unit(T - x, "litres"), "gave the volume kept"), (unit(x - 3, "litres"), "slipped by 3"), (unit(x + 6, "litres"), "slipped by 6")],
            f"Milk falls from {num(m0)} to {num(m0 * (1 - F(x, T)))} L while volume stays {T} L → x = {x} L.", dict(T=T, r=list(r), nr=list(nr)))
    for a, b in [(20, 30), (10, 30)]:
        add("D5", "Equal costs, not equal weights (trap)", "amount", f"A trader spends equal amounts on two grades of tea costing {inr(a)} and {inr(b)} per kg and mixes all of it. What is the cost per kg of the mixture?", inr(F(2 * a * b, a + b)),
            [(inr(F(a + b, 2)), "assumed equal weights"), (inr(F(a + b, 2) + 1), "averaged and slipped"), (inr(F(2 * a * b, a + b) + 2), "slipped by 2"), (inr(F(a * b, a + b)), "forgot the 2"), (inr(b - a), "gave the gap"), (inr(F(2 * a * b, a + b) - 2), "slipped by 2")],
            f"Equal money → weights ∝ 1/price; cost = 2ab/(a + b) = {inr(F(2 * a * b, a + b))}.", dict(a=a, b=b))

SOLVE = {
    "E1": lambda p: next((x, y) for x in range(1, 100) for y in range(1, 100) if p["a"] * x + p["b"] * y == p["m"] * (x + y) and gcd(x, y) == 1),
    "E2": lambda p: inr(F(p["a"] * p["r"][0] + p["b"] * p["r"][1], sum(p["r"]))),
    "E3": lambda p: unit(F(p["T"] * p["w"], p["m"] + p["w"]), "litres"),
    "E4": lambda p: next((x, y) for x in range(1, 100) for y in range(1, 100) if p["p1"] * x + p["p2"] * y == p["m"] * (x + y) and gcd(x, y) == 1),
    "E5": lambda p: F(p["n"] * p["a"] + p["k"] * p["b"], p["n"] + p["k"]),
    "M1": lambda p: next((x, y) for x in range(1, 200) for y in range(1, 200) if (p["a"] * x + p["b"] * y) * (100 + p["g"]) == p["sp"] * 100 * (x + y) and gcd(x, y) == 1),
    "M2": lambda p: unit(__import__("functools").reduce(lambda m, _: m - m * F(p["frac"], p["T"]), range(p["k"]), F(p["T"])), "litres"),
    "M3": lambda p: unit(next(F(x, 10) for x in range(0, 10000) if F(p["T"] * p["r"][0], sum(p["r"])) * p["nr"][1] == (F(p["T"] * p["r"][1], sum(p["r"])) + F(x, 10)) * p["nr"][0]), "litres"),
    "M4": lambda p: (F(p["r1"][0], sum(p["r1"])) * p["q"][0] + F(p["r2"][0], sum(p["r2"])) * p["q"][1], F(p["r1"][1], sum(p["r1"])) * p["q"][0] + F(p["r2"][1], sum(p["r2"])) * p["q"][1]),
    "M5": lambda p: pct(F(p["w"] * 100, p["milk"])),
    "M6": lambda p: unit(bf(lambda x: p["a"] * x + p["b"] * (p["T"] - x) == p["m"] * p["T"], 1, p["T"]), "kg"),
    "M7": lambda p: bf(lambda k: p["avgA"] * k + p["avgB"] * (p["n"] - k) == p["avg_all"] * p["n"], 1, p["n"]),
    "M8": lambda p: unit(next(F(x, 10) for x in range(1, 10000) if (F(p["T"] * p["d"], 100) + F(x, 10)) * 100 == p["c"] * (p["T"] + F(x, 10))), "litres"),
    "M9": lambda p: unit(next(F(x, 10) for x in range(1, 10000) if F(p["T"] * p["c"], 100) * 100 == p["d"] * (p["T"] + F(x, 10))), "litres"),
    "M10": lambda p: unit(next(F(t, 10) for t in range(0, p["H"] * 10 + 1) if F(t, 10) * p["a"] + (p["H"] - F(t, 10)) * p["b"] == p["D"]), "hours"),
    "M11": lambda p: inr(bf(lambda x: x * p["p1"] + (p["T"] - x) * p["p2"] == p["total_int"] * 100, 1, p["T"])),
    "M12": lambda p: pct(F(p["c1"] * p["ratio"][0] + p["c2"] * p["ratio"][1], sum(p["ratio"]))),
    "M13": lambda p: (F(p["v0"]) * (1 - F(p["d"], p["v0"] + p["w0"])), F(p["w0"]) * (1 - F(p["d"], p["v0"] + p["w0"])) + p["d"]),
    "M14": lambda p: next((x, y) for x in range(1, 100) for y in range(1, 100) if p["a"] * x + p["b"] * y == p["m"] * (x + y) and gcd(x, y) == 1),
    "M15": lambda p: pct(F(p["v1"] * p["s1"] + p["v2"] * p["s2"], p["v1"] + p["v2"])),
    "M16": lambda p: bf(lambda g: g * p["pg"] + (p["T"] - g) * p["pb"] == p["tot_pass"] * p["T"], 1, p["T"]),
    "M17": lambda p: (F(p["cp"] * (100 + p["g"]), p["sp_mix"] * 100) - 1, 1),
    "M18": lambda p: inr(F(p["a"] * p["wa"] + p["b"], p["wa"] + 1)),
    "M19": lambda p: unit(p["T"] - __import__("functools").reduce(lambda m, _: m - m * F(p["d"], p["T"]), range(2), F(p["T"])), "litres"),
    "M20": lambda p: (lambda c1, c2, t: next((x, y) for x in range(1, 100) for y in range(1, 100) if c1 * x + c2 * y == t * (x + y) and gcd(x, y) == 1))(F(p["r1"][0], sum(p["r1"])), F(p["r2"][0], sum(p["r2"])), F(*p["tgt"])),
    "D1": lambda p: next((x, y) for x in range(1, 100) for y in range(1, 100) if F(p["a"] + p["b"], 2) * x + p["c"] * y == p["m"] * (x + y) and gcd(x, y) == 1),
    "D2": lambda p: (lambda v: (v, p["T"] - v))(__import__("functools").reduce(lambda m, _: m - m * F(p["d"], p["T"]), range(3), F(p["T"]))),
    "D3": lambda p: next((x, y) for x in range(1, 200) for y in range(1, 200) if (p["a"] * x + p["b"] * y) * (100 + p["g"]) == p["sp"] * 100 * (x + y) and gcd(x, y) == 1),
    "D4": lambda p: unit(bf(lambda x: F(p["T"] * p["r"][0], sum(p["r"])) * (1 - F(x, p["T"])) * p["nr"][1] == (p["T"] - F(p["T"] * p["r"][0], sum(p["r"])) * (1 - F(x, p["T"]))) * p["nr"][0], 1, p["T"]), "litres"),
    "D5": lambda p: inr(F(2 * 60, 60 // p["a"] + 60 // p["b"])),
}
