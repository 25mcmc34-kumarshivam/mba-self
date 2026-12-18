from qengine import *
NAME, SHORT = "Boat & Stream", "boats"
PATTERN = ("PYQ Q35 (2 marks): upstream and downstream speeds found from distance ÷ time (one leg in minutes), then still-water "
           "speed and a time in still water. Medium questions use u = b − s and d = b + s in both directions, round trips, "
           "stream speed from times and average speed.")
def bf(cond, lo=1, hi=10000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def kmh(x): return unit(x, "km/h")
def hrs(x): return unit(x, "hours")

def build(add):
    add = with_slips(add)
    for b, s in [(12, 3), (15, 5)]:
        add("E1", "Downstream speed", "km/h", f"A boat moves at {b} km/h in still water. The river flows at {s} km/h. What is its speed downstream?", kmh(b + s),
            [(kmh(b - s), "gave the upstream speed"), (kmh(b), "ignored the stream"), (kmh(b * s), "multiplied"), (kmh(F(b + s, 2)), "averaged")],
            f"Downstream = {b} + {s} = {b + s} km/h.", dict(b=b, s=s, k="down"))
    for b, s in [(10, 2), (18, 4)]:
        add("E2", "Upstream speed", "km/h", f"A motorboat's speed in still water is {b} km/h and the current is {s} km/h. What is its speed against the current?", kmh(b - s),
            [(kmh(b + s), "gave the downstream speed"), (kmh(b), "ignored the current"), (kmh(F(b, s)), "divided"), (kmh(b - 2 * s), "subtracted twice")],
            f"Upstream = {b} − {s} = {b - s} km/h.", dict(b=b, s=s, k="up"))
    for d, u in [(16, 20), (12, 18)]:
        add("E3", "Still water from up and down", "km/h", f"A boat goes downstream at {u} km/h and upstream at {d} km/h. What is its speed in still water?", kmh(F(u + d, 2)),
            [(kmh(F(u - d, 2)), "gave the stream"), (kmh(u - d), "took the difference"), (kmh(u + d), "added"), (kmh(u), "gave the downstream speed")],
            f"(down + up)/2 = ({u} + {d})/2 = {num(F(u + d, 2))} km/h.", dict(d=d, u=u, k="still"))
    for d, u in [(9, 15), (14, 20)]:
        add("E4", "Stream from up and down", "km/h", f"A boat's downstream speed is {u} km/h and its upstream speed is {d} km/h. What is the speed of the stream?", kmh(F(u - d, 2)),
            [(kmh(F(u + d, 2)), "gave the still-water speed"), (kmh(u - d), "forgot to halve"), (kmh(d), "gave the upstream speed"), (kmh(F(u - d, 4)), "halved twice")],
            f"(down − up)/2 = ({u} − {d})/2 = {num(F(u - d, 2))} km/h.", dict(d=d, u=u, k="stream"))
    for b, s, dist in [(9, 3, 36), (14, 2, 48)]:
        t = F(dist, b + s)
        add("E5", "Time downstream", "hours", f"A boat goes at {b} km/h in still water; the stream flows at {s} km/h. How long will it take to go {dist} km downstream?", hrs(t),
            [(hrs(F(dist, b - s)), "went upstream"), (hrs(F(dist, b)), "ignored the stream"), (hrs(t * 2), "doubled"), (hrs(F(dist, b + 2 * s)), "added the stream twice")],
            f"{dist}/({b} + {s}) = {num(t)} hours.", dict(b=b, s=s, dist=dist))
    # ---------------- medium ----------------
    for d, tdown, tup, ds in [(6, 45, 90, 9), (10, 40, 100, 7)]:
        down = F(d * 60, tdown); up = F(d * 60, tup); b = (up + down) / 2; t = F(ds) / b
        add("M1", "Still-water time from two timed legs", "text", f"A canoeist paddles {d} km downstream in {hm(tdown)} and the same {d} km back upstream in {hm(tup)}. How long would {ds} km take in still water?", hm(t * 60),
            [(hm(F(ds) / up * 60), "used the upstream speed"), (hm(F(ds) / down * 60), "used the downstream speed"), (hm(F(ds) / ((down - up) / 2) * 60), "used the stream speed"), (hm(F(ds * (tdown + tup), 2 * d)), "averaged the times")],
            f"Down {num(down)} km/h, up {num(up)} km/h; still = {num(b)} km/h; {ds}/{num(b)} h = {hm(t * 60)}.", dict(d=d, tdown=tdown, tup=tup, ds=ds))
    for b, s, d in [(10, 2, 24), (8, 2, 15)]:
        t = F(d, b + s) + F(d, b - s)
        add("M2", "Round trip time", "hours", f"A boat with a still-water speed of {b} km/h goes {d} km downstream and returns. The current is {s} km/h. How long does the round trip take?", hrs(t),
            [(hrs(F(2 * d, b)), "ignored the current"), (hrs(F(d, b + s) * 2), "used the downstream speed both ways"), (hrs(F(d, b - s) * 2), "used the upstream speed both ways"), (hrs(F(2 * d, b + s)), "added the current both ways")],
            f"{d}/{b + s} + {d}/{b - s} = {num(F(d, b + s))} + {num(F(d, b - s))} = {num(t)} h.", dict(b=b, s=s, d=d))
    for d, tu, td in [(24, 4, 2), (30, 5, 3)]:
        up, down = F(d, tu), F(d, td)
        add("M3", "Stream speed from two times", "km/h", f"A boat covers {d} km upstream in {tu} hours and the same distance downstream in {td} hours. What is the speed of the stream?", kmh((down - up) / 2),
            [(kmh(down - up), "forgot to halve"), (kmh((down + up) / 2), "gave the still-water speed"), (kmh(F(d, tu - td)), "divided by the time gap"), (kmh(up), "gave the upstream speed")],
            f"Up {num(up)}, down {num(down)} km/h → stream = ({num(down)} − {num(up)})/2 = {num((down - up) / 2)} km/h.", dict(d=d, tu=tu, td=td))
    for d, tu, td in [(36, 6, 3), (45, 9, 5)]:
        up, down = F(d, tu), F(d, td)
        add("M4", "Still-water speed from two times", "km/h", f"A launch takes {tu} hours to go {d} km upstream and {td} hours to come back. What is its speed in still water?", kmh((down + up) / 2),
            [(kmh((down - up) / 2), "gave the stream speed"), (kmh(F(2 * d, tu + td)), "used the average speed"), (kmh(down), "gave the downstream speed"), (kmh(up + down), "forgot to halve")],
            f"Up {num(up)}, down {num(down)} km/h → still = ({num(up)} + {num(down)})/2 = {num((up + down) / 2)} km/h.", dict(d=d, tu=tu, td=td))
    for b, s in [(16, 4), (8, 4)]:
        v = F(2 * (b + s) * (b - s), 2 * b)
        add("M5", "Average speed of a round trip", "km/h", f"A boat's speed in still water is {b} km/h and the river flows at {s} km/h. What is its average speed for a trip downstream and back?", kmh(v),
            [(kmh(b), "assumed the stream cancels"), (kmh(F(b + s + b - s, 2) + 1), "averaged and slipped"), (kmh(b - s), "gave the upstream speed"), (kmh(b + s), "gave the downstream speed")],
            f"Average = (b + s)(b − s)/b = {b + s} × {b - s}/{b} = {num(v)} km/h.", dict(b=b, s=s))
    for k, s in [(2, 3), (3, 2)]:
        # takes k times as long upstream as downstream; stream s → still b
        b = F(s * (k + 1), k - 1)
        add("M6", "Upstream takes k times as long", "km/h", f"A man takes {k} times as long to row a distance upstream as to row it downstream. If the stream flows at {s} km/h, what is his speed in still water?", kmh(b),
            [(kmh(s * k), "multiplied"), (kmh(F(s * (k - 1), k + 1)), "inverted the fraction"), (kmh(s * (k + 1)), "forgot to divide"), (kmh(b - s), "gave the upstream speed")],
            f"(b + s)/(b − s) = {k} → b = s(k + 1)/(k − 1) = {num(b)} km/h.", dict(k=k, s=s))
    for b, s, t in [(9, 3, 3), (10, 2, 5)]:
        # goes downstream and back in t hours total: distance?
        d = t / (F(1, b + s) + F(1, b - s))
        add("M7", "Distance from round-trip time", "km", f"A boat with a still-water speed of {b} km/h goes downstream to a place and comes back in {t} hours. The stream flows at {s} km/h. How far is the place?", unit(d, "km"),
            [(unit(b * F(t, 2), "km"), "ignored the stream"), (unit((b + s) * F(t, 2), "km"), "used the downstream speed"), (unit((b - s) * F(t, 2), "km"), "used the upstream speed"), (unit(d * 2, "km"), "gave the round-trip distance")],
            f"d/{b + s} + d/{b - s} = {t} → d = {num(d)} km.", dict(b=b, s=s, t=t))
    for du, dd, t in [(20, 30, 5), (24, 36, 6)]:
        # takes t hours to go du upstream and dd downstream, and also t hours for another combo; solve simply with given still speed? use: equal times for du upstream and dd downstream, stream s given
        s = 2; b = F(s * (dd + du), dd - du)
        add("M8", "Equal times up and down", "km/h", f"A boat takes the same time to go {du} km upstream as {dd} km downstream. If the stream flows at {s} km/h, what is the boat's speed in still water?", kmh(b),
            [(kmh(F(s * (dd - du), dd + du)), "inverted the fraction"), (kmh(s * F(dd, du)), "multiplied by the distance ratio"), (kmh(b - s), "gave the upstream speed"), (kmh(b + s), "gave the downstream speed")],
            f"{du}/(b − {s}) = {dd}/(b + {s}) → b = {s}({dd} + {du})/({dd} − {du}) = {num(b)} km/h.", dict(du=du, dd=dd, s=s))
    for b, s, d in [(12, 4, 32), (20, 5, 75)]:
        add("M9", "Upstream time", "hours", f"How long will a boat that does {b} km/h in still water take to go {d} km upstream in a river flowing at {s} km/h?", hrs(F(d, b - s)),
            [(hrs(F(d, b + s)), "went downstream"), (hrs(F(d, b)), "ignored the current"), (hrs(F(d, b - 2 * s)), "subtracted the current twice"), (hrs(F(2 * d, b - s)), "doubled the distance")],
            f"{d}/({b} − {s}) = {num(F(d, b - s))} hours.", dict(b=b, s=s, d=d))
    for b, s, d in [(6, 2, 16), (8, 4, 24)]:
        # time gap between upstream and downstream
        g = F(d, b - s) - F(d, b + s)
        add("M10", "Gap between up and down times", "hours", f"A boat rows at {b} km/h in still water. The current is {s} km/h. How much longer does {d} km upstream take than {d} km downstream?", hrs(g),
            [(hrs(F(d, b - s)), "gave the upstream time"), (hrs(F(d, b + s)), "gave the downstream time"), (hrs(F(d, s)), "divided by the current"), (hrs(g * 2), "doubled")],
            f"{d}/{b - s} − {d}/{b + s} = {num(F(d, b - s))} − {num(F(d, b + s))} = {num(g)} h.", dict(b=b, s=s, d=d))
    for b, ratio in [(15, (3, 2)), (20, (5, 3))]:
        # downstream : upstream speed ratio given; find stream speed
        s = F(b * (ratio[0] - ratio[1]), ratio[0] + ratio[1])
        add("M11", "Stream from a speed ratio", "km/h", f"A boat's speed in still water is {b} km/h. Its downstream and upstream speeds are in the ratio {ratio[0]} : {ratio[1]}. What is the speed of the stream?", kmh(s),
            [(kmh(F(b * ratio[1], ratio[0])), "scaled the still speed"), (kmh(F(b, ratio[0] + ratio[1])), "divided by the ratio sum"), (kmh(b - s), "gave the upstream speed"), (kmh(b + s), "gave the downstream speed")],
            f"(b + s) : (b − s) = {ratio[0]} : {ratio[1]} → s = b × ({ratio[0]} − {ratio[1]})/({ratio[0]} + {ratio[1]}) = {num(s)} km/h.", dict(b=b, ratio=list(ratio)))
    for up, down in [(6, 10), (8, 14)]:
        add("M12", "Ratio of still speed to stream", "ratio", f"A swimmer's speed is {down} km/h with the current and {up} km/h against it. What is the ratio of his speed in still water to the speed of the current?", rat(F(up + down, 2), F(down - up, 2)),
            [(rat(down, up), "used the two given speeds"), (rat(F(down - up, 2), F(up + down, 2)), "inverted"), (rat(up + down, down - up + 1), "slipped"), (rat(up, F(down - up, 2)), "used the upstream speed")],
            f"Still = {num(F(up + down, 2))}, current = {num(F(down - up, 2))} → {rat(F(up + down, 2), F(down - up, 2))}.", dict(up=up, down=down))
    for b, s, t in [(6, 2, 3), (9, 3, 3)]:
        # rows to a point and back in t hours: distance
        d = t * (b * b - s * s) / F(2 * b)
        add("M13", "Row out and back in a set time", "km", f"A man can row at {b} km/h in still water. The river runs at {s} km/h. It takes him {t} hour{'s' if t > 1 else ''} to row to a place and back. How far is the place?", unit(d, "km"),
            [(unit(F(b * t, 2), "km"), "ignored the river"), (unit(F((b + s) * t, 2), "km"), "used the downstream speed"), (unit(d * 2, "km"), "gave the round trip"), (unit(F((b - s) * t, 2), "km"), "used the upstream speed")],
            f"d/{b + s} + d/{b - s} = {t} → d = {t} × ({b}² − {s}²)/(2 × {b}) = {num(d)} km.", dict(b=b, s=s, t=t))
    for b, s, t_up in [(8, 2, 5), (10, 2, 3)]:
        d = (b - s) * t_up; t_down = F(d, b + s)
        add("M14", "Back with the current", "hours", f"A boat (still-water speed {b} km/h) takes {t_up} hours to travel upstream to a jetty in a river flowing at {s} km/h. How long will the return trip take?", hrs(t_down),
            [(hrs(t_up), "assumed the same time"), (hrs(F(b * t_up, b + s)), "used the still speed for the distance"), (hrs(F(d, b)), "ignored the current"), (hrs(t_down * 2), "doubled")],
            f"Distance = {b - s} × {t_up} = {d} km; back at {b + s} km/h → {num(t_down)} h.", dict(b=b, s=s, t_up=t_up))
    for du, tu, dd, td in [(15, 3, 21, 3), (18, 3, 28, 2)]:
        up, down = F(du, tu), F(dd, td); b = (up + down) / 2
        add("M15", "Still speed from two legs", "km/h", f"A boat goes {du} km upstream in {tu} hours and {dd} km downstream in {td} hours. What is its speed in still water?", kmh(b),
            [(kmh((down - up) / 2), "gave the stream speed"), (kmh(F(du + dd, tu + td)), "used the overall average"), (kmh(up), "gave the upstream speed"), (kmh(down), "gave the downstream speed")],
            f"Up {num(up)}, down {num(down)} → still {num(b)} km/h.", dict(du=du, tu=tu, dd=dd, td=td))
    for b, s in [(6, 2), (9, 3)]:
        # time ratio upstream : downstream for same distance
        add("M16", "Time ratio up : down", "ratio", f"A boat's speed in still water is {b} km/h and the stream's is {s} km/h. What is the ratio of the time taken upstream to the time taken downstream over the same distance?", rat(b + s, b - s),
            [(rat(b - s, b + s), "inverted"), (rat(b, s), "used the speeds"), ("1 : 1", "assumed equal times"), (rat(b + s, b), "used the still speed")],
            f"Time ∝ 1/speed: up : down = ({b} + {s}) : ({b} − {s}) = {rat(b + s, b - s)}.", dict(b=b, s=s))
    for b, s, d in [(12, 6, 36), (9, 3, 36)]:
        avg = F(2 * d) / (F(d, b + s) + F(d, b - s))
        add("M17", "Average speed over a round trip", "km/h", f"A ferry travels {d} km downstream and {d} km back upstream. Its still-water speed is {b} km/h and the current is {s} km/h. What is its average speed for the whole trip?", kmh(avg),
            [(kmh(b), "assumed the current cancels"), (kmh(b + s), "gave the downstream speed"), (kmh(b - s), "gave the upstream speed"), (kmh(avg - 1), "slipped by 1")],
            f"Total time {num(F(d, b + s) + F(d, b - s))} h for {2 * d} km → {num(avg)} km/h.", dict(b=b, s=s, d=d))
    for s, d, gap in [(2, 24, 1), (3, 36, 3)]:
        # upstream takes 'gap' hours more than downstream for d km; stream s → still b
        b = bf(lambda b: F(d, b - s) - F(d, b + s) == gap if b > s else False, 1, 100)
        add("M18", "Still speed from a time gap", "km/h", f"A boat takes {gap} hour{'s' if gap > 1 else ''} longer to go {d} km upstream than {d} km downstream. If the stream flows at {s} km/h, what is the boat's speed in still water?", kmh(b),
            [(kmh(b + s), "gave the downstream speed"), (kmh(b - s), "gave the upstream speed"), (kmh(F(d, gap)), "divided the distance by the gap"), (kmh(b * 2), "doubled")],
            f"{d}/(b − {s}) − {d}/(b + {s}) = {gap} → b = {b} km/h.", dict(s=s, d=d, gap=gap))
    for b, frac in [(10, (2, 5)), (12, (1, 3))]:
        s = b * F(*frac)
        add("M19", "Stream as a fraction", "ratio", f"A boat's speed in still water is {b} km/h and the stream flows at {fr(F(*frac))} of that. What is the ratio of its downstream speed to its upstream speed?", rat(b + s, b - s),
            [(rat(b - s, b + s), "inverted"), (rat(b, s), "used still : stream"), (rat(1 + F(*frac), 1), "ignored the upstream"), (rat(b + s, b), "used the still speed"), (rat(b - s, b), "compared upstream with still water"), (rat(b + s, s), "compared downstream with the stream")],
            f"Stream = {num(s)}; down {num(b + s)}, up {num(b - s)} → {rat(b + s, b - s)}.", dict(b=b, frac=list(frac)))
    for b, s, dist in [(18, 6, 48), (15, 3, 36)]:
        # Two boats start from A and B... simpler: boat goes downstream dist then upstream back half the distance; total time
        t = F(dist, b + s) + F(dist, 2 * (b - s))
        add("M20", "Down then half-way back", "hours", f"A boat (still-water speed {b} km/h) goes {dist} km downstream and then comes back half that distance against a {s} km/h current. How long does it take in all?", hrs(t),
            [(hrs(F(dist, b + s) + F(dist, b - s)), "came all the way back"), (hrs(F(3 * dist, 2 * b)), "ignored the current"), (hrs(F(dist, b + s)), "counted one leg"), (hrs(t * 2), "doubled")],
            f"{dist}/{b + s} + {num(F(dist, 2))}/{b - s} = {num(t)} h.", dict(b=b, s=s, dist=dist))
    # ---------------- difficult ----------------
    for b, s, d in [(12, 3, 18), (10, 2, 24)]:
        # two boats start towards each other: one from upstream end going down, one from downstream end going up, same still speed b
        t = F(d, 2 * b)
        add("D1", "Two boats meet (trap)", "hours", f"Two boats, each with a still-water speed of {b} km/h, start at the same time from two piers {d} km apart on a river flowing at {s} km/h, heading towards each other. After how many minutes do they meet?", unit(t * 60, "minutes"),
            [(unit(F(d, 2 * (b + s)) * 60, "minutes"), "added the current to both"), (unit(F(d, 2 * (b - s)) * 60, "minutes"), "took the current off both"), (unit(F(d, b) * 60, "minutes"), "used one boat"), (unit(t * 120, "minutes"), "doubled")],
            f"Closing speed = (b + s) + (b − s) = {2 * b} km/h; the current cancels → {d}/{2 * b} h = {num(t * 60)} minutes.", dict(b=b, s=s, d=d))
    for b, s, d in [(10, 2, 12), (8, 2, 15)]:
        # rows downstream d km, then upstream d km; how long would same 2d km take in still water? difference
        diff = F(d, b + s) + F(d, b - s) - F(2 * d, b)
        add("D2", "Extra time caused by the current", "minutes", f"A rower with a still-water speed of {b} km/h goes {d} km downstream and back on a river flowing at {s} km/h. How many minutes longer does this take than the same {2 * d} km in still water?", unit(diff * 60, "minutes"),
            [("0 minutes", "assumed the current cancels"), (unit(F(d, b - s) * 60, "minutes"), "gave the upstream time"), (unit(F(2 * d, b) * 60, "minutes"), "gave the still-water time"), (unit(diff * 120, "minutes"), "doubled")],
            f"Round trip {num((F(d, b + s) + F(d, b - s)) * 60)} min vs still water {num(F(2 * d, b) * 60)} min → {num(diff * 60)} min longer.", dict(b=b, s=s, d=d))
    for d1, t1, d2, t2 in [((12, 16), 5, (8, 24), 5), ((18, 20), 5, (12, 40), 6)]:
        # d1 = (up km, down km) takes t1; d2 takes t2 → solve u, v
        res = None
        for U in range(1, 40):
            for V in range(U + 1, 60):
                if F(d1[0], U) + F(d1[1], V) == t1 and F(d2[0], U) + F(d2[1], V) == t2: res = (U, V)
        U, V = res; b = F(U + V, 2)
        add("D3", "Two trips, two unknowns", "km/h", f"A boat goes {d1[0]} km upstream and {d1[1]} km downstream in {t1} hours, and {d2[0]} km upstream and {d2[1]} km downstream in {t2} hours. What is its speed in still water?", kmh(b),
            [(kmh(F(V - U, 2)), "gave the stream speed"), (kmh(U), "gave the upstream speed"), (kmh(V), "gave the downstream speed"), (kmh(F(sum(d1), t1)), "used the average of the first trip")],
            f"Let up = u, down = v: {d1[0]}/u + {d1[1]}/v = {t1}, {d2[0]}/u + {d2[1]}/v = {t2} → u = {U}, v = {V}; still = {num(b)} km/h.", dict(d1=list(d1), t1=t1, d2=list(d2), t2=t2))
    for b, s, t_total, rest in [(10, 2, 5, None), (12, 4, 6, None)]:
        d = t_total / (F(1, b + s) + F(1, b - s))
        add("D4", "Round trip, find the distance", "km", f"A tourist boat with a still-water speed of {b} km/h makes a round trip on a river flowing at {s} km/h, spending exactly {t_total} hours on the water. How far upstream did it go?", unit(d, "km"),
            [(unit(b * F(t_total, 2), "km"), "ignored the current"), (unit((b + s) * F(t_total, 2), "km"), "used the downstream speed"), (unit(d * 2, "km"), "gave the round trip"), (unit((b - s) * F(t_total, 2), "km"), "used the upstream speed")],
            f"d/{b + s} + d/{b - s} = {t_total} → d = {num(d)} km.", dict(b=b, s=s, t_total=t_total))
    for b, s in [(5, 5), (4, 4)]:
        add("D5", "Current equals boat speed (trap)", "text", f"A boat's speed in still water is {b} km/h and the river flows at {s} km/h. What happens when the boat heads upstream?",
            "It cannot make any headway",
            [(f"It moves upstream at {b} km/h", "ignored the current"), (f"It moves upstream at {b + s} km/h", "added the current"), (f"It drifts downstream at {s} km/h", "let the current win"), (f"It moves downstream at {b + s} km/h", "doubled the drift")],
            f"Upstream speed = {b} − {s} = 0: it cannot make any headway.", dict(b=b, s=s))

SOLVE = {
    "E1": lambda p: kmh(p["b"] + p["s"]),
    "E2": lambda p: kmh(p["b"] - p["s"]),
    "E3": lambda p: kmh(next(F(b, 2) for b in range(1, 200) if F(b, 2) * 2 == p["u"] + p["d"])),
    "E4": lambda p: kmh(next(F(s, 2) for s in range(0, 200) if p["d"] + F(s, 2) * 2 == p["u"])),
    "E5": lambda p: hrs(F(p["dist"], p["b"] + p["s"])),
    "M1": lambda p: hm(F(p["ds"]) / ((F(p["d"] * 60, p["tdown"]) + F(p["d"] * 60, p["tup"])) / 2) * 60),
    "M2": lambda p: hrs(F(p["d"], p["b"] + p["s"]) + F(p["d"], p["b"] - p["s"])),
    "M3": lambda p: kmh(next(F(s, 2) for s in range(0, 200) for b in [F(p["d"], p["tu"]) + F(s, 2)] if b + F(s, 2) == F(p["d"], p["td"]))),
    "M4": lambda p: kmh((F(p["d"], p["tu"]) + F(p["d"], p["td"])) / 2),
    "M5": lambda p: kmh(F(2) / (F(1, p["b"] + p["s"]) + F(1, p["b"] - p["s"]))),
    "M6": lambda p: kmh(next(F(b, 2) for b in range(1, 400) if F(b, 2) > p["s"] and F(b, 2) + p["s"] == p["k"] * (F(b, 2) - p["s"]))),
    "M7": lambda p: unit(next(F(d, 4) for d in range(1, 4000) if F(d, 4) / (p["b"] + p["s"]) + F(d, 4) / (p["b"] - p["s"]) == p["t"]), "km"),
    "M8": lambda p: kmh(next(F(b, 2) for b in range(1, 400) if F(b, 2) > p["s"] and p["du"] * (F(b, 2) + p["s"]) == p["dd"] * (F(b, 2) - p["s"]))),
    "M9": lambda p: hrs(F(p["d"], p["b"] - p["s"])),
    "M10": lambda p: hrs(F(p["d"], p["b"] - p["s"]) - F(p["d"], p["b"] + p["s"])),
    "M11": lambda p: kmh(next(F(s, 4) for s in range(0, 400) if (p["b"] + F(s, 4)) * p["ratio"][1] == (p["b"] - F(s, 4)) * p["ratio"][0])),
    "M12": lambda p: (F(p["up"] + p["down"], 2), F(p["down"] - p["up"], 2)),
    "M13": lambda p: unit(next(F(d, 10) for d in range(1, 4000) if F(d, 10) / (p["b"] + p["s"]) + F(d, 10) / (p["b"] - p["s"]) == p["t"]), "km"),
    "M14": lambda p: hrs(F((p["b"] - p["s"]) * p["t_up"], p["b"] + p["s"])),
    "M15": lambda p: kmh((F(p["du"], p["tu"]) + F(p["dd"], p["td"])) / 2),
    "M16": lambda p: (F(1, p["b"] - p["s"]), F(1, p["b"] + p["s"])),
    "M17": lambda p: kmh(F(2 * p["d"]) / (F(p["d"], p["b"] + p["s"]) + F(p["d"], p["b"] - p["s"]))),
    "M18": lambda p: kmh(bf(lambda b: b > p["s"] and F(p["d"], b - p["s"]) - F(p["d"], b + p["s"]) == p["gap"], 1, 100)),
    "M19": lambda p: (p["b"] * (1 + F(*p["frac"])), p["b"] * (1 - F(*p["frac"]))),
    "M20": lambda p: hrs(F(p["dist"], p["b"] + p["s"]) + F(p["dist"], 2) / (p["b"] - p["s"])),
    "D1": lambda p: unit(60 * next(F(t, 60) for t in range(1, 6000) if F(t, 60) * ((p["b"] + p["s"]) + (p["b"] - p["s"])) == p["d"]), "minutes"),
    "D2": lambda p: unit((F(p["d"], p["b"] + p["s"]) + F(p["d"], p["b"] - p["s"]) - F(2 * p["d"], p["b"])) * 60, "minutes"),
    "D3": lambda p: kmh(next(F(U + V, 2) for U in range(1, 40) for V in range(U + 1, 60) if F(p["d1"][0], U) + F(p["d1"][1], V) == p["t1"] and F(p["d2"][0], U) + F(p["d2"][1], V) == p["t2"])),
    "D4": lambda p: unit(next(F(d, 4) for d in range(1, 4000) if F(d, 4) / (p["b"] + p["s"]) + F(d, 4) / (p["b"] - p["s"]) == p["t_total"]), "km"),
    "D5": lambda p: "It cannot make any headway" if p["b"] == p["s"] else "?",
}
