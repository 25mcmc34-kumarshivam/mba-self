from qengine import *
from datetime import date, timedelta
NAME, SHORT = "Calendar", "calendar"
PATTERN = ("No pattern in this paper: the 2024 Slot 1 QA paper asked no calendar question. The set follows the syllabus: odd days, "
           "leap years, the day of the week for a date, repeating calendars and day counts across months.")
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
def sh(d, k): return DAYS[(DAYS.index(d) + k) % 7]
def wd(dt): return DAYS[dt.weekday()]
def leap(y): return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def ds(dt): return f"{dt.day} {MON[dt.month - 1]} {dt.year}"
def dayopts(ans, offs):
    return [(sh(ans, k), why) for k, why in offs + [(3, "slipped by three days"), (-3, "slipped back three days"), (4, "slipped by four days")]]

def build(add):
    add = with_slips(add)
    for y in [2028, 1900]:
        add("E1", "Is it a leap year?", "text", f"Is {y} a leap year?", "Yes" if leap(y) else "No",
            [("No" if leap(y) else "Yes", "used only the divisible-by-4 rule" if y == 1900 else "misapplied the century rule"), ("Only in February", "confused the year with the month"), ("Cannot be decided", "did not apply the rule"), ("Every fourth year only after 2000", "made up a rule")],
            f"{y} {'is divisible by 4 and not a century year' if y == 2028 else 'is a century year not divisible by 400'} → {'leap' if leap(y) else 'not leap'}.", dict(y=y))
    for y, kind in [(2023, "ordinary"), (2024, "leap")]:
        add("E2", "Odd days in a year", "number", f"How many odd days are there in {'an ordinary year' if kind == 'ordinary' else 'a leap year'}?", num(1 if kind == "ordinary" else 2),
            [(num(2 if kind == "ordinary" else 1), "swapped ordinary and leap"), ("0", "thought 365 is a multiple of 7"), (num(365 % 10 if kind == "ordinary" else 366 % 10), "took the last digit"), ("7", "counted a whole week")],
            f"{365 if kind == 'ordinary' else 366} = 52 weeks + {1 if kind == 'ordinary' else 2} day(s).", dict(kind=kind))
    for d0, k in [("Monday", 10), ("Thursday", 16)]:
        ans = sh(d0, k)
        add("E3", "Days after", "text", f"Today is {d0}. What day of the week will it be {k} days from today?", ans,
            dayopts(ans, [(-1, "counted today"), (1, "added one extra"), (-3, "took k mod 7 wrongly"), (2, "slipped by two days")]),
            f"{k} = {k // 7} week{'s' if k // 7 != 1 else ''} + {k % 7} → {d0} + {k % 7} = {ans}.", dict(d0=d0, k=k))
    for d0, k in [("Wednesday", 9), ("Saturday", 20)]:
        ans = sh(d0, -k)
        add("E4", "Days before", "text", f"Today is {d0}. What day of the week was it {k} days ago?", ans,
            dayopts(ans, [(2 * (k % 7), "counted forward"), (1, "stopped one day short"), (-1, "went one day too far"), (3, "slipped by three days")]),
            f"{k} mod 7 = {k % 7}; {d0} − {k % 7} = {ans}.", dict(d0=d0, k=k))
    for m, y in [(2, 2024), (2, 2023)]:
        n = 29 if leap(y) else 28
        add("E5", "Days in February", "number", f"How many days are there in February {y}?", num(n),
            [(num(57 - n), "used the other kind of year"), ("30", "used a 30-day month"), ("31", "used a 31-day month"), (num(n - 2), "slipped by 2")],
            f"{y} is {'a leap' if leap(y) else 'not a leap'} year → {n} days.", dict(y=y))
    # ---------------- medium ----------------
    for d1, d2 in [(date(2025, 3, 5), date(2025, 3, 26)), (date(2026, 7, 4), date(2026, 8, 1))]:
        k = (d2 - d1).days; ans = sh(wd(d1), k)
        add("M1", "Same month or next month", "text", f"{ds(d1)} is a {wd(d1)}. What day of the week is {ds(d2)}?", ans,
            dayopts(ans, [(-1, "counted the start date"), (1, "added one extra"), (-2, "used 30 days for every month"), (3, "slipped by three days")]),
            f"{k} days later; {k} mod 7 = {k % 7} → {ans}.", dict(d1=str(d1), d2=str(d2)))
    for y, d0 in [(2026, "Thursday"), (2027, "Friday")]:
        ans = sh(d0, 1)
        add("M2", "Same date next ordinary year", "text", f"1 January {y} is a {d0}. What day of the week is 1 January {y + 1}?", ans,
            dayopts(ans, [(-1, "assumed no shift"), (1, "used a leap-year shift"), (-2, "went backwards"), (3, "slipped by two days")]),
            f"{y} has 365 days = 1 odd day → {d0} + 1 = {ans}.", dict(y=y, d0=d0))
    for y, d0 in [(2024, "Monday"), (2028, "Saturday")]:
        ans = sh(d0, 2)
        add("M3", "Across a leap year", "text", f"1 January {y} was a {d0}. What day of the week was 1 January {y + 1}?", ans,
            dayopts(ans, [(-1, "used only 1 odd day"), (-2, "assumed no shift"), (1, "added three odd days"), (-3, "went backwards")]),
            f"{y} is a leap year: 366 days = 2 odd days → {d0} + 2 = {ans}.", dict(y=y, d0=d0))
    for c in [100, 400]:
        v = 5 if c == 100 else 0
        add("M4", "Odd days in centuries", "number", f"How many odd days are there in {c} years?", num(v),
            [(num(c % 7), "took the years mod 7"), (num(c // 4 % 7), "counted only the leap years"), (num(1 if c == 100 else 6), "slipped"), (num(3 if c == 100 else 5), "used the 300- or 100-year value")],
            f"{'76 ordinary + 24 leap = 76 + 48 = 124 = 17 weeks + 5' if c == 100 else '4 × 5 + 1 = 21 = 3 weeks + 0'} → {v}.", dict(c=c))
    for dt in [date(2000, 8, 15), date(2010, 1, 26)]:
        ans = wd(dt)
        add("M5", "Day of the week for a date", "text", f"What day of the week was {ds(dt)}?", ans,
            dayopts(ans, [(1, "forgot the year itself is incomplete"), (-1, "counted an extra leap year"), (2, "treated 2000 as non-leap"), (-2, "slipped by two days")]),
            f"Count odd days from 1 January 0001 (or use a known date): {ds(dt)} falls on a {ans}.", dict(dt=str(dt)))
    for y in [2026, 2019]:
        nxt = next(z for z in range(y + 1, y + 40) if leap(z) == leap(y) and (date(z, 1, 1) - date(y, 1, 1)).days % 7 == 0)
        add("M6", "Repeat of a calendar", "number", f"The calendar of {y} will be used again in which year?", num(nxt),
            [(num(y + 7), "assumed a 7-year cycle"), (num(y + 28), "used the 28-year cycle"), (num(y + 4), "assumed a 4-year cycle"), (num(nxt + 1), "slipped by one year")],
            f"Add odd days year by year until the total is a multiple of 7 and the leap status matches → {nxt}.", dict(y=y))
    for y in [2024, 2025]:
        # number of Mondays in a year? count 53-day weekdays
        start = date(y, 1, 1); n = 366 if leap(y) else 365
        doms = sorted({wd(start + timedelta(i)) for i in range(n) if sum(1 for j in range(n) if wd(start + timedelta(j)) == wd(start + timedelta(i))) == 53}, key=DAYS.index)
        ans = " and ".join(doms) if len(doms) > 1 else doms[0]
        add("M7", "Weekdays appearing 53 times", "text", f"1 January {y} is a {wd(start)}. Which day(s) of the week occur 53 times in {y}?", ans,
            [(wd(start), "forgot the leap day") if len(doms) > 1 else (f"{wd(start)} and {sh(wd(start), 1)}", "treated the year as leap"), (sh(wd(start), -1), "went back a day"), (sh(wd(start), 2), "slipped"), ("None", "assumed 52 weeks exactly"), (f"{sh(wd(start), 3)} and {sh(wd(start), 4)}", "guessed mid-week days")],
            f"{n} days = 52 weeks + {n - 364}; the extra day(s) start on {wd(start)} → {ans}.", dict(y=y))
    for d1, d2 in [(date(2026, 1, 1), date(2026, 3, 1)), (date(2025, 1, 1), date(2025, 4, 1))]:
        k = (d2 - d1).days
        add("M8", "Days between two dates", "number", f"How many days are there from {ds(d1)} up to, but not including, {ds(d2)}?", num(k),
            [(num(k + 1), "included both ends"), (num(30 * (d2.month - d1.month)), "used 30 days a month"), (num(k - 1), "excluded both ends"), (num(31 * (d2.month - d1.month)), "used 31 days a month")],
            f"Add the month lengths: {k} days.", dict(d1=str(d1), d2=str(d2)))
    for dt, d0 in [(date(2026, 8, 15), "Saturday"), (date(2025, 10, 2), "Thursday")]:
        prev = date(dt.year - 1, dt.month, dt.day); ans = wd(prev)
        add("M9", "Same date, previous year", "text", f"{ds(dt)} is a {wd(dt)}. On what day of the week did {ds(prev)} fall?", ans,
            dayopts(ans, [(2, "moved forward"), (1, "assumed no shift"), (-1, "used a leap-year shift"), (3, "slipped by two days")]),
            f"The year between has {(dt - prev).days} days = {(dt - prev).days % 7} odd day → back one: {ans}.", dict(dt=str(dt)))
    for y, d0 in [(2026, "Thursday"), (2025, "Wednesday")]:
        # first day of March given Jan 1
        dt = date(y, 3, 1); k = (dt - date(y, 1, 1)).days; ans = sh(d0, k)
        add("M10", "First day of a later month", "text", f"1 January {y} is a {d0}. What day of the week is 1 March {y}?", ans,
            dayopts(ans, [(1, "took February as 29 days"), (-1, "counted 1 January twice"), (2, "used 30 days for January"), (-2, "slipped by two days")]),
            f"January 31 + February 28 = 59 days; 59 mod 7 = 3 → {ans}.", dict(y=y, d0=d0))
    for y in [2026, 2027]:
        d = date(y, 1, 1)
        n = sum(1 for i in range(31) if wd(d + timedelta(i)) == "Sunday")
        add("M11", "Sundays in a month", "number", f"1 January {y} is a {wd(d)}. How many Sundays are there in January {y}?", num(n),
            [(num(9 - n), "used the other count"), ("4" if n == 5 else "6", "assumed a fixed count"), ("31", "counted days"), (num(n * 7), "counted days in those weeks")],
            f"31 days = 4 weeks + 3 days ({wd(d)}, {sh(wd(d), 1)}, {sh(wd(d), 2)}) → {n} Sundays.", dict(y=y))
    for start, end in [(1901, 2000), (2001, 2100)]:
        n = sum(1 for y in range(start, end + 1) if leap(y))
        add("M12", "Leap years in a century", "number", f"How many leap years are there from {start} to {end}, both included?", num(n),
            [(num(25), "counted every fourth year without the century rule") if n == 24 else (num(24), "dropped 2000"), (num(100 // 4 - 1), "subtracted one extra") if n == 25 else (num(23), "subtracted two"), (num(26), "counted both ends twice"), (num(n * 4), "counted the years")],
            f"Multiples of 4 from {start} to {end} = 25; {end} is {'a leap century' if leap(end) else 'not leap'} → {n}.", dict(start=start, end=end))
    for d0, k, unit_ in [("Tuesday", 3, "weeks"), ("Friday", 2, "months")]:
        pass
    for d0, k in [("Tuesday", 61), ("Sunday", 100)]:
        ans = sh(d0, k)
        add("M13", "Large day counts", "text", f"If today is {d0}, what day of the week will it be after {k} days?", ans,
            dayopts(ans, [(-1, "counted today"), (1, "added one more"), (-(k % 7), "ignored the remainder"), (2, "slipped by two")]),
            f"{k} = 7 × {k // 7} + {k % 7} → {d0} + {k % 7} = {ans}.", dict(d0=d0, k=k))
    for m1, m2 in [((2026, 1), (2026, 10)), ((2027, 2), (2027, 3))]:
        a, b = date(m1[0], m1[1], 1), date(m2[0], m2[1], 1)
        add("M14", "Months that start on the same day", "text", f"In {m1[0]}, does {MON[m1[1] - 1]} begin on the same day of the week as {MON[m2[1] - 1]}?", "Yes" if wd(a) == wd(b) else "No",
            [("No" if wd(a) == wd(b) else "Yes", "added the month lengths wrongly"), ("Only in a leap year", "mixed in the leap rule"), ("Cannot be decided", "thought the year was needed"), ("Only if the year starts on Monday", "made up a rule")],
            f"Days between = {(b - a).days} = {(b - a).days % 7} mod 7 → {'same' if wd(a) == wd(b) else 'different'} day.", dict(a=str(a), b=str(b)))
    for dt in [date(2026, 12, 25), date(2027, 1, 26)]:
        prev = date(dt.year, 1, 1)
        add("M15", "Day-of-year number", "number", f"In {dt.year}, what is the day number of {dt.day} {MON[dt.month - 1]} counting 1 January as day 1?", num((dt - prev).days + 1),
            [(num((dt - prev).days), "started from day 0"), (num(30 * (dt.month - 1) + dt.day), "used 30-day months"), (num((dt - prev).days + 2), "counted a leap day"), (num(31 * (dt.month - 1) + dt.day), "used 31-day months")],
            f"Add the month lengths before {MON[dt.month - 1]} and {dt.day} → {(dt - prev).days + 1}.", dict(dt=str(dt)))
    for y, d0 in [(2026, "Thursday"), (2025, "Wednesday")]:
        last = date(y, 12, 31); ans = wd(last)
        add("M16", "Last day of an ordinary year", "text", f"1 January {y} is a {d0}. What day of the week is 31 December {y}?", ans,
            dayopts(ans, [(1, "added one odd day"), (-1, "went back a day"), (2, "used a leap year"), (3, "slipped by three days")]),
            f"364 days after 1 January = exactly 52 weeks → the same day, {ans}.", dict(y=y, d0=d0))
    for dt, k in [(date(2026, 1, 31), 30), (date(2025, 12, 20), 45)]:
        tgt = dt + timedelta(k)
        add("M17", "Date after a number of days", "text", f"What is the date {k} days after {ds(dt)}?", ds(tgt),
            [(ds(tgt - timedelta(1)), "counted the start date"), (ds(tgt + timedelta(1)), "added one extra"), (ds(tgt + timedelta(2)), "used 30 days for February") if dt.month == 1 else (ds(tgt - timedelta(2)), "used 30 days for every month"), (ds(tgt + timedelta(3)), "used a 31-day February") if dt.month == 1 else (ds(tgt + timedelta(2)), "slipped by two days")],
            f"Count forward month by month: {ds(tgt)}.", dict(dt=str(dt), k=k))
    for y in [2026, 2027]:
        d = date(y, 2, 1); n = 28
        add("M18", "Weekdays in an ordinary February", "number", f"February {y} starts on a {wd(d)}. How many {wd(d)}s are there in that February?", "4",
            [("5", "counted the first day twice"), ("3", "slipped"), ("28", "counted days"), ("6", "used 6 weeks")],
            "28 days = exactly 4 weeks, so every weekday occurs 4 times.", dict(y=y))
    for dt in [date(1947, 8, 15), date(1950, 1, 26)]:
        ans = wd(dt)
        add("M19", "Historic date", "text", f"On what day of the week did {ds(dt)} fall?", ans,
            dayopts(ans, [(1, "counted the current year in full"), (-1, "missed a leap year"), (2, "counted an extra leap year"), (-2, "used 1900 as leap")]),
            f"Odd days: 1600 → 0, 300 → 1, then years and months to the date → {ans}.", dict(dt=str(dt)))
    for y, d0 in [(2026, "Thursday"), (2024, "Monday")]:
        dt = date(y, 12, 25); ans = wd(dt)
        add("M20", "From 1 January to a later date", "text", f"1 January {y} is a {d0}. What day of the week is 25 December {y}?", ans,
            dayopts(ans, [(-1, "counted 1 January"), (1, "added one extra"), (1 if not leap(y) else -1, "used the other kind of year"), (-2, "slipped by two days")]),
            f"{(dt - date(y, 1, 1)).days} days later; mod 7 = {(dt - date(y, 1, 1)).days % 7} → {ans}.", dict(y=y, d0=d0))
    # ---------------- difficult ----------------
    for y in [2100, 2200]:
        nxt = next(z for z in range(y + 1, y + 50) if leap(z) == leap(y) and (date(z, 1, 1) - date(y, 1, 1)).days % 7 == 0)
        add("D1", "Calendar repeat across a century year (trap)", "number", f"Which is the next year with exactly the same calendar as {y}?", num(nxt),
            [(num(y + 28), "used the 28-year cycle"), (num(y + 11), "used the usual ordinary-year gap"), (num(y + 6), "assumed a 6-year gap"), (num(nxt + 1), "slipped by one")],
            f"{y} is not a leap year (century rule). Adding odd days year by year gives a multiple of 7 first in {nxt}.", dict(y=y))
    for dt1, dt2 in [(date(2024, 2, 10), date(2024, 3, 10)), (date(2028, 2, 5), date(2028, 3, 5))]:
        ans = wd(dt2)
        add("D2", "Through a leap February", "text", f"{ds(dt1)} is a {wd(dt1)}. What day of the week is {ds(dt2)}?", ans,
            dayopts(ans, [(-1, "used 28 days for February"), (1, "used 30 days for February"), (2, "used 31 days"), (-2, "counted back")]),
            f"{dt1.year} is leap: {(dt2 - dt1).days} days = {(dt2 - dt1).days % 7} odd day → {ans}.", dict(d1=str(dt1), d2=str(dt2)))
    for y in [2024, 2026]:
        n = sum(1 for m in range(1, 13) if date(y, m, 13).weekday() == 4)
        add("D3", "Count Friday the 13ths", "number", f"How many months in {y} have the 13th falling on a Friday?", num(n),
            [(num(n + 1), "counted an extra month"), ("12", "assumed every month"), ("0", "assumed none"), (num(n + 2), "slipped by 2")],
            f"Check the 13th of each month in {y}: {n} fall on a Friday.", dict(y=y))
    for y, d0 in [(2026, "Thursday"), (2027, "Friday")]:
        # date of the second Saturday of March
        d = date(y, 3, 1); sats = [d + timedelta(i) for i in range(31) if wd(d + timedelta(i)) == "Saturday"]; ans = sats[1].day
        add("D4", "Second weekday of a month", "number", f"1 January {y} is a {d0}. On what date in March {y} is the second Saturday?", num(ans),
            [(num(ans - 7), "gave the first Saturday"), (num(ans + 7), "gave the third Saturday"), (num(ans - 1), "slipped by one day"), (num(ans + 1), "took February as 29 days")],
            f"1 March {y} is a {wd(d)}; first Saturday {sats[0].day}, second {ans}.", dict(y=y))
    for y in [2030, 2041]:
        d0 = wd(date(y, 3, 1))
        add("D5", "Same day after 7 years? (trap)", "text", f"1 March {y} is a {d0}. Is 1 March {y + 7} also a {d0}?", "No",
            [("Yes", "assumed 7 years = whole weeks"), ("Only if no leap year falls between", "misread the effect of leap years"), ("Yes, because 7 is the week length", "confused years with days"), ("Cannot be decided", "did not count odd days")],
            f"7 × 365 days is exactly 365 weeks, but the 2 leap days in between add 2 odd days → 1 March {y + 7} is a {wd(date(y + 7, 3, 1))}.", dict(y=y))

def _d(s): return date.fromisoformat(s)
def _nxt(y): return next(z for z in range(y + 1, y + 60) if (date(z, 1, 1).weekday() == date(y, 1, 1).weekday()) and ((date(z, 3, 1) - date(z, 2, 1)).days == (date(y, 3, 1) - date(y, 2, 1)).days))
SOLVE = {
    "E1": lambda p: "Yes" if (date(p["y"], 3, 1) - date(p["y"], 2, 1)).days == 29 else "No",
    "E2": lambda p: (date(2025 if p["kind"] == "ordinary" else 2025, 1, 1) - date(2024 if p["kind"] == "ordinary" else 2024, 1, 1)).days % 7 if p["kind"] == "leap" else (date(2026, 1, 1) - date(2025, 1, 1)).days % 7,
    "E3": lambda p: DAYS[(DAYS.index(p["d0"]) + p["k"]) % 7],
    "E4": lambda p: DAYS[(DAYS.index(p["d0"]) - p["k"]) % 7],
    "E5": lambda p: (date(p["y"], 3, 1) - date(p["y"], 2, 1)).days,
    "M1": lambda p: wd(_d(p["d2"])),
    "M2": lambda p: DAYS[(DAYS.index(p["d0"]) + (date(p["y"] + 1, 1, 1) - date(p["y"], 1, 1)).days) % 7],
    "M3": lambda p: DAYS[(DAYS.index(p["d0"]) + (date(p["y"] + 1, 1, 1) - date(p["y"], 1, 1)).days) % 7],
    "M4": lambda p: (date(1601 + p["c"], 1, 1) - date(1601, 1, 1)).days % 7,
    "M5": lambda p: wd(_d(p["dt"])),
    "M6": lambda p: _nxt(p["y"]),
    "M7": lambda p: " and ".join(d for d in DAYS if sum(1 for i in range((date(p["y"] + 1, 1, 1) - date(p["y"], 1, 1)).days) if wd(date(p["y"], 1, 1) + timedelta(i)) == d) == 53),
    "M8": lambda p: (_d(p["d2"]) - _d(p["d1"])).days,
    "M9": lambda p: wd(_d(p["dt"]).replace(year=_d(p["dt"]).year - 1)),
    "M10": lambda p: wd(date(p["y"], 3, 1)),
    "M11": lambda p: sum(1 for i in range(1, 32) if date(p["y"], 1, i).weekday() == 6),
    "M12": lambda p: sum(1 for y in range(p["start"], p["end"] + 1) if (date(y, 3, 1) - date(y, 2, 1)).days == 29),
    "M13": lambda p: DAYS[(DAYS.index(p["d0"]) + p["k"]) % 7],
    "M14": lambda p: "Yes" if _d(p["a"]).weekday() == _d(p["b"]).weekday() else "No",
    "M15": lambda p: _d(p["dt"]).timetuple().tm_yday,
    "M16": lambda p: wd(date(p["y"], 12, 31)),
    "M17": lambda p: (lambda t: f"{t.day} {MON[t.month - 1]} {t.year}")(_d(p["dt"]) + timedelta(p["k"])),
    "M18": lambda p: sum(1 for i in range(1, 29) if date(p["y"], 2, i).weekday() == date(p["y"], 2, 1).weekday()),
    "M19": lambda p: wd(_d(p["dt"])),
    "M20": lambda p: wd(date(p["y"], 12, 25)),
    "D1": lambda p: _nxt(p["y"]),
    "D2": lambda p: wd(_d(p["d2"])),
    "D3": lambda p: sum(1 for m in range(1, 13) if date(p["y"], m, 13).strftime("%A") == "Friday"),
    "D4": lambda p: [d for d in range(1, 32) if date(p["y"], 3, d).strftime("%A") == "Saturday"][1],
    "D5": lambda p: "Yes" if (date(p["y"] + 7, 3, 1) - date(p["y"], 3, 1)).days % 7 == 0 else "No",
}
