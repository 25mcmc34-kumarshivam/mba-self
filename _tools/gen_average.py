from qengine import *
NAME, SHORT = "Average", "average"
PATTERN = ("PYQ Q10 and Q28 (2 marks): required average for the remaining period, and a new member raising the average "
           "(answer with units: items, kg). Medium questions use total = average × count in new structures: replacement, "
           "wrong entry corrected, overlapping groups, weighted groups, innings and consecutive numbers.")
def I(x):
    x = F(x); assert x.denominator == 1, x; return int(x)
avg = lambda L: F(sum(L), len(L))

def build(add):
    # ---------------- easy ----------------
    for L in [[42, 57, 38, 61, 47], [125, 140, 118, 133, 129, 141]]:
        a = avg(L)
        add("E1", "Mean of a list", "number", f"What is the average of {', '.join(map(str, L[:-1]))} and {L[-1]}?", num(a),
            [(num(F(sum(L), len(L) - 1)), "divided by one less than the count"), (num(F(sum(L), len(L) + 1)), "divided by one more than the count"), (num(sum(L)), "gave the total"),
             (num(F(max(L) + min(L), 2)), "averaged only the largest and smallest"), (num(L[len(L) // 2]), "took the middle value of the list"), (num(L[0]), "took the first value"), (num(max(L)), "took the largest value")], f"Total = {sum(L)}; average = {sum(L)}/{len(L)} = {num(a)}.", dict(L=L))
    for n, a in [(9, 32), (12, 45)]:
        add("E2", "Total from average", "number", f"The average score of {n} players is {a}. What is their total score?", num(n * a),
            [(num(n + a), "added instead of multiplying"), (num(n * a // 10 if n * a % 10 == 0 else (n - 1) * a), "used one player fewer"), (num((n + 1) * a), "used one player more"),
             (num(F(a * 10, n).__floor__()), "divided instead of multiplying"), (num(n * a * 2), "doubled the total")], f"Total = {n} × {a} = {n * a}.", dict(n=n, a=a))
    for L, a in [([14, 19, 23, 17], 18), ([56, 61, 48, 52, 70], 58)]:
        x = I(a * (len(L) + 1) - sum(L))
        add("E3", "Missing value", "number", f"The average of {len(L) + 1} numbers is {a}. {len(L)} of them are {', '.join(map(str, L))}. What is the remaining number?", num(x),
            [(num(a), "took the average as the missing number"), (num(a * len(L) - sum(L) + a * 0 if a * len(L) - sum(L) > 0 else a * len(L) + 2 - sum(L) + 10), "used " + str(len(L)) + " in the total"),
             (num(sum(L) - a * len(L) + a), "subtracted the wrong way"), (num(x + a // 2), "added half the average"), (num(I(avg(L)) if avg(L).denominator == 1 else round(avg(L))), "gave the average of the known numbers")],
            f"Total = {len(L) + 1} × {a} = {a * (len(L) + 1)}; known sum = {sum(L)}; missing = {x}.", dict(L=L, a=a))
    for n1, a1, n2, a2 in [(3, 24, 2, 34), (4, 15, 6, 25)]:
        c = F(n1 * a1 + n2 * a2, n1 + n2)
        add("E4", "Combined average", "number", f"The average of {n1} numbers is {a1} and the average of another {n2} numbers is {a2}. What is the average of all {n1 + n2} numbers?", num(c),
            [(num(F(a1 + a2, 2)), "averaged the two averages"), (num(n1 * a1 + n2 * a2), "gave the total"), (num(F(n1 * a2 + n2 * a1, n1 + n2)), "swapped the group sizes"), (num(a1 + a2), "added the averages"),
             (num(F(n1 * a1 + n2 * a2, n1 + n2 - 1)), "divided by one less")], f"Total = {n1} × {a1} + {n2} × {a2} = {n1 * a1 + n2 * a2}; average = {num(c)}.", dict(n1=n1, a1=a1, n2=n2, a2=a2))
    for a, n in [(13, 7), (24, 9)]:
        L = list(range(a, a + 2 * n, 2))
        add("E5", "Consecutive odd/even numbers", "number", f"What is the average of the {n} consecutive {'odd' if a % 2 else 'even'} numbers starting from {a}?", num(avg(L)),
            [(num(a + n), "added the count to the first number"), (num(L[-1]), "gave the last number"), (num(a + n - 1), "stepped by 1 instead of 2"), (num(avg(L) + 2), "went one step too far"),
             (num(F(a + L[-1] + 2, 2)), "used one number beyond the last"), (num(a + 2 * n), "added twice the count"), (num(F(a + L[-1] - 2, 2)), "stopped one step early")], f"Numbers {a} … {L[-1]}; average = (first + last)/2 = ({a} + {L[-1]})/2 = {num(avg(L))}.", dict(a=a, n=n))
    # ---------------- medium ----------------
    for m, a, k, A in [(10, 32, 15, 44), (8, 45, 12, 55)]:
        need = F(A * (m + k) - m * a, k)
        add("M1", "Required average for the rest", "number", f"A batter averages {a} runs over the first {m} innings of a season. What average must she keep over the next {k} innings so that her season average is {A}?",
            num(need), [(num(A), "kept the target average"), (num(2 * A - a), "balanced the averages without weights"), (num(F(A * (m + k) - m * a, m + k)), "divided by all the innings"),
                        (num(A + (A - a)), "added the gap once"), (num(F(A * k - m * a + A * m, k) + 5), "added 5 for safety"), (num(need + (A - a)), "added the gap again"), (num(A + m), "added the earlier innings to the target")], f"Needed total = {A} × {m + k} = {A * (m + k)}; scored {m * a}; next {k} innings need {num(need)} on average.",
            dict(m=m, a=a, k=k, A=A))
    for n, a, d, u in [(30, 15, -200, "Rs"), (20, 52, F(1, 2), "kg")]:
        if u == "Rs":
            nw = n * 0 + (n + 1) * (a * 1000 + d) - n * a * 1000
            add("M2", "New member lowers the average", "amount", f"The average monthly salary of {n} employees is Rs {a},000. When a trainee joins, the average falls by Rs {-d}. What is the trainee's salary?",
                inr(nw), [(inr(a * 1000 + d), "took the new average as the salary"), (inr(a * 1000 - d * n), "multiplied the fall by " + str(n) + " and added"), (inr(a * 1000 + d * n), "multiplied the fall by " + str(n)),
                          (inr(a * 1000 - (n + 1) * 100), "used Rs 100 per person"), (inr(a * 1000 + d * (n + 2)), "multiplied the fall by " + str(n + 2))],
                f"New total = {n + 1} × {a * 1000 + d} = {(n + 1) * (a * 1000 + d)}; old total = {n * a * 1000}; trainee = {inr(nw)}.", dict(n=n, a=a * 1000, d=d))
        else:
            nw = (n + 1) * (a + d) - n * a
            add("M2", "New member raises the average", "kg", f"A rowing crew of {n} has a mean body weight of {a} kg. Adding the coach to the crew lifts this mean by 500 g. Find the coach's body weight.",
                unit(nw, "kg"), [(unit(a + d, "kg"), "took the new average as the weight"), (unit(a + n * d, "kg"), "multiplied the rise by " + str(n) + " only"), (unit(a + 500, "kg"), "read 500 g as 500 kg"),
                                 (unit(a + 5, "kg"), "read 500 g as 5 kg"), (unit(a - n * d, "kg"), "subtracted the rise")], f"Coach = new average + {n} × rise = {num(a + d)} + {n} × 0.5 = {num(nw)} kg.", dict(n=n, a=a, d=float(d)))
    for n, out, rise in [(8, 55, F(5, 2)), (12, 48, F(3, 2))]:
        nw = out + n * rise
        add("M3", "Replacement", "kg", f"When one member weighing {out} kg in a group of {n} is replaced by a new member, the average weight rises by {num(rise)} kg. What does the new member weigh?",
            unit(nw, "kg"), [(unit(out + rise, "kg"), "added the rise once"), (unit(out - n * rise, "kg"), "subtracted the total rise"), (unit(out + (n + 1) * rise, "kg"), "counted " + str(n + 1) + " members"),
                             (unit(n * rise, "kg"), "gave the total rise only"), (unit(out + (n - 1) * rise, "kg"), "counted " + str(n - 1) + " members"), (unit(out + n, "kg"), "added one kg per member"), (unit(out + 2 * n * rise, "kg"), "doubled the total rise")], f"Total rises by {n} × {num(rise)} = {num(n * rise)} kg; new = {out} + {num(n * rise)} = {num(nw)} kg.",
            dict(n=n, out=out, rise=float(rise)))
    for k, r, d in [(17, 87, 3), (21, 96, 4)]:
        new = r - (k - 1) * d
        add("M4", "Innings raises the average", "number", f"In the {k}th innings of a series a batter scores {r} runs and so raises his average by {d}. What is his average after the {k}th innings?",
            num(new), [(num(new - d), "gave the average before the innings"), (num(F(r, k)), "divided the score by the innings"), (num(r - k * d), "multiplied the rise by " + str(k)), (num(r - d), "subtracted the rise once"),
                       (num(new + d), "added the rise again"), (num(r - (k + 1) * d), "multiplied the rise by " + str(k + 1)), (num(new - 2 * d), "subtracted the rise twice")], f"Let old average x: {k - 1}x + {r} = {k}(x + {d}) → x = {r} − {k} × {d} = {new - d}; new average = {new}.", dict(k=k, r=r, d=d))
    for n, a in [(7, 33), (9, 51)]:
        hi = a + (n - 1)
        add("M5", "Largest of consecutive odd numbers", "number", f"The average of {n} consecutive odd numbers is {a}. What is the largest of them?",
            num(hi), [(num(a - n + 1), "gave the smallest"), (num(a + n), "added the count"), (num(a + (n - 1) // 2), "stepped by 1 instead of 2"), (num(hi + 2), "went one step too far"), (num(a + n * 2), "added twice the count")],
            f"The middle number is the average {a}; there are {(n - 1) // 2} odd numbers above it, so largest = {a} + 2 × {(n - 1) // 2} = {hi}.", dict(n=n, a=a))
    for n, a, wrong, right in [(25, 40, 83, 38), (40, 72, 46, 64)]:
        c = F(n * a - wrong + right, n)
        add("M6", "Wrong entry corrected", "number", f"The average of {n} observations was found to be {a}. Later it was noticed that one value, {right}, had been entered as {wrong}. What is the correct average?",
            num(c), [(num(F(n * a + wrong - right, n)), "corrected in the wrong direction"), (num(a - (wrong - right)), "changed the average by the full error"), (num(F(n * a - wrong + right, n - 1)), "divided by one less"),
                     (num(a), "kept the old average"), (num(F(n * a - wrong, n - 1)), "removed the wrong value only")], f"Correct total = {n} × {a} − {wrong} + {right} = {n * a - wrong + right}; average = {num(c)}.", dict(n=n, a=a, wrong=wrong, right=right))
    for n1, a1, n2, a2 in [(30, 64, 20, 74), (45, 52, 35, 60)]:
        c = F(n1 * a1 + n2 * a2, n1 + n2)
        add("M7", "Average of two sections", "number", f"Section P has {n1} students with an average mark of {a1}; section Q has {n2} students averaging {a2}. What is the average mark of all the students?",
            num(c), [(num(F(a1 + a2, 2)), "averaged the averages"), (num(F(n1 * a2 + n2 * a1, n1 + n2)), "swapped the sizes"), (num(F(n1 * a1 + n2 * a2, max(n1, n2))), "divided by the larger section"),
                     (num(a2 - 1), "took one less than the higher average"), (num(F(n1 * a1 + n2 * a2, n1 + n2 + 1)), "divided by one more"), (num(a2), "took section Q's average"), (num(a1), "took section P's average")], f"Total = {n1 * a1} + {n2 * a2} = {n1 * a1 + n2 * a2}; average = {num(c)}.", dict(n1=n1, a1=a1, n2=n2, a2=a2))
    for a, b, c in [(42, 39, 47), (60, 55, 68)]:
        mid = 4 * b + 4 * c - 7 * a
        add("M8", "Middle value of overlapping groups", "number", f"The average of seven numbers is {a}. The average of the first four is {b} and the average of the last four is {c}. What is the fourth number?",
            num(mid), [(num(4 * b + 4 * c - 8 * a if 4 * b + 4 * c - 8 * a > 0 else 4 * (b + c) - 6 * a), "used 8 numbers in the total"), (num(F(b + c, 2)), "averaged the two group averages"), (num(a), "took the overall average"),
                       (num(7 * a - 4 * b), "gave the sum of the last three"), (num(mid + a - b), "subtracted the wrong group")], f"First four + last four = {4 * b} + {4 * c} = {4 * b + 4 * c}; this counts the fourth twice, so fourth = {4 * b + 4 * c} − {7 * a} = {mid}.",
            dict(a=a, b=b, c=c))
    for a, b, c in [(50, 49, 52), (36, 32, 41)]:
        six = 6 * b + 6 * c - 11 * a
        add("M9", "Common result of two halves", "number", f"The average of 11 results is {a}. The average of the first six is {b} and that of the last six is {c}. What is the sixth result?",
            num(six), [(num(F(b + c, 2)), "averaged the two halves"), (num(6 * b + 6 * c - 12 * a), "used 12 results in the total"), (num(a), "took the overall average"), (num(11 * a - 6 * b), "gave the last five"),
                       (num(six - 2), "miscounted the overlap")], f"6 × {b} + 6 × {c} = {6 * b + 6 * c}; minus 11 × {a} = {11 * a} gives the sixth result = {six}.", dict(a=a, b=b, c=c))
    for n, a, k, b in [(40, 62, 8, 42), (50, 58, 10, 78)]:
        rest = F(n * a - k * b, n - k)
        add("M10", "Excluding a group", "number", f"The average mark of {n} students is {a}. If the {k} students whose average is {b} are left out, what is the average of the rest?",
            num(rest), [(num(F(n * a - k * b, n)), "divided by all " + str(n)), (num(a - (b - a)), "reflected the gap without weights"), (num(a), "kept the same average"), (num(F(n * a - b, n - 1)), "left out only one student"),
                        (num(F(a + b, 2)), "averaged the two averages"), (num(a + k), "added the number left out"), (num(b), "took the excluded group's average")], f"Rest total = {n * a} − {k * b} = {n * a - k * b}; average = {n * a - k * b}/{n - k} = {num(rest)}.", dict(n=n, a=a, k=k, b=b))
    for m, lo, hi in [(7, 1, 100), (6, 50, 150)]:
        L = [x for x in range(lo, hi + 1) if x % m == 0]
        add("M11", "Average of multiples", "number", f"What is the average of all multiples of {m} from {lo} to {hi}?", num(avg(L)),
            [(num(F(lo + hi, 2)), "averaged the end points"), (num(F(L[0] + L[-1] + m, 2)), "used one multiple beyond the last"), (num(len(L)), "gave the number of multiples"), (num(sum(L)), "gave the total"),
             (num(F(L[0] + L[-1], 2) - m), "stepped one multiple back")], f"Multiples {L[0]} … {L[-1]} ({len(L)} of them); average = ({L[0]} + {L[-1]})/2 = {num(avg(L))}.", dict(m=m, lo=lo, hi=hi))
    for n, x, y, d in [(10, 32, 36, 2), (8, 45, 51, 3)]:
        new = F(x + y - n * d, 2)
        add("M12", "Two replaced", "years", f"In a group of {n} friends, two aged {x} and {y} years leave and two new friends join. The average age of the group falls by {d} years. What is the average age of the two new friends?",
            yrs(new), [(yrs(F(x + y, 2) - d), "lowered the leavers' average by " + str(d)), (yrs(x + y - n * d), "gave their total age"), (yrs(F(x + y + n * d, 2)), "added the fall"), (yrs(F(x + y - 2 * d, 2)), "counted 2 people's fall"),
                       (yrs(F(x + y, 2)), "kept the leavers' average")], f"Total falls by {n} × {d} = {n * d}; newcomers total {x + y} − {n * d} = {x + y - n * d}; average {num(new)} years.", dict(n=n, x=x, y=y, d=d))
    for m1, e1, e2, S in [(5, 18000, 21000, 33000), (4, 24000, 27000, 48000)]:
        inc = F(m1 * e1 + (12 - m1) * e2 + S, 12)
        add("M13", "Income from spending and saving", "amount", f"A person's average monthly expenditure is {inr(e1)} for the first {m1} months of a year and {inr(e2)} for the remaining months. If the year's saving is {inr(S)}, what is the average monthly income?",
            inr(inc), [(inr(F(e1 + e2, 2) + F(S, 12)), "averaged the two spending rates"), (inr(F(m1 * e1 + (12 - m1) * e2, 12)), "left out the saving"), (inr(F(m1 * e1 + (12 - m1) * e2 + S, 12 - m1)), "divided by the later months"),
                       (inr(e2 + F(S, 12)), "used the later rate for all months"), (inr(inc + F(S, 12)), "added the saving twice")], f"Year's spending = {m1} × {e1} + {12 - m1} × {e2} = {m1 * e1 + (12 - m1) * e2}; income = that + {S} = {m1 * e1 + (12 - m1) * e2 + S}; per month {inr(inc)}.",
            dict(m1=m1, e1=e1, e2=e2, S=S))
    for X, Y in [(28, 25), (47, 41)]:
        c = 3 * X - 2 * Y
        add("M14", "One of three from two averages", "number", f"The average of p, q and r is {X}. The average of p and q is {Y}. What is r?",
            num(c), [(num(X - Y), "subtracted the averages"), (num(3 * X - Y), "used Y as a total"), (num(2 * X - Y), "used two numbers for the first average"), (num(X + (X - Y)), "added the gap once"),
                     (num(3 * X - 2 * Y + 2), "miscounted by 2")], f"r = 3 × {X} − 2 × {Y} = {c}.", dict(X=X, Y=Y))
    for k1, k2, A in [(2, 3, 33), (3, 4, 38)]:
        third = I(F(3 * A, 1 + F(k1 * k2, k1) / k2 * 0 + F(k2, k1) * 0 + 1 + 0) if False else 0) if False else None
        # first = k1*second = k2*third -> let first = k1*k2*t ... choose t with first = k1*k2*t, second = k2*t, third = k1*t
        t = I(F(3 * A, k1 * k2 + k2 + k1)); first = k1 * k2 * t
        add("M15", "Linked numbers with an average", "number", f"Of three numbers, the first is {k1} times the second and {k2} times the third. Their average is {A}. What is the largest number?",
            num(first), [(num(k2 * t), "gave the second number"), (num(k1 * t), "gave the third number"), (num(3 * A), "gave the total"), (num(k1 * A), "multiplied the average by " + str(k1)), (num(A + k2 * t), "added the average to the second")],
            f"Let first = {k1 * k2}t, second = {k2}t, third = {k1}t: {k1 * k2 + k2 + k1}t = {3 * A} → t = {t}; first = {first}.", dict(k1=k1, k2=k2, A=A))
    for b, g, c in [(62, 70, 65), (48, 60, 52)]:
        add("M16", "Ratio from averages", "ratio", f"The average mark of the boys in a class is {b} and that of the girls is {g}. The class average is {c}. What is the ratio of boys to girls?",
            rat(g - c, c - b), [(rat(c - b, g - c), "reversed the alligation"), (rat(b, g), "used the averages as the ratio"), (rat(g, c), "compared the girls' average with the class"), ("1 : 1", "assumed equal numbers"),
                                (rat(g - b, c - b), "used the full range")], f"Alligation: boys : girls = ({g} − {c}) : ({c} − {b}) = {rat(g - c, c - b)}.", dict(b=b, g=g, c=c))
    for n, a, r in [(10, 40, 38), (12, 55, 54)]:
        two = n * a - (n - 2) * r
        add("M17", "Extremes removed", "number", f"The average of {n} numbers is {a}. When the largest and the smallest are removed, the average of the rest is {r}. What is the sum of the largest and the smallest?",
            num(two), [(num(n * a - (n - 1) * r), "removed only one number"), (num(2 * (a - r)), "doubled the change"), (num(a + r), "added the averages"), (num(F(two, 2)), "gave their average"),
                       (num(n * (a - r)), "multiplied the change by " + str(n))], f"{n} × {a} − {n - 2} × {r} = {n * a} − {(n - 2) * r} = {two}.", dict(n=n, a=a, r=r))
    for k, a, d in [(4, 36, 5), (6, 42, 4)]:
        runs = (k + 1) * (a + d) - k * a
        add("M18", "Runs needed to raise the average", "number", f"A batter has an average of {a} after {k} innings. How many runs must he score in the next innings to raise his average by {d}?",
            num(runs), [(num(a + d), "gave the new average"), (num(a + k * d), "multiplied the rise by " + str(k)), (num((k + 1) * (a + d)), "gave the new total"), (num(runs - d), "subtracted the rise"),
                        (num(a + (k + 2) * d), "multiplied the rise by " + str(k + 2))], f"New total = {k + 1} × {a + d} = {(k + 1) * (a + d)}; old total = {k * a}; needed = {runs}.", dict(k=k, a=a, d=d))
    for a, n in [(30, 5), (47, 7)]:
        nxt = a + 2 * n
        kind = "even" if a % 2 == 0 else "odd"
        add("M19", "Next block of consecutive numbers", "number", f"The average of {n} consecutive {kind} numbers is {a}. What is the average of the next {n} consecutive {kind} numbers?",
            num(nxt), [(num(a + n), "added the count"), (num(a + 2), "moved one step only"), (num(a + n - 1), "stepped by 1"), (num(2 * a), "doubled the average"), (num(a + 4 * n), "added four times the count")],
            f"Each of the next {n} numbers is {2 * n} more than its partner in the first block, so the average rises by {2 * n} to {nxt}.", dict(a=a, n=n))
    for n in [5, 11]:
        a = F(sum(i * i for i in range(1, n + 1)), n)
        add("M20", "Average of squares", "number", f"What is the average of the squares of the first {n} natural numbers?", num(a),
            [(num(F(n + 1, 2) ** 2), "squared the average"), (num(sum(i * i for i in range(1, n + 1))), "gave the total"), (num(F(n * (n + 1), 2)), "gave the sum of the numbers"), (num(n * n), "squared the count"),
             (num(F((n + 1) * (2 * n + 1), 3)), "doubled the formula")], f"Sum of squares = n(n + 1)(2n + 1)/6 = {sum(i * i for i in range(1, n + 1))}; average = (n + 1)(2n + 1)/6 = {num(a)}.", dict(n=n))
    # ---------------- difficult ----------------
    for a, b, th in [(34, 36, 40), (28, 31, 33)]:
        mon = th - 3 * (b - a)
        add("D1", "Overlapping days", "°C", f"The average temperature of Monday, Tuesday and Wednesday was {a}°C, and that of Tuesday, Wednesday and Thursday was {b}°C. Thursday's temperature was {th}°C. What was Monday's temperature?",
            unit(mon, "°C"), [(unit(th - (b - a), "°C"), "used the gap of the averages, not of the totals"), (unit(th + 3 * (b - a), "°C"), "added the difference"), (unit(a - (th - b), "°C"), "used averages as values"),
                              (unit(3 * a - th, "°C"), "subtracted Thursday from the first total"), (unit(mon + 3, "°C"), "miscounted the days")], f"Thu − Mon = 3 × ({b} − {a}) = {3 * (b - a)}; Mon = {th} − {3 * (b - a)} = {mon}°C.", dict(a=a, b=b, th=th))
    for n, a, e in [(30, 45, ((62, 26), (18, 81))), (25, 60, ((47, 74), (95, 59)))]:
        c = F(n * a + sum(r - w for w, r in e), n)
        add("D2", "Two wrong entries", "number", f"The average of {n} values was calculated as {a}. Later two errors were found: {e[0][1]} had been read as {e[0][0]} and {e[1][1]} as {e[1][0]}. What is the correct average?",
            num(c), [(num(F(n * a - sum(r - w for w, r in e), n)), "corrected in the wrong direction"), (num(F(n * a + e[0][1] - e[0][0], n)), "corrected only the first error"), (num(F(n * a + e[1][1] - e[1][0], n)), "corrected only the second error"),
                     (num(a), "kept the average"), (num(F(n * a + sum(r - w for w, r in e), n - 2)), "divided by " + str(n - 2))], f"Net correction = ({e[0][1]} − {e[0][0]}) + ({e[1][1]} − {e[1][0]}) = {sum(r - w for w, r in e)}; correct average = {num(c)}.",
            dict(n=n, a=a, e=[list(x) for x in e]))
    for m, k, kn, m2 in [(40, 35, 10, 38), (32, 26, 12, 30)]:
        N = I(F(kn * (m2 - k), m - m2))
        add("D3", "Unknown group size", "number", f"The average age of the members of a club is {m} years. When {kn} new members with an average age of {k} years join, the average falls to {m2} years. How many members did the club have before?",
            num(N), [(num(N + kn), "gave the new total membership"), (num(F(kn * (m - k), m - m2)), "used the gap from the old average"), (num(kn * (m - m2)), "multiplied instead of dividing"),
                     (num(N // 2), "halved the count"), (num(N - kn), "subtracted the newcomers"), (num(2 * N), "doubled the count"), (num(F(kn * (m2 - k), m - k)), "divided by the gap to the newcomers' average")], f"N × ({m} − {m2}) = {kn} × ({m2} − {k}) → N = {N}.", dict(m=m, k=k, kn=kn, m2=m2))
    for a3, a4, gap, a4b in [(50, 48, 3, 47), (60, 58, 4, 57)]:
        D = 4 * a4 - 3 * a3; E = D + gap; A = 4 * a4 - 4 * a4b + E
        add("D4", "Join, then replace", "kg", f"The average weight of A, B and C is {a3} kg. When D joins them the average becomes {a4} kg. E, who weighs {gap} kg more than D, then replaces A, and the average of B, C, D and E becomes {a4b} kg. What is A's weight?",
            unit(A, "kg"), [(unit(D, "kg"), "gave D's weight"), (unit(E, "kg"), "gave E's weight"), (unit(a3 + gap, "kg"), "added the gap to the first average"), (unit(4 * (a4 - a4b), "kg"), "gave the fall in the total"),
                            (unit(A + gap, "kg"), "added the gap twice")], f"D = 4 × {a4} − 3 × {a3} = {D}; E = {E}; A − E = 4 × ({a4} − {a4b}) = {4 * (a4 - a4b)} → A = {A} kg.", dict(a3=a3, a4=a4, gap=gap, a4b=a4b))
    for n in [20, 15]:
        add("D5", "Average zero (hidden trap)", "number", f"The average of {n} numbers is zero. At most how many of them can be greater than zero?",
            num(n - 1), [(num(n), "forgot that one number must balance the rest"), (num(n // 2), "assumed half must be negative"), ("0", "assumed all must be zero"), (num(n // 2 + 1), "assumed a bare majority"),
                         ("1", "assumed only one can be positive")], f"{n - 1} numbers can be positive if the remaining one is negative enough to bring the total to 0; all {n} cannot be positive.", dict(n=n))

def bfi(cond, lo=-500, hi=200000, step=1):
    s = [x for x in range(lo, hi, step) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
SOLVE = {
    "E1": lambda p: avg(p["L"]),
    "E2": lambda p: sum([p["a"]] * p["n"]),
    "E3": lambda p: bfi(lambda x: (sum(p["L"]) + x) == p["a"] * (len(p["L"]) + 1)),
    "E4": lambda p: avg([p["a1"]] * p["n1"] + [p["a2"]] * p["n2"]),
    "E5": lambda p: avg([p["a"] + 2 * i for i in range(p["n"])]),
    "M1": lambda p: F(bfi(lambda t: (p["m"] * p["a"] + t) == p["A"] * (p["m"] + p["k"]), 0, 5000), p["k"]),
    "M2": lambda p: (inr if p["n"] == 30 else (lambda v: unit(v, "kg")))(F(bfi(lambda x: (p["n"] * p["a"] * 2 + x) == (p["n"] + 1) * (p["a"] + F(p["d"]).limit_denominator(10)) * 2, 0, 10**6)) / 2 if p["n"] != 30 else
                                                                       bfi(lambda x: p["n"] * p["a"] + x == (p["n"] + 1) * (p["a"] + p["d"]), 0, 10**6)),
    "M3": lambda p: unit(F(bfi(lambda x: (-2 * p["out"] + x) == 2 * p["n"] * F(p["rise"]).limit_denominator(10), 0, 10000), 2), "kg"),
    "M4": lambda p: next(x + p["d"] for x in range(0, 500) if (p["k"] - 1) * x + p["r"] == p["k"] * (x + p["d"])),
    "M5": lambda p: next(s + 2 * (p["n"] - 1) for s in range(1, 999, 2) if avg([s + 2 * i for i in range(p["n"])]) == p["a"]),
    "M6": lambda p: F(p["n"] * p["a"] - p["wrong"] + p["right"], p["n"]),
    "M7": lambda p: avg([p["a1"]] * p["n1"] + [p["a2"]] * p["n2"]),
    "M8": lambda p: 4 * p["b"] + 4 * p["c"] - 7 * p["a"],
    "M9": lambda p: 6 * p["b"] + 6 * p["c"] - 11 * p["a"],
    "M10": lambda p: F(p["n"] * p["a"] - p["k"] * p["b"], p["n"] - p["k"]),
    "M11": lambda p: avg([x for x in range(p["lo"], p["hi"] + 1) if x % p["m"] == 0]),
    "M12": lambda p: yrs(F(bfi(lambda t: (p["x"] + p["y"]) - t == p["n"] * p["d"], 0, 500), 2)),
    "M13": lambda p: inr(F(p["m1"] * p["e1"] + (12 - p["m1"]) * p["e2"] + p["S"], 12)),
    "M14": lambda p: bfi(lambda r: 2 * p["Y"] + r == 3 * p["X"]),
    "M15": lambda p: max(next((a, b, c) for c in range(1, 300) for b in [p["k2"] * c // p["k1"]] for a in [p["k2"] * c] if a == p["k1"] * b and a + b + c == 3 * p["A"])),
    "M16": lambda p: next((x, y) for x in range(1, 50) for y in range(1, 50) if x * p["b"] + y * p["g"] == (x + y) * p["c"] and gcd(x, y) == 1),
    "M17": lambda p: p["n"] * p["a"] - (p["n"] - 2) * p["r"],
    "M18": lambda p: bfi(lambda x: p["k"] * p["a"] + x == (p["k"] + 1) * (p["a"] + p["d"]), 0, 2000),
    "M19": lambda p: avg([p["a"] - (p["n"] - 1) + 2 * i for i in range(p["n"], 2 * p["n"])]),
    "M20": lambda p: avg([i * i for i in range(1, p["n"] + 1)]),
    "D1": lambda p: unit(next(m for m in range(-50, 100) for t in [3 * p["a"] - m] if t + p["th"] == 3 * p["b"]), "°C"),
    "D2": lambda p: F(p["n"] * p["a"] - p["e"][0][0] + p["e"][0][1] - p["e"][1][0] + p["e"][1][1], p["n"]),
    "D3": lambda p: bfi(lambda N: N * p["m"] + p["kn"] * p["k"] == (N + p["kn"]) * p["m2"], 1, 1000),
    "D4": lambda p: unit(next(A for A in range(1, 300) for D in [4 * p["a4"] - 3 * p["a3"]] if (3 * p["a3"] - A) + D + D + p["gap"] == 4 * p["a4b"]), "kg"),
    "D5": lambda p: max(k for k in range(p["n"] + 1) if k < p["n"]),
}
