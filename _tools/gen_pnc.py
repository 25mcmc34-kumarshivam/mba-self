from qengine import *
from itertools import combinations, permutations, product
NAME, SHORT = "Permutation & Combination", "pnc"
PATTERN = ("PYQ Q31 (2 marks): choose a committee from two groups with an 'at least' condition, adding the cases case by case "
           "(nCr × nCr). Medium questions use selection with conditions, arrangements of letters and people, digits, "
           "together/apart rules and the factorial basics.")
def C(n, r): return comb(n, r) if 0 <= r <= n else 0
def P(n, r): return factorial(n) // factorial(n - r) if 0 <= r <= n else 0
def cnt(it, pred=lambda x: True): return sum(1 for x in it if pred(x))
def ppl(m, w): return ["M"] * m + ["W"] * w

def build(add):
    add = with_slips(add)
    for n in [5, 6]:
        add("E1", "Arrange n distinct objects", "number", f"In how many ways can {n} different books be arranged in a row on a shelf?", num(factorial(n)),
            [(num(n * n), "squared n"), (num(factorial(n - 1)), "used (n − 1)!"), (num(2 ** n), "used 2ⁿ"), (num(n * (n + 1) // 2), "added 1 to n")],
            f"{n}! = {factorial(n)}.", dict(n=n))
    for n, r in [(8, 2), (10, 3)]:
        add("E2", "Choose r from n", "number", f"In how many ways can {r} students be chosen from {n} for a quiz team?", num(C(n, r)),
            [(num(P(n, r)), "counted order"), (num(n * r), "multiplied n and r"), (num(C(n, r - 1)), "chose one fewer"), (num(factorial(r)), "used r!")],
            f"{n}C{r} = {C(n, r)}.", dict(n=n, r=r))
    for n, r in [(7, 3), (6, 2)]:
        add("E3", "Ordered selection", "number", f"From {n} runners, in how many ways can the first {r} places be awarded?", num(P(n, r)),
            [(num(C(n, r)), "ignored order"), (num(n ** r), "allowed repeats"), (num(n * r), "multiplied n and r"), (num(factorial(n)), "arranged all n")],
            f"{n}P{r} = {P(n, r)}.", dict(n=n, r=r))
    for n in [8, 10]:
        add("E4", "Handshakes", "number", f"At a meeting, each of {n} people shakes hands once with every other person. How many handshakes take place?", num(C(n, 2)),
            [(num(n * (n - 1)), "counted each handshake twice"), (num(n * n), "squared n"), (num(n - 1), "counted one person"), (num(C(n, 2) + n), "added n")],
            f"{n}C2 = {C(n, 2)}.", dict(n=n))
    for a, b in [(4, 3), (5, 6)]:
        add("E5", "Multiplication principle", "number", f"A café offers {a} sandwiches and {b} drinks. In how many ways can a customer choose one sandwich and one drink?", num(a * b),
            [(num(a + b), "added the choices"), (num(C(a + b, 2)), "chose any two items"), (num(a ** b), "used powers"), (num(a * b * 2), "counted both orders")],
            f"{a} × {b} = {a * b}.", dict(a=a, b=b))
    # ---------------- medium ----------------
    for m, w, k, need, who in [(6, 5, 4, 2, "women"), (8, 4, 5, 2, "women")]:
        tot = sum(C(w, i) * C(m, k - i) for i in range(need, k + 1))
        add("M1", "Committee with an 'at least' rule", "number", f"A club has {m} male and {w} female members. A {k}-member panel must include at least {need} {who}. How many panels are possible?", num(tot),
            [(num(C(m + w, k)), "ignored the condition"), (num(C(w, need) * C(m, k - need)), "took only the exact case"), (num(C(w, need) * C(m + w - need, k - need)), "chose the rest from everyone (double count)"), (num(sum(C(w, i) * C(m, k - i) for i in range(need + 1, k + 1))), "left out the exact case")],
            f"Add cases: " + " + ".join(f"{w}C{i}×{m}C{k - i}" for i in range(need, k + 1)) + f" = {tot}.", dict(m=m, w=w, k=k, need=need))
    for word in ["MANGO", "TABLE"]:
        n = len(word)
        add("M2", "Letters of a word, all distinct", "number", f"How many different arrangements can be made of all the letters of the word {word}?", num(factorial(n)),
            [(num(factorial(n - 1)), "fixed one letter"), (num(n ** n), "allowed repeats"), (num(C(n, 2)), "chose two letters"), (num(factorial(n) // 2), "halved")],
            f"{n} distinct letters → {n}! = {factorial(n)}.", dict(word=word))
    for word in ["LETTER", "BANANA"]:
        n = len(word); from collections import Counter
        cc = Counter(word); den = 1
        for v in cc.values(): den *= factorial(v)
        add("M3", "Letters with repeats", "number", f"How many distinct arrangements are there of the letters of {word}?", num(factorial(n) // den),
            [(num(factorial(n)), "ignored the repeated letters"), (num(factorial(n) // max(factorial(v) for v in cc.values())), "divided for one repeat only"), (num(factorial(len(cc))), "used distinct letters only"), (num(factorial(n) // den * 2), "doubled")],
            f"{n}!/({' × '.join(f'{v}!' for v in cc.values() if v > 1)}) = {factorial(n) // den}.", dict(word=word))
    for n in [5, 6]:
        tog = 2 * factorial(n - 1)
        add("M4", "Two people together", "number", f"In how many ways can {n} people sit in a row if two particular people must sit side by side?", num(tog),
            [(num(factorial(n - 1)), "forgot the pair can swap"), (num(factorial(n)), "ignored the condition"), (num(factorial(n) - tog), "gave the 'apart' count"), (num(2 * factorial(n - 2)), "used (n − 2)!")],
            f"Glue the pair: ({n} − 1)! × 2 = {tog}.", dict(n=n))
    for n in [5, 6]:
        apart = factorial(n) - 2 * factorial(n - 1)
        add("M5", "Two people never together", "number", f"{n} friends stand in a queue. In how many ways can they stand if two of them refuse to stand next to each other?", num(apart),
            [(num(2 * factorial(n - 1)), "gave the together count"), (num(factorial(n)), "ignored the condition"), (num(factorial(n) - factorial(n - 1)), "forgot the pair can swap"), (num(factorial(n - 2)), "removed the two")],
            f"Total {factorial(n)} − together {2 * factorial(n - 1)} = {apart}.", dict(n=n))
    for digs, k in [((1, 2, 3, 4, 5), 3), ((2, 3, 5, 7, 8, 9), 3)]:
        add("M6", "Numbers from digits, no repeat", "number", f"How many {k}-digit numbers can be formed from the digits {', '.join(map(str, digs))} if no digit repeats?", num(P(len(digs), k)),
            [(num(len(digs) ** k), "allowed repeats"), (num(C(len(digs), k)), "ignored order"), (num(factorial(len(digs))), "used all digits"), (num(P(len(digs), k - 1)), "formed one digit fewer")],
            f"{len(digs)}P{k} = {P(len(digs), k)}.", dict(digs=list(digs), k=k))
    for digs, k in [((0, 1, 2, 3, 4), 3), ((0, 2, 4, 6, 8, 9), 3)]:
        v = cnt(permutations(digs, k), lambda t: t[0] != 0)
        add("M7", "Numbers with a zero among the digits", "number", f"How many {k}-digit numbers with no repeated digit can be made from {', '.join(map(str, digs))}?", num(v),
            [(num(P(len(digs), k)), "let 0 lead"), (num(P(len(digs) - 1, k)), "dropped 0 altogether"), (num((len(digs) - 1) * len(digs) ** (k - 1)), "allowed repeats after the first"), (num(C(len(digs), k)), "ignored order")],
            f"First digit: {len(digs) - 1} choices (not 0); then {len(digs) - 1}P{k - 1} = {P(len(digs) - 1, k - 1)} → {v}.", dict(digs=list(digs), k=k))
    for n in [6, 8]:
        add("M8", "Circular seating", "number", f"In how many ways can {n} people be seated around a round table?", num(factorial(n - 1)),
            [(num(factorial(n)), "treated it as a row"), (num(factorial(n - 1) // 2), "treated it as a necklace"), (num(factorial(n - 2)), "fixed two people"), (num(n * (n - 1)), "multiplied two choices")],
            f"Fix one person: ({n} − 1)! = {factorial(n - 1)}.", dict(n=n))
    for n in [8, 10]:
        add("M9", "Diagonals of a polygon", "number", f"How many diagonals does a polygon with {n} sides have?", num(C(n, 2) - n),
            [(num(C(n, 2)), "counted the sides as diagonals"), (num(n * (n - 3)), "forgot to halve"), (num(n - 3), "counted from one vertex"), (num(C(n, 3)), "counted triangles")],
            f"{n}C2 − {n} = {C(n, 2)} − {n} = {C(n, 2) - n}.", dict(n=n))
    for n, col in [(10, 4), (12, 5)]:
        v = C(n, 3) - C(col, 3)
        add("M10", "Triangles with collinear points", "number", f"There are {n} points in a plane, of which {col} lie on one straight line and no other three are in a line. How many triangles can be formed?", num(v),
            [(num(C(n, 3)), "ignored the collinear points"), (num(C(n - col, 3)), "dropped the collinear points"), (num(C(n, 3) - col), "subtracted the points, not the triples"), (num(C(n, 2) - C(col, 2)), "counted lines")],
            f"{n}C3 − {col}C3 = {C(n, 3)} − {C(col, 3)} = {v}.", dict(n=n, col=col))
    for n, k, must in [(10, 4, 1), (9, 5, 2)]:
        v = C(n - must, k - must)
        add("M11", "Particular people must be included", "number", f"A team of {k} is to be chosen from {n} players. In how many ways can it be done if {'one particular player is' if must == 1 else 'two particular players are'} always included?", num(v),
            [(num(C(n, k)), "ignored the condition"), (num(C(n - must, k)), "excluded them instead"), (num(C(n, k - must)), "did not remove them from the pool"), (num(C(n, k) - v), "gave the 'not included' count")],
            f"Choose the rest: {n - must}C{k - must} = {v}.", dict(n=n, k=k, must=must))
    for n, k, ex in [(10, 4, 1), (12, 3, 2)]:
        v = C(n - ex, k)
        add("M12", "Particular people kept out", "number", f"In how many ways can a group of {k} be chosen from {n} people if {'one particular person refuses' if ex == 1 else 'two particular people refuse'} to join?", num(v),
            [(num(C(n, k)), "ignored the refusals"), (num(C(n - ex, k - ex)), "included them"), (num(C(n, k) - ex), "subtracted people, not groups"), (num(P(n - ex, k)), "counted order")],
            f"{n - ex}C{k} = {v}.", dict(n=n, k=k, ex=ex))
    for b, g in [(4, 3), (5, 4)]:
        # boys and girls alternate in a row (b = g + 1)
        v = factorial(b) * factorial(g)
        add("M13", "Alternate seating", "number", f"{b} boys and {g} girls sit in a row so that no two girls are side by side and no two boys are side by side. How many arrangements are possible?", num(v),
            [(num(factorial(b + g)), "ignored the rule"), (num(2 * v), "allowed a girl to start"), (num(factorial(b) + factorial(g)), "added"), (num(factorial(b)), "arranged the boys only")],
            f"Pattern B G B G … B fixed; {b}! × {g}! = {v}.", dict(b=b, g=g))
    for word, vow in [("ORANGE", "AEIOU"), ("PLANET", "AEIOU")]:
        n = len(word); v = sum(1 for ch in word if ch in vow)
        tog = factorial(n - v + 1) * factorial(v)
        add("M14", "Vowels together", "number", f"In how many arrangements of the letters of {word} do all the vowels come together?", num(tog),
            [(num(factorial(n - v + 1)), "forgot to arrange the vowels"), (num(factorial(n)), "ignored the condition"), (num(factorial(n) - tog), "gave 'not all together'"), (num(factorial(n - v) * factorial(v)), "forgot the vowel block is a unit")],
            f"Treat the {v} vowels as one block: {n - v + 1}! × {v}! = {tog}.", dict(word=word))
    for k, opts in [(3, 4), (5, 3)]:
        add("M15", "Each choice independent", "number", f"A test has {k} questions, each with {opts} options. In how many ways can all the questions be answered?", num(opts ** k),
            [(num(k ** opts), "swapped base and power"), (num(k * opts), "multiplied"), (num(P(opts, k) if k <= opts else C(k + opts, k)), "did not allow repeats"), (num(opts ** k - 1), "removed one")],
            f"{opts} choices each → {opts}^{k} = {opts ** k}.", dict(k=k, opts=opts))
    for n, k in [(6, 4), (8, 5)]:
        add("M16", "nCr = nC(n − r)", "number", f"If ⁿC{k} = ⁿC{n - k}, what is n? (Given ⁿC{k} = ⁿC{n - k} and {k} ≠ {n - k}.)", num(n),
            [(num(k), "gave r"), (num(n - k), "gave n − r"), (num(abs(2 * k - n)), "took the difference"), (num(k * (n - k)), "multiplied")],
            f"ⁿCr = ⁿCs with r ≠ s → n = r + s = {k} + {n - k} = {n}.", dict(n=n, k=k))
    for m, w, k_m, k_w in [(5, 4, 2, 2), (6, 5, 3, 2)]:
        v = C(m, k_m) * C(w, k_w)
        add("M17", "Exact mix from two groups", "number", f"From {m} engineers and {w} designers, a project team of {k_m} engineers and {k_w} designers is to be chosen. How many teams are possible?", num(v),
            [(num(C(m + w, k_m + k_w)), "pooled both groups"), (num(C(m, k_m) + C(w, k_w)), "added the choices"), (num(P(m, k_m) * P(w, k_w)), "counted order"), (num(C(m, k_w) * C(w, k_m)), "swapped the group sizes")],
            f"{m}C{k_m} × {w}C{k_w} = {C(m, k_m)} × {C(w, k_w)} = {v}.", dict(m=m, w=w, k_m=k_m, k_w=k_w))
    for n in [5, 6]:
        v = 2 ** n - 1
        add("M18", "At least one item chosen", "number", f"In how many ways can a person invite one or more of {n} friends to dinner?", num(v),
            [(num(2 ** n), "included inviting nobody"), (num(factorial(n)), "arranged the friends"), (num(n), "invited one at a time"), (num(C(n, 2)), "invited two")],
            f"Each friend in or out: 2^{n} − 1 (none) = {v}.", dict(n=n))
    for word in ["MONDAY", "FRIEND"]:
        n = len(word)
        v = factorial(n - 1)
        add("M19", "Fixed first letter", "number", f"How many arrangements of the letters of {word} begin with {word[0]}?", num(v),
            [(num(factorial(n)), "did not fix the first letter"), (num(factorial(n - 2)), "fixed two letters"), (num(n * factorial(n - 1)), "multiplied by n"), (num(C(n, 2)), "chose two letters")],
            f"Fix {word[0]}: arrange the other {n - 1} letters → {n - 1}! = {v}.", dict(word=word))
    for m, w, k in [(7, 5, 3), (6, 6, 4)]:
        v = C(m + w, k) - C(m, k)
        add("M20", "At least one woman (complement)", "number", f"A group of {k} is chosen from {m} men and {w} women. In how many ways can it be done so that the group has at least one woman?", num(v),
            [(num(C(m + w, k)), "ignored the condition"), (num(w * C(m + w - 1, k - 1)), "fixed one woman (double count)"), (num(C(m, k)), "gave the all-men count"), (num(C(w, 1) * C(m, k - 1)), "took exactly one woman")],
            f"All groups − all-men groups = {C(m + w, k)} − {C(m, k)} = {v}.", dict(m=m, w=w, k=k))
    # ---------------- difficult ----------------
    for m, w, k, maxw in [(6, 4, 4, 1), (7, 3, 5, 1)]:
        v = sum(C(w, i) * C(m, k - i) for i in range(0, maxw + 1))
        add("D1", "At most one from a group", "number", f"A {k}-person board is chosen from {m} directors and {w} investors. At most {maxw} investor may be on the board. How many boards are possible?", num(v),
            [(num(C(w, 1) * C(m, k - 1)), "took exactly one investor"), (num(C(m, k)), "took no investor"), (num(C(m + w, k) - v), "gave the opposite case"), (num(C(m + w, k)), "ignored the condition")],
            f"0 investors: {m}C{k} = {C(m, k)}; 1 investor: {w} × {m}C{k - 1} = {w * C(m, k - 1)} → {v}.", dict(m=m, w=w, k=k, maxw=maxw))
    for digs in [(1, 2, 3, 4, 5), (2, 3, 4, 5, 6)]:
        v = cnt(permutations(digs, 3), lambda t: t[2] % 2 == 0)
        ev = sum(1 for d in digs if d % 2 == 0)
        add("D2", "Even numbers from digits", "number", f"How many 3-digit even numbers with distinct digits can be formed from {', '.join(map(str, digs))}?", num(v),
            [(num(P(len(digs), 3)), "ignored 'even'"), (num(ev * len(digs) ** 2), "allowed repeats"), (num(P(len(digs), 3) - v), "counted odd numbers"), (num(ev * C(len(digs) - 1, 2)), "ignored order of the first two")],
            f"Last digit even: {ev} ways; first two from the remaining {len(digs) - 1}: {P(len(digs) - 1, 2)} → {v}.", dict(digs=list(digs)))
    for n, k in [(7, 3), (8, 3)]:
        # choose k from n in a row so that no two chosen are adjacent
        v = cnt(combinations(range(n), k), lambda c: all(c[i + 1] - c[i] > 1 for i in range(k - 1)))
        add("D3", "No two chosen adjacent", "number", f"{n} chairs stand in a row. In how many ways can {k} chairs be chosen so that no two chosen chairs are next to each other?", num(v),
            [(num(C(n, k)), "ignored the condition"), (num(C(n - 1, k)), "removed one chair only"), (num(C(n, k) - v), "gave the opposite case"), (num(P(n - k + 1, k)), "counted order")],
            f"Gaps method: C({n} − {k} + 1, {k}) = C({n - k + 1}, {k}) = {v}.", dict(n=n, k=k))
    for word in ["SCHOOL", "LETTER"]:
        from collections import Counter
        perms = set(permutations(word)); first = word[0]
        v = len(perms)
        # arrangements where the two identical letters are together
        rep = [ch for ch, c in Counter(word).items() if c == 2][0]
        tog = sum(1 for p_ in perms if rep * 2 in "".join(p_))
        add("D4", "Repeated letters kept together", "number", f"In how many distinct arrangements of {word} do the two {rep}'s appear next to each other?", num(tog),
            [(num(v), "ignored the condition"), (num(v - tog), "gave the 'apart' count"), (num(2 * tog), "swapped identical letters"), (num(factorial(len(word) - 1)), "ignored the other repeats")],
            f"Glue {rep}{rep} into one block and arrange the {len(word) - 1} units, dividing for any other repeats → {tog}.", dict(word=word))
    for n in [4, 5]:
        add("D5", "Choosing none or all (trap)", "number", f"From {n} different items, add the number of ways to choose none of them to the number of ways to choose all of them. What total do you get?", "2",
            [("0", "took nC0 as 0"), ("1", "counted only one of them"), (num(n), "took nCn as n"), (num(2 * n), "took both as n")],
            f"{n}C0 = 1 and {n}C{n} = 1, so the sum is 2.", dict(n=n))

def _word_perms(w): return set(permutations(w))
SOLVE = {
    "E1": lambda p: cnt(permutations(range(p["n"]))),
    "E2": lambda p: cnt(combinations(range(p["n"]), p["r"])),
    "E3": lambda p: cnt(permutations(range(p["n"]), p["r"])),
    "E4": lambda p: cnt(combinations(range(p["n"]), 2)),
    "E5": lambda p: cnt(product(range(p["a"]), range(p["b"]))),
    "M1": lambda p: cnt(combinations(ppl(p["m"], p["w"]) and range(p["m"] + p["w"]), p["k"]), lambda c: sum(1 for i in c if i >= p["m"]) >= p["need"]),
    "M2": lambda p: len(_word_perms(p["word"])),
    "M3": lambda p: len(_word_perms(p["word"])),
    "M4": lambda p: cnt(permutations(range(p["n"])), lambda o: abs(o.index(0) - o.index(1)) == 1),
    "M5": lambda p: cnt(permutations(range(p["n"])), lambda o: abs(o.index(0) - o.index(1)) != 1),
    "M6": lambda p: cnt(permutations(p["digs"], p["k"])),
    "M7": lambda p: cnt(permutations(p["digs"], p["k"]), lambda t: t[0] != 0),
    "M8": lambda p: cnt(permutations(range(p["n"])), lambda o: o[0] == 0),
    "M9": lambda p: cnt(combinations(range(p["n"]), 2), lambda e: (e[1] - e[0]) % p["n"] not in (1, p["n"] - 1)),
    "M10": lambda p: cnt(combinations(range(p["n"]), 3), lambda t: not all(i < p["col"] for i in t)),
    "M11": lambda p: cnt(combinations(range(p["n"]), p["k"]), lambda c: all(i in c for i in range(p["must"]))),
    "M12": lambda p: cnt(combinations(range(p["n"]), p["k"]), lambda c: all(i not in c for i in range(p["ex"]))),
    "M13": lambda p: cnt(permutations(ppl(p["b"], 0) and range(p["b"] + p["g"])), lambda o: all((o[i] < p["b"]) != (o[i + 1] < p["b"]) for i in range(len(o) - 1))),
    "M14": lambda p: sum(1 for q in _word_perms(p["word"]) if (lambda idx: max(idx) - min(idx) == len(idx) - 1)([i for i, ch in enumerate(q) if ch in "AEIOU"])),
    "M15": lambda p: cnt(product(range(p["opts"]), repeat=p["k"])),
    "M16": lambda p: next(n for n in range(1, 40) if n >= max(p["k"], p["n"] - p["k"]) and C(n, p["k"]) == C(n, p["n"] - p["k"]) and p["k"] != p["n"] - p["k"] and n == p["k"] + (p["n"] - p["k"])),
    "M17": lambda p: cnt(product(combinations(range(p["m"]), p["k_m"]), combinations(range(p["w"]), p["k_w"]))),
    "M18": lambda p: cnt(product((0, 1), repeat=p["n"]), lambda x: any(x)),
    "M19": lambda p: sum(1 for q in _word_perms(p["word"]) if q[0] == p["word"][0]),
    "M20": lambda p: cnt(combinations(range(p["m"] + p["w"]), p["k"]), lambda c: any(i >= p["m"] for i in c)),
    "D1": lambda p: cnt(combinations(range(p["m"] + p["w"]), p["k"]), lambda c: sum(1 for i in c if i >= p["m"]) <= p["maxw"]),
    "D2": lambda p: cnt(permutations(p["digs"], 3), lambda t: t[2] % 2 == 0),
    "D3": lambda p: cnt(combinations(range(p["n"]), p["k"]), lambda c: all(c[i + 1] - c[i] > 1 for i in range(p["k"] - 1))),
    "D4": lambda p: (lambda rep: sum(1 for q in _word_perms(p["word"]) if rep * 2 in "".join(q)))([ch for ch in set(p["word"]) if p["word"].count(ch) == 2][0]),
    "D5": lambda p: cnt(combinations(range(p["n"]), 0)) + cnt(combinations(range(p["n"]), p["n"])),
}
