"""Odd One Out: words, letter groups, numbers, pairs.
Number and letter sets are SEARCHED: a set is used only if, among a whole list of common properties, no other property splits it 4 to 1 in favour of another member."""
import re
from itertools import combinations
from collections import Counter
from lrkit import Kit, clean, nums
NAME = "Odd One Out"; SHORT = "odd"; KIT = K = Kit(18); add = K.add; R = K.rule; rng = K.rng
EASY_TEXT = "Find what four of them share."
PATTERN = ("2024 Slot 1 LR: five numbered items with the options in another order: words (2 of 5), letter groups (2 of 5, one with capitals inside), numbers near squares (1 of 5). "
           "Number pairs, word pairs and letter-number groups follow the syllabus.")
SOLVER = "Number and letter sets: the solver tests the printed items against a list of common properties, and every property that splits them 4 to 1 must point to the key. Words: it looks them up in a hand-made table of classes, so facts of language are checked by hand only"
def put(d, concept, items, odd, common, note, fmt):
    it = items[:]; rng.shuffle(it); st = "Choose the odd one out.<br/>"+"&nbsp;&nbsp; ".join(f"{i}) {x}" for i, x in enumerate(it, 1))
    add(d, concept, st, odd, [(x, common(x) if callable(common) else common) for x in it if x != odd], note, fmt)
def items(m): return [x.strip() for x in re.split(r"(?:^| )\d\) ", clean(m.string).split("out.")[1]) if x.strip()]
# ---------- words: class table
CLS = {"citrus fruits": "Orange Lemon Lime Grapefruit", "wind instruments": "Flute Shehnai Trumpet Clarinet", "birds that cannot fly": "Ostrich Penguin Emu Kiwi", "rivers": "Ganga Godavari Krishna Narmada",
 "parts of a plant": "Root Stem Leaf Flower", "units of length": "Metre Mile Inch Yard", "male animals": "Stallion Bull Ram Cock", "homes made by animals themselves": "Nest Burrow Web Hive", "animals with a backbone": "Frog Snake Sparrow Trout",
 "words for walking": "Stroll March Stride Trudge", "cereals": "Wheat Rice Maize Barley", "organs inside the body": "Liver Kidney Lung Heart", "cutting tools": "Saw Axe Chisel Scissors", "words for a group of animals": "Herd Flock Pack Swarm",
 "states with a sea coast": "Gujarat Odisha Kerala Goa", "words that mean to say loudly": "Shout Yell Scream Bawl", "oceans": "Pacific Atlantic Indian Arctic", "solid shapes": "Cube Cone Cylinder Sphere", "colours of the rainbow": "Violet Indigo Orange Green", "months with 31 days": "March May July August"}
CLS = {k: v.split() for k, v in CLS.items()}
def words(d, concept, cat, odd, note):
    assert odd not in CLS[cat]; put(d, concept, CLS[cat]+[odd], odd, f"belongs to the four {cat}", f"The other four are {cat}. {note}", "words")
