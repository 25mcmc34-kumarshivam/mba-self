from qengine import *
NAME, SHORT = "Time Speed Distance", "tsd"
PATTERN = ("PYQ Q16 (2 marks): ratio of speeds when distance and time are both scaled (speed = distance ÷ time). Medium questions use "
           "speed ratios from distance/time changes, average speed, late/early arrival, relative speed (meeting and overtaking) "
           "and unit conversion.")
def bf(cond, lo=1, hi=10000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def kmh(x): return unit(x, "km/h")
def km(x): return unit(x, "km")
def hrs(x): return unit(x, "hours")
def mins(x): return unit(x, "minutes")

def build(add):
    add = with_slips(add)
    for v in [72, 54]:
        add("E1", "km/h to m/s", "m/s", f"Express {v} km/h in metres per second.", unit(F(v * 5, 18), "m/s"),
            [(unit(F(v * 18, 5), "m/s"), "multiplied by 18/5"), (unit(F(v, 36) * 10, "m/s"), "divided by 3.6 wrongly"), (unit(F(v * 5, 18) + 5, "m/s"), "slipped by 5"), (unit(v // 2, "m/s"), "halved"), (unit(F(v * 5, 18) - 5, "m/s"), "slipped by 5")],
            f"{v} × 5/18 = {num(F(v * 5, 18))} m/s.", dict(v=v, k="kmh2ms"))
    for d, t in [(210, 3), (325, 5)]:
        add("E2", "Speed from distance and time", "km/h", f"A car covers {d} km in {t} hours. What is its speed?", kmh(F(d, t)),
            [(kmh(d * t), "multiplied"), (kmh(F(t * 100, d)), "inverted"), (kmh(F(d, t) + 5), "slipped by 5"), (kmh(F(d, t) - 5), "slipped by 5"), (kmh(F(d, t + 1)), "used one hour more")],
            f"{d}/{t} = {num(F(d, t))} km/h.", dict(d=d, t=t))
    for s, t in [(45, F(4, 3)), (60, F(5, 2))]:
        add("E3", "Distance", "km", f"A bus travels at {s} km/h for {hm(t * 60)}. How far does it go?", km(s * t),
            [(km(s * int(t)), "dropped the minutes"), (km(F(s, t)), "divided"), (km(s * t + 10), "slipped by 10"), (km(s * (int(t) + F(t - int(t)) * 100 / 60) if False else s * (int(t) + F(int((t - int(t)) * 60), 100))), "read the minutes as a decimal"), (km(s * t - 10), "slipped by 10")],
            f"{s} × {num(t)} = {num(s * t)} km.", dict(s=s, t=[t.numerator, t.denominator]))
    for a, b in [(40, 60), (30, 50)]:
        v = F(2 * a * b, a + b)
        add("E4", "Average speed, equal distances", "km/h", f"A cyclist goes to a town at {a} km/h and returns along the same road at {b} km/h. What is the average speed for the round trip?", kmh(v),
            [(kmh(F(a + b, 2)), "averaged the speeds"), (kmh(F(a * b, a + b)), "forgot the 2"), (kmh(v + 2), "slipped by 2"), (kmh(b - a), "took the difference"), (kmh(v - 2), "slipped by 2")],
            f"2ab/(a + b) = 2 × {a} × {b}/{a + b} = {num(v)} km/h.", dict(a=a, b=b))
    for v in [15, 25]:
        add("E5", "m/s to km/h", "km/h", f"Express {v} m/s in km/h.", kmh(F(v * 18, 5)),
            [(kmh(F(v * 5, 18)), "multiplied by 5/18"), (kmh(v * 3), "multiplied by 3"), (kmh(F(v * 18, 5) + 6), "slipped by 6"), (kmh(v * 60), "multiplied by 60"), (kmh(F(v * 18, 5) - 6), "slipped by 6")],
            f"{v} × 18/5 = {num(F(v * 18, 5))} km/h.", dict(v=v, k="ms2kmh"))
    # ---------------- medium ----------------
    for dk, tk in [((3, 2), (3, 1)), ((1, 3), (2, 3))]:
        v = rat(F(*dk) / F(*tk), 1)
        add("M1", "Speed ratio from scaled distance and time", "ratio", f"A runner covers a distance in some time. A walker covers {fr(F(*dk))} of that distance in {fr(F(*tk))} of that time. What is the ratio of the walker's speed to the runner's?", v,
            [(rat(F(*tk) / F(*dk), 1), "inverted"), (rat(F(*dk) * F(*tk), 1), "multiplied"), (rat(dk[0], tk[0]), "used numerators only"), (rat(F(*dk) + F(*tk), 1), "added"), (rat(dk[0] * tk[1], 1), "mixed the terms")],
            f"Speed = distance/time → ({fr(F(*dk))}) ÷ ({fr(F(*tk))}) = {fr(F(*dk) / F(*tk))} → {v}.", dict(dk=list(dk), tk=list(tk)))
    for s1, s2, late in [(40, 50, 15), (30, 40, 20)]:
        d = F(s1 * s2, s2 - s1) * F(late, 60) * 2 if False else F(s1 * s2, s2 - s1) * F(late * 2, 60)
        add("M2", "Late and early", "km", f"Driving at {s1} km/h a man reaches his office {late} minutes late; at {s2} km/h he reaches {late} minutes early. How far is his office?", km(d),
            [(km(F(s1 * s2, s2 - s1) * F(late, 60)), "used only one delay"), (km(F(s1 + s2, 2) * F(late * 2, 60)), "averaged the speeds"), (km(d + 10), "slipped by 10"), (km(d - 10), "slipped by 10"), (km(d * 2), "doubled")],
            f"Time gap = {late * 2} min = {fr(F(late * 2, 60))} h; d/{s1} − d/{s2} = {fr(F(late * 2, 60))} → d = {num(d)} km.", dict(s1=s1, s2=s2, late=late))
    for a, b, d in [(45, 55, 300), (36, 44, 240)]:
        t = F(d, a + b)
        add("M3", "Meeting time", "hours", f"Two cars start at the same time from towns {d} km apart and drive towards each other at {a} km/h and {b} km/h. After how long do they meet?", hrs(t),
            [(hrs(F(d, b - a)), "subtracted the speeds"), (hrs(F(d, a)), "used one speed"), (hrs(t + 1), "slipped by 1"), (hrs(t * 2), "doubled"), (hrs(F(d, b)), "used the faster speed only")],
            f"Closing speed {a + b} km/h; {d}/{a + b} = {num(t)} hours.", dict(a=a, b=b, d=d))
    for a, b, head in [(40, 50, 2), (30, 45, 3)]:
        t = F(a * head, b - a)
        add("M4", "Overtaking", "hours", f"A goods carrier leaves a depot at {a} km/h. {head} hours later a van leaves the same depot on the same road at {b} km/h. How long after the van starts does it catch the carrier?", hrs(t),
            [(hrs(F(a * head, a + b)), "added the speeds"), (hrs(t + head), "counted from the carrier's start"), (hrs(head), "gave the head start"), (hrs(t * 2), "doubled"), (hrs(t - 2), "slipped by 2")],
            f"Lead = {a} × {head} = {a * head} km; gap closes at {b - a} km/h → {num(t)} hours.", dict(a=a, b=b, head=head))
    for d1, s1, d2, s2 in [(120, 40, 180, 60), (100, 25, 200, 50)]:
        v = F(d1 + d2, F(d1, s1) + F(d2, s2))
        add("M5", "Average speed, unequal legs", "km/h", f"A traveller covers {d1} km at {s1} km/h and the next {d2} km at {s2} km/h. What is the average speed for the whole journey?", kmh(v),
            [(kmh(F(s1 + s2, 2)), "averaged the speeds"), (kmh(F(2 * s1 * s2, s1 + s2)), "used the equal-distance formula"), (kmh(v + 3), "slipped by 3"), (kmh(v - 3), "slipped by 3"), (kmh(F(d1 * s1 + d2 * s2, d1 + d2)), "weighted by distance")],
            f"Time = {d1}/{s1} + {d2}/{s2} = {num(F(d1, s1) + F(d2, s2))} h; {d1 + d2}/{num(F(d1, s1) + F(d2, s2))} = {num(v)} km/h.", dict(d1=d1, s1=s1, d2=d2, s2=s2))
    for k, saved in [((3, 4), 20), ((4, 5), 15)]:
        # walking at k of usual speed, late by 'saved' min → usual time
        t = F(saved * k[0], k[1] - k[0])
        add("M6", "Slower speed, late arrival", "minutes", f"Walking at {k[0]}/{k[1]} of her usual speed, a student reaches school {saved} minutes late. What is her usual time?", mins(t),
            [(mins(F(saved * k[1], k[1] - k[0])), "gave the slower time"), (mins(saved * k[0]), "multiplied"), (mins(F(saved * k[1], k[0])), "scaled the wrong way"), (mins(t + 10), "slipped by 10"), (mins(t - 10), "slipped by 10")],
            f"Time grows by a factor {k[1]}/{k[0]}; extra = {fr(F(k[1] - k[0], k[0]))} × T = {saved} → T = {num(t)} min.", dict(k=list(k), saved=saved))
    for s, stop in [(60, 10), (54, 12)]:
        v = s * F(60 - stop, 60)
        add("M7", "Speed with stoppages", "km/h", f"Without stops a bus averages {s} km/h; with stops it averages {num(v)} km/h. For how many minutes per hour does the bus stop?", mins(stop),
            [(mins(s - v), "took the speed gap as minutes"), (mins(F((s - v) * 60, v)), "divided by the slower speed"), (mins(stop + 2), "slipped by 2"), (mins(stop * 2), "doubled"), (mins(stop - 2), "slipped by 2"), (mins(stop + 5), "slipped by 5"), (mins(stop + 3), "slipped by 3")],
            f"Lost distance per hour = {num(s - v)} km, which takes {num(s - v)}/{s} × 60 = {stop} min.", dict(s=s, v=[v.numerator, v.denominator]))
    for d, t1, t2 in [(240, 6, 5), (300, 5, 4)]:
        add("M8", "Speed increase to save time", "km/h", f"A car covers {d} km in {t1} hours. By how much must it increase its speed to cover the same distance in {t2} hours?", kmh(F(d, t2) - F(d, t1)),
            [(kmh(F(d, t2)), "gave the new speed"), (kmh(F(d, t1 - t2)), "divided by the time saved"), (kmh(F(d, t2) - F(d, t1) + 4), "slipped by 4"), (kmh(F(d, t1)), "gave the old speed"), (kmh(F(d, t2) - F(d, t1) - 4), "slipped by 4")],
            f"{d}/{t2} − {d}/{t1} = {num(F(d, t2) - F(d, t1))} km/h.", dict(d=d, t1=t1, t2=t2))
    for a, b, gap in [(5, 7, 6), (4, 6, 8)]:
        t = F(gap, b - a)
        add("M9", "Same direction gap", "hours", f"Two hikers start together from the same point and walk in the same direction at {a} km/h and {b} km/h. After how long will they be {gap} km apart?", hrs(t),
            [(hrs(F(gap, a + b)), "added the speeds"), (hrs(F(gap, b)), "used the faster speed"), (hrs(t + 1), "slipped by 1"), (hrs(t * 2), "doubled"), (hrs(F(gap, a)), "used the slower speed")],
            f"Gap grows at {b - a} km/h; {gap}/{b - a} = {num(t)} hours.", dict(a=a, b=b, gap=gap))
    for d, s, t_total in [(36, None, 6), (48, None, 6)]:
        # round trip: goes at s, returns at s+? simpler: goes at x, returns at x - 3? Use: up at x km/h and down at 2x, total time t_total
        x = F(d, t_total) * F(3, 2)
        add("M10", "Round trip, double speed back", "km/h", f"A man rides {d} km to a village and returns at twice his outward speed. The whole trip takes {t_total} hours. What was his outward speed?", kmh(x),
            [(kmh(F(2 * d, t_total)), "used the average speed"), (kmh(F(d, t_total)), "used one leg over the total time"), (kmh(x * 2), "gave the return speed"), (kmh(x + 2), "slipped by 2"), (kmh(x - 2), "slipped by 2")],
            f"{d}/x + {d}/(2x) = {t_total} → {num(F(3 * d, 2))}/x = {t_total} → x = {num(x)} km/h.", dict(d=d, t_total=t_total))
    for d, ratio in [(1000, (5, 4)), (600, (6, 5))]:
        lead = d - F(d * ratio[1], ratio[0])
        add("M11", "Race lead", "m", f"In a {d} m race, the speeds of A and B are in the ratio {ratio[0]} : {ratio[1]}. By how many metres does A beat B?", unit(lead, "m"),
            [(unit(F(d * ratio[1], ratio[0]), "m"), "gave B's distance"), (unit(F(d, ratio[0])), "gave one part of the race")  if False else (unit(F(d, ratio[0]), "m"), "gave one part of the race"), (unit(lead + 20, "m"), "slipped by 20"), (unit(F(d * (ratio[0] - ratio[1]), ratio[1]), "m"), "used B's term as base"), (unit(lead - 20, "m"), "slipped by 20"), (unit(lead + 40, "m"), "slipped by 40"), (unit(lead - 40, "m"), "slipped by 40")],
            f"When A runs {d} m, B runs {d} × {ratio[1]}/{ratio[0]} = {num(F(d * ratio[1], ratio[0]))} m; lead = {num(lead)} m.", dict(d=d, ratio=list(ratio)))
    for s1, s2 in [(3, 4), (5, 6)]:
        # same distance: time ratio
        add("M12", "Time ratio from speed ratio", "ratio", f"The speeds of two scooters are in the ratio {s1} : {s2}. What is the ratio of the times they take to cover the same distance?", rat(s2, s1),
            [(rat(s1, s2), "kept the speed ratio"), (rat(s1 * s1, s2 * s2), "squared"), ("1 : 1", "assumed equal times"), (rat(s1 + s2, s2), "added"), (rat(s2 * s2, s1 * s1), "squared the inverse")],
            f"Time ∝ 1/speed → {s2} : {s1}.", dict(s1=s1, s2=s2))
    for d, a, b, wait in [(60, 20, 30, 1), (90, 30, 45, 2)]:
        # A starts; B starts 'wait' hours later from other end, meet when?
        t = F(d - a * wait, a + b)
        add("M13", "Meeting with a late start", "hours", f"P and Q are {d} km apart. A cyclist leaves P for Q at {a} km/h; {wait} hour{'s' if wait > 1 else ''} later another leaves Q for P at {b} km/h. How many minutes after the second cyclist starts do they meet?", mins(t * 60),
            [(mins(F(d, a + b) * 60), "ignored the late start"), (mins((t + wait) * 60), "counted from the first start"), (mins(t * 120), "doubled"), (mins(t * 60 + 10), "slipped by 10"), (mins(t * 60 - 10), "slipped by 10")],
            f"First covers {a * wait} km alone; gap {d - a * wait} km closes at {a + b} km/h → {num(t)} h = {num(t * 60)} min.", dict(d=d, a=a, b=b, wait=wait))
    for d, t_meet, a in [(200, 2, 45), (330, 3, 50)]:
        b = F(d, t_meet) - a
        add("M14", "Other speed from meeting", "km/h", f"Two cars {d} km apart start towards each other and meet after {t_meet} hours. One travels at {a} km/h. What is the speed of the other?", kmh(b),
            [(kmh(F(d, t_meet)), "gave the combined speed"), (kmh(F(d, t_meet) + a), "added the speeds"), (kmh(b + 5), "slipped by 5"), (kmh(a), "assumed equal speeds"), (kmh(b - 5), "slipped by 5")],
            f"Combined speed {num(F(d, t_meet))}; other = {num(F(d, t_meet))} − {a} = {num(b)} km/h.", dict(d=d, t_meet=t_meet, a=a))
    for s, frac_inc, saved in [(40, (1, 4), 30), (60, (1, 5), 20)]:
        # increasing speed by frac, saves 'saved' minutes; distance?
        T = saved * (1 + F(*frac_inc)) / F(*frac_inc); d = s * T / 60
        add("M15", "Faster by a fraction", "km", f"If a man drives at {fr(1 + F(*frac_inc))} of his usual speed of {s} km/h, he saves {saved} minutes on a trip. How long is the trip?", km(d),
            [(km(s * F(saved, 60)), "multiplied the speed by the time saved"), (km(d * 2), "doubled"), (km(d + 10), "slipped by 10"), (km(s * (T - saved) / 60), "used the shorter time"), (km(d - 10), "slipped by 10")],
            f"Time falls to {fr(1 / (1 + F(*frac_inc)))} of usual; saved {fr(1 - 1 / (1 + F(*frac_inc)))} × T = {saved} → T = {num(T)} min; distance = {s} × {num(T)}/60 = {num(d)} km.", dict(s=s, frac_inc=list(frac_inc), saved=saved))
    for d, t, part, s_first in [(300, 6, 120, 40), (240, 5, 90, 45)]:
        rest_t = t - F(part, s_first); v = F(d - part, rest_t)
        add("M16", "Speed needed for the rest", "km/h", f"A driver must cover {d} km in {t} hours. He does the first {part} km at {s_first} km/h. At what speed must he cover the rest to arrive on time?", kmh(v),
            [(kmh(F(d, t)), "used the overall average"), (kmh(F(d - part, t)), "used the full time"), (kmh(v + 5), "slipped by 5"), (kmh(2 * F(d, t) - s_first), "balanced the speeds"), (kmh(v - 5), "slipped by 5")],
            f"Time used {num(F(part, s_first))} h; left {num(rest_t)} h for {d - part} km → {num(v)} km/h.", dict(d=d, t=t, part=part, s_first=s_first))
    for a, b, t in [(4, 6, 3), (3, 5, 2)]:
        add("M17", "Walking away", "km", f"Two friends walk away from each other in opposite directions at {a} km/h and {b} km/h. How far apart are they after {t} hours?", km((a + b) * t),
            [(km((b - a) * t), "subtracted the speeds"), (km(b * t), "used one speed"), (km((a + b) * t + 2), "slipped by 2"), (km(F(a + b, 2) * t), "averaged the speeds"), (km((a + b) * t - 2), "slipped by 2")],
            f"Separation speed {a + b} km/h × {t} h = {(a + b) * t} km.", dict(a=a, b=b, t=t))
    for v1, t1, d2 in [(48, 5, 180), (60, 3, 150)]:
        d = v1 * t1; t = F(d2, v1)
        add("M18", "Same speed, new distance", "hours", f"A lorry covers {d} km in {t1} hours. At the same speed, how long will it take for {d2} km?", hrs(t),
            [(hrs(F(d2 * t1, d) + 1), "slipped by 1"), (hrs(F(d * t1, d2)), "inverted the proportion"), (hrs(F(d2, d)), "divided the distances"), (hrs(t * 2), "doubled"), (hrs(t1), "kept the time")],
            f"Speed = {d}/{t1} = {v1} km/h; {d2}/{v1} = {num(t)} hours.", dict(v1=v1, t1=t1, d2=d2))
    for d, s, rest in [(60, 15, 20), (45, 9, 15)]:
        # rest after every hour? simpler: walking d km at s with a rest of 'rest' minutes after every full hour (not at end)
        hours = F(d, s); full = int(hours) - (1 if hours == int(hours) else 0); tot = hours * 60 + full * rest
        add("M19", "Rests on a walk", "minutes", f"A man walks {d} km at {s} km/h and rests {rest} minutes at the end of every hour of walking, but not when he arrives. How long does the whole walk take?", hm(tot),
            [(hm(hours * 60), "ignored the rests"), (hm(hours * 60 + int(hours) * rest), "added a rest at the end"), (hm(hours * 60 + (full - 1) * rest), "missed one rest"), (hm(tot + 30), "slipped by 30 minutes"), (hm(tot - 30), "slipped by 30 minutes")],
            f"Walking {num(hours * 60)} min with {full} rest(s) of {rest} min → {hm(tot)}.", dict(d=d, s=s, rest=rest))
    for a, b in [(36, 54), (45, 60)]:
        # equal distances, ratio of times
        v = rat(b, a)
        add("M20", "Time ratio in a relay", "ratio", f"In a relay, two runners each run one 400 m lap, at {a} km/h and {b} km/h. What is the ratio of their lap times?", v,
            [(rat(a, b), "used the speeds directly"), ("1 : 1", "assumed equal times"), (rat(a + b, b), "added"), (rat(a * a, b * b), "squared"), (rat(b - a, a), "used the gap")],
            f"Time ∝ 1/speed → {b} : {a} = {v}.", dict(a=a, b=b))
    # ---------------- difficult ----------------
    for a, b, d in [(40, 60, 150), (30, 45, 135)]:
        # two start towards each other; distance from start of slower when they meet; then where they meet second time? keep first meet but ask distance difference
        t = F(d, a + b); diff = (b - a) * t
        add("D1", "Meeting point gap", "km", f"Two cars start at the same time from towns {d} km apart and drive towards each other at {a} km/h and {b} km/h. When they meet, how much farther has the faster car gone?", km(diff),
            [(km(b * t), "gave the faster car's distance"), (km(a * t), "gave the slower car's distance"), (km((b - a) * F(d, b - a) if False else F(d, 2)), "halved the distance"), (km(diff + 10), "slipped by 10"), (km(b - a), "gave the speed gap")],
            f"Meet after {num(t)} h; faster goes {num(b * t)} km, slower {num(a * t)} km; gap {num(diff)} km.", dict(a=a, b=b, d=d))
    for d, s, late, early in [(12, 4, 16, 20), (6, 3, 8, 12)]:
        # walking at s, late by 'late' min; at s+? early by 'early' → find new speed
        T = F(d, s) * 60 - late; s2 = F(d * 60, T - early)
        add("D2", "Speed to arrive early", "km/h", f"Walking {d} km at {s} km/h, Ravi is {late} minutes late. At what speed must he walk to be {early} minutes early?", kmh(s2),
            [(kmh(F(d * 60, F(d, s) * 60 - late)), "only removed the delay"), (kmh(s + 1), "added 1 km/h"), (kmh(F(d * 60, F(d, s) * 60 - late - early) + 1), "slipped by 1"), (kmh(s * 2), "doubled"), (kmh(F(d * 60, F(d, s) * 60 - early)), "used only the early margin")],
            f"On-time = {num(F(d, s) * 60)} − {late} = {num(T)} min; needs {d} km in {num(T - early)} min → {num(s2)} km/h.", dict(d=d, s=s, late=late, early=early))
    for a, b, d in [(4, 6, 20), (3, 5, 24)]:
        # A and B walk towards each other from two ends; dog runs back and forth at c until they meet: distance by dog
        c = 15 if a == 4 else 12; t = F(d, a + b)
        add("D3", "Dog between walkers", "km", f"Two walkers {d} km apart walk towards each other at {a} km/h and {b} km/h. A dog starts with one walker and runs back and forth between them at {c} km/h until they meet. How far does the dog run?", km(c * t),
            [(km(d), "gave the gap"), (km(c * F(d, b - a)), "used the gap speed"), (km(c * t * 2), "doubled"), (km(c * t + 5), "slipped by 5"), (km(F(d * c, a + b + c)), "added the dog's speed")],
            f"They meet after {d}/{a + b} = {num(t)} h; dog runs {c} × {num(t)} = {num(c * t)} km.", dict(a=a, b=b, d=d, c=c))
    for t1, t2 in [(9, 4), (16, 9)]:
        # after meeting, A takes t1 h and B takes t2 h to reach destinations; speed ratio sqrt(t2/t1)
        r = rat(isqrt(t1), isqrt(t2))
        add("D4", "After-meeting times", "ratio", f"Two trains start at the same time from X and Y towards each other. After they pass each other, they take {t1} hours and {t2} hours to reach Y and X respectively. What is the ratio of the speed of the first train to that of the second?", rat(isqrt(t2), isqrt(t1)),
            [(rat(t2, t1), "forgot the square root"), (rat(isqrt(t1), isqrt(t2)), "inverted"), (rat(t1, t2), "used the times directly"), (rat(t2 + 1, t1), "slipped"), ("1 : 1", "assumed equal speeds")],
            f"S1 : S2 = √{t2} : √{t1} = {rat(isqrt(t2), isqrt(t1))}.", dict(t1=t1, t2=t2))
    for s, k in [(60, 2), (60, 3)]:
        add("D5", "Average speed trap", "km/h", f"A car goes up a hill at {s // k} km/h and comes back down the same road at {s} km/h. What is the average speed for the round trip?", kmh(F(2 * (s // k) * s, s // k + s)),
            [(kmh(F(s // k + s, 2)), "averaged the speeds"), (kmh(F((s // k) * s, s // k + s)), "forgot the 2"), (kmh(s - s // k), "took the difference"), (kmh(F(2 * (s // k) * s, s // k + s) + 5), "slipped by 5"), (kmh(F(2 * (s // k) * s, s // k + s) - 5), "slipped by 5")],
            f"2ab/(a + b) = 2 × {s // k} × {s}/{s // k + s} = {num(F(2 * (s // k) * s, s // k + s))} km/h.", dict(s=s, k=k))

SOLVE = {
    "E1": lambda p: unit(F(p["v"] * 1000, 3600), "m/s"),
    "E2": lambda p: kmh(F(p["d"], p["t"])),
    "E3": lambda p: km(p["s"] * F(*p["t"])),
    "E4": lambda p: kmh(F(2) / (F(1, p["a"]) + F(1, p["b"]))),
    "E5": lambda p: kmh(F(p["v"] * 3600, 1000)),
    "M1": lambda p: (F(*p["dk"]) / F(*p["tk"]), 1),
    "M2": lambda p: km(next(F(d, 2) for d in range(1, 5000) if F(d, 2 * p["s1"]) - F(d, 2 * p["s2"]) == F(2 * p["late"], 60))),
    "M3": lambda p: hrs(next(F(t, 60) for t in range(1, 6000) if F(t, 60) * (p["a"] + p["b"]) == p["d"])),
    "M4": lambda p: hrs(next(F(t, 60) for t in range(1, 6000) if p["a"] * (p["head"] + F(t, 60)) == p["b"] * F(t, 60))),
    "M5": lambda p: kmh(F(p["d1"] + p["d2"]) / (F(p["d1"], p["s1"]) + F(p["d2"], p["s2"]))),
    "M6": lambda p: mins(bf(lambda T: T * F(p["k"][1], p["k"][0]) - T == p["saved"], 1, 1000)),
    "M7": lambda p: mins(F(p["s"] - F(*p["v"]), p["s"]) * 60),
    "M8": lambda p: kmh(F(p["d"], p["t2"]) - F(p["d"], p["t1"])),
    "M9": lambda p: hrs(next(F(t, 60) for t in range(1, 6000) if (p["b"] - p["a"]) * F(t, 60) == p["gap"])),
    "M10": lambda p: kmh(next(F(x, 10) for x in range(1, 2000) if F(p["d"]) / F(x, 10) + F(p["d"]) / (2 * F(x, 10)) == p["t_total"])),
    "M11": lambda p: unit(p["d"] - F(p["d"] * p["ratio"][1], p["ratio"][0]), "m"),
    "M12": lambda p: (F(1, p["s1"]), F(1, p["s2"])),
    "M13": lambda p: mins(60 * next(F(t, 60) for t in range(1, 6000) if p["a"] * (p["wait"] + F(t, 60)) + p["b"] * F(t, 60) == p["d"])),
    "M14": lambda p: kmh(F(p["d"], p["t_meet"]) - p["a"]),
    "M15": lambda p: km(next(F(d, 2) for d in range(1, 2000) if F(d, 2) / p["s"] * 60 - F(d, 2) / (p["s"] * (1 + F(*p["frac_inc"]))) * 60 == p["saved"])),
    "M16": lambda p: kmh(F(p["d"] - p["part"]) / (p["t"] - F(p["part"], p["s_first"]))),
    "M17": lambda p: km((p["a"] + p["b"]) * p["t"]),
    "M18": lambda p: hrs(F(p["d2"], p["v1"])),
    "M19": lambda p: hm(_walk(p["d"], p["s"], p["rest"])),
    "M20": lambda p: (F(400, p["a"]), F(400, p["b"])),
    "D1": lambda p: km((p["b"] - p["a"]) * F(p["d"], p["a"] + p["b"])),
    "D2": lambda p: kmh(F(p["d"] * 60) / (F(p["d"] * 60, p["s"]) - p["late"] - p["early"])),
    "D3": lambda p: km(p["c"] * F(p["d"], p["a"] + p["b"])),
    "D4": lambda p: next((x, y) for x in range(1, 20) for y in range(1, 20) if x * x * p["t1"] == y * y * p["t2"] and gcd(x, y) == 1),
    "D5": lambda p: kmh(F(2) / (F(1, p["s"] // p["k"]) + F(1, p["s"]))),
}
def _walk(d, s, rest):
    t, left = F(0), F(d)
    while True:
        if left <= s: return t + left / s * 60
        left -= s; t += 60 + rest
