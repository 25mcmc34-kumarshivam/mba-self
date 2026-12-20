"""Analogy: word pairs, common quality, number pairs, letter groups.
Word questions: the relation table below is the stored knowledge; the solver looks the printed words up in it and checks that only one option stands in the same relation.
Number and letter questions: the solver tries a whole family of simple rules on the printed pair and accepts an answer only if it is reached by the simplest rules and by no other option."""
import re
from collections import Counter
from lrkit import Kit, clean, nums
NAME = "Analogy"; SHORT = "analogy"; KIT = K = Kit(17); add = K.add; R = K.rule
EASY_TEXT = "Make a sentence with the pair."
PATTERN = ("2024 Slot 1 LR: 'a : b :: c : ?' with words (1 of 5) and with numbers (2 of 5), the common quality of three words (1) and a letter group with opposite letters (1). "
           "Choosing the pair, wrong pair, three-number sets and mixed letter-number pairs follow the syllabus.")
SOLVER = "Word questions: the solver looks the printed words up in a hand-made relation table, so facts of language are checked by hand only. Number and letter questions: it tries a family of rules on the printed pair and needs exactly one option reached by any rule that fits"
# ---------- words: relation -> pairs (first, second). Wrong options are near words, so the table also holds their real partners.
REL = {"animal and its home": "Lion:Den Bee:Hive Horse:Stable Spider:Web Eskimo:Igloo Bird:Nest Dog:Kennel Rabbit:Burrow Cow:Shed Pig:Sty",
 "animal and its young one": "Sheep:Lamb Goat:Kid Hen:Chick Horse:Foal Deer:Fawn Frog:Tadpole Cow:Calf Dog:Puppy Cat:Kitten Swan:Cygnet Butterfly:Caterpillar",
 "animal and its cry": "Lion:Roar Frog:Croak Donkey:Bray Horse:Neigh Snake:Hiss Pigeon:Coo Elephant:Trumpet Owl:Hoot Crow:Caw Duck:Quack",
 "worker and tool": "Carpenter:Saw Sculptor:Chisel Farmer:Plough Surgeon:Scalpel Tailor:Needle Blacksmith:Anvil Barber:Scissors Painter:Brush Mason:Trowel Woodcutter:Axe",
 "worker and place of work": "Chef:Kitchen Teacher:School Judge:Court Actor:Stage Scientist:Laboratory Pilot:Cockpit Sailor:Ship Priest:Temple Banker:Bank Doctor:Hospital",
 "worker and product": "Baker:Bread Poet:Poem Potter:Pots Cobbler:Shoes Author:Book Composer:Music Weaver:Cloth Architect:Plan Confectioner:Sweets",
 "instrument and what it measures": "Thermometer:Temperature Barometer:Pressure Odometer:Distance Hygrometer:Humidity Ammeter:Current Seismograph:Earthquakes Speedometer:Speed Altimeter:Height Anemometer:Wind Chronometer:Time",
 "study and its subject": "Botany:Plants Entomology:Insects Ornithology:Birds Seismology:Earthquakes Cardiology:Heart Zoology:Animals Astronomy:Stars Numismatics:Coins Dermatology:Skin Geology:Rocks",
 "group and its member": "Constellation:Star Fleet:Ship Library:Book Bouquet:Flower Pack:Wolf Choir:Singer Army:Soldier Herd:Cow Archipelago:Island Team:Player",
 "part and whole": "Petal:Flower Page:Book Blade:Fan Key:Piano Pedal:Bicycle Toe:Foot Sole:Shoe Wick:Candle Branch:Tree Lid:Box",
 "raw material and product": "Flour:Bread Milk:Curd Grapes:Wine Clay:Pottery Wood:Furniture Cotton:Cloth Iron:Steel Pulp:Paper Leather:Shoes Latex:Rubber",
 "strong form of the first word": "Warm:Hot Dislike:Hate Hungry:Starving Smile:Laugh Drizzle:Downpour Breeze:Gale Cool:Cold Tired:Exhausted Happy:Ecstatic Big:Huge",
 "opposite words": "Expand:Contract Generous:Stingy Arrogant:Humble Victory:Defeat Ancient:Modern Praise:Blame Permanent:Temporary Arrive:Depart Brave:Cowardly Scarce:Plentiful",
 "words of the same meaning": "Brave:Bold Abandon:Leave Quick:Fast Begin:Start Vacant:Empty Infant:Baby Enormous:Huge Annual:Yearly Rich:Wealthy Silent:Quiet",
 "country and its money": "Japan:Yen Bangladesh:Taka China:Yuan Russia:Rouble Thailand:Baht Korea:Won Britain:Pound Mexico:Peso",
 "state and its capital": "Kerala:Thiruvananthapuram Odisha:Bhubaneswar Gujarat:Gandhinagar Rajasthan:Jaipur Assam:Dispur Bihar:Patna Punjab:Chandigarh Karnataka:Bengaluru",
 "game and its place": "Cricket:Pitch Boxing:Ring Tennis:Court Skating:Rink Golf:Course Athletics:Track Wrestling:Mat Swimming:Pool",
 "disease and the part it attacks": "Pneumonia:Lungs Jaundice:Liver Cataract:Eyes Eczema:Skin Arthritis:Joints Rickets:Bones Goitre:Thyroid Pyorrhoea:Gums",
 "tool and its action": "Knife:Cut Pen:Write Spade:Dig Needle:Sew Oven:Bake Broom:Sweep Gun:Shoot Axe:Chop",
 "thing and its cover or case": "Sword:Scabbard Letter:Envelope Pillow:Pillowcase Gift:Wrapper Arrow:Quiver Pistol:Holster"}