words("E", "words: things of one kind (easy)", "cereals", "Mustard", "Mustard is an oilseed."); words("E", "words: things of one kind (easy)", "wind instruments", "Sitar", "The sitar has strings.")
words("E", "words: nature (easy)", "parts of a plant", "Soil", "Soil is not a part of the plant."); words("E", "words: nature (easy)", "rivers", "Chilika", "Chilika is a lake.")
words("M", "words: animals", "birds that cannot fly", "Peacock", "The peacock can fly."); words("M", "words: animals", "male animals", "Mare", "A mare is a female horse.")
words("M", "words: science", "animals with a backbone", "Butterfly", "An insect has no backbone."); words("M", "words: science", "organs inside the body", "Nose", "The nose is seen from outside.")
words("M", "words: places and shapes", "states with a sea coast", "Jharkhand", "Jharkhand has no sea coast."); words("M", "words: places and shapes", "solid shapes", "Circle", "A circle is a flat figure.")
words("M", "words: measure and calendar", "units of length", "Acre", "An acre is a unit of area."); words("M", "words: measure and calendar", "months with 31 days", "June", "June has 30 days.")
words("D", "words: fine difference in meaning", "words for walking", "Recline", "To recline is to lean back or lie, not to move on foot."); words("D", "words: fine difference in meaning", "homes made by animals themselves", "Kennel", "A kennel is built for the dog by people.")
def wordpairs(d, concept, rel, prs, odd, note): put(d, concept, prs+[odd], odd, f"has the relation '{rel}'", f"Relation of the other four: {rel}. {note}", "word pairs"); PT[rel] = prs
PT = {}
wordpairs("M", "word pairs", "animal and its young one", ["Cow – Calf", "Sheep – Lamb", "Goat – Kid", "Deer – Fawn"], "Horse – Mare", "A mare is the female, the young one is a foal.")
wordpairs("M", "word pairs", "worker and tool", ["Tailor – Needle", "Farmer – Plough", "Painter – Brush", "Barber – Scissors"], "Baker – Bread", "Bread is the product of the baker.")
wordpairs("M", "word pairs: direction of the relation", "part first, whole second", ["Petal – Flower", "Page – Book", "Toe – Foot", "Sole – Shoe"], "Tree – Branch", "Here the whole comes first.")
wordpairs("M", "word pairs: direction of the relation", "opposite words", ["Victory – Defeat", "Ancient – Modern", "Arrive – Depart", "Praise – Blame"], "Vacant – Empty", "These two words mean the same.")
# ---------- numbers
isq = lambda n: n >= 0 and int(n**.5+.5)**2 == n; icb = lambda n: round(abs(n)**(1/3))**3 == n
prime = lambda n: n > 1 and all(n % q for q in range(2, int(n**.5)+1)); dg = lambda n: [int(c) for c in str(n)]
NP = {"even": lambda n: n % 2 == 0, "prime": prime, "perfect square": isq, "perfect cube": icb, **{f"divisible by {k}": (lambda n, k=k: n % k == 0) for k in (3, 4, 5, 6, 7, 8, 9, 11, 13, 17, 19)},
      "one less than a square": lambda n: isq(n+1), "one more than a square": lambda n: isq(n-1), "one less than a cube": lambda n: icb(n+1), "one more than a cube": lambda n: icb(n-1), "n × (n + 1)": lambda n: any(k*(k+1) == n for k in range(40)), "two more than a square": lambda n: isq(n-2),
      "palindrome": lambda n: str(n) == str(n)[::-1], "middle digit = sum of the other two": lambda n: len(dg(n)) == 3 and dg(n)[1] == dg(n)[0]+dg(n)[2], "last digit = product of the first two": lambda n: len(dg(n)) == 3 and dg(n)[2] == dg(n)[0]*dg(n)[1], "last digit = sum of the first two": lambda n: len(dg(n)) == 3 and dg(n)[2] == dg(n)[0]+dg(n)[1],
      "digits rising": lambda n: all(a < b for a, b in zip(dg(n), dg(n)[1:])), "digits falling": lambda n: all(a > b for a, b in zip(dg(n), dg(n)[1:])), "a repeated digit": lambda n: len(set(dg(n))) < len(dg(n)), "has the digit 0": lambda n: 0 in dg(n),
      "middle digits = product of the outer digits": lambda n: len(dg(n)) == 4 and dg(n)[1]*10+dg(n)[2] == dg(n)[0]*dg(n)[3], "square of a prime number": lambda n: isq(n) and prime(int(n**.5+.5)), "product of two next primes": lambda n: any(n == a*b for a, b in zip(PP, PP[1:])),
      "digit sum even": lambda n: sum(dg(n)) % 2 == 0, "first digit = last digit": lambda n: dg(n)[0] == dg(n)[-1], "last digit 5": lambda n: n % 10 == 5, "all digits odd": lambda n: all(c % 2 for c in dg(n)), "all digits even": lambda n: all(c % 2 == 0 for c in dg(n)), "two digits": lambda n: len(dg(n)) == 2, "three digits": lambda n: len(dg(n)) == 3}
PP = [p for p in range(2, 60) if prime(p)]
for s in range(5, 25): NP[f"digit sum {s}"] = lambda n, s=s: sum(dg(n)) == s
def splits(v, P):
    """{property: odd member} for every property that holds for all but one, or for one only (the second kind counts only for strong properties)"""
    out = {}
    for nme, f in P.items():
        h = [bool(f(x)) for x in v]
        if sum(h) == 4: out[nme] = v[h.index(False)]
        elif sum(h) == 1 and nme in STRONG: out["only one: "+nme] = v[h.index(True)]
    return out
