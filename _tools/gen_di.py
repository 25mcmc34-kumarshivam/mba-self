"""Generate the DI set: 12 chart sets x 5 questions (2 easy, 8 medium, 2 difficult sets).
Answers and wrong options are computed from the same data the charts are drawn from.
usage: python gen_di.py <topic_folder> [seed]"""
import sys, os, json, random
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import bar_chart, pie_chart, line_chart

OUT = sys.argv[1]; WORK = os.path.join(OUT, "_work"); os.makedirs(WORK, exist_ok=True)

def num(x):
    x = F(x).limit_denominator(10**6) if not isinstance(x, F) else x
    if x.denominator == 1: return str(x.numerator)
    s = f"{float(x):.2f}".rstrip("0").rstrip(".")
    return s
def pct(x): return num(x) + "%"
def deg(x): return num(x) + "°"
def rat(a, b):
    a, b = F(a), F(b); r = a / b; return f"{r.numerator} : {r.denominator}"
def inr(n):
    n = F(n)
    if n.denominator != 1: return "Rs " + num(n)
    s = str(n.numerator); head, tail = s[:-3], s[-3:]
    if head:
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return "Rs " + s
def crore(x): return f"Rs {num(x)} crore"
def lakh(x): return f"Rs {num(x)} lakh"

def pick(correct, cands, k=4):
    out, seen = [], {str(correct)}
    for v, why in cands:
        if v is not None and str(v) not in seen:
            seen.add(str(v)); out.append((str(v), why))
        if len(out) == k: return out
    raise ValueError(f"not enough distractors for {correct}: {cands}")

SETS, Qs = {}, []
def S(sid, diff, directions, data, chart=None, table=None, table_widths=None, title=None, note=None, width=150):
    SETS[sid] = dict(diff=diff, directions=directions, data=data, chart=chart, table=table, table_widths=table_widths,
                     title=title, note=note, width=width)
def add(sid, tid, concept, fmt, stem, correct, wrong, method, params=None):
    Qs.append(dict(set=sid, tid=tid, diff=SETS[sid]["diff"], concept=concept, fmt=fmt, scenario=sid, stem=stem,
                   correct=str(correct), wrong=pick(correct, wrong), method=method, params=params or {}))

# ============ S1 · easy · table ============
prod = ["Pens", "Notebooks", "Files", "Markers", "Erasers"]
y22 = [420, 360, 150, 240, 180]; y23 = [504, 330, 180, 300, 162]
S("S1", "easy", "Study the table, which gives the number of units of five products sold by a stationery shop in 2022 and 2023, and answer the questions that follow.",
  dict(products=prod, y2022=y22, y2023=y23),
  table=[["Product"] + prod, ["2022"] + list(map(str, y22)), ["2023"] + list(map(str, y23))], table_widths=[30, 30, 30, 30, 30, 30],
  title="Units sold by a stationery shop")
s22, s23 = sum(y22), sum(y23)
add("S1", "TB-total", "Column total", "number", "How many units in all did the shop sell in 2023?", s23,
    [(s22, "added the 2022 column"), (s23 - y23[0], "left out Pens"), (s22 + s23, "added both years"), (num(F(s23, 5)), "gave the average, not the total")],
    f"Add the 2023 column: {' + '.join(map(str, y23))} = {s23}.")
add("S1", "TB-pctinc", "% increase", "percentage", "Taking 2022 as the base, how much higher (in per cent) were the Pen sales of 2023?", pct(F(y23[0]-y22[0], y22[0])*100),
    [(pct(F(y23[0]-y22[0], y23[0])*100), "divided by the 2023 value (wrong base)"), (pct(y23[0]-y22[0]), "read the rise in units as a percentage"),
     (pct(F(y23[0], y22[0])*100), "gave 2023 as a percentage of 2022"), (pct(F(y23[0]-y22[0], y22[0])*10), "decimal slip")],
    f"Rise = {y23[0]} − {y22[0]} = {y23[0]-y22[0]}; {y23[0]-y22[0]}/{y22[0]} × 100 = {num(F(y23[0]-y22[0], y22[0])*100)}%.")
add("S1", "TB-diff", "Difference across rows", "number", "How many more Markers were sold in 2023 than Files in 2022?", y23[3]-y22[2],
    [(y23[3]-y23[2], "used Files sold in 2023"), (y22[3]-y22[2], "used Markers sold in 2022"), (y23[3]+y22[2], "added instead of subtracting"),
     (y23[3]-y22[3], "found the change in Markers")],
    f"Markers 2023 − Files 2022 = {y23[3]} − {y22[2]} = {y23[3]-y22[2]}.")
add("S1", "TB-avg", "Row average", "number", "What was the average number of units sold per product in 2022?", num(F(s22, 5)),
    [(num(F(s23, 5)), "averaged the 2023 row"), (num(F(s22 + s23, 10)), "averaged both years together"), (num(F(s22, 4)), "divided by 4"),
     (num(F(s22, 6)), "divided by 6")],
    f"2022 total = {s22}; average = {s22}/5 = {num(F(s22, 5))}.")
add("S1", "TB-ratio", "Ratio across cells", "ratio", "What is the ratio of Notebooks sold in 2022 to Erasers sold in 2023?", rat(y22[1], y23[4]),
    [(rat(y23[4], y22[1]), "reversed the ratio"), (rat(y22[1], y22[4]), "used Erasers sold in 2022"), (rat(y23[1], y23[4]), "used Notebooks sold in 2023"),
     (rat(y23[1], y22[4]), "took both from the wrong year")],
    f"{y22[1]} : {y23[4]} = {rat(y22[1], y23[4])} (divide by {gcd(y22[1], y23[4])}).")

# ============ S2 · easy · pie (%) ============
bud = {"Rent": 25, "Food": 30, "Education": 15, "Transport": 10, "Savings": 12, "Others": 8}; TOT2 = 60000
pie_chart(os.path.join(WORK, "S2.png"), bud, "Monthly budget of a family (% of income)", unit="%")
S("S2", "easy", f"The pie chart shows how a family divides its monthly income of {inr(TOT2)}. Study it and answer the questions that follow.",
  dict(parts=bud, total=TOT2), chart="S2.png", width=88)
