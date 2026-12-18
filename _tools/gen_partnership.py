from qengine import *
NAME, SHORT = "Partnership", "partnership"
PATTERN = ("PYQ Q5 and Q40 (2 marks): profit-sharing ratio when partners join late or add/withdraw capital mid-way; options are "
           "three-term ratios with near-miss values. Medium questions use capital × time in new structures (unknown time, unknown capital, "
           "working-partner commission, charity first, grazing rent).")

def sim(pl, T=12):
    """pl: list of partners; each partner is a list of (month, capital from that month on). Month-by-month total."""
    out = []
    for ev in pl:
        tot = 0
        for m in range(T):
            cur = 0
            for mm, c in ev:
                if mm <= m: cur = c
            tot += cur
        out.append(tot)
    return out
def share(P, w, i): return F(P) * w[i] / sum(w)
mo = lambda x: unit(x, "months")

def build(add):
    # ---------------- easy ----------------
    for a, b, P in [(40000, 60000, 25000), (35000, 45000, 32000)]:
        A = P * a // (a + b)
        add("E1", "Capital ratio", "amount", f"Two friends start a shop with {inr(a)} and {inr(b)} for the same period. The year's profit is {inr(P)}. What is the share of the friend who invested {inr(a)}?",
            inr(A), [(inr(P - A), "gave the other friend's share"), (inr(P // 2), "split the profit equally"), (inr(P * a // b), "used a : b as a fraction of the profit"),
                     (inr(P - 2 * A if P > 2 * A else 2 * A - P), "gave the difference of the shares"), (inr(A // 2), "halved the share")], f"Share = {inr(P)} × {a}/{a + b} = {inr(A)}.", dict(a=a, b=b, P=P))
    for m in [4, 3]:
        add("E2", "Same capital, different time", "ratio", f"P and Q put in equal amounts of money. P stays for the whole year, while Q joins {m} months after the start. In what ratio should the profit be shared (P : Q)?",
            rat(12, 12 - m), [(rat(12 - m, 12), "reversed the ratio"), (rat(m, 12), "used the months Q missed"), (rat(12, m), "used the months Q missed, reversed"), (rat(12 - m, m), "compared Q's time with its gap"),
                              ("1 : 1", "ignored the time")], f"Equal capitals, so the ratio = time ratio = 12 : {12 - m} = {rat(12, 12 - m)}.", dict(m=m))
    for a, b, P in [(5, 3, 48000), (7, 4, 66000)]:
        d = P * (a - b) // (a + b)
        add("E3", "Difference of shares", "amount", f"Profit of {inr(P)} is divided between two partners in the ratio {a} : {b}. By how much does the larger share exceed the smaller?",
            inr(d), [(inr(P * a // (a + b)), "gave the larger share"), (inr(P * b // (a + b)), "gave the smaller share"), (inr(P // (a + b)), "gave one ratio part"), (inr(P * (a - b) // a), "divided by the larger term"),
                     (inr(P * (a - b) // b), "divided by the smaller term")], f"Difference = {a - b} parts of {a + b}: {inr(P)} × {a - b}/{a + b} = {inr(d)}.", dict(a=a, b=b, P=P))
    for x, t1, y, t2 in [(30000, 8, 40000, 9), (50000, 6, 20000, 10)]:
        add("E4", "Capital × time", "ratio", f"Rohit invests {inr(x)} for {t1} months and Sohan invests {inr(y)} for {t2} months. In what ratio should they share the profit (Rohit : Sohan)?",
            rat(x * t1, y * t2), [(rat(x, y), "ignored the time"), (rat(t1, t2), "ignored the capital"), (rat(y * t2, x * t1), "reversed the ratio"), (rat(x * t2, y * t1), "paired each capital with the other's time"),
                                  (rat(x + t1 * 1000, y + t2 * 1000), "added instead of multiplying")], f"{x} × {t1} : {y} × {t2} = {rat(x * t1, y * t2)}.", dict(x=x, t1=t1, y=y, t2=t2))
    for a, b, S in [(3, 5, 27000), (4, 7, 36000)]:
        P = S * (a + b) // a
        add("E5", "Total from one share", "amount", f"Two partners share profit in the ratio {a} : {b}. The first partner receives {inr(S)}. What is the total profit?",
            inr(P), [(inr(S * b // a), "gave the second partner's share"), (inr(S * (a + b) // b), "divided by the wrong term"), (inr(S * 2), "doubled the share"), (inr(S + S * b // a + S // a), "added one part too many"),
                     (inr(S * a // b + S), "inverted the ratio")], f"One part = {S}/{a} = {S // a}; total = {a + b} parts = {inr(P)}.", dict(a=a, b=b, S=S))
    # ---------------- medium ----------------
    for c, j in [((45000, 60000, 75000), (0, 3, 4)), ((200000, 300000, 400000), (0, 2, 6))]:
        w = [ci * (12 - ji) for ci, ji in zip(c, j)]
        add("M1", "Late joiners (three partners)", "ratio", f"X starts a business with {inr(c[0])}. Y joins {j[1]} months later with {inr(c[1])}, and Z joins {j[2]} months after the start with {inr(c[2])}. In what ratio should the first year's profit be shared?",
            rat(*w), [(rat(*c), "ignored the time"), (rat(*[12 - ji for ji in j]), "ignored the capital"), (rat(*[ci * (12 - ji + 1) for ci, ji in zip(c, j)]), "counted one extra month for each"),
                      (rat(*[ci * ji if ji else ci * 12 for ci, ji in zip(c, j)]), "multiplied by the months missed"), (rat(*w[::-1]), "reversed the order")],
            "Capital × months: " + " : ".join(f"{ci // 1000}k × {12 - ji}" for ci, ji in zip(c, j)) + f" = {rat(*w)}.", dict(c=list(c), j=list(j)))
    for A0, Ad, Am, B0, Bd, Bm in [(40000, 20000, 4, 70000, 20000, 6), (30000, 15000, 8, 50000, 10000, 3)]:
        w = sim([[(0, A0), (Am, A0 + Ad)], [(0, B0), (Bm, B0 - Bd)]])
        add("M2", "Add and withdraw", "ratio", f"A starts with {inr(A0)} and adds {inr(Ad)} after {Am} months. B starts with {inr(B0)} and withdraws {inr(Bd)} after {Bm} months. In what ratio should the year's profit be shared (A : B)?",
            rat(*w), [(rat(A0, B0), "used the starting capitals"), (rat(A0 + Ad, B0 - Bd), "used the final capitals"), (rat(A0 * Am + (A0 + Ad) * (12 - Am) + Ad * 1, B0 * 12), "ignored B's withdrawal"),
                      (rat(A0 * (12 - Am) + (A0 + Ad) * Am, B0 * (12 - Bm) + (B0 - Bd) * Bm), "swapped the before/after periods"), (rat(w[1], w[0]), "reversed the ratio")],
            f"A: {A0} × {Am} + {A0 + Ad} × {12 - Am} = {w[0]}; B: {B0} × {Bm} + {B0 - Bd} × {12 - Bm} = {w[1]}; ratio {rat(*w)}.", dict(A0=A0, Ad=Ad, Am=Am, B0=B0, Bd=Bd, Bm=Bm))
    for p, q, t1, t2 in [(4, 3, 8, 9), (5, 8, 12, 16)]:
        add("M3", "Capital from profit and time", "ratio", f"Two partners share profit in the ratio {p} : {q}. Their money was in the business for {t1} months and {t2} months respectively. What was the ratio of their capitals?",
            rat(F(p, t1), F(q, t2)), [(rat(p * t1, q * t2), "multiplied by the time instead of dividing"), (rat(p, q), "took the profit ratio as the capital ratio"), (rat(F(q, t2), F(p, t1)), "reversed the ratio"),
                                      (rat(t1, t2), "gave the time ratio"), (rat(F(p, t2), F(q, t1)), "divided by the other partner's time")], f"Capital = profit ÷ time: {p}/{t1} : {q}/{t2} = {rat(F(p, t1), F(q, t2))}.", dict(p=p, q=q, t1=t1, t2=t2))
    for a, b, r1, r2 in [(36000, 48000, 9, 8), (50000, 75000, 4, 3)]:
        x = next(x for x in range(12) if a * 12 * r2 == r1 * b * (12 - x))
        add("M4", "Unknown joining time", "months", f"M starts a business with {inr(a)}. Some months later N joins with {inr(b)}. At the end of the year the profit is shared in the ratio {r1} : {r2}. After how many months did N join?",
            mo(x), [(mo(12 - x), "gave the months N stayed"), (mo(x + 1), "counted one month too many"), (mo(12 - r2), "subtracted the ratio term from 12"), (mo(x * 2), "doubled the gap"),
                    (mo(r1 - r2 + x if r1 - r2 + x != x else x + 3), "added the ratio gap"), (mo(r1), "took the first ratio term as months"), (mo(r2), "took the second ratio term as months"), (mo(12 * r2 // r1), "scaled 12 by the profit ratio")], f"{a} × 12 : {b} × (12 − x) = {r1} : {r2} → 12 − x = {12 - x} → x = {x}.", dict(a=a, b=b, r1=r1, r2=r2))
    for k, a, b, P in [(10, 3, 2, 50000), (20, 2, 3, 75000)]:
        com = P * k // 100; A = com + (P - com) * a // (a + b)
        add("M5", "Working partner's commission", "amount", f"A runs the business and gets {k}% of the profit as commission; the rest is shared by A and B in the ratio {a} : {b}. If the profit is {inr(P)}, how much does A receive in all?",
            inr(A), [(inr(P * a // (a + b)), "forgot the commission"), (inr(com + P * a // (a + b)), "shared the full profit after paying commission"), (inr(com), "gave the commission only"),
                     (inr((P - com) * b // (a + b)), "gave B's share"), (inr((P - com) * a // (a + b)), "left out the commission")], f"Commission = {inr(com)}; rest {inr(P - com)} × {a}/{a + b} = {inr((P - com) * a // (a + b))}; total {inr(A)}.",
            dict(k=k, a=a, b=b, P=P))
    for k, m, P in [(3, 2, 50000), (2, 5, 56000)]:
        A = P * m // (m + k)
        add("M6", "Multiples of capital and time", "amount", f"Q's capital is {k} times P's, but P's money stays in the business {m} times as long as Q's. The total profit is {inr(P)}. What is P's share?",
            inr(A), [(inr(P - A), "gave Q's share"), (inr(P * k // (m + k)), "swapped the multiples"), (inr(P // 2), "split equally"), (inr(P * 1 // (1 + k)), "ignored the time"), (inr(P * m // (m + 1)), "ignored the capital")],
            f"P : Q = 1 × {m} : {k} × 1 = {m} : {k}; P = {inr(P)} × {m}/{m + k} = {inr(A)}.", dict(k=k, m=m, P=P))
    for c, P, S in [(24000, 50000, 20000), (45000, 64000, 24000)]:
        B = c * (P - S) // S
        add("M7", "Unknown capital", "amount", f"Lata invests {inr(c)} and Mona invests some money for the same period. Out of a profit of {inr(P)}, Lata gets {inr(S)}. How much did Mona invest?",
            inr(B), [(inr(P - S), "gave Mona's profit"), (inr(c * S // (P - S)), "inverted the ratio"), (inr(c * P // S), "used the total profit"), (inr(P - c if P > c else c - S), "subtracted capital from profit"),
                     (inr(B - c if B > c else B + c), "gave the difference of the capitals")], f"Lata : Mona = {S} : {P - S}; Mona = {c} × {P - S}/{S} = {inr(B)}.", dict(c=c, P=P, S=S))
    for A0, m, B0 in [(80000, 6, 50000), (60000, 8, 45000)]:
        w = sim([[(0, A0), (m, A0 // 2)], [(0, B0)]])
        add("M8", "Half withdrawn", "ratio", f"E invests {inr(A0)} and F invests {inr(B0)}. After {m} months E withdraws half of his money. In what ratio is the year's profit shared (E : F)?",
            rat(*w), [(rat(A0, B0), "ignored the withdrawal"), (rat(A0 // 2, B0), "used half for the whole year"), (rat(A0 * m, B0 * 12), "dropped E's later months"), (rat(w[1], w[0]), "reversed the ratio"),
                      (rat(A0 * (12 - m) + A0 // 2 * m, B0 * 12), "applied the halving at the wrong time"), (rat(A0 * m + A0 // 2 * (12 - m), B0 * (12 - m)), "gave F only the later months"), (rat(A0 // 2 * (12 - m), B0 * 12), "dropped E's first " + str(m) + " months")], f"E: {A0} × {m} + {A0 // 2} × {12 - m} = {w[0]}; F: {B0} × 12 = {w[1]}.", dict(A0=A0, m=m, B0=B0))
    for c, t, P in [((2, 3, 4), (6, 5, 3), 65000), ((3, 4, 5), (4, 3, 2), 85000)]:
        w = [a * b for a, b in zip(c, t)]; C = P * w[2] // sum(w)
        add("M9", "Ratio of capitals and of times", "amount", f"Three partners' capitals are in the ratio {':'.join(map(str, c)).replace(':', ' : ')} and the periods of their investments are in the ratio {' : '.join(map(str, t))}. The profit is {inr(P)}. What is the third partner's share?",
            inr(C), [(inr(P * c[2] // sum(c)), "used the capital ratio only"), (inr(P * t[2] // sum(t)), "used the time ratio only"), (inr(P * w[0] // sum(w)), "gave the first partner's share"),
                     (inr(P // 3), "split equally"), (inr(P * w[1] // sum(w)), "gave the second partner's share")], f"Products: {' : '.join(map(str, w))}; third = {inr(P)} × {w[2]}/{sum(w)} = {inr(C)}.", dict(c=list(c), t=list(t), P=P))
    for a, x in [(30000, 4), (42000, 5)]:
        y = a * 12 // (12 - x)
        add("M10", "Equal profits", "amount", f"G starts with {inr(a)}. H joins {x} months later. At the year end both get equal profit. How much did H invest?",
            inr(y), [(inr(a), "ignored the late start"), (inr(a * (12 - x) // 12), "scaled the wrong way"), (inr(a * 12 // x), "divided by the months missed"), (inr(a + a * x // 12), "added a part for the gap"),
                     (inr(y + a // 12), "counted one month less")], f"{a} × 12 = y × {12 - x} → y = {inr(y)}.", dict(a=a, x=x))
    for k, a, b, S in [(10, 5, 4, 30000), (20, 3, 5, 21000)]:
        rest = S * (a + b) // a; P = rest * 100 // (100 - k)
        add("M11", "Charity first", "amount", f"A firm first gives {k}% of its profit to charity and then shares the rest between X and Y in the ratio {a} : {b}. X gets {inr(S)}. What was the total profit?",
            inr(P), [(inr(rest), "forgot the charity"), (inr(rest * (100 + k) // 100), "added " + str(k) + "% instead of dividing"), (inr(S * (a + b) // b), "used Y's term"), (inr(P - rest), "gave the charity amount"),
                     (inr(rest + S), "added X's share again")], f"Shared part = {S} × {a + b}/{a} = {rest}, which is {100 - k}% of the profit; profit = {inr(P)}.", dict(k=k, a=a, b=b, S=S))
    for fa, ta, fb, tb, P in [((1, 3), (1, 4), (1, 4), (1, 2), 7500), ((1, 5), (1, 2), (3, 10), (2, 3), 16000)]:
        fc = 1 - F(*fa) - F(*fb); w = [F(*fa) * F(*ta), F(*fb) * F(*tb), fc]; C = P * w[2] / sum(w)
        add("M12", "Fractions of capital and time", "amount", f"P supplies {fr(F(*fa))} of the capital for {fr(F(*ta))} of the time, Q supplies {fr(F(*fb))} of the capital for {fr(F(*tb))} of the time, and R supplies the rest of the capital for the whole time. Out of a profit of {inr(P)}, what is R's share?",
            inr(C), [(inr(P * fc), "used R's capital fraction only"), (inr(P * w[0] / sum(w)), "gave P's share"), (inr(P * w[1] / sum(w)), "gave Q's share"), (inr(F(P, 3)), "split equally"),
                     (inr(P * fc / (F(*fa) + F(*fb) + fc) * 2 if P * fc * 2 < P else P - P * fc), "ignored the time fractions"), (inr(P - C), "gave P and Q together"), (inr(C * 2 if C * 2 < P else C // 2), "doubled/halved R's weight")], f"Weights: {fr(w[0])} : {fr(w[1])} : {fr(w[2])} = {rat(*w)}; R = {inr(C)}.",
            dict(fa=list(fa), ta=list(ta), fb=list(fb), tb=list(tb), P=P))
    for r, who, m, P in [((4, 5, 6), 0, 6, 70000), ((3, 4, 5), 0, 4, 55000)]:
        k = 10000; pl = [[(0, ri * k)] for ri in r]; pl[who].append((m, r[who] * k // 2)); w = sim(pl); A = P * w[0] // sum(w)
        add("M13", "Withdrawal changes the ratio", "amount", f"A, B and C invest in the ratio {' : '.join(map(str, r))}. After {m} months A takes out half of his capital. The year's profit is {inr(P)}. What is A's share?",
            inr(A), [(inr(P * r[0] // sum(r)), "ignored the withdrawal"), (inr(P * r[0] // 2 // (sum(r) - r[0] // 2 * 0) if False else P * r[0] // (2 * sum(r) - r[0])), "used half capital for the whole year"),
                     (inr(P * w[1] // sum(w)), "gave B's share"), (inr(P * w[2] // sum(w)), "gave C's share"), (inr(A // 2), "halved A's share")], f"A: {r[0]} × {m} + {num(F(r[0], 2))} × {12 - m} = {num(F(w[0], k))}; B: {r[1] * 12}; C: {r[2] * 12}; A's share = {inr(A)}.",
            dict(r=list(r), m=m, P=P))
    for S, t1, t2 in [(90000, 10, 8), (100000, 8, 12)]:
        A = S * t2 // (t1 + t2)
        add("M14", "Equal shares, unknown split", "amount", f"J and K together invest {inr(S)}. J's money is used for {t1} months and K's for {t2} months, and they share the profit equally. How much did J invest?",
            inr(A), [(inr(S - A), "gave K's capital"), (inr(S // 2), "split the capital equally"), (inr(S * t1 // (t1 + t2)), "matched capital with own time"), (inr(A * 2 if 2 * A < S else S - 2 * (S - A)), "doubled the gap"),
                     (inr(abs(S - 2 * A)), "gave the difference of the capitals"), (inr(S * t2 // t1), "scaled the total by K's time over J's"), (inr(S * t2 // (2 * t1)), "divided by twice J's time"), (inr(S // 4), "took one-fourth of the total")], f"J × {t1} = K × {t2} with J + K = {S} → J = {S} × {t2}/{t1 + t2} = {inr(A)}.", dict(S=S, t1=t1, t2=t2))
    for c, D in [((30000, 45000, 50000), 8000), ((40000, 60000, 100000), 9000)]:
        r = [ci // hcf(*c) for ci in c]; part = D // (r[2] - r[0]); P = part * sum(r)
        add("M15", "Total from a difference of shares", "amount", f"Three partners invest {inr(c[0])}, {inr(c[1])} and {inr(c[2])} for the same period. The third partner's share of the profit is {inr(D)} more than the first's. What is the total profit?",
            inr(P), [(inr(D * sum(r) // r[2]), "divided by the third term"), (inr(D * 3), "multiplied the gap by the number of partners"), (inr(part * r[2]), "gave the third partner's share"),
                     (inr(part * r[1]), "gave the second partner's share"), (inr(D * sum(r) // r[0]), "divided by the first term")], f"Ratio {' : '.join(map(str, r))}; difference = {r[2] - r[0]} parts = {D} → part = {part}; total = {sum(r)} parts = {inr(P)}.", dict(c=list(c), D=D))
    for g, R in [(((12, 6), (10, 9), (9, 4)), 6600), (((15, 4), (20, 6), (18, 5)), 8100)]:
        w = [a * b for a, b in g]; C = R * w[2] // sum(w)
        add("M16", "Grazing rent", "amount", f"Three farmers rent a pasture for {inr(R)}. The first grazes {g[0][0]} cows for {g[0][1]} months, the second {g[1][0]} cows for {g[1][1]} months and the third {g[2][0]} cows for {g[2][1]} months. How much rent should the third farmer pay?",
            inr(C), [(inr(R * g[2][0] // sum(x for x, _ in g) if R * g[2][0] % sum(x for x, _ in g) == 0 else R // 3 + 100), "used the number of cows only"), (inr(R // 3), "split equally"), (inr(R * w[0] // sum(w)), "gave the first farmer's rent"),
                     (inr(R * w[1] // sum(w)), "gave the second farmer's rent"), (inr(R * g[2][1] // sum(t for _, t in g)), "used the months only"), (inr(R * w[2] // (w[0] + w[1])), "divided by the other two only"), (inr(R - R * w[2] // sum(w)), "gave the other two together")], f"Cow-months: {' : '.join(map(str, w))}; third = {inr(R)} × {w[2]}/{sum(w)} = {inr(C)}.",
            dict(g=[list(x) for x in g], R=R))
    for a, ta, b, tb, L in [(36000, 10, 27000, 12, 9500), (50000, 6, 40000, 12, 6500)]:
        A = L * a * ta // (a * ta + b * tb)
        add("M17", "Sharing a loss", "amount", f"S invests {inr(a)} for {ta} months and T invests {inr(b)} for {tb} months. The business makes a loss of {inr(L)}. How much of the loss does S bear?",
            inr(A), [(inr(L - A), "gave T's part of the loss"), (inr(L * a // (a + b) if L * a % (a + b) == 0 else L // 2 + 250), "ignored the time"), (inr(L // 2), "split equally"), (inr(L * ta // (ta + tb)), "ignored the capital"),
                     (inr(abs(L - 2 * A)), "gave the difference")], f"S : T = {a * ta} : {b * tb} = {rat(a * ta, b * tb)}; S bears {inr(A)}.", dict(a=a, ta=ta, b=b, tb=tb, L=L))
    for a, b, m, c in [(60000, 40000, 4, 50000), (30000, 45000, 8, 60000)]:
        w = sim([[(0, a)], [(0, b), (m, 0)], [(m, c)]])
        add("M18", "One leaves, one joins", "ratio", f"U and V start a business with {inr(a)} and {inr(b)}. After {m} months V leaves and W joins with {inr(c)} for the rest of the year. In what ratio is the year's profit shared (U : V : W)?",
            rat(*w), [(rat(a, b, c), "ignored the time"), (rat(a * 12, b * 12, c * (12 - m)), "kept V for the whole year"), (rat(a * 12, b * (12 - m), c * m), "swapped V's and W's months"),
                      (rat(a * m, b * m, c * (12 - m)), "gave U only the first " + str(m) + " months"), (rat(*w[::-1]), "reversed the order")], f"U {a} × 12, V {b} × {m}, W {c} × {12 - m} → {rat(*w)}.", dict(a=a, b=b, m=m, c=c))
    for s, a, b, P in [(2000, 2, 1, 84000), (1500, 3, 5, 98000)]:
        sal = 12 * s; A = sal + (P - sal) * a // (a + b)
        add("M19", "Monthly salary to a partner", "amount", f"Partner A is paid {inr(s)} a month for managing the firm. The profit left after this salary is shared by A and B in the ratio {a} : {b}. If the year's profit before the salary is {inr(P)}, what does A receive in all?",
            inr(A), [(inr(P * a // (a + b)), "forgot the salary"), (inr((P - sal) * a // (a + b)), "left out the salary from A's total"), (inr(s + (P - s) * a // (a + b)), "took one month's salary"),
                     (inr((P - sal) * b // (a + b)), "gave B's share"), (inr(sal + P * a // (a + b)), "shared the profit before the salary")], f"Salary = 12 × {s} = {sal}; rest {P - sal} × {a}/{a + b} = {(P - sal) * a // (a + b)}; total {inr(A)}.",
            dict(s=s, a=a, b=b, P=P))
    for a, b, j in [(30000, 40000, 6), (20000, 45000, 4)]:
        p = F(a * 12 * 100, a * 12 + b * (12 - j))
        add("M20", "Share as a percentage", "percentage", f"K starts a business with {inr(a)}. L joins {j} months later with {inr(b)}. What percentage of the year's profit goes to K?",
            pct(p), [(pct(100 - p), "gave L's percentage"), (pct(F(a * 100, a + b)), "ignored the time"), (pct(50), "split equally"), (pct(F(a * 12 * 100, b * (12 - j))), "compared K with L instead of the total"),
                     (pct(F(a * 12 * 100, a * 12 + b * 12)), "kept L for the whole year")], f"K : L = {a} × 12 : {b} × {12 - j} = {rat(a * 12, b * (12 - j))}; K = {num(p)}%.", dict(a=a, b=b, j=j))
    # ---------------- difficult ----------------
    for A, B, C, k, P in [((40000, 20000, 6), (50000, 10000, 6), (60000, 3), F(25, 2), 64000), ((30000, 30000, 4), (60000, 20000, 8), (80000, 6), 14, 50000)]:
        w = sim([[(0, A[0]), (A[2], A[0] + A[1])], [(0, B[0]), (B[2], B[0] - B[1])], [(C[1], C[0])]]); com = P * F(k) / 100; Cs = (P - com) * w[2] / sum(w)
        add("D1", "Changes + commission", "amount", f"X starts with {inr(A[0])} and adds {inr(A[1])} after {A[2]} months. Y starts with {inr(B[0])} and withdraws {inr(B[1])} after {B[2]} months. Z joins after {C[1]} months with {inr(C[0])}. X, who manages the firm, first takes {num(k)}% of the profit. The year's profit is {inr(P)}. What is Z's share?",
            inr(Cs), [(inr(P * w[2] / sum(w)), "forgot X's commission"), (inr((P - com) * C[0] / (A[0] + B[0] + C[0])), "used starting capitals only"), (inr((P - com) * w[0] / sum(w)), "gave X's share without commission"),
                      (inr((P - com) / 3), "split the rest equally"), (inr((P - com) * w[1] / sum(w)), "gave Y's share"), (inr(P - com), "gave the amount left after commission"), (inr(com), "gave the commission"), (inr(Cs + com), "added the commission to Z")],
            f"Capital-months: X {w[0]}, Y {w[1]}, Z {w[2]} → {rat(*w)}. Commission = {num(com)}; rest {num(P - com)}; Z = {inr(Cs)}.", dict(A=list(A), B=list(B), C=list(C), k=float(k), P=P))
    for inv, pr in [((2, 3, 5), (4, 9, 15)), ((4, 3, 2), (2, 3, 2))]:
        t = [F(p, i) for p, i in zip(pr, inv)]
        add("D2", "Time ratio from two ratios", "ratio", f"Three partners' investments are in the ratio {' : '.join(map(str, inv))} and their profits are in the ratio {' : '.join(map(str, pr))}. What is the ratio of the periods of their investments?",
            rat(*t), [(rat(*[p * i for p, i in zip(pr, inv)]), "multiplied instead of dividing"), (rat(*[F(i, p) for p, i in zip(pr, inv)]), "divided the wrong way"), (rat(*pr), "gave the profit ratio"),
                      (rat(*inv), "gave the investment ratio"), (rat(*[p + i for p, i in zip(pr, inv)]), "added the ratios")], f"Time = profit ÷ investment: " + " : ".join(f"{p}/{i}" for p, i in zip(pr, inv)) + f" = {rat(*t)}.",
            dict(inv=list(inv), pr=list(pr)))
    for a, b, x, k, P in [(60000, 80000, 3, 10, 140000), (50000, 75000, 6, 20, 105000)]:
        rest = P * (100 - k) // 100; A = rest * a * 12 // (a * 12 + b * (12 - x))
        add("D3", "Unknown time after charity", "months", f"M starts a business with {inr(a)}; N joins some months later with {inr(b)}. Of the year's profit of {inr(P)}, {k}% goes to charity and M gets {inr(A)} of the rest. After how many months did N join?",
            mo(x), [(mo(12 - x), "gave the months N stayed"), (mo(next((y for y in range(12) if P * a * 12 == A * (a * 12 + b * (12 - y))), x + 2)), "ignored the charity"), (mo(x + 1), "counted one month too many"),
                    (mo(x - 1 if x > 1 else x + 3), "counted one month too few"), (mo(2 * x), "doubled the months")], f"Rest = {rest}; M : N = {A} : {rest - A} = {rat(A, rest - A)} = {a} × 12 : {b} × (12 − x) → x = {x}.",
            dict(a=a, b=b, k=k, P=P, A=A))
    for a, b, m, wp, add_, c, P in [(50000, 40000, 6, 20, 10000, 60000, 64000), (60000, 45000, 4, 25, 15000, 75000, 93000)]:
        w = sim([[(0, a), (m, a * (100 - wp) // 100)], [(0, b), (m, b + add_)], [(m, c)]]); d = P * (w[1] - w[2]) // sum(w)
        add("D4", "Mid-year restructuring", "amount", f"A and B start with {inr(a)} and {inr(b)}. After {m} months A withdraws {wp}% of his capital, B adds {inr(add_)}, and C joins with {inr(c)}. The year's profit is {inr(P)}. By how much does B's share exceed C's?",
            inr(d), [(inr(P * w[1] // sum(w)), "gave B's share"), (inr(P * w[2] // sum(w)), "gave C's share"), (inr(P * (b - c if b > c else c - b) // (a + b + c)), "used starting capitals"),
                     (inr(P * abs(b * 12 - c * (12 - m)) // (a * 12 + b * 12 + c * (12 - m))), "ignored the mid-year changes"), (inr(2 * d), "doubled the gap")],
            f"A {w[0]}, B {w[1]}, C {w[2]} (capital-months) → {rat(*w)}; B − C = {inr(P)} × {w[1] - w[2]}/{sum(w)} = {inr(d)}.", dict(a=a, b=b, m=m, wp=wp, add_=add_, c=c, P=P))
    for g, x, R in [(((24, 3), (10, 5)), (12, 4), 8500), (((15, 4), (12, 5)), (20, 3), 5400)]:
        w = [a * b for a, b in g] + [x[0] * x[1]]; Cs = R * w[2] // sum(w)
        add("D5", "Unknown herd size", "number", f"Three farmers share a pasture rent of {inr(R)}. The first grazes {g[0][0]} cows for {g[0][1]} months, the second {g[1][0]} cows for {g[1][1]} months, and the third grazes some cows for {x[1]} months and pays {inr(Cs)}. How many cows did the third farmer graze?",
            num(x[0]), [(num(w[2]), "gave the cow-months, not the cows"), (num(x[0] + x[1]), "added the months"), (num(Cs * 3 // R * 10 if False else x[0] // 2), "halved the herd"), (num(x[0] * 2), "doubled the herd"),
                        (num(F(Cs * (w[0] + w[1]), R * x[1]).__round__()), "divided by the others' share, not the total")], f"Third's share = {Cs}/{R} = {fr(F(Cs, R))} of the total. Others = {w[0] + w[1]} cow-months, so total = {sum(w)}; third = {w[2]} = x × {x[1]} → x = {x[0]}.",
            dict(g=[list(t) for t in g], m=x[1], R=R, Cs=Cs))

def _sh(P, pl, i, T=12):
    w = sim(pl, T); return F(P) * w[i] / sum(w)
SOLVE = {
    "E1": lambda p: inr(_sh(p["P"], [[(0, p["a"])], [(0, p["b"])]], 0)),
    "E2": lambda p: tuple(sim([[(0, 1)], [(p["m"], 1)]])),
    "E3": lambda p: inr(abs(_sh(p["P"], [[(0, p["a"])], [(0, p["b"])]], 0) - _sh(p["P"], [[(0, p["a"])], [(0, p["b"])]], 1))),
    "E4": lambda p: tuple(sim([[(0, p["x"]), (p["t1"], 0)], [(0, p["y"]), (p["t2"], 0)]])),
    "E5": lambda p: inr(next(P for P in range(1, 10**6) if P * p["a"] == p["S"] * (p["a"] + p["b"]))),
    "M1": lambda p: tuple(sim([[(j, c)] for c, j in zip(p["c"], p["j"])])),
    "M2": lambda p: tuple(sim([[(0, p["A0"]), (p["Am"], p["A0"] + p["Ad"])], [(0, p["B0"]), (p["Bm"], p["B0"] - p["Bd"])]])),
    "M3": lambda p: next((x, y) for s in range(2, 200) for x in range(1, s) for y in [s - x] if x * p["t1"] * p["q"] == y * p["t2"] * p["p"] and gcd(x, y) == 1),
    "M4": lambda p: mo(next(x for x in range(12) if sim([[(0, p["a"])], [(x, p["b"])]])[0] * p["r2"] == sim([[(0, p["a"])], [(x, p["b"])]])[1] * p["r1"])),
    "M5": lambda p: inr(F(p["P"] * p["k"], 100) + F(p["P"] * (100 - p["k"]), 100) * p["a"] / (p["a"] + p["b"])),
    "M6": lambda p: inr(_sh(p["P"], [[(0, 1), (p["m"], 0)], [(0, p["k"]), (1, 0)]], 0)),
    "M7": lambda p: inr(next(B for B in range(1000, 10**6, 1000) if p["S"] * (p["c"] + B) == p["P"] * p["c"])),
    "M8": lambda p: tuple(sim([[(0, p["A0"]), (p["m"], p["A0"] // 2)], [(0, p["B0"])]])),
    "M9": lambda p: inr(F(p["P"]) * p["c"][2] * p["t"][2] / sum(a * b for a, b in zip(p["c"], p["t"]))),
    "M10": lambda p: inr(next(y for y in range(1000, 10**6, 1000) if sim([[(0, p["a"])], [(p["x"], y)]])[0] == sim([[(0, p["a"])], [(p["x"], y)]])[1])),
    "M11": lambda p: inr(next(P for P in range(1000, 10**6, 1000) if P * (100 - p["k"]) * p["a"] == p["S"] * 100 * (p["a"] + p["b"]))),
    "M12": lambda p: inr(F(p["P"]) * (1 - F(*p["fa"]) - F(*p["fb"])) / (F(*p["fa"]) * F(*p["ta"]) + F(*p["fb"]) * F(*p["tb"]) + 1 - F(*p["fa"]) - F(*p["fb"]))),
    "M13": lambda p: inr(_sh(p["P"], [[(0, 2 * p["r"][0]), (p["m"], p["r"][0])], [(0, 2 * p["r"][1])], [(0, 2 * p["r"][2])]], 0)),
    "M14": lambda p: inr(next(J for J in range(1000, p["S"], 1000) if J * p["t1"] == (p["S"] - J) * p["t2"])),
    "M15": lambda p: inr(next(P for P in range(100, 10**6, 100) if _sh(P, [[(0, c)] for c in p["c"]], 2) - _sh(P, [[(0, c)] for c in p["c"]], 0) == p["D"])),
    "M16": lambda p: inr(_sh(p["R"], [[(0, a), (b, 0)] for a, b in p["g"]], 2)),
    "M17": lambda p: inr(_sh(p["L"], [[(0, p["a"]), (p["ta"], 0)], [(0, p["b"]), (p["tb"], 0)]], 0)),
    "M18": lambda p: tuple(sim([[(0, p["a"])], [(0, p["b"]), (p["m"], 0)], [(p["m"], p["c"])]])),
    "M19": lambda p: inr(12 * p["s"] + F(p["P"] - 12 * p["s"]) * p["a"] / (p["a"] + p["b"])),
    "M20": lambda p: pct(_sh(100, [[(0, p["a"])], [(p["j"], p["b"])]], 0)),
    "D1": lambda p: inr(_sh(p["P"] * (1 - F(p["k"]).limit_denominator(100) / 100), [[(0, p["A"][0]), (p["A"][2], p["A"][0] + p["A"][1])], [(0, p["B"][0]), (p["B"][2], p["B"][0] - p["B"][1])], [(p["C"][1], p["C"][0])]], 2)),
    "D2": lambda p: next(t for s in range(3, 60) for a in range(1, s) for b in range(1, s - a) for t in [(a, b, s - a - b)]
                         if all(t[i] * p["inv"][i] * p["pr"][0] == p["pr"][i] * t[0] * p["inv"][0] for i in range(3)) and hcf(*t) == 1),
    "D3": lambda p: mo(next(x for x in range(12) if _sh(p["P"] * (100 - p["k"]) // 100, [[(0, p["a"])], [(x, p["b"])]], 0) == p["A"])),
    "D4": lambda p: inr(_sh(p["P"], *[[[(0, p["a"]), (p["m"], p["a"] * (100 - p["wp"]) // 100)], [(0, p["b"]), (p["m"], p["b"] + p["add_"])], [(p["m"], p["c"])]]], 1)
                        - _sh(p["P"], [[(0, p["a"]), (p["m"], p["a"] * (100 - p["wp"]) // 100)], [(0, p["b"]), (p["m"], p["b"] + p["add_"])], [(p["m"], p["c"])]], 2)),
    "D5": lambda p: num(next(x for x in range(1, 200) if _sh(p["R"], [[(0, a), (b, 0)] for a, b in p["g"]] + [[(0, x), (p["m"], 0)]], 2) == p["Cs"])),
}
