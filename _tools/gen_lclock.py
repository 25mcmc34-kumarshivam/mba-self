"""Clock & Calendar: 30 question forms, two of each. Solver uses Python's calendar and a minute-by-minute (or finer) clock."""
import re, calendar
from datetime import date, timedelta as TD
from fractions import Fraction as Fr
from lrkit import Kit, clean, ordn
NAME = "Clock & Calendar"; SHORT = "lclock"; KIT = K = Kit(22)
EASY_TEXT = "Remove whole weeks, or use 30° and 6°."
PATTERN = ("2024 Slot 1 LR: one question: the weekday of one date is given, the weekday of a date in the next month is asked. "
           "Years, leap years, the same calendar, angles, mirror time and wrong clocks follow the syllabus. The longer QA sets on Clock and Calendar are Topics 25 and 26 of the QA folder.")
SOLVER = "The solver gets only the text read back from the final PDF; it finds weekdays with the Python calendar, counts days one by one, and runs the hands of the clock through the time in small steps"
WD = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]; MN = list(calendar.month_name); RW = "("+"|".join(WD)+")"; RM = "("+"|".join(MN[1:])+")"; RD = r"(\d+) "+RM+r",? (\d{4})"
wd = lambda d: WD[d.weekday()]; D = lambda a, b, c: date(int(c), MN.index(b), int(a)); fd = lambda d: f"{d.day} {MN[d.month]} {d.year}"
hm = lambda m: f"{int(m)//60 % 12 or 12}:{int(m) % 60:02d}"; T = lambda s: (lambda a, b: int(a) % 12*60+int(b))(*s.split(":"))
def ang(m): a = abs(Fr(m)*Fr(11, 2)) % 360; return min(a, 360-a)
def dg(x): x = Fr(x); return f"{int(x)}" if x.denominator == 1 else f"{float(x):g}"
def mn(x): x = Fr(x); a, b = divmod(x.numerator, x.denominator); return f"{a}" if not b else f"{a} {b}/{x.denominator}"
cw = lambda w, n: WD[(WD.index(w)+n) % 7]
def days(right, n, extra=()):
    """wrong weekdays for a shift of n days: named"""
    return list(extra)+[(cw(right, 1), "counts one day too many"), (cw(right, -1), "counts one day too few"), (cw(right, 2), "goes wrong by 2 days in the remainder"), (cw(right, -2), "goes wrong by 2 days the other way"), (cw(right, 3), "goes wrong by 3 days")]
nm = lambda v, *p: [(str(x), y) for x, y in p if x is not None and x != v]
A = K.add; rule = K.rule
# ---------------- easy
for a, n in (("Tuesday", 45), ("Saturday", 100)):
    r = cw(a, n); A("E", "weekday after some days", f"Today is {a}. What day of the week will it be after {n} days?", r, days(r, n, [(cw(a, -n), "counts backwards")]), f"{n} = 7 × {n//7} + {n % 7}. Only the remainder {n % 7} counts: {a} + {n % 7} days = {r}.", "weekdays")
@rule(r"Today is "+RW+r"\. What day of the week will it be after (\d+) days")
def _(m, o, d, x): return wd(next(date(2023, 1, i) for i in range(1, 8) if wd(date(2023, 1, i)) == m[1])+TD(int(m[2])))
for a, n in (("Monday", 61), ("Thursday", 86)):
    r = cw(a, -n); A("E", "weekday before some days", f"If today is {a}, which day was it {n} days ago?", r, days(r, n, [(cw(a, n), "counts forwards")]), f"{n} = 7 × {n//7} + {n % 7}. Go back {n % 7} days from {a}: {r}.", "weekdays")
@rule(r"If today is "+RW+r", which day was it (\d+) days ago")
def _(m, o, d, x): return wd(next(date(2023, 1, i) for i in range(1, 8) if wd(date(2023, 1, i)) == m[1])-TD(int(m[2])))
for h in (4, 7):
    r = 30*h if h <= 6 else 360-30*h; A("E", "angle at a full hour", f"What is the smaller angle between the hands of a clock at exactly {h} o'clock?", f"{r}°", nm(f"{r}°", (f"{r+30}°", "counts one hour mark too many"), (f"{r-30}°", "counts one hour mark too few"), (f"{360-r}°", "gives the larger angle"), (f"{5*h}°", "takes 5° for every hour mark"), (f"{r+15}°", "adds half an hour mark")), f"At {h} o'clock the hands are {min(h, 12-h)} hour marks apart: {min(h, 12-h)} × 30° = {r}°.", "angles")
