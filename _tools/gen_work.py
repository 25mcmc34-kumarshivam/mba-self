from qengine import *
NAME, SHORT = "Time & Work", "work"
PATTERN = ("PYQ Q18 (2 marks): man-hours with a relative efficiency (B is a fraction as efficient as A, works different hours per "
           "day). Medium questions use efficiency ratios, hours-per-day changes, M1D1H1 = M2D2H2, joining/leaving workers and wages "
           "shared by work done.")
def bf(cond, lo=1, hi=10000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def days(x): return unit(x, "days")

def build(add):
    add = with_slips(add)
    for a, b in [(12, 24), (15, 10)]:
        v = F(a * b, a + b)
        add("E1", "Two together", "days", f"P can finish a job in {a} days and Q in {b} days. How long will they take working together?", days(v),
            [(days(F(a + b, 2)), "averaged the days"), (days(a + b), "added the days"), (days(abs(a - b)), "took the difference"), (days(v + 2), "slipped by 2"), (days(F(a * b, abs(a - b))), "subtracted the rates")],
            f"1/{a} + 1/{b} = {fr(F(1, a) + F(1, b))} per day → {num(v)} days.", dict(a=a, b=b))
    for m, d, m2 in [(12, 15, 20), (8, 21, 14)]:
        v = F(m * d, m2)
        add("E2", "More workers, fewer days", "days", f"{m} workers can build a wall in {d} days. How many days will {m2} workers take?", days(v),
            [(days(F(m2 * d, m)), "used direct proportion"), (days(d - (m2 - m)), "subtracted the extra workers"), (days(F(d * m, m + m2)), "added the workers"), (days(v + 1), "slipped by 1"), (days(v - 1), "slipped by 1"), (days(v + 3), "slipped by 3"), (days(v - 3), "slipped by 3")],
            f"{m} × {d} = {m * d} worker-days; ÷ {m2} = {num(v)} days.", dict(m=m, d=d, m2=m2))
    for a, k in [(20, 2), (18, 3)]:
        v = F(a, k)
        add("E3", "Twice as fast", "days", f"A takes {a} days to do a job. B works {k} times as fast as A. How long does B take alone?", days(v),
            [(days(a * k), "multiplied"), (days(a - k), "subtracted"), (days(F(a, k + 1)), "found the time together"), (days(v + 2), "slipped by 2"), (days(a + k), "added")],
            f"B's time = {a}/{k} = {num(v)} days.", dict(a=a, k=k))
    for a, t in [(16, 4), (25, 5)]:
        v = 1 - F(t, a)
        add("E4", "Fraction left", "fraction", f"A can complete a task in {a} days. What fraction of the task is left after he works for {t} days?", fr(v),
            [(fr(F(t, a)), "gave the part done"), (fr(F(a - t, t)), "divided by the days worked"), (fr(F(1, t)), "used 1/t"), (fr(F(t, a - t)), "compared done with left"), (fr(v - F(1, a)), "slipped by a day")],
            f"Done = {t}/{a}; left = {fr(v)}.", dict(a=a, t=t))
    for a, b, together in [(10, None, 6), (20, None, 12)]:
        bb = F(a * together, a - together)
        add("E5", "One alone from together", "days", f"A and B together finish a job in {together} days. A alone takes {a} days. How long does B take alone?", days(bb),
            [(days(a - together), "subtracted the days"), (days(a + together), "added the days"), (days(F(a * together, a + together)), "added the rates"), (days(bb + 3), "slipped by 3"), (days(together * 2), "doubled the joint time")],
            f"1/{together} − 1/{a} = {fr(F(1, together) - F(1, a))} → B = {num(bb)} days.", dict(a=a, together=together))
    # ---------------- medium ----------------
    for a, ha, eff, D in [(12, 6, (3, 4), 12), (9, 10, (5, 6), 12)]:
        need = F(a * ha) / F(*eff); hb = need / D
        add("M1", "Hours per day for a slower worker", "hours", f"P finishes a job in {a} days working {ha} hours a day. Q is only {eff[0]}/{eff[1]} as efficient as P but must finish the same job in {D} days. How many hours a day must Q work?", unit(hb, "hours"),
            [(unit(F(a * ha, D), "hours"), "ignored the efficiency"), (unit(F(a * ha, D) * F(*eff), "hours"), "multiplied by the efficiency"), (unit(ha, "hours"), "kept P's hours"), (unit(hb + 1, "hours"), "slipped by 1"), (unit(hb + 2, "hours"), "slipped by 2"), (unit(hb - 1, "hours"), "slipped by 1"), (unit(hb + 3, "hours"), "slipped by 3")],
            f"P needs {a * ha} hours; Q needs {a * ha} ÷ {fr(F(*eff))} = {num(need)} hours; over {D} days → {num(hb)} hours a day.", dict(a=a, ha=ha, eff=list(eff), D=D))
    for m1, d1, h1, m2, h2 in [(15, 24, 8, 20, 9), (12, 18, 10, 9, 8)]:
        v = F(m1 * d1 * h1, m2 * h2)
        add("M2", "M1D1H1 = M2D2H2", "days", f"{m1} men working {h1} hours a day finish a road in {d1} days. In how many days will {m2} men finish it working {h2} hours a day?", days(v),
            [(days(F(m2 * d1 * h2, m1 * h1)), "inverted the proportion"), (days(F(m1 * d1, m2)), "ignored the hours"), (days(F(d1 * h1, h2)), "ignored the men"), (days(v + 2), "slipped by 2"), (days(v - 2), "slipped by 2"), (days(v + 4), "slipped by 4")],
            f"{m1} × {d1} × {h1} = {m2} × D × {h2} → D = {num(v)}.", dict(m1=m1, d1=d1, h1=h1, m2=m2, h2=h2))
    for a, b, t in [(20, 30, 6), (18, 24, 6)]:
        rest = (1 - t * (F(1, a) + F(1, b))) * b
        add("M3", "One leaves", "days", f"A and B can do a job in {a} and {b} days. They work together for {t} days, then A leaves. How many more days does B need?", days(rest),
            [(days(b - t), "subtracted the days"), (days(F(a * b, a + b) - t), "subtracted from the joint time"), (days((1 - F(t, a)) * b), "counted only A's work"), (days(rest + 2), "slipped by 2"), (days(rest + t), "added the days already worked")],
            f"Done together = {t} × {fr(F(1, a) + F(1, b))} = {fr(t * (F(1, a) + F(1, b)))}; left {fr(1 - t * (F(1, a) + F(1, b)))} × {b} = {num(rest)} days.", dict(a=a, b=b, t=t))
    for a, b, c in [(10, 15, 30), (12, 18, 36)]:
        v = 1 / (F(1, a) + F(1, b) + F(1, c))
        add("M4", "Three together", "days", f"A, B and C can do a job in {a}, {b} and {c} days respectively. How long will all three take together?", days(v),
            [(days(F(a + b + c, 3)), "averaged the days"), (days(F(a * b, a + b)), "left out C"), (days(v + 1), "slipped by 1"), (days(v * 2), "doubled"), (days(F(c, 3)), "divided the longest time by 3"), (days(v + 3), "slipped by 3"), (days(v + 4), "slipped by 4")],
            f"1/{a} + 1/{b} + 1/{c} = {fr(F(1, a) + F(1, b) + F(1, c))} → {num(v)} days.", dict(a=a, b=b, c=c))
    for ab, bc, ca in [(12, 15, 20), (10, 12, 15)]:
        tot = (F(1, ab) + F(1, bc) + F(1, ca)) / 2; v = 1 / tot
        add("M5", "Pairs given, all three", "days", f"A and B can do a job in {ab} days, B and C in {bc} days, and C and A in {ca} days. How long will A, B and C take together?", days(v),
            [(days(1 / (F(1, ab) + F(1, bc) + F(1, ca))), "forgot to halve"), (days(F(ab + bc + ca, 3)), "averaged"), (days(v * 2), "doubled"), (days(v + 2), "slipped by 2"), (days(F(ab + bc + ca, 2)), "halved the sum of days"), (days(v + 4), "slipped by 4"), (days(v - 2), "slipped by 2")],
            f"2(A + B + C) = 1/{ab} + 1/{bc} + 1/{ca} = {fr(2 * tot)} → A + B + C = {fr(tot)} → {num(v)} days.", dict(ab=ab, bc=bc, ca=ca))
    for ab, bc, ca, who in [(12, 15, 20, "A"), (10, 12, 15, "C")]:
        tot = (F(1, ab) + F(1, bc) + F(1, ca)) / 2; rate = tot - (F(1, bc) if who == "A" else F(1, ab)); v = 1 / rate
        add("M6", "Pairs given, one alone", "days", f"A and B together take {ab} days, B and C {bc} days, and C and A {ca} days to do a job. How long will {who} alone take?", days(v),
            [(days(1 / tot), "gave all three together"), (days(F(ab + ca, 2) if who == "A" else F(bc + ca, 2)), "averaged two pair times"), (days(v / 2), "halved"), (days(v + 5), "slipped by 5"), (days(1 / (F(1, ab) + F(1, ca) - F(1, bc))), "forgot to halve")],
            f"A + B + C = {fr(tot)}; {who} = {fr(tot)} − {fr(F(1, bc) if who == 'A' else F(1, ab))} = {fr(rate)} → {num(v)} days.", dict(ab=ab, bc=bc, ca=ca, who=who))
    for a, b, W in [(6, 8, 2800), (10, 15, 4500)]:
        sa = W * F(1, a) / (F(1, a) + F(1, b))
        add("M7", "Wages shared by work", "amount", f"A can do a job in {a} days and B in {b} days. They do it together and are paid {inr(W)}. What is A's share?", inr(sa),
            [(inr(W - sa), "gave B's share"), (inr(F(W, 2)), "split equally"), (inr(F(W * a, a + b)), "shared in the ratio of days"), (inr(sa + 100), "slipped by 100"), (inr(sa - 100), "slipped by 100")],
            f"Shares ∝ rates 1/{a} : 1/{b} = {b} : {a}; A = {b}/{a + b} × {W} = {inr(sa)}.", dict(a=a, b=b, W=W))
    for a, k in [(30, 3), (24, 2)]:
        # A is k times as efficient as B; together they finish in a days? → B alone
        b = a * (k + 1)
        add("M8", "Efficiency ratio, together given", "days", f"A is {k} times as efficient as B. Together they finish a job in {a} days. How long will B take alone?", days(b),
            [(days(F(a * (k + 1), k)), "gave A's time"), (days(a * k), "multiplied by k"), (days(a + k), "added"), (days(b + 4), "slipped by 4"), (days(a * (k + 2)), "added an extra share")],
            f"Rates A : B = {k} : 1; B does 1/{k + 1} of the joint rate → B alone = {a} × {k + 1} = {b} days.", dict(a=a, k=k))
    for m, d, after, extra in [(20, 30, 10, 5), (30, 40, 16, 10)]:
        v = after + F((m * d - m * after), m + extra)
        add("M9", "Workers join midway", "days", f"{m} men can finish a job in {d} days. After {after} days, {extra} more men join. In how many days in all is the job finished?", days(v),
            [(days(F(m * d, m + extra)), "assumed they joined at the start"), (days(d), "ignored the new men"), (days(v - after), "gave the days after joining"), (days(v + 2), "slipped by 2"), (days(v - 2), "slipped by 2")],
            f"Left after {after} days: {m * (d - after)} man-days; with {m + extra} men: {num(F(m * (d - after), m + extra))} days; total {num(v)}.", dict(m=m, d=d, after=after, extra=extra))
    for a, b in [(12, 24), (10, 15)]:
        # alternate days starting with A
        rate_pair = F(1, a) + F(1, b); full = int(1 / rate_pair); done = full * rate_pair
        t = 2 * full + (1 if done + F(1, a) >= 1 else 1 + (1 - done - F(1, a)) / F(1, b))
        if done + F(1, a) < 1: t = 2 * full + 1 + (1 - done - F(1, a)) * b
        else: t = 2 * full + (1 - done) * a
        add("M10", "Alternate days", "days", f"A can do a job in {a} days and B in {b} days. They work on alternate days, A starting. In how many days is the job finished?", days(t),
            [(days(F(a * b, a + b)), "worked them together"), (days(2 * F(a * b, a + b)), "doubled the joint time"), (days(F(a + b, 2)), "averaged"), (days(t + 1), "slipped by 1"), (days(t - 1), "slipped by 1"), (days(t + 2), "slipped by 2")],
            f"Each 2-day pair does {fr(rate_pair)}; after {2 * full} days {fr(done)} is done; the rest takes {num(t - 2 * full)} more day(s) → {num(t)} days.", dict(a=a, b=b))
    for a, b, c in [(20, 30, 60), (24, 40, 30)]:
        # A and B fill, C undoes work? use: A and B work, C destroys? Use 'A and B start; C joins after 2 days' simpler: A,B,C together but C leaves 3 days before finish
        pass
    for a, b, c, lv in [(10, 18, 30, 4), (10, 12, 24, 3)]:
        # all three start; C leaves lv days before the end
        T = (1 + lv * F(1, c)) / (F(1, a) + F(1, b) + F(1, c))
        add("M11", "One leaves before the end", "days", f"A, B and C can do a job in {a}, {b} and {c} days. All three start together, but C leaves {lv} days before the job is finished. How long does the job take?", days(T),
            [(days(1 / (F(1, a) + F(1, b) + F(1, c))), "ignored C leaving"), (days(1 / (F(1, a) + F(1, b) + F(1, c)) + lv), "added the days C was away"), (days(F(a * b, a + b)), "left C out"), (days(T + 1), "slipped by 1"), (days(T - 1), "slipped by 1")],
            f"A and B work T days, C works T − {lv}: T({fr(F(1, a) + F(1, b))}) + (T − {lv})/{c} = 1 → T = {num(T)}.", dict(a=a, b=b, c=c, lv=lv))
    for m, w, d, m2, w2 in [((1, 2), None, None, None, None), ((2, 3), None, None, None, None)]:
        pass
    for m1, w1, d1, m2, w2 in [(4, 6, 8, 1, 5), (6, 8, 10, 2, 6)]:
        # 1 man = 2 women in work; m1 men + w1 women finish in d1 days; how long for m2 men + w2 women?
        e = 2
        v = F((m1 * e + w1) * d1, m2 * e + w2)
        add("M12", "Men and women", "days", f"One man does as much work as two women. {m1} men and {w1} women finish a job in {d1} days. How long will {m2} {'man' if m2 == 1 else 'men'} and {w2} women take?", days(v),
            [(days(F((m1 + w1) * d1, m2 + w2)), "counted men and women alike"), (days(F((m1 + w1 * e) * d1, m2 + w2 * e)), "doubled the women instead"), (days(v + 2), "slipped by 2"), (days(v - 2), "slipped by 2"), (days(F(m2 * e + w2, (m1 * e + w1)) * d1), "inverted"), (days(v + 4), "slipped by 4")],
            f"In women-units: ({m1} × 2 + {w1}) × {d1} = ({m2} × 2 + {w2}) × D → D = {num(v)}.", dict(m1=m1, w1=w1, d1=d1, m2=m2, w2=w2))
    for a, t, k in [(24, 6, 9), (30, 9, 14)]:
        doneA = F(t, a); bb = k / (1 - doneA)
        add("M13", "Finish what was left", "days", f"A can finish a job in {a} days. He works for {t} days and B completes the rest in {k} days. How long would B take to do the whole job alone?", days(bb),
            [(days(k + t), "added the days"), (days(k * a / t / 2), "scaled the wrong part"), (days(F(k * a, a - t) + 4), "slipped by 4"), (days(k), "gave B's days on the rest"), (days(a - t + k), "mixed the days")],
            f"A does {t}/{a} = {fr(doneA)}; B does {fr(1 - doneA)} in {k} days → whole in {num(bb)} days.", dict(a=a, t=t, k=k))
    for d1, more, less in [(30, 10, 6), (40, 15, 10)]:
        # x men take d1 days; with 'more' extra men it takes 'less' fewer days? find x
        x = bf(lambda x: x * d1 == (x + more) * (d1 - less) if (d1 - less) > 0 else False, 1, 1000) if any(x * d1 == (x + more) * (d1 - less) for x in range(1, 1000)) else None
        add("M14", "Find the original workforce", "number", f"A group of men can finish a job in {d1} days. If {more} more men join, it takes {less} fewer days. How many men were there at first?", num(x),
            [(num(x + more), "gave the larger group"), (num(more), "gave the extra men"), (num(F(more * d1, less)), "inverted the ratio"), (num(x + 5), "slipped by 5"), (num(x * 2), "doubled")],
            f"x × {d1} = (x + {more})({d1 - less}) → x = {x}.", dict(d1=d1, more=more, less=less))
    for a, b in [(8, 12), (15, 10)]:
        v = rat(b, a)
        add("M15", "Efficiency ratio from times", "ratio", f"A takes {a} days and B takes {b} days to do the same job. What is the ratio of A's efficiency to B's?", v,
            [(rat(a, b), "used the times directly"), (rat(a + b, b), "added"), (rat(a * a, b * b), "squared"), (rat(b - a if b > a else a - b, a), "used the gap"), (rat(b, a + b), "used the total")],
            f"Efficiency ∝ 1/time → {b} : {a} = {v}.", dict(a=a, b=b))
    for a, b, W, days_done in [(12, 20, 3000, 5), (15, 30, 4500, 6)]:
        # A and B work together for days_done days; C finishes rest in 2 days; total wages W: share of C
        done = days_done * (F(1, a) + F(1, b)); c_share = W * (1 - done)
        add("M16", "Third worker's wage", "amount", f"A and B can do a job in {a} and {b} days. They work together for {days_done} days and C finishes the rest. The total pay is {inr(W)}, shared by work done. What does C get?", inr(c_share),
            [(inr(F(W, 3)), "split three ways"), (inr(W * done), "gave A and B's pay"), (inr(W * days_done * F(1, a)), "gave A's pay"), (inr(c_share + 200), "slipped by 200"), (inr(c_share - 200), "slipped by 200")],
            f"A + B did {days_done} × {fr(F(1, a) + F(1, b))} = {fr(done)}; C did {fr(1 - done)} → {inr(c_share)}.", dict(a=a, b=b, W=W, days_done=days_done))
    for m1, d1, l1, m2, l2 in [(10, 12, 60, 15, 90), (8, 15, 40, 12, 72)]:
        v = F(d1 * l2 * m1, l1 * m2)
        add("M17", "Work with length", "days", f"{m1} workers dig a {l1} m trench in {d1} days. How many days will {m2} workers take to dig a {l2} m trench?", days(v),
            [(days(F(d1 * l1 * m1, l2 * m2)), "inverted the lengths"), (days(F(d1 * l2, l1)), "ignored the workers"), (days(F(d1 * m1, m2)), "ignored the lengths"), (days(v + 2), "slipped by 2"), (days(v - 2), "slipped by 2")],
            f"Days ∝ length/workers: {d1} × ({l2}/{l1}) × ({m1}/{m2}) = {num(v)}.", dict(m1=m1, d1=d1, l1=l1, m2=m2, l2=l2))
    for a, b in [(20, 30), (36, 45)]:
        t = F(a * b, a + b); share = rat(b, a)
        add("M18", "Share of work done together", "fraction", f"A and B, who can do a job alone in {a} and {b} days, finish it together. What fraction of the job does A do?", fr(F(b, a + b)),
            [(fr(F(a, a + b)), "used A's days"), (fr(F(1, 2)), "assumed half"), (fr(F(1, a)), "gave one day's work"), (fr(F(b - a, b)), "used the gap"), (fr(F(b, a + b) + F(1, 10)), "slipped by 1/10")],
            f"Work ∝ rate: A : B = {b} : {a}; A does {fr(F(b, a + b))}.", dict(a=a, b=b))
    for n, d in [(5, 12), (8, 15)]:
        # n persons can do job in d days; how many days for 2n persons to do twice the work?
        add("M19", "Double the work, double the men", "days", f"{n} people can paint {n} rooms in {d} days. How many days will {2 * n} people take to paint {2 * n} rooms?", days(d),
            [(days(2 * d), "doubled the days"), (days(F(d, 2)), "halved the days"), (days(4 * d), "multiplied by 4"), (days(d + 2), "slipped by 2"), (days(d - 2), "slipped by 2")],
            f"Each person paints one room in {d} days, so {d} days.", dict(n=n, d=d))
    for a, b, early in [(12, 15, 3), (18, 24, 4)]:
        # A and B together; B leaves 'early' days before completion
        T = (1 + early * F(1, b)) / (F(1, a) + F(1, b))
        add("M20", "B leaves before the end", "days", f"A and B can do a job in {a} and {b} days. They start together, but B leaves {early} days before the work is over. How long does the job take?", days(T),
            [(days(F(a * b, a + b)), "ignored B leaving"), (days(F(a * b, a + b) + early), "added the days"), (days(a - early), "subtracted the days from A's time"), (days(T + 1), "slipped by 1"), (days(T - 1), "slipped by 1"), (days(T + 2), "slipped by 2"), (days(T - 2), "slipped by 2")],
            f"T/{a} + (T − {early})/{b} = 1 → T = {num(T)}.", dict(a=a, b=b, early=early))
    # ---------------- difficult ----------------
    for a, eff, ha, hb, together in [(10, (4, 5), 6, 5, None), (10, (3, 2), 8, 8, None)]:
        hrsA = a * ha; rA = F(1, hrsA); rB = rA * F(*eff)
        T = 1 / (rA * ha + rB * hb)
        add("D1", "Different efficiencies and hours, together", "days", f"A finishes a job in {a} days working {ha} hours a day. B is {fr(F(*eff))} as efficient as A and works {hb} hours a day. Working together (each on his own hours), how many days will they take?", days(T),
            [(days(1 / (rA * ha + rA * hb)), "ignored B's efficiency"), (days(1 / (rA * ha + rB * ha)), "gave B A's hours"), (days(F(a * a, 2 * a)), "halved A's time"), (days(T + 2), "slipped by 2"), (days(T * 2), "doubled")],
            f"A does {fr(rA * ha)} per day; B does {fr(rB * hb)} per day; total {fr(rA * ha + rB * hb)} → {num(T)} days.", dict(a=a, eff=list(eff), ha=ha, hb=hb))
    for m, d, h, quit_after, quit_n in [(24, 20, 8, 8, 8), (30, 18, 6, 6, 10)]:
        rest = F(m * (d - quit_after), m - quit_n)
        add("D2", "Workers leave midway", "days", f"{m} workers can finish a job in {d} days. After {quit_after} days, {quit_n} workers leave. How many more days are needed?", days(rest),
            [(days(d - quit_after), "ignored the workers leaving"), (days(F(m * d, m - quit_n)), "assumed they left at the start"), (days(rest + quit_after), "gave the total time"), (days(rest + 2), "slipped by 2"), (days(rest - 2), "slipped by 2")],
            f"Left: {m} × {d - quit_after} = {m * (d - quit_after)} worker-days; ÷ {m - quit_n} = {num(rest)} days.", dict(m=m, d=d, quit_after=quit_after, quit_n=quit_n))
    for a, b, c in [(6, 8, 24), (10, 15, 30)]:
        # A works alone first day, A+B second, A+B+C third... repeating? Simple: A and B work together, C undoes (negative) – use: A, B build; C demolishes
        T = 1 / (F(1, a) + F(1, b) - F(1, c))
        add("D3", "One worker undoes work", "days", f"A can build a wall in {a} days and B in {b} days, but C can knock the same wall down in {c} days. If all three work at the same time, how long will the wall take to build?", days(T),
            [(days(1 / (F(1, a) + F(1, b) + F(1, c))), "added C's rate"), (days(F(a * b, a + b)), "ignored C"), (days(T + 2), "slipped by 2"), (days(T * 2), "doubled"), (days(c - F(a * b, a + b)), "subtracted the times")],
            f"1/{a} + 1/{b} − 1/{c} = {fr(F(1, a) + F(1, b) - F(1, c))} → {num(T)} days.", dict(a=a, b=b, c=c))
    for a, b, W, extra_c, total_days in [(24, 40, 3000, None, 12), (20, 30, 6000, None, 10)]:
        # A and B with help of C finish in total_days; C's share of wages
        rc = F(1, total_days) - F(1, a) - F(1, b); c_share = W * rc * total_days
        add("D4", "Helper's wage", "amount", f"A and B can do a job in {a} and {b} days. With C's help they finish it in {total_days} days and are paid {inr(W)} in all. What is C's share, if pay is by work done?", inr(c_share),
            [(inr(F(W, 3)), "split three ways"), (inr(W * F(total_days, a)), "gave A's share"), (inr(W * F(total_days, b)), "gave B's share"), (inr(c_share + 100), "slipped by 100"), (inr(c_share * 2), "doubled"), (inr(c_share - 100), "slipped by 100")],
            f"A does {total_days}/{a}, B does {total_days}/{b}; C does the rest {fr(rc * total_days)} → {inr(c_share)}.", dict(a=a, b=b, W=W, total_days=total_days))
    for n, d in [(6, 6), (9, 9)]:
        add("D5", "n cats, n mice (trap)", "number", f"{n} hens lay {n} eggs in {d} days. How many eggs will {2 * n} hens lay in {2 * d} days?", num(4 * n),
            [(num(2 * n), "doubled only once"), (num(n), "kept the same"), (num(8 * n), "doubled three times"), (num(3 * n), "added the doublings"), (num(n * d), "multiplied the given numbers")],
            f"Twice the hens and twice the days → 4 × {n} = {4 * n} eggs.", dict(n=n, d=d))

def _alt(a, b):
    w, t = F(0), 0
    while True:
        r = F(1, a) if t % 2 == 0 else F(1, b)
        if w + r >= 1: return t + (1 - w) / r
        w += r; t += 1
SOLVE = {
    "E1": lambda p: days(1 / (F(1, p["a"]) + F(1, p["b"]))),
    "E2": lambda p: days(F(p["m"] * p["d"], p["m2"])),
    "E3": lambda p: days(F(p["a"], p["k"])),
    "E4": lambda p: fr(1 - F(p["t"], p["a"])),
    "E5": lambda p: days(1 / (F(1, p["together"]) - F(1, p["a"]))),
    "M1": lambda p: unit(next(F(h, 4) for h in range(1, 400) if F(h, 4) * p["D"] * F(*p["eff"]) == p["a"] * p["ha"]), "hours"),
    "M2": lambda p: days(F(p["m1"] * p["d1"] * p["h1"], p["m2"] * p["h2"])),
    "M3": lambda p: days((1 - p["t"] * (F(1, p["a"]) + F(1, p["b"]))) * p["b"]),
    "M4": lambda p: days(1 / (F(1, p["a"]) + F(1, p["b"]) + F(1, p["c"]))),
    "M5": lambda p: days(2 / (F(1, p["ab"]) + F(1, p["bc"]) + F(1, p["ca"]))),
    "M6": lambda p: (lambda t: days(1 / (t - (F(1, p["bc"]) if p["who"] == "A" else F(1, p["ab"])))))((F(1, p["ab"]) + F(1, p["bc"]) + F(1, p["ca"])) / 2),
    "M7": lambda p: inr(F(p["W"] * p["b"], p["a"] + p["b"])),
    "M8": lambda p: days(p["a"] * (p["k"] + 1)),
    "M9": lambda p: days(p["after"] + F(p["m"] * (p["d"] - p["after"]), p["m"] + p["extra"])),
    "M10": lambda p: days(_alt(p["a"], p["b"])),
    "M11": lambda p: days((1 + F(p["lv"], p["c"])) / (F(1, p["a"]) + F(1, p["b"]) + F(1, p["c"]))),
    "M12": lambda p: days(F((p["m1"] * 2 + p["w1"]) * p["d1"], p["m2"] * 2 + p["w2"])),
    "M13": lambda p: days(p["k"] / (1 - F(p["t"], p["a"]))),
    "M14": lambda p: bf(lambda x: x * p["d1"] == (x + p["more"]) * (p["d1"] - p["less"]), 1, 1000),
    "M15": lambda p: (F(1, p["a"]), F(1, p["b"])),
    "M16": lambda p: inr(p["W"] * (1 - p["days_done"] * (F(1, p["a"]) + F(1, p["b"])))),
    "M17": lambda p: days(F(p["d1"] * p["l2"] * p["m1"], p["l1"] * p["m2"])),
    "M18": lambda p: fr(F(1, p["a"]) / (F(1, p["a"]) + F(1, p["b"]))),
    "M19": lambda p: days(F(p["d"] * 2 * p["n"] * p["n"], p["n"] * 2 * p["n"])),
    "M20": lambda p: days((1 + F(p["early"], p["b"])) / (F(1, p["a"]) + F(1, p["b"]))),
    "D1": lambda p: days(1 / (F(p["ha"], p["a"] * p["ha"]) + F(p["hb"], p["a"] * p["ha"]) * F(*p["eff"]))),
    "D2": lambda p: days(F(p["m"] * (p["d"] - p["quit_after"]), p["m"] - p["quit_n"])),
    "D3": lambda p: days(1 / (F(1, p["a"]) + F(1, p["b"]) - F(1, p["c"]))),
    "D4": lambda p: inr(p["W"] * (1 - F(p["total_days"], p["a"]) - F(p["total_days"], p["b"]))),
    "D5": lambda p: p["n"] * 2 * 2,
}
