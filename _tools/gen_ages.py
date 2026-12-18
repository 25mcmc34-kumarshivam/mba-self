from qengine import *
NAME, SHORT = "Ages", "ages"
PATTERN = ("PYQ Q6 and Q32 (2 marks): a chained relation (operations on one age give another) and a constant-difference "
           "'n years ago k times' problem; options in years. Medium questions use these two ideas in new structures, plus ratio-shift, "
           "sum/product and average-of-family questions that CET asks in other slots.")

def bf(cond, lo=1, hi=160):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s; return s[0]
def bf2(cond, lo=1, hi=120):
    s = [(x, y) for x in range(lo, hi) for y in range(lo, hi) if cond(x, y)]; assert len(s) == 1, s; return s[0]

def build(add):
    # ---------------- easy ----------------
    for S, d in [(56, 8), (73, 17)]:
        a = (S + d) // 2
        add("E1", "Sum and difference", "years", f"The ages of two cousins add up to {S} years, and one is {d} years older than the other. How old is the elder cousin?",
            yrs(a), [(yrs(a - d), "gave the younger cousin's age"), (yrs(S // 2), "split the sum equally"), (yrs(S - d), "subtracted the gap from the sum and stopped"),
                     (yrs(a + d), "added the gap twice")], f"Elder = ({S} + {d}) ÷ 2 = {a} years.", dict(S=S, d=d))
    for a, b, S in [(4, 5, 63), (7, 3, 80)]:
        k = S // (a + b); e = max(a, b) * k
        add("E2", "Ratio and sum", "years", f"Two colleagues' present ages are in the ratio {a} : {b} and total {S} years. What is the age of the older colleague?",
            yrs(e), [(yrs(min(a, b) * k), "gave the younger colleague's age"), (yrs(k), "stopped at one ratio part"), (yrs(S - k), "subtracted one part from the total"),
                     (yrs(max(a, b) * k + k), "took one part too many")], f"One part = {S} ÷ {a + b} = {k}; older = {max(a, b)} × {k} = {e} years.", dict(a=a, b=b, S=S))
    for s, k, n in [(9, 4, 6), (12, 3, 5)]:
        f = s * k + n
        add("E3", "Multiple, then future age", "years", f"A girl is {s} years old and her father is {k} times as old. How old will the father be {n} years from now?",
            yrs(f), [(yrs(s * k), "gave his present age"), (yrs((s + n) * k), "multiplied the girl's future age by " + str(k)), (yrs(s * k - n), "went back instead of forward"),
                     (yrs(s + n), "gave the girl's future age")], f"Father now = {k} × {s} = {s * k}; in {n} years = {f}.", dict(s=s, k=k, n=n))
    for m, a, b in [(14, 11, 16), (21, 18, 27)]:
        c = 3 * m - a - b
        add("E4", "Average to total", "years", f"Three siblings have an average age of {m} years. Two of them are {a} and {b} years old. How old is the third sibling?",
            yrs(c), [(yrs(m), "took the average as the missing age"), (yrs(2 * m - a - b + m // 2 if 2 * m - a - b + m // 2 != c else c + 3), "used two siblings in the total"),
                     (yrs(3 * m - a), "subtracted only one known age"), (yrs((a + b) // 2), "averaged the two known ages")],
            f"Total = 3 × {m} = {3 * m}; third = {3 * m} − {a} − {b} = {c} years.", dict(m=m, a=a, b=b))
    for x, ago, d in [(30, 5, 7), (44, 9, 12)]:
        y = x + ago - d
        add("E5", "Past age to present", "years", f"{ago} years ago Kiran was {x} years old. Her brother is {d} years younger than her. What is the brother's present age?",
            yrs(y), [(yrs(x - d), "used Kiran's age of " + str(ago) + " years ago"), (yrs(x + ago), "gave Kiran's present age"), (yrs(x + ago + d), "added the gap instead of subtracting"),
                     (yrs(x - ago - d), "went back " + str(ago) + " more years")], f"Kiran now = {x} + {ago} = {x + ago}; brother = {x + ago} − {d} = {y}.", dict(x=x, ago=ago, d=d))
    # ---------------- medium ----------------
    for a, b, n, c, d in [(3, 5, 8, 2, 3), (5, 7, 4, 3, 4)]:
        k = bf(lambda k: (a * k + n) * d == (b * k + n) * c, 1, 60); A, B = a * k, b * k
        add("M1", "Ratio shift (future)", "years", f"The present ages of Anil and Bina are in the ratio {a} : {b}. After {n} years the ratio will be {c} : {d}. What is Bina's present age?",
            yrs(B), [(yrs(A), "gave Anil's age"), (yrs(B + n), "gave Bina's age after " + str(n) + " years"), (yrs(k), "stopped at one ratio part"),
                     (yrs(b * n), "multiplied the ratio term by the years"), (yrs(B - n), "gave Bina's age " + str(n) + " years ago"), (yrs(A + n), "gave Anil's future age")], f"({a}k + {n}) : ({b}k + {n}) = {c} : {d} gives k = {k}; Bina = {b} × {k} = {B} years.",
            dict(a=a, b=b, n=n, c=c, d=d))
    for D, n, k in [(18, 6, 3), (24, 4, 4)]:
        y = D // (k - 1) - n; e = y + D
        add("M2", "Constant difference, future multiple", "years", f"Two sisters differ in age by {D} years. {n} years from now the elder will be {k} times as old as the younger. What is the elder sister's present age?",
            yrs(e), [(yrs(y), "gave the younger sister's age"), (yrs(e + n), "gave the elder's age " + str(n) + " years from now"), (yrs(D * k // (k - 1)), "ignored the " + str(n) + "-year shift"),
                     (yrs(e - 2 * n), "shifted the years the wrong way"), (yrs(D), "gave the age gap"), (yrs(y + n), "gave the younger sister's future age"), (yrs(e - n), "gave the elder's age " + str(n) + " years ago")], f"In {n} years: elder − younger = {D} and elder = {k} × younger, so younger = {D}/{k - 1} = {D // (k - 1)} then; now younger = {y}, elder = {e}.",
            dict(D=D, n=n, k=k))
    for g, a, b, c, d in [(78, 6, 3, 12, 0), (75, 5, 7, 4, 0)]:
        sis = g; gs = (g - a) // b
        sv = gs - c
        add("M3", "Chained relation", "years",
            f"If {a} is subtracted from a grandfather's age and the result is divided by {b}, we get the age of his grandson. The grandson is {c} years older than his sister, who is {sv} years old. How old is the grandfather?",
            yrs(g), [(yrs(gs * b), "forgot to add back " + str(a)), (yrs(gs * b - a), "subtracted " + str(a) + " instead of adding"), (yrs(sv * b + a), "used the sister's age"),
                     (yrs((gs + a) * b), "added " + str(a) + " before multiplying")], f"Grandson = {sv} + {c} = {gs}; grandfather = {gs} × {b} + {a} = {g} years.", dict(a=a, b=b, c=c, sv=sv))
    for S, n, k in [(60, 6, 5), (70, 5, 4)]:
        s = bf(lambda x: (S - x - n) == k * (x - n) and x > n, 1, S)
        add("M4", "Sum now, multiple in the past", "years", f"A father and son together are {S} years old. {n} years ago the father was {k} times as old as the son. What is the son's present age?",
            yrs(s), [(yrs(S - s), "gave the father's age"), (yrs(s - n), "gave the son's age " + str(n) + " years ago"), (yrs(S // (k + 1)), "ignored the time shift"),
                     (yrs(s + n), "shifted forward instead of back")], f"Let son = x: {S} − x − {n} = {k}(x − {n}) → x = {s}.", dict(S=S, n=n, k=k))
    for a, b in [(24, 30), (15, 28)]:
        P, d = a * b, b - a
        add("M5", "Product and difference", "years", f"The product of the ages of two friends is {P} and the elder is {d} years older. How old is the elder friend?",
            yrs(b), [(yrs(a), "gave the younger friend's age"), (yrs(isqrt(P)), "took the square root of the product"), (yrs(a + b), "gave the sum"),
                     (yrs(b + d), "added the gap again")], f"Try factor pairs of {P} that differ by {d}: {a} × {b}. Elder = {b}.", dict(P=P, d=d))
    for k1, k2, S in [(2, 3, 50), (3, 2, 63)]:
        C = S // (k1 * k2 + k2 + 1); B = k2 * C; A = k1 * B
        add("M6", "Chain of multiples", "years", f"Asha is {k1} times as old as Bela, and Bela is {k2} times as old as Chitra. Together they are {S} years old. How old is Bela?",
            yrs(B), [(yrs(A), "gave Asha's age"), (yrs(C), "gave Chitra's age"), (yrs(S // 3), "split the total equally"), (yrs(S // (k1 + k2 + 1)), "added the multipliers instead of chaining them")],
            f"Chitra = x, Bela = {k2}x, Asha = {k1 * k2}x; {k1 * k2 + k2 + 1}x = {S} → x = {C}; Bela = {B}.", dict(k1=k1, k2=k2, S=S))
    for n, m, t in [(5, 20, 3), (4, 24, 2)]:
        baby = n * m + n * t - n * m - 0  # placeholder replaced below
        # family of n, average m, t years ago; a baby born since; average now still m -> baby = (n+1)m - n(m+t)
        baby = (n + 1) * m - n * (m + t)
        add("M7", "Average of a family with a new member", "years", f"{t} years ago the average age of a family of {n} members was {m} years. A baby has been born since then, and the average age of the family today is still {m} years. How old is the baby?",
            yrs(baby), [(yrs(t), "assumed the baby is " + str(t)), (yrs(m - n * t // n), "subtracted one member's growth"), (yrs((n + 1) * m - n * m), "forgot the members grew " + str(t) + " years older"),
                     (yrs(n * t), "gave the total growth of the old members")], f"Old members now total {n} × ({m} + {t}) = {n * (m + t)}; family now totals {n + 1} × {m} = {(n + 1) * m}; baby = {baby}.",
            dict(n=n, m=m, t=t))
    for a, b, c, d, n in [(2, 3, 4, 5, 5), (1, 2, 3, 5, 6)]:
        x = bf(lambda x: (a * x + 2 * n) * d == (b * x + 2 * n) * c, 1, 100); A, B = a * x + n, b * x + n
        add("M8", "Ratios before and after", "years", f"{n} years ago the ages of P and Q were in the ratio {a} : {b}. {n} years from now they will be in the ratio {c} : {d}. What is the sum of their present ages?",
            yrs(A + B), [(yrs((a + b) * x), "gave the sum " + str(n) + " years ago"), (yrs(A + B + 2 * n), "gave the sum " + str(n) + " years from now"), (yrs(B), "gave Q's age only"),
                     (yrs(A + B - n), "shifted only one person")], f"{n} years ago: {a}x and {b}x. ({a}x + {2 * n}) : ({b}x + {2 * n}) = {c} : {d} → x = {x}. Present ages {A} and {B}; sum {A + B}.",
            dict(a=a, b=b, c=c, d=d, n=n))
    for F0, k in [(28, 3), (36, 4)]:
        s = F0 // (k - 1)
        add("M9", "Age at birth", "years", f"A mother was {F0} years old when her son was born. Today she is {k} times as old as her son. How old is the son today?",
            yrs(s), [(yrs(k * s), "gave the mother's present age"), (yrs(F0 // k), "divided the age at birth by " + str(k)), (yrs(F0 // (k + 1)), "divided by " + str(k + 1)),
                     (yrs(F0 - s), "subtracted from the age at birth"), (yrs(F0), "gave the mother's age at the birth"), (yrs(F0 // 2), "halved the age at birth")], f"Gap = {F0}. Mother = {k}s and {k}s − s = {F0} → s = {s}.", dict(F0=F0, k=k))
    for a, k1, b, k2 in [(5, 3, 5, 2), (4, 4, 6, 2)]:
        d = bf(lambda x: (x + 1000) and True, 1, 2) if False else None
        md = bf2(lambda M, D: M - a == k1 * (D - a) and M + b == k2 * (D + b) and D > a, 1, 120)
        add("M10", "Two multiples at two times", "years", f"{a} years ago a mother was {k1} times as old as her daughter. {b} years from now she will be {k2} times as old as her daughter. What is the mother's present age?",
            yrs(md[0]), [(yrs(md[1]), "gave the daughter's age"), (yrs(md[0] - a), "gave the mother's age " + str(a) + " years ago"), (yrs(md[0] + b), "gave the mother's age " + str(b) + " years from now"),
                         (yrs(k1 * md[1]), "applied the first multiple to today's ages")], f"M − {a} = {k1}(D − {a}) and M + {b} = {k2}(D + {b}) → D = {md[1]}, M = {md[0]}.",
            dict(a=a, k1=k1, b=b, k2=k2))
    for k, n, m in [(4, 10, 2), (3, 15, 2)]:
        b = bf(lambda B: B % k == 0 and (B + n) == m * (B // k + n), 1, 160)
        add("M11", "Fraction of an age", "years", f"Ravi's present age is one-{['', '', 'half', 'third', 'fourth'][k]} of his uncle's. After {n} years the uncle will be {m} times as old as Ravi. What is the uncle's present age?",
            yrs(b), [(yrs(b // k), "gave Ravi's age"), (yrs(b + n), "gave the uncle's age after " + str(n) + " years"), (yrs(k * n), "multiplied the years by " + str(k)),
                     (yrs(b - n), "went back instead of forward"), (yrs(k * n + n), "multiplied the years and added them"), (yrs(b // k + n), "gave Ravi's age after " + str(n) + " years"), (yrs(b + 2 * n), "added " + str(n) + " years twice"), (yrs(k * (b // k + n)), "multiplied Ravi's future age by " + str(k))], f"Ravi = x, uncle = {k}x; {k}x + {n} = {m}(x + {n}) → x = {b // k}; uncle = {b}.", dict(k=k, n=n, m=m))
    for c, g, S in [(3, 3, 42), (4, 2, 48)]:
        y = (S - g * c * (c - 1) // 2) // c
        add("M12", "Children born at equal gaps", "years", f"{c} children were born at intervals of {g} years each. The sum of their present ages is {S} years. How old is the youngest child?",
            yrs(y), [(yrs(y + (c - 1) * g), "gave the eldest child's age"), (yrs(S // c), "gave the average age"), (yrs(y + g), "gave the second child's age"),
                     (yrs((S - g * c) // c), "subtracted the gap from every child"), (yrs(y - g), "started one gap too low"), (yrs(S // c - g), "took the average minus one gap"), (yrs((S - g) // c), "subtracted only one gap"), (yrs(g * c), "multiplied the gap by the number of children")], f"Ages y, y + {g}, …: {c}y + {g * c * (c - 1) // 2} = {S} → y = {y}.", dict(c=c, g=g, S=S))
    for k, n, m in [(3, 5, 2), (4, 6, 3)]:
        sol = bf2(lambda Mn, s: Mn == k * s and Mn + n == m * (s + 2 * n), 1, 140)
        add("M13", "Age vs sum of two sons", "years", f"A man is {k} times as old as his two sons together. {n} years from now he will be {m} times as old as the two sons together. How old is the man now?",
            yrs(sol[0]), [(yrs(sol[1]), "gave the sons' combined age"), (yrs(sol[0] + n), "gave his age " + str(n) + " years from now"), (yrs(k * (sol[1] + n)), "added " + str(n) + " years for only one son"),
                          (yrs(m * (sol[1] + 2 * n)), "used the future relation for the present"), (yrs(sol[0] - n), "gave his age " + str(n) + " years ago"), (yrs(sol[1] + 2 * n), "gave the sons' combined age then")], f"Sons now total s, man {k}s; {k}s + {n} = {m}(s + {2 * n}) (each son gains {n}) → s = {sol[1]}; man = {sol[0]}.",
            dict(k=k, n=n, m=m))
    for p, S in [(25, 54), (40, 72)]:
        b = bf(lambda B: (B * (100 + p)) % 100 == 0 and B + B * (100 + p) // 100 == S, 1, 100)
        add("M14", "Percentage older", "years", f"Meena is {p}% older than her cousin, and their ages add up to {S} years. How old is the cousin?",
            yrs(b), [(yrs(S - b), "gave Meena's age"), (yrs(S // 2), "split the total equally"), (yrs(S * (100 - p) // 200 if S * (100 - p) % 200 == 0 else S * 100 // (200 + p) + 1), "took the cousin as " + str(p) + "% younger"),
                     (yrs(b - b * p // 100 if b * p % 100 == 0 else b - 3), "applied the percentage to the cousin twice")],
            f"Cousin = x, Meena = {num(F(100 + p, 100))}x; {num(F(200 + p, 100))}x = {S} → x = {b}.", dict(p=p, S=S))
    for n, a, b in [(10, 3, 4), (6, 5, 7)]:
        x = bf(lambda x: 2 * (a * x - n) == (b * x - n), 1, 60)
        add("M15", "Ratio now, half in the past", "years", f"The present ages of Gopal and Hari are in the ratio {a} : {b}. {n} years ago Gopal was half as old as Hari. What is the total of their present ages?",
            yrs((a + b) * x), [(yrs((a + b) * x - 2 * n), "gave the total " + str(n) + " years ago"), (yrs(b * x), "gave Hari's age only"), (yrs((a + b) * n), "multiplied the ratio sum by " + str(n)),
                               (yrs((a + b) * x + 2 * n), "gave the total " + str(n) + " years ahead")], f"2({a}x − {n}) = {b}x − {n} → x = {x}; total = {a + b} × {x} = {(a + b) * x}.",
            dict(n=n, a=a, b=b))
    for m, t, c in [(25, 6, 1), (24, 5, 2)]:
        avg = F(2 * (m + t) + c, 3)
        add("M16", "Average after marriage", "years", f"At the time of their marriage the average age of a husband and wife was {m} years. {t} years later they have a child aged {c}. What is the average age of the family now?",
            yrs(avg), [(yrs(F(2 * m + c, 3)), "did not age the couple"), (yrs(m + t), "left out the child"), (yrs(F(2 * (m + t) + c, 2)), "divided by 2 instead of 3"),
                       (yrs(F(2 * m + 2 * t + c + t, 3)), "aged the child by " + str(t) + " too"), (yrs(m), "kept the marriage average"), (yrs(m + t - 1), "subtracted one year for the child"), (yrs(F(2 * (m + t), 3)), "left the child out of the total but divided by 3")], f"Couple now = 2 × ({m} + {t}) = {2 * (m + t)}; family = {2 * (m + t) + c}; average = {num(avg)}.",
            dict(m=m, t=t, c=c))
    for d, k, S in [(4, 2, 44), (6, 3, 41)]:
        C = (S - d) // (2 * k + 1); B = k * C; A = B + d
        add("M17", "Older by, multiple of", "years", f"Arun is {d} years older than Balu, and Balu is {k} times as old as Charu. Their ages total {S} years. How old is Balu?",
            yrs(B), [(yrs(A), "gave Arun's age"), (yrs(C), "gave Charu's age"), (yrs((S - d) // 3), "ignored the multiple"), (yrs(B + d), "added the gap to Balu"), (yrs(A + C), "gave Arun and Charu together"), (yrs(S // 3), "split the total equally")],
            f"Charu = x, Balu = {k}x, Arun = {k}x + {d}; {2 * k + 1}x + {d} = {S} → x = {C}; Balu = {B}.", dict(d=d, k=k, S=S))
    for n, k in [(5, 3), (8, 2)]:
        a = n * (k + 1) // (k - 1)
        add("M18", "Future equals multiple of past", "years", f"{n} years from now Sunil's age will be {k} times what it was {n} years ago. What is his present age?",
            yrs(a), [(yrs(a + n), "gave his age " + str(n) + " years from now"), (yrs(a - n), "gave his age " + str(n) + " years ago"), (yrs(n * k), "multiplied the years by " + str(k)),
                     (yrs(n * (k + 1)), "used one shift only"), (yrs(a + 2 * n), "shifted forward twice"), (yrs(2 * n), "doubled the years"), (yrs(n * k + n), "multiplied, then added the years"), (yrs(a * k), "multiplied the present age by " + str(k)), (yrs(a + n * k), "added " + str(k) + " times the years")], f"x + {n} = {k}(x − {n}) → x = {a}.", dict(n=n, k=k))
    for f0, s0 in [(73, 37), (62, 26)]:
        D = f0 - s0
        add("M19", "Reversed digits", "years", f"A father's age has the same two digits as his son's age, reversed. The father is {D} years older than the son, and the sum of the two digits is {sum(map(int, str(f0)))}. How old is the father?",
            yrs(f0), [(yrs(s0), "gave the son's age"), (yrs(f0 - 9), "took the digit gap as one less"), (yrs(f0 + 9), "took the digit gap as one more"),
                      (yrs(int(str(f0)[0] * 2)), "repeated the tens digit")], f"10a + b − (10b + a) = 9(a − b) = {D} → a − b = {D // 9}; a + b = {sum(map(int, str(f0)))} → father = {f0}.", dict(D=D, s=sum(map(int, str(f0)))))
    for d, ago in [(12, 4), (16, 6)]:
        y = d + ago; e = y + d  # elder = 2 x younger, 'ago' years ago? set: ago years ago elder was 2x younger -> y - ago = d
        add("M20", "Twice as old, in the past", "years", f"A brother is {d} years older than his sister. {ago} years ago he was exactly twice her age. How old is the sister now?",
            yrs(y), [(yrs(e), "gave the brother's age"), (yrs(d), "gave her age " + str(ago) + " years ago"), (yrs(d - ago), "shifted the wrong way"), (yrs(2 * d), "doubled the gap")],
            f"{ago} years ago: B − S = {d} and B = 2S → S = {d} then; now S = {d} + {ago} = {y}.", dict(d=d, ago=ago))
    # ---------------- difficult ----------------
    for r, ago, S, after in [((3, 4, 5), 6, 54, 4), ((2, 3, 4), 5, 66, 7)]:
        k = (S + 3 * ago) // sum(r); C = r[2] * k
        add("D1", "Ratio + past sum + future", "years", f"The present ages of X, Y and Z are in the ratio {r[0]} : {r[1]} : {r[2]}. {ago} years ago the sum of their ages was {S} years. How old will Z be {after} years from now?",
            yrs(C + after), [(yrs(C), "gave Z's present age"), (yrs(r[2] * S // sum(r) + after), "applied the ratio to the past total"), (yrs(r[2] * (S + ago) // sum(r) + after if (S + ago) % sum(r) == 0 else C + after - ago), "added " + str(ago) + " years once instead of thrice"),
                             (yrs(C + after - ago), "shifted from the past age"), (yrs(C + after + ago), "added the past gap as well"), (yrs(C - ago), "gave Z's age " + str(ago) + " years ago"), (yrs((S + 3 * ago) // 3 + after), "split the present total equally")], f"Present total = {S} + 3 × {ago} = {S + 3 * ago}; part = {k}; Z = {C}; in {after} years {C + after}.",
            dict(r=list(r), ago=ago, S=S, after=after))
    for me, you in [(40, 28), (45, 30)]:
        y0, y1 = 2 * you - me, 2 * me - you
        add("D2", "'When I was your age' puzzle", "years", f"A teacher tells a student: 'When I was as old as you are now, you were {y0}. When you become as old as I am now, I shall be {y1}.' How old is the teacher now?",
            yrs(me), [(yrs(you), "gave the student's age"), (yrs((y0 + y1) // 2 + 1 if (y0 + y1) // 2 != me else me + 2), "averaged the two numbers given"), (yrs(y1 - y0), "subtracted the two numbers"),
                      (yrs(y1 - (me - you)), "went back one gap from " + str(y1)), (yrs((y0 + y1) // 2), "averaged the two numbers given"), (yrs(y1), "gave the teacher's future age")], f"Gap g: you − g = {y0}, me + g = {y1}, me = you + g → 3g = {y1} − {y0} → g = {me - you}; teacher = {me}.",
            dict(y0=y0, y1=y1))
    for n, m, d in [(11, 25, 3), (10, 30, 4)]:
        c = m + d; S = n * m
        # rest average = m - 1 ; captain c, keeper c + d? Use: keeper = captain + d? keep: rest avg = m-1, excluded 2: captain c and player c - d
        two = S - (n - 2) * (m - 1); cap = (two + d) // 2
        add("D3", "Average with two removed", "years", f"The average age of a team of {n} players is {m} years. The captain is {d} years older than the vice-captain. If the ages of these two are excluded, the average age of the rest is 1 year less than the team's average. How old is the captain?",
            yrs(cap), [(yrs(cap - d), "gave the vice-captain's age"), (yrs((S - (n - 2) * m + d) // 2), "kept the same average for the rest"), (yrs(two), "gave the two ages together"),
                       (yrs((S - (n - 1) * (m - 1) + d) // 1 if False else cap + d), "added the gap twice"), (yrs(two // 2), "split the two ages equally"), (yrs(m), "took the team average"), (yrs(m + d), "added the gap to the average")], f"Team total {S}; rest {n - 2} × {m - 1} = {(n - 2) * (m - 1)}; the two = {two}; captain = ({two} + {d}) ÷ 2 = {cap}.",
            dict(n=n, m=m, d=d))
    for a, b, n in [(36, 20, 4), (30, 18, 6)]:
        P, Q = a * b, (a - n) * (b - n)
        add("D4", "Products of ages at two times", "years", f"The product of the present ages of two brothers is {P}. {n} years ago the product of their ages was {Q}. What is the sum of their present ages?",
            yrs(a + b), [(yrs(a + b - 2 * n), "gave the sum " + str(n) + " years ago"), (yrs((P - Q) // n), "forgot the n² term"), (yrs(a - b), "gave the difference"), (yrs(a), "gave the elder's age")],
            f"(a − {n})(b − {n}) = ab − {n}(a + b) + {n * n} → {Q} = {P} − {n}(a + b) + {n * n} → a + b = {a + b}.", dict(P=P, Q=Q, n=n))
    for x, n in [(50, 10), (48, 12)]:
        p1, p2 = F(x, x - n) * 100, F(x, x + n) * 100
        add("D5", "Percentages of past and future ages", "years", f"A man's present age is {num(p1)}% of what it was {n} years ago and {num(p2)}% of what it will be {n} years from now. What is his present age?",
            yrs(x), [(yrs(x - n), "gave his age " + str(n) + " years ago"), (yrs(x + n), "gave his age " + str(n) + " years from now"), (yrs(F(p1 * n, p1 - 100) + n if False else x + 2 * n), "shifted by twice the gap"),
                     (yrs(n * 100 // (int(p1) - 100) if int(p1) != p1 else x // 2), "used only one percentage without solving"), (yrs(2 * n), "doubled the gap"), (yrs(x - n // 2), "shifted by half the gap")], f"x = {num(p1 / 100)}(x − {n}) → x = {x}; check: {x}/{x + n} = {num(p2)}%.",
            dict(p1=float(p1), p2=float(p2), n=n))

def _r(p, k): return p[k]
SOLVE = {
    "E1": lambda p: yrs(bf(lambda e: 2 * e - p["d"] == p["S"])),
    "E2": lambda p: yrs(max(bf2(lambda x, y: x + y == p["S"] and x * p["b"] == y * p["a"], 1, 100))),
    "E3": lambda p: yrs(p["s"] * p["k"] + p["n"]),
    "E4": lambda p: yrs(bf(lambda c: (p["a"] + p["b"] + c) == 3 * p["m"])),
    "E5": lambda p: yrs(p["x"] + p["ago"] - p["d"]),
    "M1": lambda p: yrs(next(p["b"] * k for k in range(1, 50) if (p["a"] * k + p["n"]) * p["d"] == (p["b"] * k + p["n"]) * p["c"])),
    "M2": lambda p: yrs(bf2(lambda e, y: e - y == p["D"] and e + p["n"] == p["k"] * (y + p["n"]))[0]),
    "M3": lambda p: yrs(bf(lambda g: g > p["a"] and (g - p["a"]) % p["b"] == 0 and (g - p["a"]) // p["b"] == p["sv"] + p["c"])),
    "M4": lambda p: yrs(bf2(lambda f, s: f + s == p["S"] and f - p["n"] == p["k"] * (s - p["n"]) and s > p["n"])[1]),
    "M5": lambda p: yrs(bf2(lambda x, y: x * y == p["P"] and x - y == p["d"])[0]),
    "M6": lambda p: yrs(bf2(lambda b, c: b == p["k2"] * c and p["k1"] * b + b + c == p["S"])[0]),
    "M7": lambda p: yrs(bf(lambda x: p["n"] * (p["m"] + p["t"]) + x == (p["n"] + 1) * p["m"], 0)),
    "M8": lambda p: yrs(sum(bf2(lambda P, Q: (P - p["n"]) * p["b"] == (Q - p["n"]) * p["a"] and (P + p["n"]) * p["d"] == (Q + p["n"]) * p["c"] and P > p["n"]))),
    "M9": lambda p: yrs(bf(lambda s: s + p["F0"] == p["k"] * s)),
    "M10": lambda p: yrs(bf2(lambda M, D: M - p["a"] == p["k1"] * (D - p["a"]) and M + p["b"] == p["k2"] * (D + p["b"]) and D > p["a"])[0]),
    "M11": lambda p: yrs(bf2(lambda R, U: U == p["k"] * R and U + p["n"] == p["m"] * (R + p["n"]))[1]),
    "M12": lambda p: yrs(bf(lambda y: sum(y + i * p["g"] for i in range(p["c"])) == p["S"])),
    "M13": lambda p: yrs(bf2(lambda Mn, s: Mn == p["k"] * s and Mn + p["n"] == p["m"] * (s + 2 * p["n"]), 1, 140)[0]),
    "M14": lambda p: yrs(bf(lambda c: c * (200 + p["p"]) == 100 * p["S"])),
    "M15": lambda p: yrs(sum(bf2(lambda g, h: g * p["b"] == h * p["a"] and 2 * (g - p["n"]) == h - p["n"]))),
    "M16": lambda p: yrs(F(2 * p["m"] + 2 * p["t"] + p["c"], 3)),
    "M17": lambda p: yrs(bf2(lambda b, c: b == p["k"] * c and (b + p["d"]) + b + c == p["S"])[0]),
    "M18": lambda p: yrs(bf(lambda x: x + p["n"] == p["k"] * (x - p["n"]))),
    "M19": lambda p: yrs(next(10 * a + b for a in range(1, 10) for b in range(1, 10) if 9 * (a - b) == p["D"] and a + b == p["s"])),
    "M20": lambda p: yrs(bf2(lambda b, s: b - s == p["d"] and b - p["ago"] == 2 * (s - p["ago"]))[1]),
    "D1": lambda p: yrs(next(p["r"][2] * k for k in range(1, 40) if sum(p["r"]) * k - 3 * p["ago"] == p["S"]) + p["after"]),
    "D2": lambda p: yrs(bf2(lambda t, s: t > s and s - (t - s) == p["y0"] and t + (t - s) == p["y1"])[0]),
    "D3": lambda p: yrs(bf2(lambda c, v: c - v == p["d"] and p["n"] * p["m"] - c - v == (p["n"] - 2) * (p["m"] - 1))[0]),
    "D4": lambda p: yrs(sum(bf2(lambda a, b: a >= b and a * b == p["P"] and (a - p["n"]) * (b - p["n"]) == p["Q"]))),
    "D5": lambda p: yrs(bf(lambda x: x > p["n"] and abs(x / (x - p["n"]) * 100 - p["p1"]) < 1e-6 and abs(x / (x + p["n"]) * 100 - p["p2"]) < 1e-6)),
}