@rule(r"smaller angle between the hands of a clock at exactly (\d+) o'clock")
def _(m, o, d, x): return dg(ang(int(m[1])*60))+"°"
for ys, k in (([2000, 1900, 2022, 2100, 2018], 0), ([1996, 1800, 1990, 2026, 2300], 0)):
    r = ys[k]; A("E", "finding the leap year", f"Which of these years {'is' if r > 1999 else 'was'} a leap year?", str(r), [(str(y), f"{y} is divisible by 100 but not by 400" if y % 100 == 0 else f"{y} leaves a remainder when it is divided by 4") for y in ys[1:]], f"A leap year is divisible by 4; a year that ends in 00 must be divisible by 400. Only {r} passes.", "years")
@rule(r"Which of these years (?:is|was) a leap year")
def _(m, o, d, x): return [v for v in o.values() if calendar.isleap(int(v))]
for n in (35, 55):
    r = 6*n; A("E", "turn of the minute hand", f"Through how many degrees does the minute hand of a clock turn in {n} minutes?", f"{r}°", nm(f"{r}°", (f"{r+30}°", "counts 5 minutes too many"), (f"{r-30}°", "counts 5 minutes too few"), (f"{dg(Fr(n, 2))}°", "gives the turn of the hour hand"), (f"{360-r}°", "gives the rest of the circle"), (f"{5*n}°", "takes 5° for a minute")), f"The minute hand turns 360° ÷ 60 = 6° in a minute: {n} × 6° = {r}°.", "angles")
@rule(r"does the minute hand of a clock turn in (\d+) minutes")
def _(m, o, d, x): return str(sum(6 for _ in range(int(m[1]))))+"°"
# ---------------- medium: calendar
for a, b in ((date(2019, 8, 17), date(2019, 10, 2)), (date(2022, 11, 9), date(2023, 1, 26))):
    r = wd(b); n = (b-a).days; A("M", "weekday in a later month", f"{fd(a)} was a {wd(a)}. On which day of the week did {fd(b)} fall?", r, days(r, n), f"From {fd(a)} to {fd(b)} there are {n} days = 7 × {n//7} + {n % 7}. {wd(a)} + {n % 7} = {r}.", "weekdays")
@rule(RD+r" was a "+RW+r"\. On which day of the week did "+RD+" fall")
def _(m, o, d, x): assert wd(D(*m.groups()[:3])) == m[4]; return wd(D(*m.groups()[4:]))
for a, y, w in ((date(2021, 6, 14), 2026, "birthday"), (date(2015, 10, 5), 2024, "wedding day")):
    b = a.replace(year=y); n = (b-a).days; lp = sum(1 for k in range(a.year, y+1) if calendar.isleap(k) and a < date(k, 2, 29) <= b); r = wd(b); o1 = cw(wd(a), y-a.year)
    A("M", "same date some years later", f"A {w} was celebrated on {wd(a)}, {fd(a)}. On what day of the week does the same date come in {y}?", r, days(r, n, [(o1, "forgets the 29 February in the leap years")]), f"{y-a.year} years bring {y-a.year} odd days, and {lp} more for 29 February: {y-a.year+lp} odd days, remainder {(y-a.year+lp) % 7}. {wd(a)} + {(y-a.year+lp) % 7} = {r}.", "weekdays")
@rule(r"celebrated on "+RW+", "+RD+r"\. On what day of the week does the same date come in (\d{4})")
def _(m, o, d, x): a = D(*m.groups()[1:4]); assert wd(a) == m[1]; return wd(a.replace(year=int(m[5])))
def samecal(y): return next(k for k in range(y+1, y+50) if calendar.isleap(k) == calendar.isleap(y) and date(k, 1, 1).weekday() == date(y, 1, 1).weekday())
for y in (2019, 2022):
    r = samecal(y); odd = " ".join([]); A("M", "year with the same calendar", f"The wall calendar of the year {y} can be used again, without any change, for the first time in which year?", str(r), nm(str(r), (y+7, "adds 7 years and forgets the leap years"), (y+6, "adds 6 years; that works only for the year after a leap year"), (y+28, "adds the full cycle of 28 years; the same calendar comes earlier"), (r+1, "counts one year too many"), (r-1, "counts one year too few"), (y+12, "adds 12 years")), f"Add the odd days year by year (1 for an ordinary year, 2 for a leap year) until the sum is a multiple of 7 and the new year is of the same kind: {r}. Both years start on {wd(date(y, 1, 1))} and have 365 days.", "years")