v = lambda k: F(bud[k]*TOT2, 100)
add("S2", "PP-amount", "Value from % share", "amount", "How much does the family spend on Food every month?", inr(v("Food")),
    [(inr(v("Rent")), "read the Rent sector"), (inr(v("Food")/10), "decimal slip"), (inr(TOT2//2), "treated 30% as one half"), (inr(TOT2//3), "treated 30% as one third")],
    f"30% of {inr(TOT2)} = {inr(v('Food'))}.")
add("S2", "PP-angle", "Central angle from %", "angle", "What is the central angle of the sector for Education?", deg(F(bud["Education"]*360, 100)),
    [(deg(bud["Education"]), "read the percentage as degrees"), (deg(F(bud["Transport"]*360, 100)), "angle of the Transport sector"),
     (deg(F(bud["Savings"]*360, 100)), "angle of the Savings sector"), (deg(60), "treated 15% as one sixth")],
    "Angle = 15% × 360° = 54°.")
add("S2", "PP-diff", "Difference of two sectors", "amount", "By how much does the monthly Rent exceed the monthly Transport expense?", inr(v("Rent")-v("Transport")),
    [(inr(v("Rent")), "gave Rent alone"), (inr(v("Transport")), "gave Transport alone"), (inr(v("Rent")+v("Transport")), "added the two"),
     (inr((v("Rent")-v("Transport"))/10), "decimal slip")],
    f"(25% − 10%) of {inr(TOT2)} = 15% × {TOT2} = {inr(v('Rent')-v('Transport'))}.")
add("S2", "PP-ratio", "Ratio of sectors", "ratio", "What is the ratio of the family's Savings to its Education expense?", rat(12, 15),
    [(rat(15, 12), "reversed the ratio"), (rat(12, 25), "compared Savings with Rent"), (rat(12, 30), "compared Savings with Food"), (rat(15, 10), "compared Education with Transport")],
    "12 : 15 = 4 : 5.")
add("S2", "PP-pctof", "One sector as % of another", "percentage", "The Transport expense is what percentage of the Food expense?", pct(F(10, 30)*100),
    [(pct(F(30, 10)*100), "inverted the comparison"), (pct(20), "subtracted the percentages"), (pct(10), "gave Transport's share of the whole income"),
     (pct(100 - F(10, 30)*100), "gave how much less, not what percent")],
    "10/30 × 100 = 33.33%.")

# ============ S3 · medium · grouped bar ============
yrs3 = [2016, 2017, 2018, 2019, 2020]
P3 = {"Plant P": [40, 55, 50, 60, 45], "Plant Q": [35, 40, 55, 50, 70], "Plant R": [50, 45, 40, 65, 55]}
bar_chart(os.path.join(WORK, "S3.png"), yrs3, P3, "Cars produced by three plants (in thousands)", "Thousand cars")
S("S3", "medium", "The bar graph gives the number of cars (in thousands) produced by three plants P, Q and R of a company from 2016 to 2020. Study it and answer the questions that follow.",
  dict(years=yrs3, series=P3), chart="S3.png")
p, q, r = P3["Plant P"], P3["Plant Q"], P3["Plant R"]
add("S3", "GB-ratioavg", "Ratio of averages (sub-period)", "ratio",
    "Considering only the last three years shown, Plant P's mean annual output bears what ratio to Plant Q's mean annual output?", rat(sum(p[2:]), sum(q[2:])),
    [(rat(sum(p), sum(q)), "used all five years"), (rat(sum(p[1:4]), sum(q[1:4])), "used 2017–2019"), (rat(sum(q[2:]), sum(p[2:])), "reversed the ratio"),
     (rat(sum(p[2:]), sum(r[2:])), "compared P with R")],
    f"Averages over the same 3 years compare like totals: P = {'+'.join(map(str, p[2:]))} = {sum(p[2:])}, Q = {'+'.join(map(str, q[2:]))} = {sum(q[2:])}; ratio {rat(sum(p[2:]), sum(q[2:]))}.")
add("S3", "GB-pctinc", "% change of one series", "percentage", "By what percentage did Plant Q's output in 2020 exceed its output in 2016?", pct(F(q[4]-q[0], q[0])*100),
    [(pct(F(q[4]-q[0], q[4])*100), "divided by the 2020 value"), (pct(q[4]-q[0]), "read the rise in thousands as a percentage"),
     (pct(F(q[4], q[0])*100 + 100), "added 100 twice"), (pct(F(q[4]-q[1], q[1])*100), "measured from 2017")],
    f"Rise = {q[4]} − {q[0]} = {q[4]-q[0]}; {q[4]-q[0]}/{q[0]} × 100 = {num(F(q[4]-q[0], q[0])*100)}%.")
add("S3", "GB-tie", "Comparison of totals with a tie", "named choice", "Taking all five years together, which plant(s) produced the fewest cars?", "P and Q both",
    [("Plant P", f"missed the tie: P and Q both total {sum(p)}"), ("Plant Q", f"missed the tie: P and Q both total {sum(q)}"), ("Plant R", f"R has the highest total ({sum(r)})"),
     ("Q and R both", "picked the wrong pair")],
    f"Totals: P = {sum(p)}, Q = {sum(q)}, R = {sum(r)}. P and Q tie for the lowest.")
d = r[3] - q[0]
add("S3", "GB-unit", "Difference with unit options", "unit options", "How many more cars did Plant R produce in 2019 than Plant Q produced in 2016?", f"{d},000",
    [(f"{d//10},00,000", "multiplied by 10,000 instead of 1,000"), (f"{d//10},000", "dropped a zero"), (f"{d}", "forgot the unit (thousands)"),
     (f"{(r[3]-r[0])},000", "compared R with its own 2016 output")],
    f"R 2019 − Q 2016 = {r[3]} − {q[0]} = {d} thousand = {d},000 cars.")
ch = {yrs3[i]: F(r[i]-r[i-1], r[i-1]) for i in range(1, 5)}
best = max(ch, key=lambda k: abs(ch[k]))
add("S3", "GB-maxpct", "Largest % change (rise or fall)", "year options",
    "Measured against the year just before it, Plant R's output changed by the largest percentage (up or down) in", str(best),
    [("2020", f"largest fall ({num(ch[2020]*100)}%), but smaller than the {num(ch[best]*100)}% rise"), ("2018", f"change of only {num(ch[2018]*100)}%"),
     ("2017", f"change of only {num(ch[2017]*100)}%"), ("2019 and 2020", "the two changes are not equal")],
    "Changes for R: " + "; ".join(f"{k}: {num(v*100)}%" for k, v in ch.items()) + f". Greatest size: {best}.")

# ============ S4 · medium · pie (degrees) + total ============
exp4 = {"Salaries": 108, "Raw material": 90, "Marketing": 54, "Transport": 36, "R&D": 45, "Taxes": 27}; T4 = 72
pie_chart(os.path.join(WORK, "S4.png"), exp4, "Annual expenditure of a company (central angles)")
S("S4", "medium", f"The pie chart shows how a company's annual expenditure of Rs {T4} crore is divided among six heads (central angles in degrees). Study it and answer the questions that follow.",
  dict(parts=exp4, total=T4), chart="S4.png", width=88)
a4 = lambda k: F(exp4[k]*T4, 360)
add("S4", "PD-amount", "Value from angle", "amount", "How much did the company spend on Marketing?", crore(a4("Marketing")),
    [(crore(a4("Transport")), "read the Transport sector"), (crore(F(54*T4, 100)), "read the angle as a percentage"), (crore(a4("Marketing")/10), "decimal slip"),
     (crore(a4("R&D")), "read the R&D sector")],
    f"54/360 × {T4} = {num(a4('Marketing'))} crore.")
add("S4", "PD-pctof", "Sector as % of another", "percentage", "Spending on R&D is what percentage of spending on Salaries?", pct(F(45, 108)*100),
    [(pct(F(108, 45)*100), "inverted the comparison"), (pct(F(45, 360)*100), "gave R&D's share of the total"), (pct(108-45), "subtracted the angles"),
     (pct(100 - F(45, 108)*100), "gave how much less, not what percent")],
    "45/108 × 100 = 41.67%.")
add("S4", "PD-combo", "Pair of sectors adding to a share", "named choice", "Which two heads together account for exactly one-fourth of the total expenditure?",
    "Marketing and Transport",
    [("R&D and Taxes", "45° + 27° = 72°, which is one-fifth"), ("Salaries and Taxes", "108° + 27° = 135°"), ("Marketing and R&D", "54° + 45° = 99°"),
     ("Raw material and Transport", "90° + 36° = 126°")],
    "One-fourth of 360° = 90°. Marketing + Transport = 54° + 36° = 90°.")
na = F(54*3, 2) / F(6, 5)
add("S4", "PD-newangle", "New angle after growth", "angle",
    "A year later the company's overall spending is 1.2 times this year's, while its Marketing budget is 1.5 times. How many degrees will the Marketing sector then measure?", deg(na),
    [(deg(F(54*3, 2)), "ignored the rise in the total"), (deg(F(54*13, 10)), "used 50% − 20% = 30% growth"), (deg(F(54*5, 6)), "ignored the rise in Marketing"),
     (deg(F(54*6, 5)), "applied only the 20% rise")],
    "New angle = 54° × 1.5 ÷ 1.2 = 67.5°.")
add("S4", "PD-diff", "Difference of two sectors", "amount", "By how much did spending on Raw material exceed spending on Taxes?", crore(a4("Raw material")-a4("Taxes")),
    [(crore(63), "read the difference in degrees as crore"), (crore(a4("Raw material")), "gave Raw material alone"), (crore(a4("Taxes")), "gave Taxes alone"),
     (crore(a4("Raw material")-a4("R&D")), "subtracted R&D instead of Taxes")],
    f"(90° − 27°)/360° × {T4} = 63/360 × {T4} = {num(a4('Raw material')-a4('Taxes'))} crore.")

# ============ S5 · medium · single bar ============
yrs5 = [2015, 2016, 2017, 2018, 2019, 2020]; ex5 = [120, 150, 135, 180, 162, 213]
bar_chart(os.path.join(WORK, "S5.png"), yrs5, {"Exports": ex5}, "Exports of a firm (Rs crore)", "Rs crore")
S("S5", "medium", "The bar graph gives the exports (in Rs crore) of a firm from 2015 to 2020. Study it and answer the questions that follow.",
  dict(years=yrs5, values=ex5), chart="S5.png")
av = F(sum(ex5), 6)
add("S5", "SB-avg", "Average of a series", "amount", "What were the average yearly exports of the firm over the six years?", crore(av),
    [(crore(F(ex5[0]+ex5[-1], 2)), "averaged only the first and last years"), (crore(F(sum(ex5), 5)), "divided by 5"), (crore(F(sum(ex5[1:]), 5)), "left out 2015"),
     (crore(F(sum(ex5), 7)), "divided by 7")],
    f"Total = {sum(ex5)}; average = {sum(ex5)}/6 = {num(av)} crore.")
above = sum(1 for x in ex5 if x > av)
add("S5", "SB-above", "Count above average", "number", "In how many years were the exports higher than the six-year average?", above,
    [(above-1, "left out 2019, which is just above the average"), (above+1, "counted 2016 (150) as above"), (1, "counted only the top year"), (0, "compared with the highest year")],
    f"Average = {num(av)}. Years above it: " + ", ".join(str(y) for y, x in zip(yrs5, ex5) if x > av) + f" → {above}.")
add("S5", "SB-pctdec", "% decrease", "percentage", "By what percentage did exports fall from 2018 to 2019?", pct(F(ex5[3]-ex5[4], ex5[3])*100),
    [(pct(F(ex5[3]-ex5[4], ex5[4])*100), "divided by the 2019 value"), (pct(ex5[3]-ex5[4]), "read the fall in crore as a percentage"),
     (pct(F(ex5[4], ex5[3])*100), "gave 2019 as a percentage of 2018"), (pct(F(ex5[3]-ex5[4], ex5[3])*10), "decimal slip")],
    f"Fall = {ex5[3]} − {ex5[4]} = {ex5[3]-ex5[4]}; {ex5[3]-ex5[4]}/{ex5[3]} × 100 = {num(F(ex5[3]-ex5[4], ex5[3])*100)}%.")
gr = {yrs5[i]: F(ex5[i]-ex5[i-1], ex5[i-1]) for i in range(1, 6)}
bg = max(gr, key=gr.get)
add("S5", "SB-maxpct", "Highest % increase (vs absolute)", "year options", "In which year was the percentage increase in exports over the previous year the highest?", str(bg),
    [("2020", f"largest rise in crore (+{ex5[5]-ex5[4]}), but only {num(gr[2020]*100)}%"), ("2016", f"rise of {num(gr[2016]*100)}%"), ("2019", "exports fell that year"),
     ("2018 and 2020", "the two percentages are not equal")],
    "Increases: " + "; ".join(f"{k}: {num(v*100)}%" for k, v in gr.items()) + f". Highest: {bg}.")
add("S5", "SB-ratio", "Ratio of two-year sums", "ratio", "What is the ratio of the total exports in 2015 and 2016 together to the total exports in 2019 and 2020 together?",
    rat(ex5[0]+ex5[1], ex5[4]+ex5[5]),
    [(rat(ex5[4]+ex5[5], ex5[0]+ex5[1]), "reversed the ratio"), (rat(ex5[0]+ex5[1], ex5[3]+ex5[4]), "used 2018 and 2019"), (rat(ex5[0], ex5[5]), "used only 2015 and 2020"),
     (rat(ex5[1]+ex5[2], ex5[4]+ex5[5]), "used 2016 and 2017")],
    f"({ex5[0]} + {ex5[1]}) : ({ex5[4]} + {ex5[5]}) = {ex5[0]+ex5[1]} : {ex5[4]+ex5[5]} = {rat(ex5[0]+ex5[1], ex5[4]+ex5[5])}.")

# ============ S6 · medium · pie (%) + ratio table ============
st6 = {"Commerce": 30, "Science": 25, "Arts": 20, "Management": 15, "Law": 10}; T6 = 2400
bg6 = {"Commerce": (5, 3), "Science": (7, 5), "Arts": (1, 2), "Management": (2, 1), "Law": (3, 1)}
pie_chart(os.path.join(WORK, "S6.png"), st6, "Students of a university by stream (%)", unit="%")
S("S6", "medium", f"The pie chart shows how the {T6} students of a university are spread over five streams. The table gives the ratio of boys to girls in each stream. Study both and answer the questions that follow.",
  dict(parts=st6, total=T6, ratio=bg6), chart="S6.png", width=85,
  table=[["Stream"] + list(st6), ["Boys : Girls"] + [f"{a} : {b}" for a, b in bg6.values()]], table_widths=[30, 30, 30, 30, 30, 30])
n6 = {k: F(v*T6, 100) for k, v in st6.items()}
boys = {k: n6[k]*bg6[k][0]/sum(bg6[k]) for k in st6}; girls = {k: n6[k]*bg6[k][1]/sum(bg6[k]) for k in st6}
add("S6", "PR-girls", "Share then ratio", "number", "How many girls study Arts?", num(girls["Arts"]),
    [(num(boys["Arts"]), "gave the boys"), (num(n6["Arts"]/2), "split Arts equally"), (num(n6["Arts"]), "gave all Arts students"), (num(n6["Management"]), "used the Management share")],
    f"Arts = 20% of {T6} = {num(n6['Arts'])}; girls = 2/3 × {num(n6['Arts'])} = {num(girls['Arts'])}.")
add("S6", "PR-diffin", "Difference within a stream", "number", "By how many do the boys in Science outnumber the girls in Science?", num(boys["Science"]-girls["Science"]),
    [(2, "gave the difference of the ratio terms"), (num(boys["Science"]), "gave the boys"), (num(girls["Science"]), "gave the girls"), (num(n6["Science"]*2/10), "divided by 10 instead of 12")],
    f"Science = {num(n6['Science'])}; difference = (7 − 5)/12 × {num(n6['Science'])} = {num(boys['Science']-girls['Science'])}.")
add("S6", "PR-sum", "Sum across streams", "number", "How many boys are there in Commerce and Law together?", num(boys["Commerce"]+boys["Law"]),
    [(num(n6["Commerce"]+n6["Law"]), "gave all students of the two streams"), (num(boys["Commerce"]), "left out Law"), (num(girls["Commerce"]+girls["Law"]), "gave the girls"),
     (num((n6["Commerce"]+n6["Law"])*F(5, 8)), "applied Commerce's ratio to both streams")],
    f"Commerce boys = 5/8 × {num(n6['Commerce'])} = {num(boys['Commerce'])}; Law boys = 3/4 × {num(n6['Law'])} = {num(boys['Law'])}; total {num(boys['Commerce']+boys['Law'])}.")
mg = max(girls, key=girls.get)
add("S6", "PR-most", "Maximum after combining chart and table", "named choice", "Which stream has the largest number of girls?", mg,
    [("Commerce", f"largest stream, but only {num(girls['Commerce'])} girls"), ("Science", f"{num(girls['Science'])} girls"), ("Arts and Commerce", "the two are not equal"),
     ("Management", f"{num(girls['Management'])} girls")],
    "Girls: " + ", ".join(f"{k} {num(v)}" for k, v in girls.items()) + f". Most: {mg}.")
add("S6", "PR-pct", "Cross-stream percentage", "percentage", "The number of girls in Management is what percentage of the number of boys in Law?", pct(girls["Management"]/boys["Law"]*100),
    [(pct(boys["Law"]/girls["Management"]*100), "inverted the comparison"), (pct(girls["Management"]/boys["Management"]*100), "compared with boys in Management"),
     (pct(girls["Law"]/boys["Law"]*100), "compared girls and boys of Law"), (pct(st6["Management"]-st6["Law"]), "subtracted the stream shares")],
    f"Girls in Management = 1/3 × {num(n6['Management'])} = {num(girls['Management'])}; boys in Law = {num(boys['Law'])}; {num(girls['Management'])}/{num(boys['Law'])} × 100 = {num(girls['Management']/boys['Law']*100)}%.")

# ============ S7 · medium · income vs expenditure ============
yrs7 = [2017, 2018, 2019, 2020, 2021]; I7 = [80, 96, 110, 120, 150]; E7 = [64, 72, 88, 100, 120]
bar_chart(os.path.join(WORK, "S7.png"), yrs7, {"Income": I7, "Expenditure": E7}, "Income and expenditure of a company (Rs lakh)", "Rs lakh")
S("S7", "medium", "The bar graph gives the income and expenditure (in Rs lakh) of a company from 2017 to 2021. Profit = Income − Expenditure; Profit % = Profit ÷ Expenditure × 100. Answer the questions that follow.",
  dict(years=yrs7, income=I7, expenditure=E7), chart="S7.png")
pp = {y: F(i-e, e) for y, i, e in zip(yrs7, I7, E7)}; pa = {y: i-e for y, i, e in zip(yrs7, I7, E7)}
by = max(pp, key=pp.get)
add("S7", "IE-maxpct", "Highest profit % (vs absolute)", "year options", "In which year did the company earn the highest profit percentage?", str(by),
    [("2021", f"highest profit in rupees ({pa[2021]} lakh) but only {num(pp[2021]*100)}%"), ("2017 and 2019", "both are 25%, which is not the highest"),
     ("2020", f"the lowest ({num(pp[2020]*100)}%)"), ("2019", f"{num(pp[2019]*100)}%")],
    "Profit %: " + "; ".join(f"{y}: {num(v*100)}%" for y, v in pp.items()) + f". Highest: {by}.")
add("S7", "IE-avg", "Average of a series", "amount", "What was the average yearly expenditure of the company over the five years?", lakh(F(sum(E7), 5)),
    [(lakh(F(sum(I7), 5)), "averaged the income"), (lakh(F(sum(pa.values()), 5)), "averaged the profit"), (lakh(F(E7[0]+E7[-1], 2)), "averaged only the first and last years"),
     (lakh(F(sum(E7), 4)), "divided by 4")],
    f"Total expenditure = {sum(E7)}; average = {sum(E7)}/5 = {num(F(sum(E7), 5))} lakh.")
add("S7", "IE-pctinc", "% increase over a span", "percentage", "Comparing 2021 with 2017, the income grew by how many per cent of its 2017 level?", pct(F(I7[4]-I7[0], I7[0])*100),
    [(pct(F(I7[4]-I7[0], I7[4])*100), "divided by the 2021 value"), (pct(I7[4]-I7[0]), "read the rise in lakh as a percentage"),
     (pct(F(I7[4], I7[0])*100), "gave 2021 as a percentage of 2017"), (pct(F(I7[4]-I7[1], I7[1])*100), "measured from 2018")],
    f"Rise = {I7[4]} − {I7[0]} = {I7[4]-I7[0]}; {I7[4]-I7[0]}/{I7[0]} × 100 = {num(F(I7[4]-I7[0], I7[0])*100)}%.")
c7 = sum(1 for v in pa.values() if v > 20)
add("S7", "IE-count", "Count with a strict condition", "number", "In how many years did income exceed expenditure by more than Rs 20 lakh?", c7,
    [(c7+1, "counted 2020, where the gap is exactly 20 (not more than 20)"), (5, "counted every year with a profit"), (c7-1, "left out 2019 (gap 22)"), (1, "counted only the biggest gap")],
    "Gaps: " + ", ".join(f"{y}: {v}" for y, v in pa.items()) + f". More than 20 in {c7} years.")
add("S7", "IE-ratio", "Ratio across two series", "ratio", "What is the ratio of the total income in 2017 and 2018 to the total expenditure in 2020 and 2021?",
    rat(I7[0]+I7[1], E7[3]+E7[4]),
    [(rat(E7[3]+E7[4], I7[0]+I7[1]), "reversed the ratio"), (rat(I7[0]+I7[1], I7[3]+I7[4]), "used income for both"), (rat(E7[0]+E7[1], E7[3]+E7[4]), "used expenditure for both"),
     (rat(I7[0], E7[4]), "used one year each")],
    f"({I7[0]} + {I7[1]}) : ({E7[3]} + {E7[4]}) = {I7[0]+I7[1]} : {E7[3]+E7[4]} = {rat(I7[0]+I7[1], E7[3]+E7[4])}.")

# ============ S8 · medium · pie (degrees) + yields ============
cr8 = {"Wheat": 100, "Rice": 80, "Maize": 60, "Pulses": 40, "Sugarcane": 50, "Others": 30}; T8 = 1800
yl8 = {"Wheat": 12, "Rice": 18, "Maize": 10, "Pulses": 6}
pie_chart(os.path.join(WORK, "S8.png"), cr8, "Cultivated area of a village by crop (central angles)")
S("S8", "medium", f"The pie chart shows how the {T8} acres of cultivated land in a village are shared among crops (central angles in degrees). "
  "Yields (quintals per acre): Wheat 12, Rice 18, Maize 10, Pulses 6. Study the data and answer the questions that follow.",
  dict(parts=cr8, total=T8, yields=yl8), chart="S8.png", width=88)
ar = {k: F(v*T8, 360) for k, v in cr8.items()}; pr = {k: ar[k]*yl8[k] for k in yl8}
add("S8", "CR-area", "Area from angle", "number", "How many acres are under Rice?", num(ar["Rice"]),
    [(80, "read the angle as acres"), (num(ar["Wheat"]), "read the Wheat sector"), (num(F(T8, 5)), "treated Rice as one-fifth of the land"), (num(F(T8, 4)), "treated Rice as one-fourth")],
    f"80/360 × {T8} = {num(ar['Rice'])} acres.")
add("S8", "CR-prod", "Area × yield", "number", "What is the total production of Wheat (in quintals)?", num(pr["Wheat"]),
    [(100*12, "multiplied the angle by the yield"), (num(ar["Wheat"]), "gave the area, not the production"), (num(pr["Rice"]), "worked out Rice"), (num(ar["Wheat"]*10), "used a yield of 10")],
    f"Area = 100/360 × {T8} = {num(ar['Wheat'])} acres; production = {num(ar['Wheat'])} × 12 = {num(pr['Wheat'])} quintals.")
add("S8", "CR-pct", "Production as % of another", "percentage", "Rice production is what percentage of Wheat production?", pct(pr["Rice"]/pr["Wheat"]*100),
    [(pct(pr["Wheat"]/pr["Rice"]*100), "inverted the comparison"), (pct(F(80, 100)*100), "compared areas only"), (pct(F(18, 12)*100), "compared yields only"),
     (pct(pr["Rice"]/pr["Wheat"]*100 - 100), "gave only the excess")],
    f"Rice = {num(ar['Rice'])} × 18 = {num(pr['Rice'])}; Wheat = {num(pr['Wheat'])}; {num(pr['Rice'])}/{num(pr['Wheat'])} × 100 = {num(pr['Rice']/pr['Wheat']*100)}%.")
lp = min(pr, key=pr.get)
add("S8", "CR-least", "Minimum after area × yield", "named choice", "Among Wheat, Rice, Maize and Pulses, which crop has the smallest production?", lp,
    [("Maize", f"lowest yield after Pulses, but {num(pr['Maize'])} quintals"), ("Wheat", f"{num(pr['Wheat'])} quintals"), ("Pulses and Maize both", "the two are not equal"),
     ("Rice", f"largest production ({num(pr['Rice'])} quintals)")],
    "Production: " + ", ".join(f"{k} {num(v)}" for k, v in pr.items()) + f" quintals. Smallest: {lp}.")
need = 15*pr["Pulses"]/ar["Sugarcane"]
add("S8", "CR-yield", "Yield needed for a production target", "number",
    "The yield of Sugarcane is not given. What yield (quintals per acre) of Sugarcane would make its production exactly 15 times the production of Pulses?", num(need),
    [(15*6, "multiplied the Pulses yield by 15, ignoring the areas"), (num(15*6*ar["Sugarcane"]/ar["Pulses"]), "used the area ratio the wrong way round"),
     (num(15*pr["Pulses"]), "gave the production target, not the yield"), (num(15*pr["Pulses"]/T8), "divided by the whole village area")],
    f"Pulses = {num(ar['Pulses'])} × 6 = {num(pr['Pulses'])} q; target = 15 × {num(pr['Pulses'])} = {num(15*pr['Pulses'])} q; Sugarcane area = {num(ar['Sugarcane'])} acres; yield = {num(need)}.")

# ============ S9 · medium · grouped bar (3 courses) ============
yrs9 = [2019, 2020, 2021, 2022, 2023]
C9 = {"Course A": [12, 15, 18, 16, 20], "Course B": [10, 14, 12, 18, 16], "Course C": [14, 11, 15, 16, 24]}
bar_chart(os.path.join(WORK, "S9.png"), yrs9, C9, "Students enrolled in three courses (in hundreds)", "Hundreds")
S("S9", "medium", "The bar graph gives the number of students (in hundreds) enrolled in three courses A, B and C of an institute from 2019 to 2023. Study it and answer the questions that follow.",
  dict(years=yrs9, series=C9), chart="S9.png")
A9, B9, Cc = C9["Course A"], C9["Course B"], C9["Course C"]; tot9 = [a+b+c for a, b, c in zip(A9, B9, Cc)]
add("S9", "GB-avg", "Average with a unit (hundreds)", "number", "What was the average number of students enrolled in Course B per year?", num(F(sum(B9), 5)*100),
    [(num(F(sum(B9), 5)), "forgot the unit (hundreds)"), (num(F(sum(B9), 4)*100), "divided by 4"), (num(sum(B9)*100), "gave the total"), (num(F(B9[0]+B9[-1], 2)*100), "averaged only 2019 and 2023")],
    f"B total = {sum(B9)} hundred; average = {sum(B9)}/5 = {num(F(sum(B9), 5))} hundred = {num(F(sum(B9), 5)*100)}.")
c9 = sum(1 for a, c in zip(A9, Cc) if a > c)
add("S9", "GB-count", "Count of years (strict comparison)", "number", "In how many years was the enrolment in Course A higher than that in Course C?", c9,
    [(c9+1, "counted 2022, where A and C are equal"), (sum(1 for a, b in zip(A9, B9) if a > b), "compared A with B"), (1, "counted only 2021"), (5, "counted every year")],
    "A vs C: " + ", ".join(f"{y}: {a} vs {c}" for y, a, c in zip(yrs9, A9, Cc)) + f". A higher in {c9} years.")
add("S9", "GB-yrpct", "Year total as % of another", "percentage", "The total enrolment in 2023 was what percentage of the total enrolment in 2020?", pct(F(tot9[4], tot9[1])*100),
    [(pct(F(tot9[4]-tot9[1], tot9[1])*100), "gave only the increase"), (pct(F(tot9[1], tot9[4])*100), "inverted the comparison"), (pct(F(tot9[4], tot9[0])*100), "compared with 2019"),
     (pct(F(tot9[4], tot9[3])*100), "compared with 2022")],
    f"Totals: 2020 = {tot9[1]}, 2023 = {tot9[4]}; {tot9[4]}/{tot9[1]} × 100 = {num(F(tot9[4], tot9[1])*100)}%.")
add("S9", "GB-yratio", "Ratio of year totals", "ratio", "What is the ratio of the total enrolment in 2019 to that in 2022?", rat(tot9[0], tot9[3]),
    [(rat(tot9[3], tot9[0]), "reversed the ratio"), (rat(tot9[0], tot9[1]), "used 2020 for the second year"), (rat(tot9[0], tot9[2]), "used 2021 for the second year"),
     (rat(tot9[4], tot9[3]), "used 2023 for the first year")],
    f"2019 total = {'+'.join(str(s[0]) for s in C9.values())} = {tot9[0]}; 2022 total = {tot9[3]}; ratio {rat(tot9[0], tot9[3])}.")
add("S9", "GB-share", "Share of one series in a year", "percentage", "What percentage of the students enrolled in 2023 were in Course C?", pct(F(Cc[4], tot9[4])*100),
    [(pct(F(Cc[4], A9[4]+B9[4])*100), "compared C with A + B, not with the total"), (pct(Cc[4]), "read the hundreds as a percentage"), (pct(F(100, 3)), "assumed equal shares"),
     (pct(F(B9[4], tot9[4])*100), "worked out Course B's share")],
    f"2023 total = {tot9[4]}; C = {Cc[4]}; {Cc[4]}/{tot9[4]} × 100 = {num(F(Cc[4], tot9[4])*100)}%.")

# ============ S10 · medium · pie (degrees) + one known value ============
bk = {"Paper": 90, "Printing": 72, "Binding": 54, "Royalty": 54, "Promotion": 36, "Transport": 54}; PR10 = 18000
pie_chart(os.path.join(WORK, "S10.png"), bk, "Cost of publishing a book (central angles)")
S("S10", "medium", f"The pie chart shows how the cost of publishing an edition of 1,000 copies of a book is divided among six heads (central angles in degrees). "
  f"The printing cost of the edition is {inr(PR10)}. Study the data and answer the questions that follow.",
  dict(parts=bk, printing=PR10, copies=1000), chart="S10.png", width=88)
u = F(PR10, 72)
add("S10", "BK-amount", "Value from a known sector", "amount", "What is the cost of paper for the edition?", inr(u*90),
    [(inr(u*72*72/90), "inverted the ratio of the angles"), (inr(u*18), "gave only the extra over printing"), (inr(u*360), "gave the total cost of the edition"),
     (inr(PR10), "assumed paper costs the same as printing")],
    f"Paper : Printing = 90 : 72, so paper = {PR10} × 90/72 = {num(u*90)}.")
add("S10", "BK-pctmore", "% more than", "percentage", "By what percentage is the Royalty more than the Promotion cost?", pct(F(54-36, 36)*100),
    [(pct(F(54-36, 54)*100), "divided by the Royalty (wrong base)"), (pct(18), "read the difference in degrees as a percentage"), (pct(F(54, 36)*100), "gave Royalty as a percentage of Promotion"),
     (pct(5), "took the difference as a share of 360°")],
    "(54 − 36)/36 × 100 = 50%.")
cpc = u*360/1000; mp = cpc*F(5, 4)
add("S10", "BK-mp", "Cost per copy + mark-up", "amount", "The marked price of each copy is fixed 25% above its cost. What is the marked price of a copy?", inr(mp),
    [(inr(F(PR10, 1000)*F(5, 4)), "marked up the printing cost only"), (inr(cpc), "forgot the mark-up"), (inr(cpc*F(13, 10)), "used 30% instead of 25%"),
     (inr(cpc*F(6, 5)), "used 20% instead of 25%")],
    f"Total cost = {PR10} × 360/72 = {num(u*360)}; per copy = {num(cpc)}; marked price = {num(cpc)} × 1.25 = {num(mp)}.")
add("S10", "BK-same", "Equal sectors (combined option)", "named choice", "Which head(s) cost exactly as much as Binding?", "Royalty and Transport both",
    [("Royalty only", "Transport is also 54°"), ("Transport only", "Royalty is also 54°"), ("Promotion and Printing", "36° and 72°, not 54°"), ("Paper", "90°, not 54°")],
    "Binding = 54°. Royalty = 54° and Transport = 54°.")
newp = F(90*4, 5); na10 = newp/(360-90+newp)*360
add("S10", "BK-newangle", "New angle when one sector shrinks", "angle", "If the cost of paper falls by 20% and every other cost stays the same, what will be the central angle for paper?", deg(na10),
    [(deg(newp), "ignored the fall in the total cost"), (deg(90), "assumed the total falls by 20% too"), (deg(18), "gave the change in the angle"),
     (deg(newp/(360+18)*360), "added the saving to the total instead of subtracting")],
    f"New paper = 90 × 0.8 = 72 units; new total = 360 − 18 = 342; angle = 72/342 × 360 = {num(na10)}°.")

# ============ S11 · difficult · line graph of growth rates ============
yrs11 = [2019, 2020, 2021, 2022, 2023]; gM = [10, 20, -5, 15, 10]; gN = [20, 0, 10, -10, 25]; bM, bN = 200, 250
line_chart(os.path.join(WORK, "S11.png"), yrs11, {"Firm M": gM, "Firm N": gN}, "Growth in revenue over the previous year (%)", "% growth", suffix="%")
S("S11", "difficult", f"The line graph shows the percentage growth in the revenue of two firms, M and N, over the previous year. "
  f"In 2018 the revenue of M was Rs {bM} crore and that of N was Rs {bN} crore. Study the graph and answer the questions that follow.",
  dict(years=yrs11, gM=gM, gN=gN, baseM=bM, baseN=bN), chart="S11.png", width=125)
def chain(b, g):
    out, v = [], F(b)
    for x in g: v = v*(100+x)/100; out.append(v)
    return out
RM, RN = chain(bM, gM), chain(bN, gN)
add("S11", "LG-chain", "Successive growth", "amount", "What was the revenue of Firm M in 2021?", crore(RM[2]),
    [(crore(bM*F(100+sum(gM[:3]), 100)), "added the growth rates"), (crore(RM[1]), "stopped at 2020"), (crore(F(bM)*F(120, 100)*F(95, 100)), "skipped 2019"),
     (crore(F(bM)*F(110, 100)*F(95, 100)), "skipped 2020")],
    f"200 × 1.10 × 1.20 × 0.95 = {num(RM[2])} crore.")
add("S11", "LG-fall", "Negative growth vs zero growth", "year options", "In which year did the revenue of Firm N fall?", "2022",
    [("2020", "0% growth means no change, not a fall"), ("2020 and 2022", "2020 had no change"), ("2021", "growth fell to 10% but revenue still rose"),
     ("2023", "revenue rose by 25%")],
    "Revenue falls only when growth is negative: N's growth is −10% in 2022.")
ov = (RN[4]/RN[0] - 1)*100
add("S11", "LG-overall", "Compound % change over a span", "percentage", "Firm N's revenue in 2023 was higher than its 2019 revenue by what per cent of the 2019 figure?", pct(ov),
    [(pct(sum(gN[1:])), "added the growth rates"), (pct((RN[4]/bN - 1)*100), "measured from 2018"), (pct(sum(gN)), "added all five growth rates"),
     (pct(10 + 25), "added only the positive rates")],
    f"2019 → 2023 multiplies by 1.00 × 1.10 × 0.90 × 1.25 = {num(RN[4]/RN[0])}, a rise of {num(ov)}%.")
add("S11", "LG-ratio", "Ratio after chaining both series", "ratio", "What was the ratio of the revenue of M to that of N in 2020?", rat(RM[1], RN[1]),
    [(rat(bM, bN), "used the 2018 revenues"), (rat(RM[0], RN[1]), "used M's 2019 revenue"), (rat(RN[1], RM[1]), "reversed the ratio"), (rat(RM[1], RN[3]), "used N's 2022 revenue")],
    f"M 2020 = 200 × 1.1 × 1.2 = {num(RM[1])}; N 2020 = 250 × 1.2 × 1.0 = {num(RN[1])}; ratio {rat(RM[1], RN[1])}.")
cnt = sum(1 for a, b in zip(RM, RN) if a > b); cg = sum(1 for a, b in zip(gM, gN) if a > b)
add("S11", "LG-count", "Levels vs growth rates (hidden trap)", "number", "In how many of the years from 2019 to 2023 was the revenue of M higher than that of N?", cnt,
    [(cg, "counted the years in which M grew faster"), (cg+1, "counted the faster-growth years plus 2021"), (1, "counted only 2022, when N fell"), (5, "assumed M was ahead every year")],
    "Revenues (crore): " + "; ".join(f"{y}: M {num(a)}, N {num(b)}" for y, a, b in zip(yrs11, RM, RN)) + f". M is never higher → {cnt}.")

# ============ S12 · difficult · pie (%) + table ============
dp = {"Production": 35, "Sales": 20, "Accounts": 10, "HR": 10, "IT": 25}; T12 = 4800
fm = {"Production": (1, 3), "Sales": (3, 5), "Accounts": (1, 1), "HR": (3, 1), "IT": (2, 3)}
pie_chart(os.path.join(WORK, "S12.png"), dp, "Employees of a company by department (%)", unit="%")
S("S12", "difficult", f"The pie chart shows how the {T12:,} employees of a company are spread over five departments. The table gives the ratio of female to male employees in each department. Answer the questions that follow.",
  dict(parts=dp, total=T12, ratio=fm), chart="S12.png", width=85,
  table=[["Department"] + list(dp), ["Female : Male"] + [f"{a} : {b}" for a, b in fm.values()]], table_widths=[30, 30, 30, 30, 30, 30])
n12 = {k: F(v*T12, 100) for k, v in dp.items()}
fe = {k: n12[k]*fm[k][0]/sum(fm[k]) for k in dp}; ma = {k: n12[k]*fm[k][1]/sum(fm[k]) for k in dp}
TF, TM = sum(fe.values()), sum(ma.values())
add("S12", "EM-femalepct", "Weighted share across groups", "percentage", "What percentage of all the employees are female?", pct(TF/T12*100),
    [(pct(TM/T12*100), "worked out the males"), (pct(sum(F(a, a+b) for a, b in fm.values())/5*100), "averaged the five ratios without weights"),
     (pct(TF/TM*100), "compared females with males, not with the total"), (pct(40), "used IT's ratio for everyone")],
    "Females: " + ", ".join(f"{k} {num(v)}" for k, v in fe.items()) + f" = {num(TF)}; {num(TF)}/{T12} × 100 = {num(TF/T12*100)}%.")
add("S12", "EM-diff", "Cross-department difference", "number", "By how many do the male employees in IT outnumber the female employees in Sales?", num(ma["IT"]-fe["Sales"]),
    [(num(ma["IT"]-fe["IT"]), "subtracted IT's females"), (num(ma["IT"]+fe["Sales"]), "added instead of subtracting"), (num(fe["IT"]), "gave IT's females"), (num(ma["IT"]), "gave IT's males")],
    f"IT males = 3/5 × {num(n12['IT'])} = {num(ma['IT'])}; Sales females = 3/8 × {num(n12['Sales'])} = {num(fe['Sales'])}; difference {num(ma['IT']-fe['Sales'])}.")
hs = max(dp, key=lambda k: F(fm[k][0], sum(fm[k])))
add("S12", "EM-share", "Highest proportion vs highest count", "named choice", "In which department do females form the largest proportion of the staff?", hs,
    [("IT", f"most females by number ({num(fe['IT'])}), but only 40% of IT"), ("Accounts", "only half"), ("Production", "largest department, only 25% female"),
     ("HR and IT", "the proportions are not equal")],
    "Female share: " + ", ".join(f"{k} {num(F(a, a+b)*100)}%" for k, (a, b) in fm.items()) + f". Largest: {hs}.")
mv = ma["Production"]/3; ns = (n12["Sales"]+mv)/T12*360
add("S12", "EM-angle", "New angle after a transfer", "angle",
    "One-third of the male employees of Production move to Sales; the total staff is unchanged. What will be the central angle for Sales in a new pie chart?", deg(ns),
    [(deg(F(dp["Sales"]*360, 100)), "ignored the transfer"), (deg(mv/T12*360), "gave the angle of the moved staff only"),
     (deg((n12["Sales"]+n12["Production"]/3)/T12*360), "moved one-third of ALL Production staff"), (deg((n12["Sales"]+ma["Production"])/T12*360), "moved all Production males")],
    f"Production males = 3/4 × {num(n12['Production'])} = {num(ma['Production'])}; one-third = {num(mv)}; Sales becomes {num(n12['Sales'])} + {num(mv)} = {num(n12['Sales']+mv)}; angle = {num(n12['Sales']+mv)}/{T12} × 360 = {num(ns)}°.")
add("S12", "EM-ratio", "Overall ratio from group ratios", "ratio", "What is the ratio of all female employees to all male employees?", rat(TF, TM),
    [(rat(TM, TF), "reversed the ratio"), (rat(2, 3), "used IT's ratio for everyone"), (rat(3, 5), "used Sales' ratio for everyone"), (rat(TF, T12), "compared females with all employees")],
    f"Females = {num(TF)}, males = {num(TM)}; {num(TF)} : {num(TM)} = {rat(TF, TM)}.")

# ---------------- ordering, keys ----------------
from collections import Counter
assert len(Qs) == 60 and Counter(q["diff"] for q in Qs) == {"easy": 10, "medium": 40, "difficult": 10}
for q in Qs:
    vals = [q["correct"]] + [w for w, _ in q["wrong"]]; assert len(set(vals)) == 5, (q["tid"], vals)
assert max(Counter(q["tid"] for q in Qs).values()) <= 2

seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2024
rng = random.Random(seed)
order_sets = ["S1", "S2"] + rng.sample(["S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"], 8) + ["S11", "S12"]
order = [q for s in order_sets for q in Qs if q["set"] == s]
def key_plan(n):
    while True:
        seq = list("ABCDE" * (n // 5)); rng.shuffle(seq)
        if all(not (seq[i] == seq[i+1] == seq[i+2]) for i in range(n-2)) and sum(seq[i] == seq[i+1] for i in range(n-1)) <= 4: return seq
TIMES = {"easy": 45, "medium": 60, "difficult": 90}
for i, (q, k) in enumerate(zip(order, key_plan(60)), 1):
    q["no"] = i; q["key"] = k; wrong = q["wrong"][:]; rng.shuffle(wrong)
    q["options"] = {k: q["correct"]}; q["why"] = {}
    for L, (vv, why) in zip([L for L in "ABCDE" if L != k], wrong): q["options"][L] = vv; q["why"][L] = why
    q["options"] = dict(sorted(q["options"].items())); q["time"] = TIMES[q["diff"]]
for s in order_sets:
    nos = [q["no"] for q in order if q["set"] == s]; SETS[s]["first"], SETS[s]["last"] = min(nos), max(nos)
meta = dict(times=TIMES, sets=SETS, set_order=order_sets,
            pattern="MAH-CET DI format: data sets of 5 questions each with options A–E, single correct, no negative marking. Medium sets mirror the paper "
                    "(grouped bar graph and pie chart in degrees) and its option styles: ratios, percentages, amounts with units, unit options "
                    "(thousand / lakh), named choices with ties ('P and Q both'), and year options with combinations. Easy sets use a table and a % pie; "
                    "difficult sets combine a growth-rate line graph, and a pie chart with a ratio table.")
json.dump(order, open(os.path.join(WORK, "di_set.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(meta, open(os.path.join(WORK, "di_set_meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print("written", len(order), Counter(q["key"] for q in order), order_sets)