STRONG = {"even", "prime", "perfect square", "perfect cube", "divisible by 5", "divisible by 3", "palindrome", "two digits", "a repeated digit", "has the digit 0", "divisible by 7", "divisible by 9", "divisible by 11", "has a vowel", "all vowels"}
def numset(d, concept, prop, lo, hi, oddlo, oddhi, note, common=None, pool=None, nearby=lambda n: True, must=(), reason=None):
    f = NP[prop]; good = [n for n in (pool or range(lo, hi)) if f(n)]; bad = [n for n in range(oddlo, oddhi) if not f(n) and nearby(n)]
    for _ in range(60000):
        g = rng.sample(good, 4); b = rng.choice(bad); v = g+[b]; s = splits(v, NP)
        if s and set(s.values()) == {b} and max(v) < 4*min(v)+400 and not (USED & set(v)): break
    else: raise SystemExit(("no set", concept, prop))
    USED.update(v); put(d, concept, list(map(str, v)), str(b), lambda x: f"fits: {common(int(x)) if common else prop}", f"Four numbers have the property '{prop}'. "+(reason(b) if reason else note.format(b))+" "+(f"Only {b} does not." if not note and not reason else ""), "numbers")
USED = set(); fac = lambda n: next((f"{n} = {q} × {n//q}" for q in range(2, n) if n % q == 0), "")
rt = lambda n: int(n**.5+.5); cr = lambda n: round(n**(1/3))
numset("E", "numbers: prime", "prime", 11, 90, 21, 96, "{}", nearby=lambda n: n % 2 and n % 5, reason=lambda b: f"{fac(b)} is not prime."); numset("E", "numbers: prime", "divisible by 7", 30, 190, 30, 190, "", reason=lambda b: f"{b} ÷ 7 leaves {b % 7}.")
numset("E", "numbers: square or cube", "perfect square", 30, 400, 30, 400, "", common=lambda n: f"{n} = {rt(n)}²", nearby=lambda n: not isq(n+1) and not isq(n-1), reason=lambda b: f"{b} lies between {rt(b)-(rt(b)**2 > b)}² and {rt(b)+(rt(b)**2 < b)}²."); numset("E", "numbers: square or cube", "perfect cube", 8, 1400, 60, 900, "", common=lambda n: f"{n} = {cr(n)}³", nearby=isq, reason=lambda b: f"{b} = {rt(b)}² is a square, not a cube.")
numset("M", "numbers: next to a square", "one less than a square", 24, 600, 40, 600, "", common=lambda n: f"{n} = {rt(n+1)}² − 1", nearby=lambda n: isq(n+2) or isq(n), reason=lambda b: f"{b} is no square minus 1.")
numset("M", "numbers: next to a square", "one more than a square", 37, 700, 37, 700, "", common=lambda n: f"{n} = {rt(n-1)}² + 1", nearby=lambda n: isq(n-2) or isq(n+1), reason=lambda b: f"{b} is no square plus 1.")
numset("M", "numbers: next to a cube", "one less than a cube", 7, 1400, 60, 1100, "", common=lambda n: f"{n} = {cr(n+1)}³ − 1", nearby=lambda n: icb(n-1) or isq(n+1), reason=lambda b: f"{b} is no cube minus 1."); numset("M", "numbers: next to a cube", "one more than a cube", 9, 1800, 60, 1100, "", common=lambda n: f"{n} = {cr(n-1)}³ + 1", nearby=lambda n: icb(n+1) or isq(n-1), reason=lambda b: f"{b} is no cube plus 1.")
numset("M", "numbers: product of neighbours", "n × (n + 1)", 20, 500, 40, 500, "", common=lambda n: f"{n} = {int(n**.5)} × {int(n**.5)+1}", nearby=lambda n: n % 2 == 0 and any(abs(k*(k+1)-n) == 2 for k in range(30)), reason=lambda b: f"{b} is not a product of two neighbouring numbers.")
numset("M", "numbers: product of neighbours", "product of two next primes", 10, 2000, 30, 900, "", common=lambda n: next(f"{n} = {a} × {b}, primes next to each other" for a, b in zip(PP, PP[1:]) if a*b == n), nearby=lambda n: n % 2 == 1 and any(n == a*b for a, b in zip(PP, PP[2:])), reason=lambda b: next(f"{b} = {x} × {y}: between these primes lies another one." for x, y in zip(PP, PP[2:]) if x*y == b))
numset("M", "numbers: divisible by a prime", "divisible by 13", 60, 400, 60, 400, "", common=lambda n: f"{n} = 13 × {n//13}", reason=lambda b: f"{b} ÷ 13 leaves {b % 13}."); numset("M", "numbers: divisible by a prime", "divisible by 17", 60, 500, 60, 500, "", common=lambda n: f"{n} = 17 × {n//17}", reason=lambda b: f"{b} ÷ 17 leaves {b % 17}.")
numset("M", "numbers: digits add up", "digit sum 14", 150, 990, 150, 990, "", common=lambda n: " + ".join(str(n))+" = 14", reason=lambda b: f"{' + '.join(str(b))} = {sum(dg(b))}."); numset("M", "numbers: digits add up", "middle digit = sum of the other two", 120, 999, 120, 999, "", common=lambda n: f"{n}: {dg(n)[0]} + {dg(n)[2]} = {dg(n)[1]}", nearby=lambda n: 0 not in dg(n), reason=lambda b: f"In {b} the outer digits add up to {dg(b)[0]+dg(b)[2]}.")
numset("M", "numbers: digits multiplied", "last digit = product of the first two", 120, 999, 120, 999, "", common=lambda n: f"{n}: {dg(n)[0]} × {dg(n)[1]} = {dg(n)[2]}", nearby=lambda n: 0 not in dg(n), reason=lambda b: f"In {b}: {dg(b)[0]} × {dg(b)[1]} = {dg(b)[0]*dg(b)[1]}.")
numset("M", "numbers: digits multiplied", "middle digits = product of the outer digits", 1000, 9999, 2000, 9999, "", common=lambda n: f"{n}: {dg(n)[0]} × {dg(n)[3]} = {str(n)[1:3]}", nearby=lambda n: abs(dg(n)[1]*10+dg(n)[2]-dg(n)[0]*dg(n)[3]) in (1, 2), reason=lambda b: f"In {b}: {dg(b)[0]} × {dg(b)[3]} = {dg(b)[0]*dg(b)[3]}, not {str(b)[1:3]}.")
numset("D", "numbers: hidden property", "square of a prime number", 25, 3000, 80, 2300, "", common=lambda n: f"{n} = {rt(n)}², and {rt(n)} is prime", nearby=lambda n: isq(n) and n % 2 == 1 and n % 5, reason=lambda b: f"All five are squares, but {b} = {rt(b)}² and {rt(b)} is not prime.")
numset("D", "numbers: hidden property", "two more than a square", 27, 900, 27, 900, "", common=lambda n: f"{n} = {rt(n-2)}² + 2", nearby=lambda n: isq(n-1) or isq(n+2) or isq(n-3), reason=lambda b: f"{b} is no square plus 2.")
@R(r"^Choose the odd one out\. ?1\) \d+ +2\) \d+ +3\) \d+ +4\) \d+ +5\) \d+$")
def _(m, o, d, data): v = list(map(int, items(m))); s = set(splits(v, NP).values()); return [str(x) for x in s]
# ---------- letters
AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; P_ = lambda c: AB.index(c.upper())+1; st = lambda w: tuple(P_(b)-P_(a) for a, b in zip(w, w[1:]))
def letsteps(d, concept, steps, n, oddstep, caps=None):
    for _ in range(20000):
        S_ = rng.sample(AB, 5); g = []
        for i, c in enumerate(S_):
            s = oddstep if i == 4 else steps; x = [P_(c)]
            for k in s: x.append(x[-1]+k)
            if min(x) < 1 or max(x) > 26: break
            w = "".join(AB[k-1] for k in x); g.append("".join(c if j in (caps or range(9)) else c.lower() for j, c in enumerate(w)))
        else:
            s = splits(g, LP); u = [w for w in g if w not in LUSE]
            if len(u) == 5 and len(set(g)) == 5 and (not s or set(s.values()) == {g[4]}): break
    else: raise SystemExit(("letters", concept, steps))
    LUSE.update(g); f = lambda s: ", ".join(f"{k:+d}".replace("-", "−") for k in s)
    put(d, concept, g, g[4], lambda x: f"steps {f(steps)}", f"Steps of the other four: {f(steps)}. In {g[4]} they are {f(oddstep)}.", "letter groups")
