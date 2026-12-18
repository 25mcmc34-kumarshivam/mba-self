from qengine import *
NAME, SHORT = "Clock", "clock"
PATTERN = ("PYQ Q2 and Q30 (2 marks): counting hand positions (right angles in a day) and a watch that gains a fixed amount per interval; "
           "options are counts and clock times ('11 : 36 a.m.'). Medium questions add angles at a given time, coincide/opposite/right-angle "
           "times between two hours, faulty clocks (gain/loss per day), mirror images and striking clocks.")

def ang(h, m):   # angle between hands at h:m (m may be a Fraction)
    a = abs(F(30 * (h % 12)) - F(11, 2) * m) % 360; return min(a, 360 - a)
def tstr(mins):  # minutes since midnight -> '1:30 p.m.'
    mins = int(mins) % 1440; h, m = divmod(mins, 60); return f"{h % 12 or 12}:{m:02d} {'a.m.' if h < 12 else 'p.m.'}"
def mix(x, u="min"):
    x = F(x); w, r = divmod(x.numerator, x.denominator)
    return (f"{w} {r}/{x.denominator} {u}" if w else f"{r}/{x.denominator} {u}") if r else f"{w} {u}"
def past(x, h): return mix(x).replace(" min", "") + f" min past {h}"
deg = lambda x: num(x) + "°"

