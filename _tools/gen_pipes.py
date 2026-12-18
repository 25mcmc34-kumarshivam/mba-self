from qengine import *
NAME, SHORT = "Pipe & Cistern", "pipes"
PATTERN = ("PYQ Q12 (2 marks): a set of identical filling pipes and emptying pipes; given the time to fill with all open, find how "
           "many are of each kind. Medium questions use net rates with inlets and leaks, pipes opened or closed part-way, "
           "capacity from flow rates and pipes compared by efficiency.")
def bf(cond, lo=1, hi=10000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def hrs(x): return unit(x, "hours")
def mins(x): return unit(x, "minutes")

def build(add):
    add = with_slips(add)
    for a, b in [(10, 15), (20, 30)]:
        v = F(a * b, a + b)
        add("E1", "Two inlets", "hours", f"Pipe A fills a tank in {a} hours and pipe B in {b} hours. How long will both take together?", hrs(v),
            [(hrs(F(a + b, 2)), "averaged"), (hrs(a + b), "added the times"), (hrs(b - a), "took the difference"), (hrs(v + 2), "slipped by 2"), (hrs(F(a * b, b - a)), "subtracted the rates"), (hrs(v + 4), "slipped by 4")],
            f"1/{a} + 1/{b} = {fr(F(1, a) + F(1, b))} → {num(v)} hours.", dict(a=a, b=b))
    for f, e in [(6, 10), (8, 12)]:
        v = F(f * e, e - f)
        add("E2", "Inlet with outlet", "hours", f"A pipe fills a tank in {f} hours and a drain empties it in {e} hours. If both are open, how long does the empty tank take to fill?", hrs(v),
            [(hrs(F(f * e, f + e)), "added the rates"), (hrs(e - f), "subtracted the times"), (hrs(f + e), "added the times"), (hrs(v + 3), "slipped by 3"), (hrs(v - 3), "slipped by 3"), (hrs(v * 2), "doubled")],
            f"1/{f} − 1/{e} = {fr(F(1, f) - F(1, e))} → {num(v)} hours.", dict(f=f, e=e))
    for a, t in [(12, 3), (20, 5)]:
        v = F(t, a)
        add("E3", "Part filled", "fraction", f"A pipe can fill a cistern in {a} minutes. What part of the cistern does it fill in {t} minutes?", fr(v),
            [(fr(1 - v), "gave the part left"), (fr(F(1, t)), "used 1/t"), (fr(F(a - t, a)), "subtracted first"), (fr(F(t, a - t)), "compared filled with empty"), (fr(v * 2), "doubled"), (fr(F(t, a + t)), "added the minutes to the base"), (fr(F(1, a) * (t - 1)), "counted one minute too few")],
            f"{t}/{a} = {fr(v)}.", dict(a=a, t=t))
    for cap, rate in [(1200, 40), (900, 15)]:
        v = F(cap, rate)
        add("E4", "Time from flow rate", "minutes", f"A tank holds {cap} litres. A pipe pours in {rate} litres a minute. How long does it take to fill the empty tank?", mins(v),
            [(mins(cap * rate // 100), "multiplied"), (mins(F(cap, rate * 2)), "halved"), (mins(v + 10), "slipped by 10"), (mins(v - 10), "slipped by 10"), (mins(v * 2), "doubled"), (mins(F(cap, 60)), "divided by 60")],
            f"{cap}/{rate} = {num(v)} minutes.", dict(cap=cap, rate=rate))
    for n, t in [(3, 12), (4, 20)]:
        v = t * n
        add("E5", "Identical pipes", "hours", f"{n} identical pipes together fill a tank in {t} hours. How long will one pipe take alone?", hrs(v),
            [(hrs(F(t, n)), "divided instead"), (hrs(t + n), "added"), (hrs(t), "kept the same time"), (hrs(v + n), "slipped by n"), (hrs(v - t), "used one pipe fewer"), (hrs(v * 2), "doubled")],
            f"One pipe is {n} times slower: {t} × {n} = {v} hours.", dict(n=n, t=t))
    # ---------------- medium ----------------
    for N, f, e, T in [(10, 15, 30, 15), (11, 6, 12, 3)]:
        k = bf(lambda k: F(k, f) - F(N - k, e) == F(1, T), 0, N + 1)
        add("M1", "How many outlets", "number", f"A reservoir has {N} identical-looking pipes; each inlet alone fills it in {f} hours and each outlet alone empties it in {e} hours. With all {N} open, the empty reservoir fills in {T} hours. How many outlets are there?", num(N - k),
            [(num(k), "gave the inlets"), (num(N - k + 1), "slipped by 1"), (num(N - k - 1), "slipped by 1"), (num(F(N, 2)), "split equally"), (num(N - k + 2), "slipped by 2"), (num(2), "guessed a small number")],
            f"k/{f} − ({N} − k)/{e} = 1/{T} → k = {k} inlets, so {N - k} outlets.", dict(N=N, f=f, e=e, T=T))
    for a, b, t in [(12, 18, 4), (20, 30, 6)]:
        rest = (1 - t * (F(1, a) + F(1, b))) * b
        add("M2", "One pipe closed later", "hours", f"Pipes A and B can fill a tank in {a} and {b} hours. Both are opened, and after {t} hours A is shut. How much longer does B take to fill the tank?", hrs(rest),
            [(hrs(b - t), "subtracted the hours"), (hrs((1 - F(t, a)) * b), "counted only A's water"), (hrs(F(a * b, a + b) - t), "subtracted from the joint time"), (hrs(rest + t), "gave the total time"), (hrs(rest + 2), "slipped by 2"), (hrs(rest - 2), "slipped by 2")],
            f"In {t} h: {t} × {fr(F(1, a) + F(1, b))} = {fr(t * (F(1, a) + F(1, b)))}; rest {fr(1 - t * (F(1, a) + F(1, b)))} × {b} = {num(rest)} h.", dict(a=a, b=b, t=t))
    for f, extra in [(8, 2), (6, 3)]:
        # with a leak the tank fills 'extra' hours late; time for leak to empty
        g = f + extra; v = F(f * g, g - f)
        add("M3", "Leak delays filling", "hours", f"A pipe normally fills a tank in {f} hours. Because of a leak at the bottom it takes {extra} hours longer. How long would the leak take to empty a full tank?", hrs(v),
            [(hrs(f + extra), "gave the filling time with the leak"), (hrs(F(f * g, f + g)), "added the rates"), (hrs(f * extra), "multiplied"), (hrs(v + 4), "slipped by 4"), (hrs(v - 4), "slipped by 4"), (hrs(v * 2), "doubled")],
            f"Leak rate = 1/{f} − 1/{g} = {fr(F(1, f) - F(1, g))} → {num(v)} hours.", dict(f=f, extra=extra))
    for a, b, c in [(12, 15, 20), (6, 8, 24)]:
        v = 1 / (F(1, a) + F(1, b) - F(1, c))
        add("M4", "Two inlets and one outlet", "hours", f"Pipes A and B fill a tank in {a} and {b} hours; pipe C empties it in {c} hours. If all three are opened together on an empty tank, when will it be full?", hrs(v),
            [(hrs(1 / (F(1, a) + F(1, b) + F(1, c))), "added C's rate"), (hrs(F(a * b, a + b)), "ignored C"), (hrs(v + 2), "slipped by 2"), (hrs(v - 1), "slipped by 1"), (hrs(c - F(a * b, a + b)), "subtracted the times"), (hrs(v * 2), "doubled"), (hrs(v + 3), "slipped by 3")],
            f"1/{a} + 1/{b} − 1/{c} = {fr(F(1, a) + F(1, b) - F(1, c))} → {num(v)} hours.", dict(a=a, b=b, c=c))
    for f, e, frac in [(20, 30, (1, 2)), (12, 18, (2, 3))]:
        v = F(*frac) / (F(1, f) - F(1, e))
        add("M5", "Fill a fraction with a drain open", "hours", f"An inlet fills a tank in {f} hours and an outlet empties it in {e} hours. Both are opened on an empty tank. How long until the tank is {frac[0]}/{frac[1]} full?", hrs(v),
            [(hrs(1 / (F(1, f) - F(1, e))), "filled the whole tank"), (hrs(F(*frac) * f), "ignored the outlet"), (hrs(F(*frac) / (F(1, f) + F(1, e))), "added the rates"), (hrs(v + 5), "slipped by 5"), (hrs(v - 5), "slipped by 5"), (hrs(v * 2), "doubled")],
            f"Net rate {fr(F(1, f) - F(1, e))}; {frac[0]}/{frac[1]} ÷ {fr(F(1, f) - F(1, e))} = {num(v)} hours.", dict(f=f, e=e, frac=list(frac)))
    for a, b, t in [(30, 45, 10), (24, 40, 6)]:
        v = (1 - F(t, a)) / (F(1, a) + F(1, b)) + t
        add("M6", "Second pipe opened later", "minutes", f"Pipe A alone fills a tank in {a} minutes and pipe B in {b} minutes. A is opened first, and B is opened {t} minutes later. In how many minutes from the start is the tank full?", mins(v),
            [(mins(F(a * b, a + b)), "opened both at the start"), (mins(F(a * b, a + b) + t), "added the delay to the joint time"), (mins(a), "used A alone"), (mins(v + 2), "slipped by 2"), (mins(v - 2), "slipped by 2"), (mins(v - t), "gave the time after B opened")],
            f"A fills {t}/{a} = {fr(F(t, a))}; rest {fr(1 - F(t, a))} at {fr(F(1, a) + F(1, b))} per min = {num(v - t)} min; total {num(v)}.", dict(a=a, b=b, t=t))
    for cap, inflow, outflow in [(3600, 60, 20), (2400, 50, 30)]:
        v = F(cap, inflow - outflow)
        add("M7", "Litres in, litres out", "minutes", f"A {cap}-litre tank is filled by a pipe pouring {inflow} litres a minute, while a tap draws {outflow} litres a minute. How long does the empty tank take to fill?", mins(v),
            [(mins(F(cap, inflow)), "ignored the tap"), (mins(F(cap, inflow + outflow)), "added the flows"), (mins(v + 10), "slipped by 10"), (mins(v - 10), "slipped by 10"), (mins(v * 2), "doubled"), (mins(F(cap, outflow)), "used the tap only")],
            f"Net {inflow - outflow} L/min; {cap}/{inflow - outflow} = {num(v)} minutes.", dict(cap=cap, inflow=inflow, outflow=outflow))
    for f, e, rate in [(12, 8, 5), (10, 5, 4)]:
        tap = F(1, e) - F(1, f); cap = F(rate * 60) / tap
        add("M8", "Capacity from a leak", "litres", f"A leak can empty a full tank in {e} hours. If a tap that lets in {rate} litres a minute is also kept open, the full tank takes {f} hours to empty. What is the capacity of the tank?", unit(cap, "litres"),
            [(unit(rate * 60 * f, "litres"), "used the slower emptying time"), (unit(rate * 60 * e, "litres"), "used the leak time only"), (unit(F(rate * 60) / (F(1, f) + F(1, e)), "litres"), "added the rates"), (unit(cap + 600, "litres"), "slipped by 600"), (unit(cap * 2, "litres"), "doubled"), (unit(cap - 600, "litres"), "slipped by 600")],
            f"Tap supplies 1/{e} − 1/{f} = {fr(tap)} of the tank per hour = {rate * 60} L → capacity = {num(cap)} L.", dict(f=f, e=e, rate=rate))
    for a, b in [(12, 24), (15, 20)]:
        # A and B alternate hours, A first
        w, t = F(0), F(0)
        while True:
            for r in (F(1, a), F(1, b)):
                if w + r >= 1: t += (1 - w) / r; w = F(1); break
                w += r; t += 1
            if w == 1: break
        add("M9", "Alternate hours", "hours", f"Pipes A and B fill a tank in {a} and {b} hours. They are opened alternately for one hour each, A first. How long does the tank take to fill?", hrs(t),
            [(hrs(F(a * b, a + b)), "ran them together"), (hrs(2 * F(a * b, a + b)), "doubled the joint time"), (hrs(F(a + b, 2)), "averaged"), (hrs(t + 1), "slipped by 1"), (hrs(t - 1), "slipped by 1"), (hrs(t + 2), "slipped by 2"), (hrs(t + 3), "slipped by 3")],
            f"Each 2-hour pair fills {fr(F(1, a) + F(1, b))}; run the pairs until the last part is done → {num(t)} hours.", dict(a=a, b=b))
    for a, k in [(36, 3), (40, 4)]:
        # B is k times faster than A; together fill in ? A alone 'a' minutes
        v = F(a, k + 1)
        add("M10", "Faster pipe", "minutes", f"Pipe A fills a pool in {a} minutes. Pipe B is {k} times as fast as A. How long do both take together?", mins(v),
            [(mins(F(a, k)), "gave B alone"), (mins(F(a * k, k + 1)), "inverted the shares"), (mins(F(a, 2)), "halved"), (mins(v + 3), "slipped by 3"), (mins(v - 3), "slipped by 3"), (mins(a * (k + 1)), "multiplied")],
            f"Rates 1 : {k}, total {k + 1} × A's rate → {a}/{k + 1} = {num(v)} minutes.", dict(a=a, k=k))
    for a, b, both in [(10, None, 6), (15, None, 10)]:
        bb = F(a * both, a - both)
        add("M11", "Second pipe alone", "hours", f"Two pipes together fill a tank in {both} hours. One of them alone takes {a} hours. How long would the other take alone?", hrs(bb),
            [(hrs(a - both), "subtracted the times"), (hrs(a + both), "added the times"), (hrs(F(a * both, a + both)), "added the rates"), (hrs(bb + 3), "slipped by 3"), (hrs(bb - 3), "slipped by 3"), (hrs(both * 2), "doubled the joint time")],
            f"1/{both} − 1/{a} = {fr(F(1, both) - F(1, a))} → {num(bb)} hours.", dict(a=a, both=both))
    for a, b, c in [(20, 30, 60), (12, 15, 20)]:
        v = 1 / (F(1, a) + F(1, b) + F(1, c))
        add("M12", "Three inlets", "hours", f"Three pipes can fill a tank alone in {a}, {b} and {c} hours. How long will all three take together?", hrs(v),
            [(hrs(F(a + b + c, 3)), "averaged"), (hrs(F(a * b, a + b)), "left out the third"), (hrs(v + 2), "slipped by 2"), (hrs(v * 2), "doubled"), (hrs(F(a, 3)), "divided the fastest by 3"), (hrs(v + 4), "slipped by 4"), (hrs(v + 6), "slipped by 6")],
            f"1/{a} + 1/{b} + 1/{c} = {fr(F(1, a) + F(1, b) + F(1, c))} → {num(v)} hours.", dict(a=a, b=b, c=c))
    for f, e, after in [(6, 9, 3), (10, 15, 5)]:
        # inlet opened; after 'after' hours outlet also opened; total time
        v = after + (1 - F(after, f)) / (F(1, f) - F(1, e))
        add("M13", "Outlet opened later", "hours", f"An inlet fills a tank in {f} hours; an outlet empties it in {e} hours. The inlet is opened on an empty tank, and the outlet is opened {after} hours later. When is the tank full (from the start)?", hrs(v),
            [(hrs(F(f * e, e - f)), "opened both at the start"), (hrs(f), "ignored the outlet"), (hrs(v - after), "gave the time after the outlet opened"), (hrs(v + 2), "slipped by 2"), (hrs(v - 2), "slipped by 2"), (hrs(f + after), "added the delay")],
            f"After {after} h: {fr(F(after, f))} full; rest {fr(1 - F(after, f))} at {fr(F(1, f) - F(1, e))} per h = {num(v - after)} h; total {num(v)}.", dict(f=f, e=e, after=after))
    for f, e, start_frac in [(4, 6, (1, 2)), (5, 8, (2, 5))]:
        # tank partly full; both open: time to fill
        v = (1 - F(*start_frac)) / (F(1, f) - F(1, e))
        add("M14", "Partly full tank, both open", "hours", f"A tank is {start_frac[0]}/{start_frac[1]} full. An inlet that fills the whole tank in {f} hours and an outlet that empties it in {e} hours are both opened. How long until the tank is full?", hrs(v),
            [(hrs(1 / (F(1, f) - F(1, e))), "filled from empty"), (hrs((1 - F(*start_frac)) * f), "ignored the outlet"), (hrs(F(*start_frac) / (F(1, f) - F(1, e))), "used the full part"), (hrs(v + 2), "slipped by 2"), (hrs(v - 2), "slipped by 2"), (hrs(v * 2), "doubled")],
            f"Needs {fr(1 - F(*start_frac))} at {fr(F(1, f) - F(1, e))} per h → {num(v)} hours.", dict(f=f, e=e, start_frac=list(start_frac)))
    for e1, e2, f in [(20, 30, 10), (24, 40, 12)]:
        # Two outlets and one inlet; tank full; all open: time to empty
        net = F(1, e1) + F(1, e2) - F(1, f)
        v = 1 / net
        add("M15", "Emptying with an inlet open", "hours", f"A full tank has two outlets that can empty it in {e1} and {e2} hours, and an inlet that fills it in {f} hours. If all three are opened, how long will the full tank take to empty?", hrs(v),
            [(hrs(F(e1 * e2, e1 + e2)), "ignored the inlet"), (hrs(1 / (F(1, e1) + F(1, e2) + F(1, f))), "added the inlet's rate"), (hrs(v + 10), "slipped by 10"), (hrs(v - 10), "slipped by 10"), (hrs(v * 2), "doubled"), (hrs(e1 + e2 - f), "added and subtracted times")],
            f"1/{e1} + 1/{e2} − 1/{f} = {fr(net)} → {num(v)} hours.", dict(e1=e1, e2=e2, f=f))
    for a, b in [(10, 15), (6, 9)]:
        v = rat(b, a)
        add("M16", "Share of water", "ratio", f"Pipes A and B fill a tank in {a} and {b} hours. If both run together until the tank is full, in what ratio do they supply water?", v,
            [(rat(a, b), "used the times"), ("1 : 1", "assumed equal shares"), (rat(a * a, b * b), "squared"), (rat(b - a, a), "used the gap"), (rat(a + b, b), "added")],
            f"Water ∝ rate: 1/{a} : 1/{b} = {v}.", dict(a=a, b=b))
    for a, rate_ratio in [(15, (2, 3)), (20, (3, 5))]:
        # A and B; B's rate = ratio of A's; time together
        b = F(a) * rate_ratio[0] / rate_ratio[1]
        v = F(a * b) / (a + b)
        add("M17", "Pipe with a smaller bore", "minutes", f"Pipe A fills a tank in {a} minutes. Pipe B lets water through {rate_ratio[1]}/{rate_ratio[0]} as fast as A. How long do A and B take together?", mins(v),
            [(mins(F(a, 2)), "assumed equal pipes"), (mins(b), "gave B alone"), (mins(a + b), "added the times"), (mins(v + 2), "slipped by 2"), (mins(v - 2), "slipped by 2"), (mins(a * F(a * rate_ratio[1], rate_ratio[0]) / (a + F(a * rate_ratio[1], rate_ratio[0]))), "inverted B's speed")],
            f"B takes {a} × {rate_ratio[0]}/{rate_ratio[1]} = {num(b)} min; together {num(v)} minutes.", dict(a=a, rr=list(rate_ratio)))
    for a, b, close_before in [(10, 16, 3), (20, 30, 5)]:
        # both open; A closed 'close_before' minutes before full → total time
        T = (1 + F(close_before, a)) / (F(1, a) + F(1, b))
        add("M18", "Closed before the end", "minutes", f"Pipes A and B fill a tank in {a} and {b} minutes. Both are opened together, and A is closed {close_before} minutes before the tank is full. How long does the tank take to fill?", mins(T),
            [(mins(F(a * b, a + b)), "ignored the closing"), (mins(F(a * b, a + b) + close_before), "added the minutes"), (mins(b - close_before), "subtracted from B's time"), (mins(T + 1), "slipped by 1"), (mins(T - 1), "slipped by 1"), (mins(T + 2), "slipped by 2")],
            f"(T − {close_before})/{a} + T/{b} = 1 → T = {num(T)} minutes.", dict(a=a, b=b, close_before=close_before))
    for cap, n, perpipe in [(1800, 3, 20), (2400, 4, 15)]:
        v = F(cap, n * perpipe)
        add("M19", "Several pipes, litres per minute", "minutes", f"{n} identical pipes each pour {perpipe} litres a minute into a {cap}-litre tank. How long does the empty tank take to fill?", mins(v),
            [(mins(F(cap, perpipe)), "used one pipe"), (mins(F(cap * n, perpipe)), "multiplied by the pipes"), (mins(v + 5), "slipped by 5"), (mins(v - 5), "slipped by 5"), (mins(v * 2), "doubled"), (mins(F(cap, n + perpipe)), "added the numbers")],
            f"{n} × {perpipe} = {n * perpipe} L/min; {cap}/{n * perpipe} = {num(v)} minutes.", dict(cap=cap, n=n, perpipe=perpipe))
    for f, t in [(12, 15), (20, 24)]:
        # tank fills in f h; due to leak in t h; leak alone with full tank, how long to empty half?
        leak = F(1, f) - F(1, t); v = F(1, 2) / leak
        add("M20", "Leak empties half", "hours", f"A tank normally fills in {f} hours but takes {t} hours because of a leak. With the inlet shut, how long will the leak take to empty a full tank to half?", hrs(v),
            [(hrs(1 / leak), "emptied it completely"), (hrs(t - f), "subtracted the times"), (hrs(F(t, 2)), "halved the filling time"), (hrs(v + 5), "slipped by 5"), (hrs(v - 5), "slipped by 5"), (hrs(v * 2 + 10), "doubled and slipped")],
            f"Leak rate = 1/{f} − 1/{t} = {fr(leak)}; half the tank takes {num(v)} hours.", dict(f=f, t=t))
    # ---------------- difficult ----------------
    for N, f, e, T in [(12, 9, 18, 2), (10, 10, 20, 10)]:
        k = bf(lambda k: F(k, f) - F(N - k, e) == F(1, T), 0, N + 1)
        add("D1", "Count inlets from a fill time", "number", f"A tank has {N} pipes. Each inlet fills it in {f} hours and each outlet empties it in {e} hours. With all pipes open, the empty tank fills in {T} hours. How many pipes are inlets?", num(k),
            [(num(N - k), "gave the outlets"), (num(k + 1), "slipped by 1"), (num(k - 1), "slipped by 1"), (num(F(N, 2)), "split equally"), (num(k + 2), "slipped by 2"), (num(F(f, T)), "divided the times")],
            f"k/{f} − ({N} − k)/{e} = 1/{T} → k = {k}.", dict(N=N, f=f, e=e, T=T))
    for a, b, c, t in [(10, 15, 12, 2), (6, 8, 12, 2)]:
        # A and B fill, C drains; all opened; after t hours C is closed; total time
        net1 = F(1, a) + F(1, b) - F(1, c); done = net1 * t; rest = (1 - done) / (F(1, a) + F(1, b)); T = t + rest
        add("D2", "Drain closed after a while", "hours", f"Pipes A and B fill a tank in {a} and {b} hours; drain C empties it in {c} hours. All three are opened on an empty tank, and C is closed after {t} hour{'s' if t > 1 else ''}. When is the tank full (from the start)?", hrs(T),
            [(hrs(F(a * b, a + b)), "ignored the drain"), (hrs(1 / net1), "kept the drain open"), (hrs(F(a * b, a + b) + t), "added the drain's hours"), (hrs(T + 1), "slipped by 1"), (hrs(T - 1), "slipped by 1"), (hrs(rest), "gave the time after closing")],
            f"First {t} h: {fr(done)} filled; rest {fr(1 - done)} at {fr(F(1, a) + F(1, b))} per h = {num(rest)} h; total {num(T)}.", dict(a=a, b=b, c=c, t=t))
    for cap_extra, f, leak_rate in [(None, 6, None), (None, 8, None)]:
        pass
    for f, delay, rate in [(6, 1, 10), (9, 3, 6)]:
        # A pipe fills in f hours; a leak makes it take 'delay' hours more; leak drains 'rate' L/min; capacity?
        g = f + delay; leak = F(1, f) - F(1, g); cap = F(rate * 60) / leak
        add("D3", "Capacity from a leak rate", "litres", f"An inlet fills a tank in {f} hours. A leak, which drains {rate} litres a minute, makes the filling take {delay} hour{'s' if delay > 1 else ''} longer. What is the capacity of the tank?", unit(cap, "litres"),
            [(unit(rate * 60 * g, "litres"), "used the slower fill time"), (unit(rate * 60 * f, "litres"), "used the normal fill time"), (unit(cap / 60, "litres"), "forgot minutes to hours"), (unit(cap + 600, "litres"), "slipped by 600"), (unit(cap * 2, "litres"), "doubled"), (unit(cap - 600, "litres"), "slipped by 600")],
            f"Leak empties a full tank in {num(1 / leak)} h = {num(60 / leak)} min; capacity = {rate} × {num(60 / leak)} = {num(cap)} L.", dict(f=f, delay=delay, rate=rate))
    for a, b, c in [(6, 6, 12), (4, 6, 12)]:
        # A, B, C opened at 1 pm, 2 pm, 3 pm resp? simpler: A opens; after 1h B; after another 1h C (an outlet)
        w = F(1, a) * 1 + (F(1, a) + F(1, b)) * 1
        rate = F(1, a) + F(1, b) - F(1, c)
        T = 2 + (1 - w) / rate if w < 1 else None
        add("D4", "Staggered opening", "hours", f"An empty tank has inlets A ({a} h alone) and B ({b} h alone) and outlet C ({c} h alone). A is opened at 9 a.m., B at 10 a.m. and C at 11 a.m. How many hours after 9 a.m. is the tank full?", hrs(T),
            [(hrs(1 / rate), "opened all at 9 a.m."), (hrs(F(a * b, a + b)), "ignored C and the delays"), (hrs(T - 2), "counted from 11 a.m."), (hrs(T + 1), "slipped by 1"), (hrs(T + 2), "slipped by 2"), (hrs(2 + (1 - w) / (F(1, a) + F(1, b))), "ignored C"), (hrs(T + 3), "slipped by 3")],
            f"By 11 a.m.: {fr(w)} full; then net {fr(rate)} per h → {num((1 - w) / rate)} h more; total {num(T)} h.", dict(a=a, b=b, c=c))
    for f, e in [(4, 4), (6, 6)]:
        add("D5", "Equal inlet and outlet (trap)", "text", f"An inlet fills a tank in {f} hours and an outlet empties it in {e} hours. If both are opened on a half-full tank, what happens?", "The level stays the same",
            [(f"Full in {num(F(f, 2))} hours", "ignored the outlet"), (f"Empty in {num(F(e, 2))} hours", "ignored the inlet"), (f"Full in {f} hours", "used the inlet time"), (f"Full in {f + e} hours", "added the times"), ("Empty in 1 hour", "guessed")],
            f"1/{f} − 1/{e} = 0: the net flow is zero, so the level stays the same.", dict(f=f, e=e))

SOLVE = {
    "E1": lambda p: hrs(1 / (F(1, p["a"]) + F(1, p["b"]))),
    "E2": lambda p: hrs(1 / (F(1, p["f"]) - F(1, p["e"]))),
    "E3": lambda p: fr(F(p["t"], p["a"])),
    "E4": lambda p: mins(F(p["cap"], p["rate"])),
    "E5": lambda p: hrs(p["t"] * p["n"]),
    "M1": lambda p: p["N"] - bf(lambda k: F(k, p["f"]) - F(p["N"] - k, p["e"]) == F(1, p["T"]), 0, p["N"] + 1),
    "M2": lambda p: hrs((1 - p["t"] * (F(1, p["a"]) + F(1, p["b"]))) * p["b"]),
    "M3": lambda p: hrs(1 / (F(1, p["f"]) - F(1, p["f"] + p["extra"]))),
    "M4": lambda p: hrs(1 / (F(1, p["a"]) + F(1, p["b"]) - F(1, p["c"]))),
    "M5": lambda p: hrs(F(*p["frac"]) / (F(1, p["f"]) - F(1, p["e"]))),
    "M6": lambda p: mins(p["t"] + (1 - F(p["t"], p["a"])) / (F(1, p["a"]) + F(1, p["b"]))),
    "M7": lambda p: mins(F(p["cap"], p["inflow"] - p["outflow"])),
    "M8": lambda p: unit(bf(lambda C: F(C, p["e"]) - p["rate"] * 60 == F(C, p["f"]), 1, 100000), "litres"),
    "M9": lambda p: hrs(_alt(p["a"], p["b"])),
    "M10": lambda p: mins(F(p["a"], p["k"] + 1)),
    "M11": lambda p: hrs(1 / (F(1, p["both"]) - F(1, p["a"]))),
    "M12": lambda p: hrs(1 / (F(1, p["a"]) + F(1, p["b"]) + F(1, p["c"]))),
    "M13": lambda p: hrs(p["after"] + (1 - F(p["after"], p["f"])) / (F(1, p["f"]) - F(1, p["e"]))),
    "M14": lambda p: hrs((1 - F(*p["start_frac"])) / (F(1, p["f"]) - F(1, p["e"]))),
    "M15": lambda p: hrs(1 / (F(1, p["e1"]) + F(1, p["e2"]) - F(1, p["f"]))),
    "M16": lambda p: (F(1, p["a"]), F(1, p["b"])),
    "M17": lambda p: mins(1 / (F(1, p["a"]) + F(p["rr"][1], p["rr"][0] * p["a"]))),
    "M18": lambda p: mins((1 + F(p["close_before"], p["a"])) / (F(1, p["a"]) + F(1, p["b"]))),
    "M19": lambda p: mins(F(p["cap"], p["n"] * p["perpipe"])),
    "M20": lambda p: hrs(F(1, 2) / (F(1, p["f"]) - F(1, p["t"]))),
    "D1": lambda p: bf(lambda k: F(k, p["f"]) - F(p["N"] - k, p["e"]) == F(1, p["T"]), 0, p["N"] + 1),
    "D2": lambda p: hrs(_sim([(F(1, p["a"]) + F(1, p["b"]) - F(1, p["c"]), p["t"])], F(1, p["a"]) + F(1, p["b"]))),
    "D3": lambda p: unit(F(p["rate"] * 60) / (F(1, p["f"]) - F(1, p["f"] + p["delay"])), "litres"),
    "D4": lambda p: hrs(_sim([(F(1, p["a"]), 1), (F(1, p["a"]) + F(1, p["b"]), 1)], F(1, p["a"]) + F(1, p["b"]) - F(1, p["c"]))),
    "D5": lambda p: "The level stays the same" if p["f"] == p["e"] else "?",
}
def _alt(a, b):
    w, t, i = F(0), F(0), 0
    while True:
        r = F(1, a) if i % 2 == 0 else F(1, b)
        if w + r >= 1: return t + (1 - w) / r
        w += r; t += 1; i += 1
def _sim(stages, final_rate):
    w, t = F(0), F(0)
    for r, d in stages:
        if w + r * d >= 1: return t + (1 - w) / r
        w += r * d; t += d
    return t + (1 - w) / final_rate