REL = {k: [tuple(p.split(":")) for p in v.split()] for k, v in REL.items()}
for k, v in REL.items(): assert len(dict(v)) == len(v), k
SEC = {}
for k, v in REL.items():
    for a, b in v: SEC.setdefault(b, []).append((k, a))
def why(x, r, c):
    s = sorted(SEC.get(x, []), key=lambda t: t[1] != c)
    if s and s[0][1] == c: return f"has another relation to {c} ({s[0][0]})"
    return f"goes with {s[0][1]} ({s[0][0]}), not with {c}" if s else None
def word(d, rel, a, c, wrong, notes=None):
    D = dict(REL[rel]); notes = notes or {}; o = []
    for x in wrong.split(): o.append((x, notes.get(x) or why(x, rel, c))); assert o[-1][1], (c, x); assert (c, x) not in REL[rel]
    add(d, "word pair: "+rel, f"{a} : {D[a]} :: {c} : ?", D[c], o, f"Relation: {rel}. {a} – {D[a]}, {c} – {D[c]}.", "words")
word("E", "animal and its young one", "Cow", "Horse", "Fawn Lamb Stable Kid"); word("E", "worker and place of work", "Teacher", "Judge", "Lawyer Stage Hospital Law", {"Lawyer": "works before the judge; not the place", "Law": "is what the judge uses; not the place"})
word("E", "opposite words", "Arrive", "Expand", "Enlarge Extend Depart Stretch", {"Enlarge": "means the same as Expand", "Extend": "means nearly the same as Expand", "Stretch": "means nearly the same as Expand"})
word("E", "part and whole", "Petal", "Key", "Lock Music Door Keyhole", {"Lock": "a key opens a lock; it is not a part of it", "Music": "is made with the piano; a key is not a part of music", "Door": "a key opens a door; it is not a part of it", "Keyhole": "takes the key; a key is not a part of it"})
word("M", "animal and its cry", "Donkey", "Pigeon", "Hoot Caw Nest Quack", {"Nest": "is the home of the pigeon, not its cry"}); word("M", "animal and its home", "Lion", "Rabbit", "Stable Kennel Sty Hare", {"Hare": "is a similar animal, not a home"})
word("M", "worker and tool", "Carpenter", "Surgeon", "Hospital Needle Operation Chisel", {"Operation": "is the work of a surgeon, not the tool"}); word("M", "worker and product", "Potter", "Cobbler", "Leather Anvil Cloth Needle", {"Leather": "is the material of the cobbler, not the product"})
word("M", "instrument and what it measures", "Barometer", "Hygrometer", "Temperature Height Water Wind", {"Water": "a hygrometer measures water vapour in the air, not water"}); word("M", "study and its subject", "Botany", "Entomology", "Birds Words Skin Animals", {"Words": "belongs to etymology, a word that looks similar"})
word("M", "group and its member", "Constellation", "Archipelago", "Sea Ship Water Star", {"Sea": "lies round the islands; it is not a member of the group", "Water": "lies round the islands; it is not a member of the group"}); word("M", "raw material and product", "Grapes", "Latex", "Tree Paper Steel Milk", {"Tree": "gives the latex; it is not made from it", "Milk": "only looks like latex"})
word("M", "strong form of the first word", "Dislike", "Drizzle", "Rain Cloud Hot Wet", {"Rain": "is the general word, not the strong form", "Cloud": "brings the drizzle; it is not a stronger form", "Wet": "is the effect of the drizzle"})
word("M", "disease and the part it attacks", "Jaundice", "Rickets", "Joints Children Skin Vitamin", {"Children": "are the patients, not the part of the body", "Vitamin": "is what is missing in rickets, not the part of the body"})
@R(r"^([A-Z][a-z]+) : ([A-Z][a-z]+) :: ([A-Z][a-z]+) : \?$")
def _(m, o, d, data):
    r = [k for k, v in REL.items() if (m[1], m[2]) in v]; assert len(r) == 1; return [x for x in o.values() if (m[3], x) in REL[r[0]]]