@rule(r"wall calendar of the year (\d{4}) can be used again, without any change, for the first time in which year")
def _(m, o, d, x): y = int(m[1]); return str(next(k for k in range(y+1, y+60) if all(calendar.monthcalendar(k, i) == calendar.monthcalendar(y, i) for i in range(1, 13))))
for y, mo in ((2023, 10), (2026, 5)):
    f = date(y, mo, 1); L = calendar.monthrange(y, mo)[1]; five = [cw(wd(f), i) for i in range(L-28)]; r = ", ".join(five); sh = lambda k: ", ".join(cw(x, k) for x in five)
    A("M", "weekdays that come five times", f"{MN[mo]} {y} begins on a {wd(f)}. Which days of the week come five times in this month?", r, [(sh(1), "starts with the second day of the month"), (sh(-1), "starts one day before the first"), (sh(3), "starts after the first three days"), (sh(2), "starts with the third day of the month")], f"{MN[mo]} has {L} days = 4 weeks + {L-28} days. The first {L-28} weekdays of the month come five times: {r}.", "weekdays")
@rule(RM+r" (\d{4}) begins on a "+RW+r"\. Which days of the week come five times")
def _(m, o, d, x):
    y, mo = int(m[2]), MN.index(m[1]); L = calendar.monthrange(y, mo)[1]; c = [wd(date(y, mo, i)) for i in range(1, L+1)]; return ", ".join(w for w in dict.fromkeys(c) if c.count(w) == 5)
for w0, w1, k in (("Wednesday", "Friday", 3), ("Saturday", "Tuesday", 4)):
    r = (WD.index(w1)-WD.index(w0)) % 7+1+7*(k-1); A("M", "date of a given weekday", f"The first day of a month is a {w0}. On which date does the {ordn(k)} {w1} of that month fall?", ordn(r), [(ordn(r+7) if r+7 < 32 else ordn(r+2), "counts one week too many" if r+7 < 32 else "counts two days too many"), (ordn(r-7), "counts one week too few"), (ordn(r-1), "forgets that the month starts with 1, not 0"), (ordn(r+1), "counts one day too many")], f"The first {w1} is {(WD.index(w1)-WD.index(w0)) % 7} days after the 1st: the {ordn(r-7*(k-1))}. Add {k-1} weeks: {r-7*(k-1)} + {7*(k-1)} = {r}.", "dates")
@rule(r"The first day of a month is a "+RW+r"\. On which date does the (\d)\w\w "+RW+" of that month fall")
def _(m, o, d, x): return ordn([i for i in range(1, 32) if cw(m[1], i-1) == m[3]][int(m[2])-1])
for a, b in ((date(2024, 1, 18), date(2024, 4, 5)), (date(2023, 9, 12), date(2023, 12, 25))):
    r = (b-a).days+1; A("M", "number of days, both dates counted", f"An exhibition was open every day from {fd(a)} to {fd(b)}, the first and the last day included. For how many days was it open?", str(r), nm(str(r), (r-1, "leaves out the first day"), (r+1, "counts one day twice"), (r-2, "leaves out the first and the last day"), (r+2, "takes a month with one day too many, twice"), (r-10, "slip of 10 in adding")), "Days left in "+MN[a.month]+f" with the first day: {calendar.monthrange(a.year, a.month)[1]-a.day+1}; "+"; ".join(f"{MN[i]}: {calendar.monthrange(a.year, i)[1]}" for i in range(a.month+1, b.month))+f"; {MN[b.month]}: {b.day}. Sum {r}.")
@rule(r"open every day from "+RD+" to "+RD+", the first and the last day included")
def _(m, o, d, x):
    a, b, n = D(*m.groups()[:3]), D(*m.groups()[3:]), 0
    while a <= b: n += 1; a += TD(1)
    return str(n)
for t, f1, k1, f2 in (("Thursday", "day after tomorrow", 2, "three days before yesterday"), ("Sunday", "day before yesterday", -2, "four days after tomorrow")):
    k2 = {"three days before yesterday": -4, "four days after tomorrow": 5}[f2]; r = cw(t, k2-k1); A("M", "yesterday and tomorrow", f"The {f1} {'will be' if k1 > 0 else 'was'} a {t}. Which day {'was' if k2 < 0 else 'will be'} {f2}?", r, [(cw(t, k2), f"takes {t} as today"), (cw(t, k2+k1), "moves the wrong way to find today"), (cw(r, 1), "counts one day too many"), (cw(r, -1), "counts one day too few"), (cw(r, 2), "goes wrong by 2 days"), (cw(r, 3), "goes wrong by 3 days")], f"Today is {cw(t, -k1)} ({t} {'−' if k1 > 0 else '+'} 2). {f2[0].upper()+f2[1:]} is {abs(k2)} days {'before' if k2 < 0 else 'after'} today: {r}.", "weekdays")
@rule(r"The day (after tomorrow|before yesterday) (?:will be|was) a "+RW+r"\. Which day (?:was|will be) (three|four) days (before yesterday|after tomorrow)")
def _(m, o, d, x):
    t = next(w for w in WD if cw(w, 2 if "after" in m[1] else -2) == m[2]); n = {"three": 3, "four": 4}[m[3]]; return cw(t, n+1 if "after" in m[4] else -n-1)