LUSE = set(); V = "AEIOU"
LP = {"has a vowel": lambda w: any(c.upper() in V for c in w), "starts with a vowel": lambda w: w[0].upper() in V, "ends with a vowel": lambda w: w[-1].upper() in V, "letters rising": lambda w: all(k > 0 for k in st(w)), "letters falling": lambda w: all(k < 0 for k in st(w)), "opposite ends": lambda w: P_(w[0])+P_(w[-1]) == 27, "a letter twice": lambda w: len(set(w.upper())) < len(w)}
letsteps("E", "letters: equal steps", (2, 2), 3, (2, 3)); letsteps("E", "letters: equal steps", (-1, -1), 3, (-1, -2))
letsteps("M", "letters: steps of two kinds", (4, -2), 3, (4, -1)); letsteps("M", "letters: steps of two kinds", (-3, 5), 3, (-3, 4)); letsteps("M", "letters: four in a group", (1, 2, 1), 4, (1, 3, 1)); letsteps("M", "letters: four in a group", (3, -1, 3), 4, (3, -1, 2))
letsteps("M", "letters: capitals inside", (2, 3, 2), 4, (2, 2, 2), (0, 2)); letsteps("M", "letters: capitals inside", (5, -2, 5), 4, (5, -3, 5), (1, 3))
letsteps("D", "letters: growing steps", (1, 2, 3, 4), 5, (1, 2, 4, 3)); letsteps("D", "letters: growing steps", (5, -4, 3, -2), 5, (5, -4, 3, -1))
def letpairs(d, concept, f, badf, name, badname):
    for _ in range(9999):
        c = rng.sample(AB[1:25], 5); g = [(badf if i == 4 else f)(x) for i, x in enumerate(c)]
        if None in g or any(w in LUSE for w in g) or len(set(g)) < 5: continue
        s = splits(g, LP)
        if not s or set(s.values()) == {g[4]}: break
    LUSE.update(g); put(d, concept, g, g[4], lambda x: name, f"The other four: {name}. In {g[4]} {badname}.", "letter groups")
