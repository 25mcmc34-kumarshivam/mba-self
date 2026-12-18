from qengine import *
from itertools import combinations, product, permutations
NAME, SHORT = "Probability", "probability"
PATTERN = ("PYQ Q11 and Q23 (1–2 marks): a single card from a 52-card pack meeting an either/or condition, and two balls drawn "
           "together from a bag of three colours, both of one colour (nCr ÷ nCr). Medium questions use cards, dice, coins and "
           "bags with 'or', 'and', 'at least one' and complement.")
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
SUITS = ["spades", "clubs", "hearts", "diamonds"]
DECK = [(r, s) for r in RANKS for s in SUITS]
RED = {"hearts", "diamonds"}
def C(n, r): return comb(n, r) if 0 <= r <= n else 0
def pf(x): return fr(F(x))
def deck_p(pred): return F(sum(1 for c in DECK if pred(c)), 52)
def bag(cols): return [c for c, n in cols for _ in range(n)]
def draw_p(cols, k, pred):
    b = list(range(sum(n for _, n in cols))); lab = bag(cols)
    tot = good = 0
    for comb_ in combinations(b, k):
        tot += 1; good += pred([lab[i] for i in comb_])
    return F(good, tot)
def dice_p(n, pred):
    o = list(product(range(1, 7), repeat=n)); return F(sum(1 for x in o if pred(x)), len(o))
def coin_p(n, pred):
    o = list(product("HT", repeat=n)); return F(sum(1 for x in o if pred(x)), len(o))