for a, b in (((2, 2023, "Wednesday"), (3, 2023)), ((2, 2024, "Thursday"), (5, 2024))):
    f = date(a[1], a[0], 1); assert wd(f) == a[2]; g = date(b[1], b[0], 1); n = (g-f).days; r = wd(g); lp = calendar.isleap(a[1])
    A("M", "first days of two months", f"1 {MN[a[0]]} {a[1]} was a {a[2]}. With which day of the week did {MN[b[0]]} {b[1]} start?", r, days(r, n, [(cw(r, -1 if lp else 1), "gives February the wrong number of days")]), f"{a[1]} is {'a leap year' if lp else 'an ordinary year'}, so February has {29 if lp else 28} days. Days between: {n} = 7 × {n//7} + {n % 7}. {a[2]} + {n % 7} = {r}.", "weekdays")
@rule(r"1 "+RM+r" (\d{4}) was a "+RW+r"\. With which day of the week did "+RM+r" (\d{4}) start")
def _(m, o, d, x): assert wd(D(1, m[1], m[2])) == m[3]; return wd(D(1, m[4], m[5]))
for y in (2023, 2028):
    a, b = date(y, 1, 1), date(y, 12, 31); r = wd(b); lp = calendar.isleap(y); A("M", "first and last day of a year", f"New Year's Day of {y} is a {wd(a)}. Which day of the week is the last day of {y}?", r, days(r, 364, [(cw(wd(a), 0 if lp else 1), "treats the year as "+("an ordinary year" if lp else "a leap year"))]), f"{y} has {366 if lp else 365} days, so the last day is {365 if lp else 364} days after the first: 52 weeks{' and 1 day' if lp else ''}. The last day is {'one weekday later' if lp else 'the same weekday'}: {r}.", "weekdays")
@rule(r"New Year's Day of (\d{4}) is a "+RW+r"\. Which day of the week is the last day")
def _(m, o, d, x): assert wd(date(int(m[1]), 1, 1)) == m[2]; return wd(date(int(m[1]), 12, 31))
for n, w, s in ((4, "Monday", 62), (4, "Friday", 70)):
    dts = [i for i in range(1, 8) if 4*i+42 == s][0]; q0 = 1+{62: 5, 70: 3}[s]; r = cw(w, 1-dts); q = {62: 23, 70: 19}[s]; r = cw(w, q-dts)
    A("M", "sum of the dates of a weekday", f"A month has exactly four {w}s, and the sum of their dates is {s}. On which day of the week does the {ordn(q)} of that month fall?", r, days(r, q), f"The dates are x, x + 7, x + 14, x + 21: 4x + 42 = {s}, x = {dts}. The {ordn(dts)} is a {w}; the {ordn(q)} is {q-dts} days later ({(q-dts) % 7} odd days): {r}.", "weekdays")
@rule(r"A month has exactly four (\w+)s, and the sum of their dates is (\d+)\. On which day of the week does the (\d+)\w\w of that month")
def _(m, o, d, x): return [cw(m[1], int(m[3])-i) for i in range(1, 8) if sum(range(i, i+22, 7)) == int(m[2])]
# ---------------- medium: clock
for t in ("7:20", "10:50"):
    r = ang(T(t)); h, mi = map(int, t.split(":")); big = abs(Fr(30*h)-Fr(11, 2)*mi); n0 = abs(30*h-6*mi); n0 = min(n0, 360-n0)
    A("M", "angle between the hands", f"Find the smaller angle between the hour hand and the minute hand at {t}.", f"{dg(r)}°", nm(f"{dg(r)}°", (f"{dg(n0)}°", f"leaves the hour hand at {h}; it has moved on by {dg(Fr(mi, 2))}°"), (f"{dg(360-r)}°", "gives the larger angle"), (f"{dg(r+10)}°", "slip of 10°"), (f"{dg(r+30)}°", "counts one hour mark too many"), (f"{dg(r+Fr(5, 2))}°", "moves the hour hand 5 minutes too far")), f"|30 × {h} − 5.5 × {mi}| = |{30*h} − {dg(Fr(11, 2)*mi)}| = {dg(big)}°"+(f"; smaller angle 360° − {dg(big)}° = {dg(r)}°." if big > 180 else "."), "angles")
@rule(r"smaller angle between the hour hand and the minute hand at (\d+:\d+)")
def _(m, o, d, x): return dg(ang(T(m[1])))+"°"
for t in ("3:35", "8:10"):
    r = hm(720-T(t)); A("M", "time in a mirror", f"A wall clock without numerals shows {t} when it is seen in a mirror. What is the real time?", r, nm(r, (hm(720-T(t)+60), "takes the hour from 13 instead of 12"), (hm(720-T(t)-60), "takes the hour from 11 in a wrong way"), (hm(T(t)+360), "turns the clock by half a circle"), (hm(T(t)), "copies the time in the mirror"), (hm(360-T(t) if T(t) < 360 else 1080-T(t)), "takes the image in water"), (hm(720-T(t)+10), "slip of 10 minutes")), f"Real time = 11:60 − mirror time = 11:60 − {t} = {r}.", "times")