def pairq(d, rel, a, c, wr, c2):
    D = dict(REL[rel]); add(d, c2, f"Which pair has the same relation as <b>{a} : {D[a]}</b>?", f"{c} : {D[c]}", [(f"{x} : {y}", z) for x, y, z in wr], f"Relation: {rel}. Only {c} : {D[c]} has it in the same order.", "pairs")
pairq("M", "study and its subject", "Ornithology", "Numismatics", [("Skin", "Dermatology", "has the relation the wrong way round"), ("Doctor", "Medicine", "is a person and the subject"), ("Geology", "Geologist", "is a study and the person who studies"), ("Telescope", "Stars", "is an instrument and what is seen with it")], "choose the pair")
pairq("M", "raw material and product", "Cotton", "Clay", [("Curd", "Milk", "has the relation the wrong way round"), ("Baker", "Bread", "is a worker and the product"), ("Petal", "Flower", "is a part and the whole"), ("Wood", "Forest", "is a thing and the place where it is found")], "choose the pair")
pairq("D", "strong form of the first word", "Breeze", "Tired", [("Huge", "Big", "has the stronger word first"), ("Quick", "Fast", "has two words of the same strength"), ("Hot", "Cold", "is a pair of opposites"), ("Cloud", "Rain", "is a cause and its effect")], "choose the pair: degree and order")
pairq("D", "group and its member", "Choir", "Fleet", [("Wolf", "Pack", "has the member first"), ("Captain", "Team", "is a leader and the group"), ("Library", "Reader", "is a place and its visitor"), ("Book", "Page", "is a whole and its part; a page is not a member of a group")], "choose the pair: degree and order")
PX = {("Ornithology", "Birds"): 1}
@R(r"^Which pair has the same relation as (\w+) : (\w+)\s*\?$")
def _(m, o, d, data): r = [k for k, v in REL.items() if (m[1], m[2]) in v]; assert len(r) == 1; return [x for x in o.values() if tuple(x.split(" : ")) in REL[r[0]]]
QUAL = {"Planets": "Mars Venus Saturn Jupiter", "Metals": "Copper Zinc Nickel Silver", "Spices": "Clove Cardamom Turmeric Pepper", "Gems": "Ruby Emerald Sapphire Topaz", "Fabrics": "Muslin Khadi Denim Silk", "Dances": "Kathak Bharatanatyam Odissi Kuchipudi", "Furniture": "Sofa Cupboard Stool Table", "Reptiles": "Crocodile Tortoise Lizard Snake"}
def qual(d, cat, w3, wrong): add(d, "common quality of three words"+(" (easy)" if d == "E" else ""), f"{' : '.join(w3.split())}", cat, wrong, f"All three are {cat.lower()}.", "words")
qual("E", "Spices", "Clove Cardamom Turmeric", [("Vegetables", "are cooked as a dish, not used in small amounts for taste"), ("Fruits", "are eaten fresh; these are dried"), ("Medicines", "is a use of some of them, not the common class"), ("Colours", "fits turmeric only")])
qual("E", "Metals", "Copper Zinc Nickel", [("Alloys", "are mixtures of metals such as brass"), ("Coins", "are made of them"), ("Minerals", "are the ores in which they are found"), ("Gases", "are not solid metals")])
qual("M", "Dances", "Kathak Odissi Kuchipudi", [("States", "Kuchipudi and Kathak are not states"), ("Languages", "Odia, not Odissi, is a language"), ("Festivals", "are occasions, not these arts"), ("Paintings", "Madhubani is one; these are not")])
qual("M", "Reptiles", "Crocodile Tortoise Lizard", [("Amphibians", "are frogs and toads"), ("Mammals", "feed their young with milk; these do not"), ("Insects", "have six legs"), ("Aquatic animals", "does not fit the lizard")])
@R(r"^([A-Z][a-z]+) : ([A-Z][a-z]+) : ([A-Z][a-z]+)$")
def _(m, o, d, data): s = set(m.groups()); return [x for x in o.values() if x in QUAL and s <= set(QUAL[x].split())]
# ---------- numbers: family of rules, from simple to hard
def isq(n): r = int(n**.5+.5); return r if r*r == n else None
def icb(n): r = round(n**(1/3)); return r if r**3 == n else None
F0 = {}                                    # level -> {name: function}
F0[1] = {"n²": lambda n: n*n, "n³": lambda n: n**3, "√n": lambda n: isq(n), "∛n": lambda n: icb(n)}
F0[2] = {**{f"n² {'+' if k > 0 else '−'} {abs(k)}": (lambda n, k=k: n*n+k) for k in (-2, -1, 1, 2)}, **{f"n³ {'+' if k > 0 else '−'} {abs(k)}": (lambda n, k=k: n**3+k) for k in (-2, -1, 1, 2)}, "(n + 1)²": lambda n: (n+1)**2, "(n + 1)³": lambda n: (n+1)**3, "n² + n": lambda n: n*n+n, "n² − n": lambda n: n*n-n, "n³ + n": lambda n: n**3+n, "n³ − n": lambda n: n**3-n, "a² → (a + 1)²": lambda n: (isq(n)+1)**2 if isq(n) else None, "a² → a³": lambda n: isq(n)**3 if isq(n) else None, "a³ → a²": lambda n: icb(n)**2 if icb(n) else None, "a² → (a − 1)³": lambda n: (isq(n)-1)**3 if isq(n) else None, "a³ → (a + 1)³": lambda n: (icb(n)+1)**3 if icb(n) else None,
         "a² − 1 → (a + 1)² − 1": lambda n: (isq(n+1)+1)**2-1 if isq(n+1) else None, "a² + 1 → (a + 1)² + 1": lambda n: (isq(n-1)+1)**2+1 if isq(n-1) else None, "a³ + 1 → (a + 1)³ + 1": lambda n: (icb(n-1)+1)**3+1 if icb(n-1) else None}