op = lambda c: AB[26-P_(c)]
def sf(c, k): i = P_(c)+k; return AB[i-1] if 1 <= i <= 26 else None
letpairs("M", "letters: opposite letters", lambda c: c+op(c), lambda c: c+(sf(op(c), 1) or "A"), "the two letters are opposite (their places add up to 27)", "they add up to 28"); letpairs("M", "letters: opposite letters", lambda c: c+sf(c, 1)+op(c) if sf(c, 1) else None, lambda c: c+sf(c, 1)+op(sf(c, 1)) if sf(c, 1) else None, "a letter, the next letter and the opposite of the first", "the last letter is the opposite of the second")
@R(r"^Choose the odd one out\. ?1\) [A-Za-z]+ +2\) [A-Za-z]+ +3\)")
def _(m, o, d, data):
    g = items(m); c = [set(g) & set(v) for v in CLS.values()]
    if any(len(x) == 4 for x in c): assert sum(len(x) == 4 for x in c) == 1; return list(set(g)-next(x for x in c if len(x) == 4))
    cl = [k for k in (Counter(map(sg, g)).most_common(1)[0] for sg in (st, lambda w: P_(w[0])+P_(w[-1]), lambda w: (P_(w[1])-P_(w[0]), P_(w[0])+P_(w[-1])) if len(w) == 3 else 0)) if k[1] == 4]
    return list({w for sg in (st, lambda w: P_(w[0])+P_(w[-1]), lambda w: (P_(w[1])-P_(w[0]), P_(w[0])+P_(w[-1])) if len(w) == 3 else 0) for k, n in Counter(map(sg, g)).items() if n == 4 for w in g if sg(w) != k})
# ---------- number pairs, number sets, letter and number
F = {"b = a² + 1": lambda a, b: b == a*a+1, "b = a² − a": lambda a, b: b == a*a-a, "b = 3a + 2": lambda a, b: b == 3*a+2, "b = a³ − a": lambda a, b: b == a**3-a, "b = 4a − 3": lambda a, b: b == 4*a-3, "b = a²": lambda a, b: b == a*a, "b = a² + a": lambda a, b: b == a*a+a, "b = 2a + 1": lambda a, b: b == 2*a+1, "b = a³": lambda a, b: b == a**3}
def npairs(d, concept, name, gen, aa, odd):
    a0, b0 = odd; assert not F[name](a0, b0); put(d, concept, [f"{a} – {gen(a)}" for a in aa]+[f"{a0} – {b0}"], f"{a0} – {b0}", f"fits: {name}", f"Rule of the other four: {name}. For {a0} it must be {gen(a0)}, not {b0}.", "number pairs")