@rule(r"shows (\d+:\d+) when it is seen in a mirror")
def _(m, o, d, x):
    H, M = Fr(T(m[1]), 2) % 360, T(m[1])*6 % 360; return hm(next(t for t in range(720) if Fr(t, 2) == (360-H) % 360 and t*6 % 360 == (360-M) % 360))
for h in (4, 9):
    r = Fr(60*h, 11); u = lambda x: f"{mn(x)} minutes past {h}"; A("M", "hands on top of each other", f"At what time between {h} and {h+1} o'clock are the two hands of a clock exactly on top of each other?", u(r), nm(u(r), (u(Fr(5*h)), "forgets that the hour hand moves on"), (u(Fr(60*h, 13)), "adds the two speeds instead of taking the difference"), (u(Fr(60*(h+1), 11)), f"starts from {h+1} o'clock"), (u(Fr(60*(h-1), 11)), f"starts from {h-1} o'clock")), f"At {h} o'clock the minute hand is {5*h} minute marks behind. It gains 55 marks in 60 minutes: {5*h} × 12/11 = {mn(r)} minutes.", "times")
@rule(r"between (\d+) and \d+ o'clock are the two hands of a clock exactly on top")
def _(m, o, d, x): h = int(m[1]); return f"{mn(next(Fr(i, 11) for i in range(660) if ang(60*h+Fr(i, 11)) == 0))} minutes past {h}"
for a, b, g, w in (("8:00", 10, 3, "gains"), ("6:00", 9, 4, "loses")):
    t = T(a)+60*b; s = g*b if w == "gains" else -g*b; r = hm(t+s); A("M", "clock that gains or loses", f"A clock {w} {g} minutes every hour. It was set right at {a} in the morning. What time does it show when {b} hours have really passed?", r, nm(r, (hm(t-s), f"moves the wrong way; the clock {w}"), (hm(t), "gives the real time"), (hm(t+s+(g if s > 0 else -g)), "counts one hour too many"), (hm(t+s-(g if s > 0 else -g)), "counts one hour too few")), f"In {b} hours the clock {w} {b} × {g} = {g*b} minutes. Real time {hm(t)}; the clock shows {r}.", "times")
@rule(r"A clock (gains|loses) (\d+) minutes every hour\. It was set right at (\d+:\d+) in the morning\. What time does it show when (\d+) hours")
def _(m, o, d, x):
    c = Fr(T(m[3]))
    for _ in range(int(m[4])*60): c += 1+Fr(int(m[2]), 60)*(1 if m[1] == "gains" else -1)
    return hm(c)
def count(a, b, f): return sum(1 for i in range(a*11, b*11) if f(ang(Fr(i, 11)), Fr(i, 11)))
for a, b, what, an in (("6 a.m.", "6 p.m.", "point in exactly opposite directions", 180), ("12 noon", "12 midnight", "make a right angle", 90)):
    r = {180: 11, 90: 22}[an]; A("M", "how often the hands stand in a position", f"How many times do the hands of a clock {what} from {a} to {b} of the same day?".replace("12 midnight of the same day", "12 midnight"), str(r), nm(str(r), (12 if an == 180 else 24, "counts "+("once" if an == 180 else "twice")+" for every hour"), (10 if an == 180 else 20, "leaves out one position too many"), (22 if an == 180 else 11, "counts for "+("a whole day" if an == 180 else "only one of the two right angles")), (24 if an == 180 else 44, "counts twice for every hour" if an == 180 else "counts for a whole day"), (13 if an == 180 else 23, "counts one position twice")), ("In 12 hours the hands are opposite 11 times: once in every hour, but 6 o'clock belongs to both hours from 5 to 7." if an == 180 else "In 12 hours the minute hand passes the hour hand 11 times and makes two right angles each time: 22."))
@rule(r"How many times do the hands of a clock (point in exactly opposite|make a right angle)")
def _(m, o, d, x):
    A_ = 180 if "opp" in m[1] else 90; c = {Fr(i, 11)+k for k in range(0) for i in ()}; n = 0; prev = None   # exact solutions of 5.5 t = 180 or 90 (mod 360 and 180)
    a0 = 360 if A_ == 180 else 0; st_, s0 = (Fr(720, 11), Fr(360, 11)) if A_ == 180 else (Fr(360, 11), Fr(180, 11)); t = s0
    while t < a0: t += st_
    while t < a0+720: n += 1; t += st_
    return str(n)