def build(add):
    # ---------------- easy ----------------
    for h, m in [(3, 40), (9, 30)]:
        a = ang(h, m)
        add("E1", "Angle at a time", "degrees", f"What is the angle between the hour hand and the minute hand of a clock at {h}:{m:02d}?", deg(a),
            [(deg(abs(30 * h - 6 * m)), "kept the hour hand fixed at " + str(h)), (deg(360 - a), "gave the reflex angle"), (deg(a + 15 if a + 15 <= 180 else a - 15), "moved the hour hand by a quarter step"),
             (deg(abs(30 * h - 5 * m)), "used 5° per minute for the minute hand"), (deg(F(m, 2)), "gave only the hour hand's extra movement")], f"θ = |30 × {h} − 5.5 × {m}| = |{30 * h} − {num(F(11, 2) * m)}| = {num(a)}°.", dict(h=h, m=m))
    for span, n in [("12 hours", 11), ("a day", 22)]:
        add("E2", "Coinciding hands", "count", f"Over {span}, on how many occasions do the short and long hands of a wall watch lie exactly on top of each other?", num(n),
            [(num(n + n // 11), "counted once every hour"), (num(n * 2), "counted overlaps and opposites"), (num(n - 1), "left out the start"), (num(n // 2 if n > 11 else 24), "used the wrong period"),
             (num(2 * n + 2 * (n // 11)), "counted twice an hour")], f"The minute hand gains 360° on the hour hand every 720/11 min, so the hands meet 11 times in 12 hours (the meeting near 11:59 is the one at 12:00), so {n} in {span}.", dict(span=span))
    for mins in [140, 190]:
        add("E3", "Hour hand turning", "degrees", f"Through how many degrees does the hour hand of a clock turn in {mins // 60} hours {mins % 60} minutes?", deg(F(mins, 2)),
            [(deg(mins * 6 % 360 if mins * 6 % 360 else 360), "used the minute hand's speed"), (deg(30 * (mins // 60)), "ignored the extra minutes"), (deg(mins), "took 1° per minute"), (deg(F(mins, 2) + 30), "added an hour too many"),
             (deg(F(mins, 2) - 15), "dropped half an hour")], f"Hour hand: 0.5° per minute; {mins} min × 0.5 = {num(F(mins, 2))}°.", dict(mins=mins))
    for m in [35, 48]:
        add("E4", "Minute hand turning", "degrees", f"In {m} minutes, the long (minute) hand of a wall watch sweeps out what angle?", deg(6 * m),
            [(deg(F(m, 2)), "used the hour hand's speed"), (deg(5 * m), "took 5° per minute"), (deg(F(11 * m, 2)), "gave the gain over the hour hand"), (deg(360 - 6 * m), "gave the angle still to go"),
             (deg(m), "took 1° per minute"), (deg(6 * m + 30), "added an hour mark"), (deg(3 * m), "halved the speed")], f"Minute hand: 6° per minute; {m} × 6 = {6 * m}°.", dict(m=m))
    for h, m in [(3, 20), (10, 15)]:
        tot = (11 * 60 + 60 - (h * 60 + m)) % 720; mh, mm = divmod(tot, 60); mh = mh or 12
        add("E5", "Mirror image", "time", f"A clock shows {h}:{m:02d}. What time does its image in a vertical mirror appear to show?", f"{mh}:{mm:02d}",
            [(f"{12 - h}:{m:02d}", "reflected only the hour"), (f"{h}:{60 - m:02d}", "reflected only the minutes"), (f"{(12 - h) % 12 or 12}:{60 - m:02d}", "subtracted each part from 12 and 60 separately"),
             (f"{(mh + 1) % 12 or 12}:{mm:02d}", "carried an extra hour"), (f"{m // 5 or 12}:{h * 5:02d}", "swapped the hands")], f"Mirror time = 11:60 − {h}:{m:02d} = {mh}:{mm:02d}.", dict(h=h, m=m))
    # ---------------- medium ----------------
    for start, end, lab in [(12 * 60, 18 * 60, "12 noon and 6 p.m."), (15 * 60, 21 * 60, "3 p.m. and 9 p.m.")]:
        c = sum(1 for k in range((end - start) * 22 + 1) if ang(0, F(start % 720 * 22 + k, 22)) == 90)
        add("M1", "Right angles in a span", "count", f"Counting both ends if they qualify, on how many occasions between {lab} does a wall watch show its two hands perpendicular to each other?", num(c),
            [(num(c + 1), "counted 12 per 6 hours"), (num(c - 1), "dropped an end point"), (num(22), "counted for 12 hours"), (num(6), "counted once an hour"), (num(2 * c), "counted twice per hour")],
            f"Right angles occur 22 times in 12 hours (twice an hour except two hours). Counting them between {lab} gives {c}.", dict(start=start, end=end))
    for lose, per, set_, hrs in [(2, 40, 6 * 60, 10), (3, 45, 8 * 60, 9)]:
        shown = set_ + hrs * 60 - F(hrs * 60, per) * lose
        add("M2", "Watch losing per interval", "time", f"A watch loses {lose} minutes in every {per} minutes. It is set right at {tstr(set_)}. What time does it show when the correct time is {tstr(set_ + hrs * 60)}?",
            tstr(shown), [(tstr(set_ + hrs * 60 + F(hrs * 60, per) * lose), "added the loss"), (tstr(set_ + hrs * 60 - hrs * lose), "lost " + str(lose) + " min per hour"), (tstr(set_ + hrs * 60 - lose), "lost only once"),
                          (tstr(set_ + hrs * 60 - 2 * F(hrs * 60, per) * lose), "doubled the loss"), (tstr(set_ + hrs * 60), "ignored the loss")],
            f"{hrs * 60} min contain {num(F(hrs * 60, per))} blocks of {per} min; loss = {num(F(hrs * 60, per) * lose)} min; watch shows {tstr(shown)}.", dict(lose=lose, per=per, set_=set_, hrs=hrs))
    for h in [4, 8]:
        x = F(60 * h, 11)
        add("M3", "Hands together", "time", f"At what time between {h} and {h + 1} o'clock are the two hands of a clock together?", past(x, h),
            [(past(F(60 * h, 12), h), "used 12/11 the wrong way"), (past(5 * h, h), "took the hour mark only"), (past(x + F(60, 11), h), "added an extra 60/11"), (past(F(60 * h, 11) - 1, h), "subtracted one minute"),
             (past(F(60 * (h + 1), 11), h), "used the next hour"), (past(6 * h, h), "used 5° per minute as the relative speed"), (past(F(60 * h, 11) + 1, h), "added one minute")], f"The minute hand must gain {30 * h}°: {30 * h}/5.5 = {mix(x)}.", dict(h=h))
    for h in [2, 9]:
        x = F(2 * ((30 * h + 180) % 360), 11) if (30 * h + 180) % 360 < 330 else None
        x = next(F(k, 11) for k in range(0, 660) if ang(h, F(k, 11)) == 180)
        add("M4", "Hands opposite", "time", f"At what time between {h} and {h + 1} o'clock are the hands of a clock pointing in opposite directions?", past(x, h),
            [(past(F(2 * (30 * h + 90), 11) % 60, h), "used 90° instead of 180°"), (past(x - F(60, 11), h), "subtracted an extra 60/11"), (past(F(60 * h, 11), h), "gave the time they coincide"),
             (past(5 * h + 30 if 5 * h + 30 < 60 else 5 * h - 30, h), "moved 30 minute-spaces without the hour hand"), (past(x + 1, h), "added one minute")], f"Hands are 180° apart when |{30 * h} − 5.5m| = 180 → m = {mix(x)}.", dict(h=h))
    for h in [2, 5]:
        x = min(F(k, 11) for k in range(0, 660) if ang(h, F(k, 11)) == 90)
        add("M5", "First right angle", "time", f"After {h} o'clock, at what moment do the two hands of a watch first form a 90° angle?", past(x, h),
            [(past(F(2 * (30 * h + 90), 11), h) if F(2 * (30 * h + 90), 11) < 60 else past(x + F(360, 11) if x + F(360, 11) < 60 else x - F(30, 11), h), "used the second right angle"), (past(F(2 * 90, 11), h), "ignored the hour hand's start"),
             (past(F(60 * h, 11), h), "gave the time they coincide"), (past(5 * h + 15 if 5 * h + 15 < 60 else 5 * h - 15, h), "moved 15 minute-spaces without the hour hand"), (past(x + 2, h), "added two minutes")],
            f"From {30 * h}° behind, the minute hand is at 90° when the gap is closed to 90 (or opened past it): m = {mix(x)}.", dict(h=h))
    for h, m in [(7, 25), (11, 35)]:
        a = ang(h, m)
        add("M6", "Angle with a half-degree", "degrees", f"What is the angle between the hands of a clock at {h}:{m:02d}?", deg(a),
            [(deg(abs(30 * h - 6 * m) % 360 if abs(30 * h - 6 * m) <= 180 else 360 - abs(30 * h - 6 * m)), "kept the hour hand on " + str(h)), (deg(360 - a), "gave the reflex angle"), (deg(a + 5), "added 5°"),
             (deg(abs(a - F(m, 2))), "moved the hour hand the wrong way"), (deg(a + F(m, 2) if a + F(m, 2) <= 180 else a - F(m, 2) + 30), "added the hour hand's movement twice")], f"|30 × {h} − 5.5 × {m}| = {num(a)}°.", dict(h=h, m=m))
    for g, set_, shown in [(4, 6 * 60, 14 * 60), (-6, 9 * 60, 15 * 60 + 18)]:
        true = set_ + F(shown - set_) * 60 / (60 + g)
        add("M7", "True time from a faulty clock", "time", f"A clock {'gains' if g > 0 else 'loses'} {abs(g)} minutes every hour. It is set right at {tstr(set_)}. What is the correct time when it shows {tstr(shown)}?",
            tstr(true), [(tstr(shown - g * F(shown - set_, 60)), "removed " + str(abs(g)) + " min per shown hour"), (tstr(shown), "ignored the error"), (tstr(shown + g * F(shown - set_, 60)), "corrected in the wrong direction"),
                         (tstr(shown - g), "corrected one hour only"), (tstr(true - 30), "lost half an hour")], f"Each true hour the clock shows {60 + g} min; shown span {shown - set_} min → true span {num(F(shown - set_) * 60 / (60 + g))} min; correct time {tstr(true)}.",
            dict(g=g, set_=set_, shown=shown))
    for every in [64, 60]:
        gain = 1440 * (F(720, 11) - every) / every
        add("M8", "Faulty overlap interval", "min", f"The hands of a clock meet every {every} minutes of correct time. How much does the clock gain in a day?", mix(gain),
            [(mix(1440 * (F(720, 11) - every) / F(720, 11)), "divided by the true overlap interval"), (mix((F(720, 11) - every) * 24), "multiplied by 24 only"), (mix(F(720, 11) - every), "gave the gain per overlap"),
             (mix(1440 * (65 - every) / every), "used 65 min as the true interval"), (mix(gain * 2), "doubled the gain"), (mix(gain / 2), "halved the gain"), (mix(1440 * (F(720, 11) - every) / 720), "divided by 720")], f"True interval = 720/11 = 65 5/11 min. The clock's 65 5/11 min take {every} true min → gain per day = 1440 × (65 5/11 − {every})/{every} = {mix(gain)}.",
            dict(every=every))
    for m in [20, 36]:
        add("M9", "Relative turning", "degrees", f"By how many degrees does the minute hand gain on the hour hand in {m} minutes?", deg(F(11 * m, 2)),
            [(deg(6 * m), "gave the minute hand's turn"), (deg(F(m, 2)), "gave the hour hand's turn"), (deg(F(13 * m, 2)), "added the speeds"), (deg(5 * m), "took 5° per minute"), (deg(F(11 * m, 2) + 30), "added an hour mark")],
            f"Relative speed = 6 − 0.5 = 5.5° per minute; 5.5 × {m} = {num(F(11 * m, 2))}°.", dict(m=m))
    for start, end, lab in [(13 * 60, 19 * 60, "1 p.m. and 7 p.m."), (8 * 60, 14 * 60, "8 a.m. and 2 p.m.")]:
        c = sum(1 for k in range((end - start) * 22) if ang(0, F(start % 720 * 22 + k, 22)) in (0, 180))
        add("M10", "Straight line in a span", "count", f"How many times do the hands of a clock lie in a straight line (together or opposite) between {lab}?", num(c),
            [(num(c + 1), "counted 12"), (num(c - 1), "dropped one"), (num(c // 2), "counted only the overlaps"), (num(22), "counted for 12 hours"), (num(2 * c), "counted twice")],
            f"Hands are in a line 22 times in 12 hours; scanning {lab} gives {c}.", dict(start=start, end=end))
    for h, a in [(7, 60), (3, 30)]:
        xs = sorted(F(k, 11) for k in range(0, 660) if ang(h, F(k, 11)) == a); x = xs[0]
        add("M11", "Given angle, first time", "time", f"At what time between {h} and {h + 1} o'clock are the hands of a clock {a}° apart for the first time?", past(x, h),
            [(past(xs[1], h), "gave the second time"), (past(F(2 * a, 11), h), "ignored the hour hand's start"), (past(F(60 * h, 11), h), "gave the time they coincide"), (past(x + 1, h), "added one minute"),
             (past(5 * h - a // 6 if 5 * h - a // 6 > 0 else 5 * h + a // 6, h), "counted minute spaces without the hour hand")], f"|{30 * h} − 5.5m| = {a} → m = {mix(xs[0])} or {mix(xs[1])}; the first is {mix(x)}.", dict(h=h, a=a))
    for h, m in [(5, 10), (10, 25)]:
        r = 360 - ang(h, m)
        add("M12", "Reflex angle", "degrees", f"What is the reflex angle between the hands of a clock at {h}:{m:02d}?", deg(r),
            [(deg(360 - r), "gave the smaller angle"), (deg(360 - abs(30 * h - 6 * m) if abs(30 * h - 6 * m) <= 180 else abs(30 * h - 6 * m)), "kept the hour hand fixed"), (deg(180 + ang(h, m)), "added 180°"),
             (deg(r - 30), "lost one hour mark"), (deg(r + F(m, 2) if r + F(m, 2) < 360 else r - F(m, 2)), "moved the hour hand twice")], f"Smaller angle = |30 × {h} − 5.5 × {m}| = {num(ang(h, m))}°; reflex = 360 − {num(ang(h, m))} = {num(r)}°.", dict(h=h, m=m))
    for half in [False, True]:
        c = 2 * sum(range(1, 13)) + (24 if half else 0)
        add("M13", "Strikes in a day", "count", "A clock strikes once at 1 o'clock, twice at 2 o'clock and so on" + (", and also strikes once at every half hour" if half else "") + ". How many times does it strike in a day?", num(c),
            [(num(sum(range(1, 13))), "counted 12 hours only"), (num(sum(range(1, 25))), "counted up to 24 strikes"), (num(c - 24 if half else c + 24), "handled the half-hours wrongly"), (num(c + 12), "added 12"), (num(24), "counted one strike per hour")],
            f"Hour strikes: 2 × (1 + … + 12) = 156" + (" plus 24 half-hour strikes = 180." if half else "."), dict(half=half))
    for t, n, N in [(6, 4, 10), (7, 8, 12)]:
        ans = F(t, n - 1) * (N - 1)
        add("M14", "Striking time", "seconds", f"A clock takes {t} seconds to strike {n} at {n} o'clock. How long does it take to strike {N}?", unit(ans, "seconds"),
            [(unit(F(t, n) * N, "seconds"), "divided by strikes, not gaps"), (unit(F(t, n - 1) * N, "seconds"), "counted strikes, not gaps, for " + str(N)), (unit(F(t, n) * (N - 1), "seconds"), "mixed gaps and strikes"),
             (unit(t * N // n + 1, "seconds"), "scaled and rounded up"), (unit(ans + F(t, n - 1), "seconds"), "added an extra gap"), (unit(N - n, "seconds"), "counted only the extra strikes"), (unit(2 * t, "seconds"), "doubled the time"), (unit(t + 1, "seconds"), "added only one extra gap")], f"{n} strikes have {n - 1} gaps: each {num(F(t, n - 1))} s; {N} strikes have {N - 1} gaps → {num(ans)} s.", dict(t=t, n=n, N=N))
    for d, set_, day, at, g in [(16, "12 noon on Monday", 2, 18 * 60, -1), (12, "8 p.m. on Sunday", 2, 6 * 60 + 0, 1)]:
        el = F(day * 1440 + at - (12 * 60 if g < 0 else 20 * 60) + (0 if g < 0 else 0), 1440) if False else None
        if g < 0: el = F(2 * 1440 + 18 * 60, 1440); target = 18 * 60; lab = "6 a.m. on Thursday"; target = 6 * 60; el = F(2 * 1440 + 18 * 60, 1440)
        else: el = F(1440 * 2 + 6 * 60, 1440); target = 2 * 60; lab = "2 a.m. on Wednesday"; el = F(1440 * 2 + 6 * 60, 1440)
        shown = target + g * d * el
        add("M15", "Daily gain or loss", "time", f"A clock is set right at {set_}. It {'loses' if g < 0 else 'gains'} {d} minutes a day. What time will it show at {lab}?", tstr(shown),
            [(tstr(target - g * d * el), "corrected in the wrong direction"), (tstr(target + g * d * (el.__floor__())), "counted whole days only"), (tstr(target + g * d * (el.__ceil__())), "counted an extra day"),
             (tstr(target), "ignored the error"), (tstr(target + g * d), "applied one day's error")], f"Time elapsed = {num(el)} days; error = {num(el)} × {d} = {num(d * el)} min; clock shows {tstr(shown)}.", dict(d=d, g=g, target=target, el=float(el)))
    for k in [3, 5]:
        t = F(720 * k, 11)
        add("M16", "k-th meeting after 12", "min", f"Starting from 12:00, after how many minutes will the two hands of a clock meet for the {['', '', '', 'third', '', 'fifth'][k]} time (not counting 12:00)?", mix(t),
            [(mix(65 * k), "used 65 min as the interval"), (mix(60 * k), "used 60 min as the interval"), (mix(F(720 * (k - 1), 11)), "counted 12:00 as a meeting"), (mix(F(720 * (k + 1), 11)), "counted one meeting too many"),
             (mix(F(720 * k, 12)), "divided by 12 instead of 11")], f"Meetings are 720/11 min apart; {k} × 720/11 = {mix(t)}.", dict(k=k))
    for L, m in [(7, 15), (14, 45)]:
        d = F(2 * 22 * L * m, 7 * 60)
        add("M17", "Tip of the minute hand", "cm", f"The minute hand of a clock is {L} cm long. How far does its tip travel in {m} minutes? (π = 22/7)", unit(d, "cm"),
            [(unit(F(22 * L * m, 7 * 60), "cm"), "used the radius in place of the diameter"), (unit(F(2 * 22 * L * m, 7 * 720), "cm"), "used the hour hand's speed"), (unit(F(22 * L * L * m, 7 * 60), "cm"), "used the area formula"),
             (unit(F(2 * 22 * L, 7), "cm"), "gave a full circle"), (unit(d * 2, "cm"), "doubled the arc"), (unit(2 * L, "cm"), "gave the diameter"), (unit(F(44 * L, 7) * 3 / 4, "cm"), "gave three quarters of a circle")], f"Full circle = 2πr = {num(F(44 * L, 7))} cm per 60 min; in {m} min: {num(d)} cm.", dict(L=L, m=m))
    for slow, fast, hrs, start in [(2, F(24, 5), 170, ("12 noon", "Monday")), (3, 5, 96, ("8 a.m.", "Monday"))]:
        tz = F(slow, slow + fast) * hrs
        base = 12 if start[0] == "12 noon" else 8; tot = base + tz; days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        def lab(hh): dd, h = divmod(int(hh), 24); return f"{h % 12 or 12} {'a.m.' if h < 12 else 'p.m.'} on {days[dd % 7]}"
        add("M18", "When was it correct?", "time", f"A watch that gains uniformly is {slow} minutes slow at {start[0]} on Monday and {mix(fast).replace(' min', '')} minutes fast {hrs} hours later. When did it show the correct time?",
            lab(tot), [(lab(base + hrs // 2), "took the midpoint"), (lab(base + F(fast, slow + fast) * hrs), "used the fast part"), (lab(tot + 24), "one day late"), (lab(tot - 12), "half a day early"), (lab(base + F(slow, fast) * hrs if F(slow, fast) < 1 else base + 30), "used slow : fast")],
            f"It gains {num(slow + fast)} min in {hrs} h; it gains the first {slow} min in {num(tz)} h → {lab(tot)}.", dict(slow=slow, fast=float(fast), hrs=hrs, base=base))
    for mh, mm in [(9, 40), (4, 25)]:
        tot = (11 * 60 + 60 - (mh * 60 + mm)) % 720; h, m = divmod(tot, 60); a = ang(h, m)
        add("M19", "Mirror, then angle", "degrees", f"The image of a clock in a vertical mirror shows {mh}:{mm:02d}. What is the angle between the hands at the actual time?", deg(a),
            [(deg(ang(mh, mm)), "measured the mirror time"), (deg(360 - a), "gave the reflex angle"), (deg(abs(30 * h - 6 * m) if abs(30 * h - 6 * m) <= 180 else 360 - abs(30 * h - 6 * m)), "kept the hour hand fixed"),
             (deg(a + 30 if a + 30 <= 180 else a - 30), "misread the hour by one"), (deg(F(m, 2)), "gave the hour hand's extra turn"), (deg(180 - a), "took the supplement"), (deg(a + 5), "added 5°")], f"Actual time = 11:60 − {mh}:{mm:02d} = {h}:{m:02d}; angle = |30 × {h} − 5.5 × {m}| = {num(a)}°.", dict(mh=mh, mm=mm))
    for a, b in [((10, 20), (15, 45)), ((7, 10), (11, 40))]:
        mins = (b[0] * 60 + b[1]) - (a[0] * 60 + a[1])
        add("M20", "Hour hand over a span", "degrees", f"Through how many degrees does the hour hand turn from {tstr(a[0] * 60 + a[1])} to {tstr(b[0] * 60 + b[1])}?", deg(F(mins, 2)),
            [(deg(30 * (b[0] - a[0])), "counted whole hours only"), (deg(F(mins, 2) + 30), "counted an extra hour"), (deg(mins * 6 % 360), "used the minute hand"), (deg(F(mins, 2) - 15), "dropped 30 minutes"), (deg(mins), "took 1° per minute")],
            f"Span = {mins} min; 0.5° per minute → {num(F(mins, 2))}°.", dict(a=list(a), b=list(b)))
    # ---------------- difficult ----------------
    for set_, rate, shown_el, in [(5 * 60, -16, 89 * 60), (8 * 60, 12, 121 * 60)]:
        true_el = F(shown_el) * 1440 / (1440 + rate); tt = set_ + true_el
        add("D1", "True time over several days", "time", f"A clock is set right at {tstr(set_)}. It {'loses' if rate < 0 else 'gains'} {abs(rate)} minutes in 24 hours. What is the true time when the clock shows {tstr(set_ + shown_el)}, {shown_el // 1440} days and {shown_el % 1440 // 60} hour{'s' if shown_el % 1440 // 60 != 1 else ''} later?",
            tstr(tt), [(tstr(set_ + shown_el), "ignored the error"), (tstr(set_ + shown_el + rate * F(shown_el, 1440)), "corrected in the wrong direction"), (tstr(set_ + shown_el - rate * F(shown_el, 1440)), "scaled by clock days instead of true days"),
                       (tstr(tt + 60), "added an hour"), (tstr(set_ + shown_el - rate * 4), "used 4 days of error")] if False else
            [(tstr(set_ + shown_el), "ignored the error"), (tstr(set_ + shown_el + rate * F(shown_el, 1440)), "corrected in the wrong direction"), (tstr(tt + 60), "added an hour"), (tstr(tt - 60), "subtracted an hour"),
             (tstr(set_ + shown_el - rate * (shown_el // 1440)), "corrected whole days only"), (tstr(tt + abs(rate)), "added one day's error"), (tstr(tt - abs(rate)), "subtracted one day's error")],
            f"In {1440 + rate} clock-min the true time is 1440 min. Clock span {shown_el} min → true span {num(true_el)} min; true time {tstr(tt)}.", dict(set_=set_, rate=rate, shown_el=shown_el))
    for h, a in [(4, 30), (7, 60)]:
        xs = sorted(F(k, 11) for k in range(0, 660) if ang(h, F(k, 11)) == a)
        add("D2", "Gap between two equal angles", "min", f"Between {h} and {h + 1} o'clock the hands of a clock are {a}° apart twice. How many minutes pass between these two moments?", mix(xs[1] - xs[0]),
            [(mix(F(2 * a, 6)), "used the minute hand's speed alone"), (mix(F(a, 6)), "used one angle at 6° per minute"), (mix(xs[0]), "gave the first moment"), (mix(xs[1]), "gave the second moment"),
             (mix(F(4 * a, 11)), "used twice the gap")], f"The two moments are when the minute hand is {a}° behind and {a}° ahead: gap of {2 * a}° at 5.5° per minute = {mix(xs[1] - xs[0])}.", dict(h=h, a=a))
    for g in [1, -2]:
        d = F(720, abs(g)) / 24
        add("D3", "Next correct showing", "days", f"A clock {'gains' if g > 0 else 'loses'} {abs(g)} minute{'s' if abs(g) > 1 else ''} every hour. It is set right at 12 noon. After how many days will it next show the correct time?", unit(d, "days"),
            [(unit(2 * d, "days"), "waited for a full 24-hour error"), (unit(d / 2, "days"), "halved the error needed"), (unit(F(60, abs(g)) / 24 if F(60, abs(g)) % 24 == 0 else 60 // abs(g), "days"), "needed only one hour of error"),
             (unit(F(720, abs(g)), "days"), "gave hours, not days"), (unit(d + 1, "days"), "added a day"), (unit(12 * abs(g), "days"), "multiplied 12 by the hourly error")], f"A 12-hour dial looks correct again after a 720-min error: {720 // abs(g)} hours = {num(d)} days.", dict(g=g))
    for h, m, s in [(4, 20, 30), (2, 30, 24)]:
        hr = 30 * h + F(m, 2) + F(s, 120); mi = 6 * m + F(s, 10); a = abs(hr - mi) % 360; a = min(a, 360 - a)
        add("D4", "Angle with seconds", "degrees", f"What is the angle between the hour hand and the minute hand at {h}:{m:02d}:{s:02d}?", deg(a),
            [(deg(ang(h, m)), "ignored the seconds"), (deg(abs(30 * h + F(m, 2) - mi)), "moved only the minute hand for the seconds"), (deg(abs(hr - 6 * m)), "moved only the hour hand for the seconds"),
             (deg(360 - a), "gave the reflex angle"), (deg(a + F(s, 10)), "added the seconds twice")], f"Hour hand {num(hr)}°, minute hand {num(mi)}°; difference {num(a)}°.", dict(h=h, m=m, s=s))
    for h in [4, 2]:
        x = F(2 * 2 * 30 * h, 11)
        add("D5", "As far ahead as it was behind", "time", f"At {h} o'clock the minute hand is some distance behind the hour hand. When will it first be the same distance ahead of the hour hand?", past(x, h),
            [(past(F(60 * h, 11), h), "stopped when the hands meet"), (past(10 * h, h), "ignored the hour hand's movement"), (past(F(2 * 30 * h, 6) if F(60 * h, 6) < 60 else x - 2, h), "used the minute hand's speed alone"),
             (past(x + F(60, 11), h), "added an extra 60/11"), (past(x - 1, h), "subtracted one minute")], f"It must gain 2 × {30 * h} = {60 * h}° at 5.5° per minute: {60 * h}/5.5 = {mix(x)}.", dict(h=h))

# ---------- independent re-solve: scans the dial in 1/22-minute steps ----------
def _a(m_from_12):
    hand_h = F(m_from_12, 2) % 360; hand_m = (6 * F(m_from_12)) % 360; d = abs(hand_h - hand_m); return min(d, 360 - d)
def _first(h, cond, start=0):
    for k in range(start, 60 * 22):
        if cond(_a(h * 60 + F(k, 22))): return F(k, 22)
def _all(h, cond): return [F(k, 22) for k in range(0, 60 * 22) if cond(_a(h * 60 + F(k, 22)))]
def _mix(x, u="min"):
    w = x.numerator // x.denominator; r = x - w
    return f"{w} {r.numerator}/{r.denominator} {u}" if r and w else (f"{r.numerator}/{r.denominator} {u}" if r else f"{w} {u}")
def _past(x, h): return _mix(x).replace(" min", "") + f" min past {h}"
def _t(m):
    m = int(m) % 1440; return f"{(m // 60) % 12 or 12}:{m % 60:02d} {'a.m.' if m < 720 else 'p.m.'}"
def _run(set_, true_el, per_true):   # simulate a clock that shows per_true minutes for each true minute
    return set_ + true_el * per_true
SOLVE = {
    "E1": lambda p: num(_a(p["h"] % 12 * 60 + p["m"])) + "°",
    "E2": lambda p: num(sum(1 for k in range((720 if p["span"] == "12 hours" else 1440) * 11) if _a(F(k, 11)) == 0)),
    "E3": lambda p: num(sum(F(1, 2) for _ in range(p["mins"]))) + "°",
    "E4": lambda p: num(6 * p["m"]) + "°",
    "E5": lambda p: next(f"{H}:{M:02d}" for H in range(1, 13) for M in range(60) if ((H % 12) * 60 + M + p["h"] * 60 + p["m"]) % 720 == 0),
    "M1": lambda p: num(sum(1 for k in range((p["end"] - p["start"]) * 22 + 1) if _a(F(p["start"] * 22 + k, 22)) == 90)),
    "M2": lambda p: _t(_run(p["set_"], p["hrs"] * 60, F(p["per"] - p["lose"], p["per"]))),
    "M3": lambda p: _past(_first(p["h"], lambda a: a == 0), p["h"]),
    "M4": lambda p: _past(_first(p["h"], lambda a: a == 180), p["h"]),
    "M5": lambda p: _past(_first(p["h"], lambda a: a == 90), p["h"]),
    "M6": lambda p: num(_a(p["h"] * 60 + p["m"])) + "°",
    "M7": lambda p: _t(next(p["set_"] + t for t in range(0, 1440) if _run(0, t, F(60 + p["g"], 60)) == p["shown"] - p["set_"])),
    "M8": lambda p: _mix(F(1440, p["every"]) * F(720, 11) - 1440),
    "M9": lambda p: num(sum(F(11, 2) for _ in range(p["m"]))) + "°",
    "M10": lambda p: num(sum(1 for k in range((p["end"] - p["start"]) * 22) if _a(F(p["start"] * 22 + k, 22)) in (0, 180))),
    "M11": lambda p: _past(_first(p["h"], lambda a: a == p["a"]), p["h"]),
    "M12": lambda p: num(360 - _a(p["h"] * 60 + p["m"])) + "°",
    "M13": lambda p: num(sum(2 * h for h in range(1, 13)) + (24 if p["half"] else 0)),
    "M14": lambda p: unit(F(p["t"], p["n"] - 1) * (p["N"] - 1), "seconds"),
    "M15": lambda p: _t(p["target"] + p["g"] * p["d"] * F(p["el"]).limit_denominator(100)),
    "M16": lambda p: _mix([F(k, 11) for k in range(1, 720 * 11 * 2) if _a(F(k, 11)) == 0][p["k"] - 1]),
    "M17": lambda p: unit(F(p["m"], 60) * 2 * F(22, 7) * p["L"], "cm"),
    "M18": lambda p: (lambda hh: f"{int(hh) % 24 % 12 or 12} {'a.m.' if int(hh) % 24 < 12 else 'p.m.'} on {['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][int(hh) // 24 % 7]}")(
        p["base"] + next(F(t, 10) for t in range(0, p["hrs"] * 10 + 1) if -p["slow"] + (p["slow"] + F(p["fast"]).limit_denominator(100)) * F(t, 10) / p["hrs"] == 0)),
    "M19": lambda p: num(_a(next((H % 12) * 60 + M for H in range(1, 13) for M in range(60) if ((H % 12) * 60 + M + p["mh"] * 60 + p["mm"]) % 720 == 0))) + "°",
    "M20": lambda p: num(F((p["b"][0] - p["a"][0]) * 60 + p["b"][1] - p["a"][1], 2)) + "°",
    "D1": lambda p: _t(next(p["set_"] + t for t in range(0, 20000) if t * F(1440 + p["rate"], 1440) == p["shown_el"])),
    "D2": lambda p: (lambda xs: _mix(xs[1] - xs[0]))(_all(p["h"], lambda a: a == p["a"])),
    "D3": lambda p: unit(F(next(h for h in range(1, 5000) if h * abs(p["g"]) % 720 == 0), 24), "days"),
    "D4": lambda p: num(min(abs((30 * p["h"] + F(p["m"], 2) + F(p["s"], 120)) - (6 * p["m"] + F(p["s"], 10))), 360 - abs((30 * p["h"] + F(p["m"], 2) + F(p["s"], 120)) - (6 * p["m"] + F(p["s"], 10))))) + "°",
    "D5": lambda p: _past(next(F(k, 22) for k in range(1, 60 * 22) if (6 * F(k, 22)) - (30 * p["h"] + F(k, 44)) == 30 * p["h"]), p["h"]),
}