npairs("M", "number pairs", "b = a² + 1", lambda a: a*a+1, (6, 9, 11, 14), (12, 143)); npairs("M", "number pairs", "b = 3a + 2", lambda a: 3*a+2, (13, 18, 21, 27), (24, 72))
npairs("D", "number pairs: cube or square with a change", "b = a³ − a", lambda a: a**3-a, (3, 5, 6, 8), (7, 342)); npairs("D", "number pairs: cube or square with a change", "b = a² − a", lambda a: a*a-a, (9, 12, 15, 21), (14, 196))
@R(r"^Choose the odd one out\. ?1\) \d+ – \d+ ")
def _(m, o, d, data): g = [tuple(map(int, x.split(" – "))) for x in items(m)]; return [f"{x[0]} – {x[1]}" for f in F.values() if sum(f(*x) for x in g) == 4 for x in g if not f(*x)]
G = {"c = a × b + a": lambda a, b, c: c == a*b+a, "c = a² + b²": lambda a, b, c: c == a*a+b*b, "c = (a + b)²": lambda a, b, c: c == (a+b)**2, "c = a × b": lambda a, b, c: c == a*b, "c = a + b": lambda a, b, c: c == a+b, "c = a × b + b": lambda a, b, c: c == a*b+b, "c = a² − b²": lambda a, b, c: c == a*a-b*b}
def triples(d, concept, name, gen, ab, odd):
    t = lambda x: "("+", ".join(map(str, x))+")"; assert not G[name](*odd); put(d, concept, [t((a, b, gen(a, b))) for a, b in ab]+[t(odd)], t(odd), f"fits: {name}", f"Rule of the other four: {name}. Here the last number must be {gen(*odd[:2])}, not {odd[2]}.", "number sets")
triples("D", "sets of three numbers", "c = a² + b²", lambda a, b: a*a+b*b, ((3, 5), (6, 2), (7, 4), (8, 3)), (9, 5, 96)); triples("D", "sets of three numbers", "c = a × b + a", lambda a, b: a*b+a, ((4, 7), (6, 9), (8, 5), (12, 3)), (9, 6, 60))
@R(r"^Choose the odd one out\. ?1\) \(")
def _(m, o, d, data): g = [tuple(nums(x)) for x in items(m)]; return [f"({', '.join(map(str, x))})" for f in G.values() if sum(f(*x) for x in g) == 4 for x in g if not f(*x)]
def mix(d, concept, f, its, odd, name, note): put(d, concept, [c+str(f(c)) for c in its]+[odd], odd, f"fits: {name}", f"The other four: {name}. {note}", "letters with numbers")
mix("M", "letters with numbers", lambda w: sum(P_(c) for c in w), ["CF", "HB", "EK", "GN"], "JD15", "the number is the sum of the places of the letters", "J + D = 10 + 4 = 14, not 15."); mix("M", "letters with numbers", lambda w: P_(w)**2, ["E", "I", "L", "N"], "K122", "the number is the square of the place of the letter", "K is 11, and 11² = 121.")
@R(r"^Choose the odd one out\. ?1\) [A-Z]+\d+ ")
def _(m, o, d, data):
    g = [re.match(r"([A-Z]+)(\d+)", x).groups() for x in items(m)]; H = [lambda w: sum(P_(c) for c in w), lambda w: P_(w[0])**2, lambda w: P_(w[0])*P_(w[-1]), lambda w: abs(P_(w[0])-P_(w[-1]))]
    return [w+n for f in H if sum(f(w) == int(n) for w, n in g) == 4 for w, n in g if f(w) != int(n)]
@R(r"^Choose the odd one out\. ?1\) \w+ – \w+ ")
def _(m, o, d, data): g = set(items(m)); h = [g-set(v) for v in PT.values() if len(g & set(v)) == 4]; assert len(h) == 1; return list(h[0])
# two more: numbers that differ by a step in a chain, and numbers written with letters' sums
numset("M", "numbers: a mixed test", "palindrome", 200, 999, 200, 999, "", common=lambda n: f"{n} reads the same from both ends", nearby=lambda n: len(set(dg(n))) == 2, reason=lambda b: f"{b} read backwards is {str(b)[::-1]}."); numset("M", "numbers: a mixed test", "digits rising", 125, 789, 125, 789, "", common=lambda n: f"the digits of {n} grow from left to right", nearby=lambda n: len(set(dg(n))) == 3 and 0 not in dg(n), reason=lambda b: f"In {b} the digits do not grow from left to right.")
words("M", "words: meaning", "words that mean to say loudly", "Whisper", "To whisper is to speak very softly."); words("M", "words: meaning", "words for a group of animals", "Hoof", "A hoof is a part of the foot of an animal.")
FRAME = "the stems are short rows of symbols, so the items (numbers, words, letter groups) are compared one by one; 'with the frame' means the plain comparison of characters, where colons, spaces and the fixed format count too"; SIM = "tokens"; SKEL_BY_RULE = True
def core(s): return s.replace("Choose the odd one out.", "").strip()