for h, s in ((5, 8), (6, 10)):
    for_ = 9 if h == 5 else 11; g = Fr(s, h-1); r = g*(for_-1); A("M", "striking clock", f"A clock takes {s} seconds to strike {h} at {h} o'clock. How long does it take to strike {for_} at {for_} o'clock, if the gaps between the strokes are equal?", f"{dg(r)} seconds", nm(f"{dg(r)} seconds", (f"{dg(Fr(s, h)*for_)} seconds" if (Fr(s, h)*for_*10).denominator == 1 else f"{dg(r+1)} seconds", "divides by the strokes, not by the gaps" if (Fr(s, h)*for_*10).denominator == 1 else "slip of 1 second"), (f"{dg(g*for_)} seconds", "counts one gap too many"), (f"{dg(g*(for_-2))} seconds", "counts one gap too few"), (f"{dg(r+4)} seconds", "slip of 4 seconds"), (f"{dg(r-1)} seconds", "slip of 1 second")), f"{h} strokes have {h-1} gaps: {s} ÷ {h-1} = {dg(g)} seconds each. {for_} strokes have {for_-1} gaps: {for_-1} × {dg(g)} = {dg(r)} seconds.", "seconds")
@rule(r"takes (\d+) seconds to strike (\d+) at .*? to strike (\d+) at")
def _(m, o, d, x): return f"{dg(sum(Fr(int(m[1]), int(m[2])-1) for _ in range(int(m[3])-1)))} seconds"
for iv, ago, w, nx in ((45, 15, "10:20", 1), (35, 25, "4:05", 1)):
    r = hm(T(w)-ago+iv); A("M", "time of the next bus", f"Buses leave a stop every {iv} minutes. At {w} a passenger is told that the last bus left {ago} minutes ago. When does the next bus leave?", r, nm(r, (hm(T(w)+iv), f"adds {iv} minutes to the present time"), (hm(T(w)-ago), "gives the time of the last bus"), (hm(T(w)+iv+ago), f"adds the {ago} minutes instead of taking them away"), (hm(T(w)-ago+2*iv), "gives the bus after the next one"), (hm(T(w)+ago), f"adds {ago} minutes to the present time")), f"Last bus: {w} − {ago} min = {hm(T(w)-ago)}. Next bus: + {iv} min = {r}.", "times")
@rule(r"Buses leave a stop every (\d+) minutes\. At (\d+:\d+) a passenger is told that the last bus left (\d+) minutes ago")
def _(m, o, d, x):
    t = T(m[2])-int(m[3])
    while t <= T(m[2]): t += int(m[1])
    return hm(t)
for a, b, e in (("9:15", "2:45", 1), ("7:40", "1:20", 1)):
    n = T(b)-T(a)+720 if T(b) < T(a) else T(b)-T(a); r = Fr(n, 2); A("M", "turn of the hour hand", f"Through what angle does the hour hand turn between {a} in the morning and {b} in the afternoon?", f"{dg(r)}°", nm(f"{dg(r)}°", (f"{dg(r+15)}°", "counts half an hour too much"), (f"{dg(r-15)}°", "counts half an hour too little"), (f"{dg(n//60*30)}°", "counts only the full hours"), (f"{dg(r+30)}°", "counts one hour too many"), (f"{dg(r+5)}°", "counts 10 minutes too much"), (f"{6*(n % 60)}°", "gives a turn of the minute hand")), f"From {a} to {b} are {n//60} h {n % 60} min = {n} minutes. The hour hand turns 0.5° a minute: {n} × 0.5° = {dg(r)}°.", "angles")
@rule(r"does the hour hand turn between (\d+:\d+) in the morning and (\d+:\d+) in the afternoon")
def _(m, o, d, x):
    t, k = T(m[1]), 0
    while hm(t) != m[2]: t += 1; k += Fr(1, 2)
    return dg(k)+"°"
for t, sl, jr in (("5:35", 12, 25), ("8:50", 18, 40)):
    r = hm(T(t)+sl+jr); A("M", "slow watch and a journey", f"Meena's watch is {sl} minutes slow. It shows {t} when she leaves home, and the way to the station takes {jr} minutes. What is the correct time when she arrives?", r, nm(r, (hm(T(t)-sl+jr), f"takes the {sl} minutes away; a slow watch shows too little"), (hm(T(t)+jr), "forgets that the watch is slow"), (hm(T(t)+sl), "forgets the journey"), (hm(T(t)+sl+jr+10), "slip of 10 minutes"), (hm(T(t)+2*sl+jr), "adds the mistake of the watch twice")), f"Correct time at the start: {t} + {sl} min = {hm(T(t)+sl)}. Add {jr} minutes: {r}.", "times")