F0[0] = {**{f"× {k}": (lambda n, k=k: n*k) for k in range(2, 13)}, **{f"÷ {k}": (lambda n, k=k: n//k if n % k == 0 else None) for k in range(2, 13)}, **{f"× {a}/2": (lambda n, a=a: n*a//2 if n % 2 == 0 else None) for a in (3, 5, 7)}}
F0[3] = {f"× {a} {'+' if k > 0 else '−'} {abs(k)}": (lambda n, a=a, k=k: n*a+k) for a in (2, 3, 4, 5) for k in (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5)}
dsum = lambda n: sum(map(int, str(n)))
def dpr(n):
    p = 1
    for c in str(n): p *= int(c)
    return p
F0[4] = {"digit sum": dsum, "digit product": dpr, "digits reversed": lambda n: int(str(n)[::-1]), "n + digit sum": lambda n: n+dsum(n), "n − digit sum": lambda n: n-dsum(n), "n + reversed n": lambda n: n+int(str(n)[::-1]), "square of the digit sum": lambda n: dsum(n)**2, "sum of the squares of the digits": lambda n: sum(int(c)**2 for c in str(n)), "squares of the digits side by side": lambda n: int("".join(str(int(c)**2) for c in str(n)))}
PR = [p for p in range(2, 400) if all(p % q for q in range(2, int(p**.5)+1))]
F0[5] = {"next prime number": lambda n: PR[PR.index(n)+1] if n in PR else None, "next prime but one": lambda n: PR[PR.index(n)+2] if n in PR else None, "nth prime": lambda n: PR[n-1] if n < 60 else None}
def rules(a, b): return [(k, nm, f) for k in (0, 1, 2, 3, 4, 5) for nm, f in F0[k].items() if f(a) == b]
def fits(a, b, c):
    """answers given by all rules that fit the pair (any level)"""
    return {f(c): nm for k, nm, f in rules(a, b) if f(c) is not None}
def num(d, concept, a, c, name, wrong=()):
    f = next(F0[k][name] for k in F0 if name in F0[k]); b, r = f(a), f(c); other = {x: n for x, n in fits(a, b, c).items() if x != r}   # answers of other rules are never offered
    w = list(wrong)+[(c+(b-a), f"uses the difference {b-a:+d}".replace("-", "−")+" of the first pair"), (f(c+1), f"applies the rule to {c+1}"), (f(c-1), f"applies the rule to {c-1}"), (r+1, "calculation slip of 1"), (r-1, "calculation slip of 1"), (r+10, "carrying slip of 10"), (r-10, "carrying slip of 10"), (r+2, "calculation slip of 2")]
    w = [(x, y) for x, y in w if x and x > 0 and x != r and x not in other]
    add(d, concept, f"{a} : {b} :: {c} : ?", r, w, f"Rule: {name}. {a} → {b}, {c} → {r}.")
num("E", "number pair: square or cube", 7, 12, "n²"); num("E", "number pair: square or cube", 4, 6, "n³")
num("E", "number pair: times or divided", 13, 17, "× 4"); num("E", "number pair: times or divided", 96, 54, "÷ 6")
num("M", "number pair: square ± a number", 9, 14, "n² + 2"); num("M", "number pair: square ± a number", 11, 15, "n² − 1")
num("M", "number pair: cube ± a number", 5, 8, "n³ − 1"); num("M", "number pair: cube ± a number", 6, 9, "n³ + 1")
num("M", "number pair: n² ± n", 8, 13, "n² + n"); num("M", "number pair: n² ± n", 7, 19, "n² − n")
num("M", "number pair: times, then plus or minus", 14, 23, "× 3 − 5"); num("M", "number pair: times, then plus or minus", 17, 26, "× 4 + 3")
num("M", "number pair: square and cube of one number", 49, 81, "a² → a³") ; num("M", "number pair: square and cube of one number", 216, 1000, "a³ → a²")
num("M", "number pair: work with the digits", 47, 83, "n + digit sum"); num("M", "number pair: work with the digits", 36, 72, "sum of the squares of the digits")
num("M", "number pair: near squares", 48, 99, "a² − 1 → (a + 1)² − 1"); num("M", "number pair: near squares", 65, 145, "a² + 1 → (a + 1)² + 1")
num("D", "number pair: digits squared or turned", 253, 416, "squares of the digits side by side"); num("D", "number pair: digits squared or turned", 37, 58, "n + reversed n")
num("D", "number pair: primes", 23, 43, "next prime but one"); num("D", "number pair: primes", 13, 21, "nth prime")
@R(r"^(\d+) : (\d+) :: (\d+) : \?$")
def _(m, o, d, data):
    a, b, c = map(int, m.groups()); r = fits(a, b, c); assert r; return list(r)
# three-number sets
def tri3(d, g1, g2, f, name, wr):
    assert f(*g1) and f(*g2); assert not any(f(*x) for x, _ in wr); t = lambda g: "("+", ".join(map(str, g))+")"
    add(d, "set of three numbers with the same rule", f"Choose the set that is made in the same way as <b>{t(g1)}</b>.", t(g2), [(t(x), y) for x, y in wr], f"Rule: {name}.", "number sets", data=dict(rule=name))
TR = {"third = first × second + first": lambda a, b, c: c == a*b+a, "middle = (first + third) ÷ 2 squared": lambda a, b, c: 0, "second² = first × third": lambda a, b, c: b*b == a*c, "third = first² + second": lambda a, b, c: c == a*a+b}
tri3("D", (4, 10, 25), (9, 12, 16), TR["second² = first × third"], "second² = first × third", [((8, 12, 16), "the middle is the average, 12² is not 8 × 16"), ((5, 10, 25), "10² is not 5 × 25"), ((6, 18, 36), "18² is not 6 × 36"), ((9, 15, 24), "15² is not 9 × 24")])
tri3("D", (5, 8, 33), (7, 6, 55), TR["third = first² + second"], "third = first² + second", [((6, 9, 54), "third is the product of the two"), ((8, 3, 61), "here the second number is subtracted"), ((4, 7, 53), "second² + first is used"), ((9, 4, 84), "the sum is 1 too small")])
@R(r"^Choose the set that is made in the same way as \((\d+), (\d+), (\d+)\)")
def _(m, o, d, data):
    g = tuple(map(int, m.groups())); t = []
    ex = [lambda a, b: a*b+a, lambda a, b: a*b+b, lambda a, b: a*a+b, lambda a, b: b*b+a, lambda a, b: a*a-b, lambda a, b: a+b, lambda a, b: a*b, lambda a, b: b*b/a, lambda a, b: 2*b-a, lambda a, b: (a+b)*2, lambda a, b: a*b-a, lambda a, b: a*b-b]
    fit = [f for f in ex if f(g[0], g[1]) == g[2]]; assert fit; return [x for x in o.values() if any(f(nums(x)[0], nums(x)[1]) == nums(x)[2] for f in fit)]
# ---------- letters
AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; sh = lambda c, k: AB[(AB.index(c)+k) % 26]; op = lambda c: AB[25-AB.index(c)]
LR = {}
for k in range(-6, 7):
    if k: LR[f"each letter {k:+d}".replace("-", "−")] = lambda w, k=k: "".join(sh(c, k) for c in w)
LR["opposite letters"] = lambda w: "".join(map(op, w)); LR["letters reversed"] = lambda w: w[::-1]
for k in (-3, -2, -1, 1, 2, 3):
    LR[f"reversed, then each letter {k:+d}".replace("-", "−")] = lambda w, k=k: "".join(sh(c, k) for c in w[::-1])
    LR[f"letters {k:+d}, {2*k:+d}, {3*k:+d} …".replace("-", "−")] = lambda w, k=k: "".join(sh(c, k*(i+1)) for i, c in enumerate(w))
    LR[f"letters {k:+d}, {-k:+d}, {k:+d} …".replace("-", "−")] = lambda w, k=k: "".join(sh(c, k if i % 2 == 0 else -k) for i, c in enumerate(w))
LR["opposite letters, reversed"] = lambda w: "".join(map(op, w))[::-1]
LR["neighbours exchanged"] = lambda w: "".join(w[i+1]+w[i] for i in range(0, len(w)-1, 2))+(w[-1] if len(w) % 2 else "")
def letr(d, concept, a, c, name, stem="{} : {} :: {} : ?"):
    f = LR[name]; b, r = f(a), f(c); fitn = {g(c): n for n, g in LR.items() if g(a) == b}; assert set(fitn) == {r}, (a, b, fitn)
    cand = [(g(c), f"uses '{n}'") for n, g in LR.items() if g(c) != r]; pos = [sum(x != y for x, y in zip(z, r)) for z, _ in cand]
    w = [(r[:-1]+sh(r[-1], 1), "last letter one step too far"), (sh(r[0], -1)+r[1:], "first letter one step too low"), (r[0]+sh(r[1], 1)+r[2:], "second letter one step too far")]
    K.rng.shuffle(cand); w = cand[:1]+w if not any(cand[0][0] == x for x, _ in w) else w
    if name != "letters reversed" and r[::-1] != r: w.insert(1, (r[::-1], "right letters in the reverse order"))
    add(d, concept, stem.format(a, b, c), r, w, f"Rule: {name}. {a} → {b}, {c} → {r}.", "letter groups")
ST2 = "{} is related to {} in the same way as {} is related to which group?"
letr("M", "letters: equal step", "HKQ", "DMT", "each letter +4"); letr("M", "letters: equal step", "RUN", "SKY", "each letter −3", ST2)
letr("M", "letters: opposite letters", "BEG", "KIT", "opposite letters", "{} goes with {}. What goes with {} by the same rule?"); letr("M", "letters: opposite letters", "CAMP", "FROG", "opposite letters, reversed")
letr("M", "letters: growing steps", "FAR", "GUM", "letters +1, +2, +3 …"); letr("M", "letters: growing steps", "WIND", "MOTH", "letters −1, −2, −3 …", ST2)
letr("M", "letters: plus and minus by turns", "PLAN", "CORD", "letters +2, −2, +2 …", "As {} goes with {}, so {} goes with …"); letr("M", "letters: plus and minus by turns", "JUMP", "BACK", "letters −1, +1, −1 …")
letr("D", "letters: turned round and moved", "TIME", "GOLD", "reversed, then each letter +2"); letr("D", "letters: turned round and moved", "MARKET", "SILVER", "reversed, then each letter −1")
@R(r"^(?:As )?([A-Z]{3,}) (?::|is related to|goes with) ([A-Z]{3,})(?: ::|[.,]? .*?) ([A-Z]{3,})\b")
def _(m, o, d, data): a, b, c = m.groups(); return list({g(c) for g in LR.values() if g(a) == b})
# ---------- wrong pair among five number or letter pairs
def oddpair(d, concept, prs, bad, name, note):
    add(d, concept, "Four of the pairs have the same relation. Which pair is different?", prs[bad], [(p, f"follows the rule {name}") for i, p in enumerate(prs) if i != bad], note, "pairs")
oddpair("M", "the pair with another relation", ["6 : 42", "9 : 90", "11 : 132", "8 : 70", "12 : 156"], 3, "n : n² + n", "n² + n: 42, 90, 132, 156. For 8 it must be 72, not 70.")
oddpair("M", "the pair with another relation", ["BD : YW", "FH : US", "JL : QO", "MP : NL", "CE : XV"], 3, "opposite letters", "Opposite letters: B–Y, D–W … For MP the pair must be NK, not NL.")
@R(r"^Four of the pairs have the same relation")
def _(m, o, d, data):
    P = {x: x.split(" : ") for x in o.values()}; num_ = P[next(iter(P))][0].isdigit()
    if num_: T_ = [lambda p, f=f: f(int(p[0])) == int(p[1]) for k in F0 for f in F0[k].values()]
    else: T_ = [lambda p, g=g: g(p[0]) == p[1] for g in LR.values()]
    hit = {next(x for x in P if not t(P[x])) for t in T_ if sum(bool(t(p)) for p in P.values()) == 4}; return hit
# ---------- letters with numbers
def lnum(d, a, c, f, name, wr, concept="letters and numbers"):
    add(d, concept, f"{a} : {f(a)} :: {c} : ?", f(c), wr, f"Rule: {name}. {a} → {f(a)}, {c} → {f(c)}.")
pv = lambda w: sum(AB.index(x)+1 for x in w); ov = lambda w: sum(26-AB.index(x) for x in w); pd = lambda w: "-".join(str(AB.index(x)+1) for x in w)
lnum("M", "CAB", "FED", pv, "sum of the places in the alphabet", [(16, "adds 1 too much"), (14, "adds 1 too little"), (120, "multiplies the places"), (654, "writes the places side by side"), (66, "adds the places from the end")])
lnum("M", "DOG", "HEN", lambda w: pv(w)*len(w), "sum of the places × number of letters", [(27, "gives only the sum of the places"), (30, "adds the number of letters"), (78, "takes 26 as the sum"), (84, "takes 28 as the sum"), (54, "multiplies by 2 instead of 3")])
NR = [pv, ov, lambda w: pv(w)*len(w), lambda w: pv(w)+len(w), lambda w: pv(w)-len(w), lambda w: ov(w)*len(w), lambda w: pv(w)*2, lambda w: ov(w)*2]
@R(r"^([A-Z]{3}) : (\d+) :: ([A-Z]{3}) : \?")
def _(m, o, d, data): return list({f(m[3]) for f in NR if f(m[1]) == int(m[2])})
FRAME = "the stems are short rows of symbols, so the items (numbers, words, letter groups) are compared one by one; 'with the frame' means the plain comparison of characters, where colons, spaces and the fixed format count too"; SIM = "tokens"; SKEL_BY_RULE = True
def core(s): return re.sub(r"is related to|in the same way as|which group|Which pair has the same relation as|Four of the pairs have the same relation\. Which pair is different\?|Choose the set that is made in the same way as|goes with|What goes with|by the same rule|^As|so", " ", s)