def build(add):
    for r, s in [("K", "spades"), ("7", "hearts")]:
        add("E1", "One named card", "fraction", f"Priya shuffles a standard deck and turns over the top card. How likely is it to be the {r if r != 'K' else 'king'} of {s}?", pf(F(1, 52)),
            [(pf(F(1, 13)), "counted the whole rank"), (pf(F(1, 4)), "counted the whole suit"), (pf(F(1, 26)), "counted two cards"), (pf(F(4, 52 - 4)), "used odds"), (pf(F(1, 51)), "removed a card")],
            "Only 1 of the 52 cards → 1/52.", dict(k="one"))
    for n, (lo, hi) in [(1, (3, 4)), (1, (2, 5))]:
        cnt = hi - lo + 1
        add("E2", "One die, a range", "fraction", f"A fair die is rolled once. What is the probability of getting a number from {lo} to {hi}, both included?", pf(F(cnt, 6)),
            [(pf(F(cnt - 1, 6)), "left out an end"), (pf(F(cnt + 1, 6)), "counted one extra"), (pf(F(1, 6)), "counted one face"), (pf(F(cnt, 12)), "used 12 outcomes"), (pf(F(6 - cnt, 6)), "gave the complement"), (pf(F(cnt, 5)), "used 5 faces"), (pf(F(cnt + 2, 6)), "counted two extra")],
            f"Faces {lo}–{hi}: {cnt} of 6 → {pf(F(cnt, 6))}.", dict(lo=lo, hi=hi))
    for n in [2, 3]:
        add("E3", "All heads", "fraction", f"{n} fair coins are tossed together. What is the probability that all of them show heads?", pf(F(1, 2 ** n)),
            [(pf(F(1, 2)), "considered one coin"), (pf(F(1, 2 * n)), "multiplied instead of powering"), (pf(F(1, n + 1)), "counted the number of heads as outcomes"), (pf(F(2 ** n - 1, 2 ** n)), "gave the complement"), (pf(F(n, 2 ** n)), "counted exactly one head"), (pf(F(1, 2 ** n + 1)), "added a case"), (pf(F(1, 2 ** (n + 1))), "counted an extra toss")],
            f"{2 ** n} equally likely outcomes, one is all heads → 1/{2 ** n}.", dict(n=n))
    for cols, c in [([("red", 3), ("white", 5)], "white"), ([("black", 4), ("yellow", 6), ("pink", 2)], "pink")]:
        tot = sum(n for _, n in cols); k = dict(cols)[c]
        others = [n for col, n in cols if col != c]
        add("E4", "One ball of a colour", "fraction", f"A box has {', '.join(f'{n} {col}' for col, n in cols)} balls. One ball is picked at random. What is the probability that it is {c}?", pf(F(k, tot)),
            [(pf(F(tot - k, tot)), "gave the complement"), (pf(F(k, tot - k)), "used odds"), (pf(F(1, len(cols))), "treated colours as equally likely"), (pf(F(k, tot + 1)), "miscounted the total"), (pf(F(others[0], tot)), "used another colour")],
            f"{k} {c} of {tot} → {pf(F(k, tot))}.", dict(cols=[list(x) for x in cols], c=c))
    for kind in ["face", "red"]:
        p = F(12, 52) if kind == "face" else F(26, 52)
        q = "a face card (J, Q or K)" if kind == "face" else "a red card"
        wr = [(pf(F(16, 52)), "counted aces as face cards"), (pf(F(3, 52)), "counted one suit"), (pf(1 - p), "gave the complement"), (pf(F(4, 52)), "counted one rank"), (pf(F(12, 40)) if kind == "face" else pf(F(13, 52)), "used the wrong total" if kind == "face" else "counted one red suit")]
        add("E5", "Card category", "fraction", f"In a game, a player wins if the top card of a shuffled 52-card deck is {q}. What is the chance of winning?", pf(p), wr,
            f"{p.numerator * (52 // p.denominator)} favourable of 52 → {pf(p)}.", dict(kind=kind))
    # ---------------- medium ----------------
    for (r1, s1), (r2, s2) in [(("J", "diamonds"), ("A", "spades")), (("10", "clubs"), ("Q", "hearts"))]:
        add("M1", "Either of two named cards", "fraction", f"From a pack of 52 cards one card is pulled out. Find the chance that the card is either the {r1 if r1 != 'J' else 'jack'} of {s1} or the {r2 if r2 != 'A' else 'ace'} of {s2}.", pf(F(2, 52)),
            [(pf(F(1, 52)), "counted one card"), (pf(F(1, 52 * 52)), "multiplied the chances"), (pf(F(8, 52)), "counted both ranks"), (pf(F(2, 13)), "counted both ranks as 13ths"), (pf(F(1, 13)), "counted one rank")],
            "Two distinct cards favourable → 2/52 = 1/26.", dict(k="two"))
    for cols, c in [([("orange", 5), ("purple", 4), ("grey", 3)], "orange"), ([("white", 6), ("black", 3), ("blue", 3)], "black")]:
        tot = sum(n for _, n in cols); k = dict(cols)[c]
        p = F(C(k, 2), C(tot, 2))
        add("M2", "Both of one colour", "fraction", f"Two counters are taken out together from a jar holding {', '.join(f'{n} {col}' for col, n in cols)} counters. What is the probability that both are {c}?", pf(p),
            [(pf(F(k, tot) ** 2), "replaced the first counter"), (pf(F(k, tot)), "considered one draw"), (pf(F(2 * k, tot)), "doubled one draw"), (pf(F(k * (k - 1), tot * tot)), "mixed with and without replacement"), (pf(1 - p), "gave the complement")],
            f"{k}C2/{tot}C2 = {C(k, 2)}/{C(tot, 2)} = {pf(p)}.", dict(cols=[list(x) for x in cols], c=c))
    for tgt in [7, 9]:
        p = dice_p(2, lambda x: sum(x) == tgt)
        add("M3", "Sum of two dice", "fraction", f"Two fair dice are thrown. What is the probability that the total is {tgt}?", pf(p),
            [(pf(F(1, 11)), "treated the 11 totals as equally likely"), (pf(p / 2), "counted unordered pairs"), (pf(F(1, 6)), "assumed 1/6"), (pf(p + F(1, 36)), "counted a pair twice"), (pf(1 - p), "gave the complement")],
            f"{p.numerator * (36 // p.denominator)} of 36 ordered outcomes → {pf(p)}.", dict(tgt=tgt))
    for n in [3, 4]:
        p = coin_p(n, lambda x: "H" in x)
        add("M4", "At least one head", "fraction", f"A fair coin is tossed {n} times. What is the probability of getting at least one head?", pf(p),
            [(pf(F(1, 2 ** n)), "gave all heads"), (pf(F(1, 2)), "considered one toss"), (pf(F(n, 2 ** n)), "gave exactly one head"), (pf(F(n, n + 1)), "counted heads totals as equally likely"), (pf(F(2 ** n - 2, 2 ** n)), "removed both all-heads and all-tails")],
            f"1 − P(no head) = 1 − 1/{2 ** n} = {pf(p)}.", dict(n=n))
    for kind in [("king", "spade"), ("queen", "red")]:
        if kind == ("king", "spade"):
            p = deck_p(lambda c: c[0] == "K" or c[1] == "spades"); q = "a king or a spade"; a_, b_, ab = 4, 13, 1
        else:
            p = deck_p(lambda c: c[0] == "Q" or c[1] in RED); q = "a queen or a red card"; a_, b_, ab = 4, 26, 2
        add("M5", "Overlapping 'or' events", "fraction", f"A magician fans out a full 52-card deck and you pick one card at random. What is the chance your card is {q}?", pf(p),
            [(pf(F(a_ + b_, 52)), "double-counted the overlap"), (pf(F(a_ * b_, 52 * 52)), "multiplied"), (pf(F(ab, 52)), "gave the overlap"), (pf(F(b_, 52)), "used one event"), (pf(1 - p), "gave the complement")],
            f"{a_} + {b_} − {ab} = {a_ + b_ - ab} of 52 → {pf(p)}.", dict(kind=list(kind)))
    for cols in [[("red", 3), ("blue", 5)], [("green", 4), ("yellow", 6)]]:
        (c1, n1), (c2, n2) = cols; tot = n1 + n2
        p = draw_p(cols, 2, lambda d: d.count(c1) == 1)
        add("M6", "One of each colour", "fraction", f"Kiran takes two beads at once from a pouch of {n1} {c1} and {n2} {c2} beads. What is the chance the two beads differ in colour?", pf(p),
            [(pf(F(n1 * n2, tot * tot)), "drew with replacement"), (pf(F(n1 * n2, tot * (tot - 1))), "used ordered draws for one order"), (pf(1 - p), "gave the same-colour case"), (pf(F(n1, tot) + F(n2, tot) - 1 if False else F(1, 2)), "assumed 1/2"), (pf(F(n1 + n2, C(tot, 2))), "added instead of multiplying")],
            f"{n1} × {n2}/{tot}C2 = {n1 * n2}/{C(tot, 2)} = {pf(p)}.", dict(cols=[list(x) for x in cols]))
    for d, kind in [(2, "doublet"), (2, "both even")]:
        p = dice_p(2, (lambda x: x[0] == x[1]) if kind == "doublet" else (lambda x: x[0] % 2 == 0 and x[1] % 2 == 0))
        q = "a doublet (the same number on both)" if kind == "doublet" else "an even number on each die"
        add("M7", "Two-dice event", "fraction", f"A pair of fair dice is rolled. What is the probability of {q}?", pf(p),
            [(pf(F(1, 36)), "counted one outcome"), (pf(F(1, 2)), "considered one die"), (pf(F(12, 36)), "double-counted"), (pf(1 - p), "gave the complement"), (pf(F(6, 12)), "used 12 outcomes")] if kind == "doublet" else
            [(pf(F(1, 2)), "considered one die"), (pf(F(3, 36)), "counted unordered pairs"), (pf(F(1, 6)), "assumed one face"), (pf(1 - p), "gave the complement"), (pf(F(3, 4)), "used 'at least one' instead of 'each'")],
            f"{p.numerator * (36 // p.denominator)} of 36 → {pf(p)}.", dict(kind=kind))
    for n, k in [(3, 2), (4, 2)]:
        p = coin_p(n, lambda x: x.count("H") == k)
        add("M8", "Exactly k heads", "fraction", f"{n} coins are tossed together. What is the probability of getting exactly {k} heads?", pf(p),
            [(pf(F(1, 2 ** n)), "counted one arrangement"), (pf(F(k, n)), "used k/n"), (pf(F(1, n + 1)), "treated head counts as equally likely"), (pf(coin_p(n, lambda x: x.count("H") >= k)), "gave at least k heads"), (pf(1 - p), "gave the complement")],
            f"{n}C{k} = {C(n, k)} of {2 ** n} outcomes → {pf(p)}.", dict(n=n, k=k))
    for lo, hi, m in [(1, 30, 4), (1, 50, 6)]:
        nums = range(lo, hi + 1); cnt = sum(1 for x in nums if x % m == 0)
        add("M9", "Multiple of a number", "fraction", f"A number is chosen at random from 1 to {hi}. What is the probability that it is a multiple of {m}?", pf(F(cnt, hi)),
            [(pf(F(cnt + 1, hi)), "counted one extra"), (pf(F(1, m)), "assumed exactly 1/" + str(m)), (pf(F(cnt, hi - cnt)), "used odds"), (pf(1 - F(cnt, hi)), "gave the complement"), (pf(F(cnt - 1, hi)), "missed one")],
            f"Multiples of {m} up to {hi}: {cnt} → {pf(F(cnt, hi))}.", dict(hi=hi, m=m))
    for cols in [[("red", 4), ("white", 3), ("black", 5)], [("red", 2), ("white", 4), ("black", 6)]]:
        tot = sum(n for _, n in cols)
        p = draw_p(cols, 2, lambda d: d[0] == d[1])
        add("M10", "Both of the same colour", "fraction", f"A drawer has {', '.join(f'{n} {c}' for c, n in cols)} socks. Two socks are pulled out blindly. Find the chance that they match in colour.", pf(p),
            [(pf(sum(F(n, tot) ** 2 for _, n in cols)), "drew with replacement"), (pf(1 - p), "gave different colours"), (pf(F(C(cols[2][1], 2), C(tot, 2))), "counted one colour"), (pf(F(3, C(tot, 2))), "counted colours, not balls"), (pf(F(sum(C(n, 2) for _, n in cols), tot * tot)), "used the wrong total")],
            f"({' + '.join(f'{n}C2' for _, n in cols)})/{tot}C2 = {sum(C(n, 2) for _, n in cols)}/{C(tot, 2)} = {pf(p)}.", dict(cols=[list(x) for x in cols]))
    for word in ["ORANGE", "PENCIL"]:
        v = sum(1 for ch in word if ch in "AEIOU"); n = len(word)
        add("M11", "Letter of a word", "fraction", f"A letter is chosen at random from the word {word}. What is the probability that it is a vowel?", pf(F(v, n)),
            [(pf(F(n - v, n)), "counted consonants"), (pf(F(5, 26)), "used the alphabet"), (pf(F(v, n - v)), "used odds"), (pf(F(v + 1, n)), "counted one extra"), (pf(F(1, n)), "counted one letter")],
            f"{v} vowels in {n} letters → {pf(F(v, n))}.", dict(word=word))
    for cols, c in [([("defective", 3), ("good", 9)], "good"), ([("defective", 4), ("good", 16)], "good")]:
        tot = sum(n for _, n in cols); bad = cols[0][1]
        p = draw_p(cols, 2, lambda d: "defective" in d)
        add("M12", "At least one defective", "fraction", f"A lot of {tot} bulbs has {bad} defective ones. Two bulbs are chosen together. What is the probability that at least one is defective?", pf(p),
            [(pf(F(C(bad, 2), C(tot, 2))), "gave both defective"), (pf(1 - p), "gave none defective"), (pf(F(bad * (tot - bad), C(tot, 2))), "gave exactly one"), (pf(F(2 * bad, tot)), "doubled one draw"), (pf(F(bad, tot)), "considered one draw")],
            f"1 − {tot - bad}C2/{tot}C2 = 1 − {C(tot - bad, 2)}/{C(tot, 2)} = {pf(p)}.", dict(tot=tot, bad=bad))
    for pa, pb in [((2, 3), (3, 5)), ((3, 4), (1, 2))]:
        A, B = F(*pa), F(*pb); p = A * B
        add("M13", "Both independent events", "fraction", f"The probability that Asha solves a puzzle is {pf(A)} and that Ravi solves it is {pf(B)}, independently. What is the probability that both solve it?", pf(p),
            [(pf(A + B - A * B), "gave at least one"), (pf((1 - A) * (1 - B)), "gave neither"), (pf(A * (1 - B) + B * (1 - A)), "gave exactly one"), (pf(F(A.numerator + B.numerator, A.denominator + B.denominator)), "added the fractions wrongly"), (pf(min(A, B)), "took the smaller")],
            f"{pf(A)} × {pf(B)} = {pf(p)}.", dict(pa=list(pa), pb=list(pb)))
    for pa, pb in [((1, 3), (1, 4)), ((2, 5), (1, 2))]:
        A, B = F(*pa), F(*pb); p = 1 - (1 - A) * (1 - B)
        add("M14", "At least one of two hits", "fraction", f"Two archers shoot at a target. Their chances of hitting it are {pf(A)} and {pf(B)}, independently. What is the probability that the target is hit?", pf(p),
            [(pf(A * B), "required both to hit"), (pf((1 - A) * (1 - B)), "gave neither hit"), (pf(A + B), "added without the overlap"), (pf(A * (1 - B) + B * (1 - A)), "gave exactly one hit"), (pf(max(A, B)), "took the larger")],
            f"1 − (1 − {pf(A)})(1 − {pf(B)}) = 1 − {pf((1 - A) * (1 - B))} = {pf(p)}.", dict(pa=list(pa), pb=list(pb)))
    for n_days in [53]:
        pass
    for yrs, kind in [("leap", 53), ("ordinary", 53)]:
        p = F(2, 7) if yrs == "leap" else F(1, 7)
        add("M15", "53 Sundays", "fraction", f"What is the probability that a randomly chosen {yrs} year has 53 Sundays?", pf(p),
            [(pf(F(1, 7)) if yrs == "leap" else pf(F(2, 7)), "used the other kind of year"), (pf(F(53, 365)), "divided days"), (pf(F(1, 52)), "used weeks"), (pf(F(5, 7)) if yrs == "leap" else pf(F(6, 7)), "gave the complement"), (pf(F(1, 2)), "assumed even odds")],
            f"{'2 extra days → 7 pairs, 2 contain Sunday' if yrs == 'leap' else '1 extra day, 1 in 7 is Sunday'} → {pf(p)}.", dict(yrs=yrs))
    for (r, suit_kind) in [("ace", "black"), ("10", "hearts")]:
        if r == "ace": p = deck_p(lambda c: c[0] == "A" and c[1] in ("spades", "clubs")); q = "a black ace"; wr_a = F(4 + 26, 52)
        else: p = deck_p(lambda c: c[0] == "10" and c[1] == "hearts"); q = "the 10 of hearts"; wr_a = F(4 + 13, 52)
        add("M16", "'And' within one card", "fraction", f"Ravi cuts a full deck of 52 at random and looks at the exposed card. What is the chance it is {q}?", pf(p),
            [(pf(wr_a), "used 'or' instead of 'and'"), (pf(F(1, 13)), "counted the rank only"), (pf(F(1, 2)) if r == "ace" else pf(F(1, 4)), "counted the colour/suit only"), (pf(F(1, 13) * F(1, 2) * F(1, 2)), "multiplied too many chances"), (pf(1 - p), "gave the complement")],
            f"{p.numerator * (52 // p.denominator)} card(s) of 52 → {pf(p)}.", dict(r=r))
    for cols, k in [([("red", 5), ("green", 3)], 3), ([("red", 4), ("green", 4)], 3)]:
        (c1, n1), (c2, n2) = cols; tot = n1 + n2
        p = draw_p(cols, k, lambda d: d.count(c1) == 2)
        add("M17", "Three drawn, two of one colour", "fraction", f"Three marbles are taken at random from {n1} {c1} and {n2} {c2} marbles. What is the probability of exactly two {c1}?", pf(p),
            [(pf(F(C(n1, 2), C(tot, 3))), "forgot the third marble"), (pf(F(C(n1, 2) * C(n2, 1), tot ** 3)), "used ordered draws with replacement"), (pf(F(C(n1, 3), C(tot, 3))), "took all three " + c1), (pf(F(C(n1, 2) + C(n2, 1), C(tot, 3))), "added the choices"), (pf(1 - p), "gave the complement")],
            f"{n1}C2 × {n2}C1 / {tot}C3 = {C(n1, 2) * n2}/{C(tot, 3)} = {pf(p)}.", dict(cols=[list(x) for x in cols]))
    for gt in [9, 10]:
        p = dice_p(2, lambda x: sum(x) >= gt)
        add("M18", "Sum at least a value", "fraction", f"Two dice are rolled. What is the probability that the sum is {gt} or more?", pf(p),
            [(pf(dice_p(2, lambda x: sum(x) > gt)), "left out the sum " + str(gt)), (pf(dice_p(2, lambda x: sum(x) == gt)), "counted only the sum " + str(gt)), (pf(F(13 - gt, 11)), "treated totals as equally likely"), (pf(1 - p), "gave the complement"), (pf(p * 2), "doubled")],
            f"{p.numerator * (36 // p.denominator)} of 36 → {pf(p)}.", dict(gt=gt))
    for odds in [(3, 5), (2, 7)]:
        a, b = odds
        add("M19", "Odds to probability", "fraction", f"The odds in favour of an event are {a} : {b}. What is the probability that the event occurs?", pf(F(a, a + b)),
            [(pf(F(a, b)), "used the odds as a probability"), (pf(F(b, a + b)), "gave the event not occurring"), (pf(F(b, a)), "inverted the odds"), (pf(F(a, a + b + 1)), "miscounted the total"), (pf(F(1, a + b)), "counted one share")],
            f"P = {a}/({a} + {b}) = {pf(F(a, a + b))}.", dict(a=a, b=b))
    for n_people in [5, 6]:
        # n people sit in a row at random: probability two particular people are together
        p = F(sum(1 for o in permutations(range(n_people)) if abs(o.index(0) - o.index(1)) == 1), len(list(permutations(range(n_people)))))
        add("M20", "Two people side by side", "fraction", f"{n_people} friends, including Anu and Bela, sit in a row of {n_people} chairs at random. What is the probability that Anu and Bela sit next to each other?", pf(p),
            [(pf(1 - p), "gave not together"), (pf(F(1, n_people)), "assumed 1/n"), (pf(F(2, n_people * (n_people - 1))), "fixed one order only"), (pf(p / 2), "forgot they can swap"), (pf(F(n_people - 1, n_people)), "counted adjacent seats as n − 1 of n"), (pf(F(1, n_people - 1)), "fixed Anu and counted one seat"), (pf(F(n_people - 1, n_people ** 2)), "used n² arrangements")],
            f"Together: 2 × {n_people - 1}! = {2 * factorial(n_people - 1)} of {factorial(n_people)} → {pf(p)}.", dict(n=n_people))
    # ---------------- difficult ----------------
    for cols, k in [([("white", 4), ("black", 6)], 2), ([("white", 5), ("black", 3)], 2)]:
        (c1, n1), (c2, n2) = cols; tot = n1 + n2
        # without replacement, ordered: first c1 second c2
        p = F(n1, tot) * F(n2, tot - 1)
        add("D1", "Order matters without replacement", "fraction", f"A bag has {n1} {c1} and {n2} {c2} balls. Two balls are drawn one after the other without replacement. What is the probability that the first is {c1} and the second is {c2}?", pf(p),
            [(pf(F(n1 * n2, tot * tot)), "replaced the first ball"), (pf(2 * p), "allowed either order"), (pf(F(n1, tot) * F(n2 - 1, tot - 1)), "removed a ball of the wrong colour"), (pf(F(n1 + n2 - 1, tot * (tot - 1))), "added counts"), (pf(1 - p), "gave the complement")],
            f"{n1}/{tot} × {n2}/{tot - 1} = {pf(p)}.", dict(cols=[list(x) for x in cols]))
    for tgt in [6, 8]:
        # two dice, sum tgt, given first die even? conditional
        A = [x for x in product(range(1, 7), repeat=2) if x[0] % 2 == 0]
        p = F(sum(1 for x in A if sum(x) == tgt), len(A))
        add("D2", "Conditional on the first die", "fraction", f"Two dice are thrown. Given that the first die shows an even number, what is the probability that the sum is {tgt}?", pf(p),
            [(pf(dice_p(2, lambda x: sum(x) == tgt)), "ignored the condition"), (pf(F(sum(1 for x in A if sum(x) == tgt), 36)), "kept 36 outcomes"), (pf(F(1, 6)), "assumed 1/6"), (pf(1 - p), "gave the complement"), (pf(p * 2), "doubled")],
            f"18 outcomes with an even first die; {sum(1 for x in A if sum(x) == tgt)} give {tgt} → {pf(p)}.", dict(tgt=tgt))
    for n in [2, 3]:
        # cards: n cards drawn, all hearts? use 2 cards both aces / both kings or queens
        if n == 2: p = F(C(4, 2), C(52, 2)); q = "both are aces"
        else: p = F(C(13, 3), C(52, 3)); q = "all three are spades"
        add("D3", "Several cards of a kind", "fraction", f"{'Two' if n == 2 else 'Three'} cards are drawn together from a pack of 52. What is the probability that {q}?", pf(p),
            [(pf(F(4, 52) ** 2) if n == 2 else pf(F(13, 52) ** 3), "replaced each card"), (pf(F(4, 52)) if n == 2 else pf(F(13, 52)), "considered one card"), (pf(F(2 * 4, 52)) if n == 2 else pf(F(3 * 13, 52)), "added the cards"), (pf(F(1, C(52, n))), "counted one hand"), (pf(1 - p), "gave the complement")],
            f"{'4C2/52C2 = 6/1326' if n == 2 else '13C3/52C3 = 286/22100'} = {pf(p)}.", dict(n=n))
    for word in ["CAT", "SEAT"]:
        n = len(word)
        p = F(1, factorial(n))
        add("D4", "Random arrangement spells the word", "fraction", f"The letters of the word {word} are written on cards, shuffled and laid in a row. What is the probability that they spell {word}?", pf(p),
            [(pf(F(1, n)), "fixed only the first letter"), (pf(F(1, n * n)), "squared n"), (pf(F(n, factorial(n))), "multiplied by n"), (pf(F(1, n ** n)), "allowed repeats"), (pf(1 - p), "gave the complement")],
            f"{n}! = {factorial(n)} equally likely orders, one spells {word} → {pf(p)}.", dict(word=word))
    for n in [1, 2]:
        add("D5", "Impossible event (trap)", "fraction", f"{'A single fair die is' if n == 1 else 'Two fair dice are'} rolled. What is the probability that the {'number shown' if n == 1 else 'total'} is {7 if n == 1 else 13}?", "0",
            [(pf(F(1, 6)) if n == 1 else pf(F(1, 36)), "assumed one outcome"), (pf(F(1, 7)) if n == 1 else pf(F(1, 13)), "used the number as the total"), ("1", "confused impossible with certain"), (pf(F(1, 2)), "assumed even odds"), (pf(F(1, 12)), "used 12 outcomes")],
            f"No outcome gives {7 if n == 1 else 13}, so the probability is 0.", dict(n=n))