@rule(r"watch is (\d+) minutes slow\. It shows (\d+:\d+) when she leaves home, and the way to the station takes (\d+) minutes")
def _(m, o, d, x): return hm(next(t for t in range(2000) if hm(t-int(m[1])) == m[2])+int(m[3]))
for a, b in ((5, 120), (7, 90)):
    S = [Fr(2*(30*a+k*b+360*j), 11) for k in (1, -1) for j in (-1, 0, 1)]; S = sorted(x for x in S if 0 <= x < 60); r = S[0] if b == 120 else S[1]; first = len(S) == 1 or r == S[0]
    u = lambda x: f"{mn(x)} minutes past {a}"; oth = [x for x in S if x != r]
    A("M", "time of a given angle", f"After {a} o'clock and before {a+1} o'clock, the hands of a clock make an angle of {b}° "+("for the first time" if first and len(S) > 1 else "for the second time" if len(S) > 1 else "once, after the start")+". When is that?", u(r), nm(u(r), *[(u(x), "gives the other of the two times") for x in oth], (u(Fr(60*a, 11)), "gives the time when the hands are together"), (u(Fr(r.numerator+30, 11)), "adds 15° too much"), (u(Fr(r.numerator*11, 12*r.denominator)), "forgets that the hour hand moves on"), (u(r+5), "slip of 5 minutes"), (u(r+Fr(10, 11)), "slip of 5° in the difference")), f"The hour hand leads by {30*a}° at {a} o'clock and the minute hand gains 5.5° a minute. The gain needed is {dg(r*Fr(11, 2))}°: {dg(r*Fr(11, 2))} ÷ 5.5 = {mn(r)} minutes.", "times")
@rule(r"After (\d+) o'clock and before \d+ o'clock, the hands of a clock make an angle of (\d+)° (for the first|for the second|once)")
def _(m, o, d, x): a, b = int(m[1]), int(m[2]); S = [Fr(i, 11) for i in range(1, 660) if ang(60*a+Fr(i, 11)) == b]; return f"{mn(S[1] if 'second' in m[3] else S[0])} minutes past {a}"
# ---------------- difficult
for g, l, a in ((2, 3, "9:00"), (4, 1, "6:00")):
    h = Fr(60, g+l); t = T(a)+60*h; A("D", "two wrong clocks", f"Two clocks are set right at {a} a.m. One gains {g} minutes and the other loses {l} minute{"" if l == 1 else "s"} in every hour. What is the real time when they first differ by exactly one hour?", r := hm(t)+" p.m.", nm(r, (hm(T(a)+Fr(3600, g))+" p.m." if hm(T(a)+Fr(3600, g)) != hm(t) else None, "looks only at the clock that gains"), (hm(t+60*h*Fr(g, 60))+" p.m.", "gives the time on the fast clock"), (hm(t-60*h*Fr(l, 60))+" p.m.", "gives the time on the slow clock"), (hm(t+60)+" p.m.", "counts one hour too many"), (hm(t-60)+" p.m.", "counts one hour too few")), f"In one hour the clocks move apart by {g} + {l} = {g+l} minutes. 60 ÷ {g+l} = {h} hours after {a} a.m.: {r}", "times")
@rule(r"Two clocks are set right at (\d+:\d+) a\.m\. One gains (\d+) minutes and the other loses (\d+) minutes?")
def _(m, o, d, x):
    t = 0
    while Fr(t*(int(m[2])+int(m[3])), 60) < 60: t += 1
    assert t < 1440 and T(m[1])+t >= 720; return hm(T(m[1])+t)+" p.m."
for nth, w, mo, y, ex in ((2, "Saturday", 2, 2024, (25, 3)), (3, "Tuesday", 12, 2025, (14, 1))):
    L = [date(y, mo, i) for i in range(1, calendar.monthrange(y, mo)[1]+1) if wd(date(y, mo, i)) == w]; a = L[nth-1]; b = date(y+(ex[1] < mo), ex[1], ex[0]); r = wd(b); n = (b-a).days
    A("D", "counting from the n-th weekday", f"In {MN[mo]} {y} the {ordn(nth)} {w} falls on the {ordn(a.day)}. What day of the week is {fd(b)}?", r, days(r, n, [(cw(r, -1), "gives February 28 days; 2024 is a leap year")] if mo == 2 else []), f"From {fd(a)} to {fd(b)} there are {n} days"+(" (February 2024 has 29 days)" if mo == 2 else "")+f" = 7 × {n//7} + {n % 7}. {w} + {n % 7} = {r}. The word '{ordn(nth)}' is not needed.", "weekdays")