def _cnt_draw(cols, k, pred):
    lab = bag([tuple(c) for c in cols]); good = tot = 0
    for idx in combinations(range(len(lab)), k):
        tot += 1; good += pred([lab[i] for i in idx])
    return F(good, tot)
SOLVE = {
    "E1": lambda p: F(sum(1 for c in DECK if c == ("K", "spades")), 52),
    "E2": lambda p: F(sum(1 for f in range(1, 7) if p["lo"] <= f <= p["hi"]), 6),
    "E3": lambda p: F(sum(1 for x in product("HT", repeat=p["n"]) if set(x) == {"H"}), 2 ** p["n"]),
    "E4": lambda p: _cnt_draw(p["cols"], 1, lambda d: d[0] == p["c"]),
    "E5": lambda p: deck_p(lambda c: c[0] in "JQK" and len(c[0]) == 1) if p["kind"] == "face" else deck_p(lambda c: c[1] in RED),
    "M1": lambda p: F(2, 52),
    "M2": lambda p: _cnt_draw(p["cols"], 2, lambda d: d.count(p["c"]) == 2),
    "M3": lambda p: dice_p(2, lambda x: x[0] + x[1] == p["tgt"]),
    "M4": lambda p: coin_p(p["n"], lambda x: x.count("H") >= 1),
    "M5": lambda p: deck_p(lambda c: c[0] == "K" or c[1] == "spades") if p["kind"][0] == "king" else deck_p(lambda c: c[0] == "Q" or c[1] in RED),
    "M6": lambda p: _cnt_draw(p["cols"], 2, lambda d: d[0] != d[1]),
    "M7": lambda p: dice_p(2, lambda x: x[0] == x[1]) if p["kind"] == "doublet" else dice_p(2, lambda x: x[0] % 2 == 0 and x[1] % 2 == 0),
    "M8": lambda p: coin_p(p["n"], lambda x: x.count("H") == p["k"]),
    "M9": lambda p: F(len([x for x in range(1, p["hi"] + 1) if x % p["m"] == 0]), p["hi"]),
    "M10": lambda p: _cnt_draw(p["cols"], 2, lambda d: len(set(d)) == 1),
    "M11": lambda p: F(len([ch for ch in p["word"] if ch in "AEIOU"]), len(p["word"])),
    "M12": lambda p: _cnt_draw([["d", p["bad"]], ["g", p["tot"] - p["bad"]]], 2, lambda d: "d" in d),
    "M13": lambda p: F(*p["pa"]) * F(*p["pb"]),
    "M14": lambda p: sum(F(*p["pa"]) ** a * (1 - F(*p["pa"])) ** (1 - a) * F(*p["pb"]) ** b * (1 - F(*p["pb"])) ** (1 - b) for a in (0, 1) for b in (0, 1) if a or b),
    "M15": lambda p: F(sum(1 for st in range(7) if any((st + d) % 7 == 0 for d in range(366 if p["yrs"] == "leap" else 365) if d >= 364)), 7),
    "M16": lambda p: deck_p(lambda c: c[0] == "A" and c[1] in ("spades", "clubs")) if p["r"] == "ace" else deck_p(lambda c: c == ("10", "hearts")),
    "M17": lambda p: _cnt_draw(p["cols"], 3, lambda d: d.count(p["cols"][0][0]) == 2),
    "M18": lambda p: dice_p(2, lambda x: x[0] + x[1] >= p["gt"]),
    "M19": lambda p: F(p["a"], p["a"] + p["b"]),
    "M20": lambda p: F(sum(1 for o in permutations(range(p["n"])) if abs(o.index(0) - o.index(1)) == 1), factorial(p["n"])),
    "D1": lambda p: (lambda lab: F(sum(1 for i, j in permutations(range(len(lab)), 2) if lab[i] == p["cols"][0][0] and lab[j] == p["cols"][1][0]), len(lab) * (len(lab) - 1)))(bag([tuple(c) for c in p["cols"]])),
    "D2": lambda p: (lambda A: F(sum(1 for x in A if x[0] + x[1] == p["tgt"]), len(A)))([x for x in product(range(1, 7), repeat=2) if x[0] % 2 == 0]),
    "D3": lambda p: (lambda idx: F(sum(1 for h in combinations(idx, 2) if all(DECK[i][0] == "A" for i in h)), C(52, 2)))(range(52)) if p["n"] == 2 else F(C(13, 3), C(52, 3)),
    "D4": lambda p: F(sum(1 for o in permutations(p["word"]) if "".join(o) == p["word"]), factorial(len(p["word"]))),
    "D5": lambda p: dice_p(p["n"], lambda x: sum(x) == (7 if p["n"] == 1 else 13)),
}