@rule(r"In "+RM+r" (\d{4}) the \w+ "+RW+r" falls on the (\d+)\w\w\. What day of the week is "+RD)
def _(m, o, d, x): assert wd(D(m[4], m[1], m[2])) == m[3]; return wd(D(m[5], m[6], m[7]))
for a, gain, real in (("8:00", 5, 12), ("7:00", 10, 6)):
    shown = T(a)+real*(60+gain); r = hm(T(a)+real*60); A("D", "real time from a wrong clock", f"A clock that gains {gain} minutes in every real hour was set right at {a} in the morning. Now it shows {hm(shown)} {'in the evening' if shown >= 720+300 else 'in the afternoon'} of the same day. What is the real time?", r, nm(r, (hm(shown), "reads the clock as if it were right"), (hm(shown+real*gain), "adds the gain instead of taking it away"), (hm(shown-gain), "takes the gain of one hour only"), (hm(T(a)+real*60+gain), "counts the gain of one hour too few"), (hm(T(a)+real*60-gain), "takes the gain of one hour too much"), (hm(T(a)+real*60+60), "counts one hour too many")), f"{60+gain} minutes of this clock are 60 real minutes. The clock moved {shown-T(a)} minutes: {shown-T(a)} ÷ {60+gain} = {real} real hours after {a}: {r}.", "times")
@rule(r"gains (\d+) minutes in every real hour was set right at (\d+:\d+) in the morning\. Now it shows (\d+:\d+)")
def _(m, o, d, x):
    t = 0; s = Fr(T(m[2])); target = T(m[3])
    while s < target or s < T(m[2])+1 or (s-target) % 720: t += 1; s = T(m[2])+Fr(t*(60+int(m[1])), 60)
    return hm(T(m[2])+t)
for (w1, p), (w2, q_), mo in ((("Wednesday", "after the 15th"), ("before the 19th", ""), "June"), (("Sunday", "after the 20th"), ("before the 24th", ""), "August")):
    lo, hi = int(re.findall(r"\d+", p)[0]), int(re.findall(r"\d+", w2)[0]); c = list(range(lo+1, hi)); f1 = "Thursday" if mo == "June" else "Friday"; y0 = date(2023, MN.index(mo), 1); ok = [i for i in c if i % 2 == 1] if mo == "June" else [i for i in c if i % 2 == 0]; ok = ok if len(ok) == 1 else ok; par = "an odd" if mo == "June" else "an even"
    r = cw(f1, ok[0]-1); A("D", "date from two memories", f"Asha knows that the meeting is {p} and {w2} of {mo}. Ravi knows that the date is {par} number. {mo} starts on a {f1}. On which day of the week is the meeting?", r, [(cw(f1, i-1), f"takes the {ordn(i)}, which is not {par} number") for i in c if i != ok[0]]+[(cw(f1, lo-1), f"takes the {ordn(lo)}, but the meeting is after it"), (cw(f1, hi-1), f"takes the {ordn(hi)}, but the meeting is before it"), (cw(f1, ok[0]+1), "counts two days too many")], f"Asha leaves {', '.join(ordn(i) for i in c)}; only the {ordn(ok[0])} is {par} number. {ok[0]-1} days after the 1st = {(ok[0]-1) % 7} odd days: {f1} + {(ok[0]-1) % 7} = {r}.", "weekdays"); assert len(ok) == 1
@rule(r"meeting is after the (\d+)\w\w and before the (\d+)\w\w of \w+\. Ravi knows that the date is an (odd|even) number\. \w+ starts on a "+RW)
def _(m, o, d, x): return [cw(m[4], i-1) for i in range(1, 32) if int(m[1]) < i < int(m[2]) and i % 2 == (m[3] == "odd")]
for y, w, s in ((2021, "Friday", "a year"), (2025, "Friday", "a year")):
    c = lambda yy: sum(wd(date(yy, i, 13)) == w for i in range(1, 13)); f = wd(date(y, 1, 1)); hit = [MN[i] for i in range(1, 13) if wd(date(y, i, 13)) == w]; r = hit[0]; ms = [x for x in MN[1:] if x not in hit]; near_ = ms[:3]+ms[-2:] if y == 2021 else [ms[0], ms[3], ms[6], ms[-1]]
    A("D", "thirteenth on a given weekday", f"1 January {y} is a {f}. Which is the only month of {y} in which the 13th is a {w}?" if len(hit) == 1 else "", r, [(x, f"the 13th of {x} is a {wd(date(y, MN.index(x), 13))}") for x in near_], f"13 January is 12 days after the 1st: {wd(date(y, 1, 13))}. Add the odd days of the months (3, 0, 3, 2, 3, 2, 3, 3, 2, 3, 2): the 13th is a {w} only in {r}.", "months")
@rule(r"1 January (\d{4}) is a "+RW+r"\. Which is the only month of \d+ in which the 13th is a "+RW)
def _(m, o, d, x): assert wd(date(int(m[1]), 1, 1)) == m[2]; return [MN[i] for i in range(1, 13) if wd(date(int(m[1]), i, 13)) == m[3]]
SIM = "tokens"
