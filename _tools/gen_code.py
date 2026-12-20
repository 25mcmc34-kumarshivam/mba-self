"""Coding-Decoding: 30 types, two of each. The solver learns the rule from the printed example (it tries a large family of rules) and applies it."""
import re
from itertools import permutations, product
from collections import Counter
from lrkit import Kit, clean
NAME = "Coding-Decoding"; SHORT = "code"; KIT = K = Kit(5); add = K.add; R = K.rule
EASY_TEXT = "Compare the first letters of word and code."
PATTERN = ("2024 Slot 1 LR: letter shift with an exception (1 of 5), letters to digits from two words (1), changed names (2), swapped neighbours with the word to be found (1). "
           "Sentence codes, place sums, opposite letters and codes with conditions follow the syllabus.")
SOLVER = "The solver gets only the text read back from the final PDF, learns the rule from the printed examples out of a family of about 150 rules, and needs exactly one option that fits a rule which explains all examples"
AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; V = "AEIOU"; P = lambda c: AB.index(c)+1; sh = lambda c, k: AB[(AB.index(c)+k) % 26]; op = lambda c: AB[26-P(c)]
def swap(w): return "".join(w[i+1]+w[i] for i in range(0, len(w)-1, 2))+(w[-1] if len(w) % 2 else "")
def halves(w): h = len(w)//2; return w[:h][::-1]+(w[h] if len(w) % 2 else "")+w[-h:][::-1]
def hx(w): h = len(w)//2; return w[-h:]+(w[h] if len(w) % 2 else "")+w[:h]
s_ = lambda k: f"{k:+d}".replace("-", "−")
F = {}
for k in list(range(-8, 0))+list(range(1, 9)):
    F[f"each letter {s_(k)}"] = lambda w, k=k: "".join(sh(c, k) for c in w); F[f"reversed, then each letter {s_(k)}"] = lambda w, k=k: "".join(sh(c, k) for c in w[::-1])
    F[f"consonants {s_(k)}, vowels unchanged"] = lambda w, k=k: "".join(c if c in V else sh(c, k) for c in w); F[f"neighbours exchanged, then each letter {s_(k)}"] = lambda w, k=k: "".join(sh(c, k) for c in swap(w))
    for j in range(-4, 5):
        if j != k: F[f"letters at odd places {s_(k)}, at even places {s_(j) if j else 'unchanged'}"] = lambda w, k=k, j=j: "".join(sh(c, k if i % 2 == 0 else j) for i, c in enumerate(w))
        if j and j != k: F[f"vowels {s_(k)}, consonants {s_(j)}"] = lambda w, k=k, j=j: "".join(sh(c, k if c in V else j) for c in w)
for k in (-3, -2, -1, 1, 2, 3): F[f"letters {s_(k)}, {s_(2*k)}, {s_(3*k)} and so on"] = lambda w, k=k: "".join(sh(c, k*(i+1)) for i, c in enumerate(w))
F.update({"opposite letters": lambda w: "".join(map(op, w)), "opposite letters, written backwards": lambda w: "".join(map(op, w))[::-1], "word written backwards": lambda w: w[::-1], "neighbours exchanged": swap, "each half written backwards": halves, "the two halves exchanged": hx,
          "each letter moved by the number of letters of the word": lambda w: "".join(sh(c, len(w)) for c in w), "opposite letters, then each letter +1": lambda w: "".join(sh(op(c), 1) for c in w), "consonants opposite, vowels +1": lambda w: "".join(sh(c, 1) if c in V else op(c) for c in w), "first and last letter exchanged": lambda w: w[-1]+w[1:-1]+w[0]})
def learn(ex): return {n: f for n, f in F.items() if all(f(a) == b for a, b in ex)}
NM = iter([])
def lt(d, concept, rule, ex, q, stem, dec=False):
    """ex: example words; q: the word asked. dec: the code is given and the word is asked"""
    f = F[rule]; pr = [(a, f(a)) for a in ex]; L = learn(pr); ans = {g(q) for g in L.values()}; assert ans == {f(q)}, (concept, pr, ans)
    r = q if dec else f(q); c = f(q); w = []
    if dec:
        for z, y in WD[q]: assert all(g(z) != c for g in L.values()), z; w.append((z, f"its code would be {f(z)}"))
        while len(w) < 4:
            i = len(w); z = [sh(q[0], 1)+q[1:], q[:-1]+sh(q[-1], -1), q[0]+sh(q[1], 1)+q[2:], q[1]+q[0]+q[2:], q[:2]+sh(q[2], 1)+q[3:], q[:-2]+q[-1]+q[-2]]; y = ["first letter one step off", "last letter one step off", "second letter one step off", "first two letters exchanged", "third letter one step off", "last two letters exchanged"]
            o = [(a, b) for a, b in zip(z, y) if a not in [x[0] for x in w] and a != q]; w.append(o[0])
        show = c
    else:
        near = [(g(q), f"uses the rule '{n}'") for n, g in F.items() if n.split(" ")[0] == rule.split(" ")[0] and g(q) != r]; K.rng.shuffle(near)
        w = near[:1]+[(r[:-1]+sh(r[-1], 1), "last letter one step off")]+([(r[::-1], "right letters, written backwards")] if r != r[::-1] else [])+[(r[0]+sh(r[1], -1)+r[2:], "second letter one step off"), (sh(r[0], 1)+r[1:], "first letter one step off"), (r[:-2]+r[-1]+r[-2], "last two letters exchanged")]; show = q
    vals = [x for p in pr for x in p]+[show]; add(d, concept, stem.format(*vals), r, w, f"Rule: {rule}. "+", ".join(f"{a} → {b}" for a, b in pr)+f". {q} → {c}.", "words" if dec else "letter groups")
WD = {}
def wd(q, *w): WD[q] = list(w)
A1 = "If {} is coded as {}, how is {} coded?"
lt("E", "shift by one step", "each letter +1", ["LAMP"], "ROAD", "In a code language {} is written as {}. How is {} written in it?"); lt("E", "shift by one step", "each letter −1", ["STONE"], "CHAIR", "A spy writes {} for {}. What will he write for {}?".replace("{} for {}", "the word {} as {}"))
lt("E", "word written backwards", "word written backwards", ["GARDEN"], "PLANET", "The code for {} is {}. What is the code for {}?"); lt("E", "word written backwards", "word written backwards", ["MOTHER"], "SISTER", "Reena changes {} into {} in her diary. Into what does she change {}?")
lt("E", "opposite letters", "opposite letters", ["BIRD"], "FISH", "If {} stands for BIRD".replace("{} stands for BIRD", "{} becomes {}")+", what does {} become?"); lt("E", "opposite letters", "opposite letters", ["COLD"], "WARM", "{} is sent as {} in a secret message. How will {} be sent?")
lt("M", "shift by several steps", "each letter +3", ["BRIDGE"], "TUNNEL", "{} is printed as {} on a puzzle page. How would {} be printed there?"); lt("M", "shift by several steps", "each letter −4", ["WINTER"], "SUMMER", "By a fixed rule {} turns into {}. What does {} turn into?")
lt("M", "plus and minus by turns", "letters at odd places +2, at even places −1", ["FLOWER"], "BRANCH", "In a game {} must be called {}. What must {} be called?"); lt("M", "plus and minus by turns", "letters at odd places −3, at even places +1", ["MARKET"], "POCKET", "The key changes {} to {}. To what does it change {}?")
lt("M", "growing steps", "letters +1, +2, +3 and so on", ["TIGER"], "HORSE", "The zoo writes {} on its list as {}. How does it write {}?"); lt("M", "growing steps", "letters −1, −2, −3 and so on", ["PAPER"], "CLOTH", "A shop marks {} with the code {}. With which code does it mark {}?")
lt("M", "backwards and shifted", "reversed, then each letter +1", ["SILVER"], "COPPER", "On a metal box {} is stamped as {}. What is stamped for {}?"); lt("M", "backwards and shifted", "reversed, then each letter −2", ["DOCTOR"], "LAWYER", "A machine reads {} and prints {}. What does it print after reading {}?")
lt("M", "exception for vowels", "consonants +1, vowels unchanged", ["MANGO", "PEAR"], "ORANGE", "In a certain code {} is {} and {} is {}. What is {} in that code?"); lt("M", "exception for vowels", "vowels +1, consonants −1", ["TABLE", "DESK"], "STOOL", "A carpenter notes {} as {} and {} as {}. How does he note {}?")
x = "the code letters of this word are different"
for q, w in (("BOTTLE", "BATTLE BOTTOM KETTLE BUTTER"), ("KITCHEN", "THICKEN CHICKEN KITTENS KNITTED"), ("PLATE", "PLANE SLATE PLACE PLANT"), ("HONEY", "MONEY HOTEL PHONE HONES")): wd(q, *[(z, "") for z in w.split()])
lt("M", "exchanged neighbours: find the word", "neighbours exchanged, then each letter +1", ["PENCIL"], "BOTTLE", "If {} is written as {}, which word is written as {}?", True); lt("M", "exchanged neighbours: find the word", "neighbours exchanged", ["FRIDAY"], "KITCHEN", "{} appears as {} in a code book. Which word appears there as {}?", True)
lt("M", "shift: find the word", "each letter +2", ["GLASS"], "PLATE", "{} is hidden as {}. Which word is hidden as {}?", True); lt("M", "shift: find the word", "letters at odd places +1, at even places −1", ["SUGAR"], "HONEY", "The label of {} shows {}. The label of which word shows {}?", True)
lt("M", "halves of the word", "the two halves exchanged", ["SUNDAY"], "RETURN", "With a trick {} is changed to {}. To what will the same trick change {}?"); lt("M", "halves of the word", "each half written backwards", ["TEMPLE"], "MOSQUE", "The notice board shows {} as {}. How does it show {}?")
lt("D", "two operations together", "opposite letters, written backwards", ["RIVER"], "OCEAN", "A sailor codes {} as {}. How will he code {}?"); lt("D", "two operations together", "consonants opposite, vowels +1", ["FATHER"], "COUSIN", "In a family code {} is {}. What is {} in this code?")
lt("D", "shift by the length of the word", "each letter moved by the number of letters of the word", ["BOY", "CHILD"], "PARENT", "{} is coded as {} and {} as {}. How is {} coded by the same rule?"); lt("D", "shift by the length of the word", "each letter moved by the number of letters of the word", ["RED", "GREEN"], "BLUE", "A painter writes {} as {} and {} as {}. How does he write {}?")
Wd = r"\b[A-Z]{3,}\b"
def isl(m, o):
    t = m.string; w = re.findall(Wd, t); dec = bool(re.search(r"[wW]hich word", t)); n = len(w); assert n % 2; pr = [(w[i], w[i+1]) for i in range(0, n-1, 2)]; L = learn(pr); assert L, pr
    return [x for x in o.values() if any((f(x) == w[-1]) if dec else (f(w[-1]) == x) for f in L.values())]
# ---------- letters to digits
def digits(d, concept, ws, q, mp, stem, extra=None):
    M_ = {}; [M_.setdefault(c, str(x)) for w, x in zip(ws, mp) for c, x in zip(w, str(x))]; assert all("".join(M_[c] for c in w) == str(x) for w, x in zip(ws, mp)) and len(set(M_.values())) == len(M_), M_
    r = "".join(M_[c] for c in q); w = [(r[1]+r[0]+r[2:], "first two digits exchanged"), (r[:-2]+r[-1]+r[-2], "last two digits exchanged"), (r[::-1], "written backwards"), (r[:-1]+str((int(r[-1])+1) % 10), "last digit read wrongly"), (r[:2]+str((int(r[2])+3) % 10)+r[3:], "third digit read wrongly")]
    add(d, concept, stem.format(*[x for p in zip(ws, mp) for x in p], q), r, [x for x in w if x[0] != r], ", ".join(f"{c} = {M_[c]}" for c in sorted(set(q)))+f". {q} = {r}.", "digit codes")
digits("E", "letters to digits, one word", ["TRADE"], "RATED", [63914], "If {} is coded as {}, what is the code of {}?"); digits("E", "letters to digits, one word", ["STREAM"], "MASTER", [805217], "The word {} has the code number {}. Which code number has {}?")
digits("M", "letters to digits, two words", ["ROUND", "CABLE"], "BOULDER", [51493, 72608], "If {} is {} and {} is {} in a number code, what is {}?"); digits("M", "letters to digits, two words", ["MOUSE", "TRAIN"], "STATION", [27415, 80369], "A clerk files {} under {} and {} under {}. Under which number does he file {}?")
@R(r"(number code|A clerk files|code number|is coded as \d+)")
def _(m, o, d, data):
    t = re.findall(r"\b[A-Z]{3,}\b|\b\d{3,}\b", m.string); M_ = {}
    for a, b in zip(t[:-1:2], t[1::2]): M_.update(zip(a, b))
    return "".join(M_[c] for c in t[-1])
# ---------- numbers from places
N = {"sum of the places": lambda w: sum(map(P, w)), "sum of the places from the end (Z = 1)": lambda w: sum(27-P(c) for c in w), "sum of the places + number of letters": lambda w: sum(map(P, w))+len(w), "sum of the places − number of letters": lambda w: sum(map(P, w))-len(w), "sum of the places × number of letters": lambda w: sum(map(P, w))*len(w), "twice the sum of the places": lambda w: 2*sum(map(P, w)), "number of letters squared": lambda w: len(w)**2, "place of the first letter × place of the last letter": lambda w: P(w[0])*P(w[-1]), "place of the first letter + place of the last letter": lambda w: P(w[0])+P(w[-1]), "consonants added, vowels subtracted": lambda w: sum(P(c)*(-1 if c in V else 1) for c in w)}
def num(d, concept, rule, ex, q, stem):
    f = N[rule]; r = f(q); pr = [(a, f(a)) for a in ex]; L = {n: g for n, g in N.items() if all(g(a) == b for a, b in pr)}; assert {g(q) for g in L.values()} == {r}, L
    w = [(g(q), f"uses '{n}'") for n, g in N.items() if g(q) != r and abs(g(q)-r) < 60 and g(q) > 0]; K.rng.shuffle(w); w = w[:2]+[(r+1, "adding slip of 1"), (r-1, "adding slip of 1"), (r+10, "adding slip of 10")]
    add(d, concept, stem.format(*[x for p in pr for x in p], q), r, w, f"Rule: {rule}. "+", ".join(f"{a} = {b}" for a, b in pr)+f", {q} = {r}.")
num("M", "number code: sum of places", "sum of the places", ["BAT", "GOAL"], "TEAM", "If {} = {} and {} = {}, then {} = ?"); num("M", "number code: sum of places", "sum of the places from the end (Z = 1)", ["ICE", "LAKE"], "RIVER", "In a list {} has the value {} and {} has the value {}. What is the value of {}?")
num("M", "number code: first and last letter", "place of the first letter × place of the last letter", ["DUCK", "FROG"], "HEN", "Every word gets a number: {} gets {} and {} gets {}. Which number does {} get?"); num("M", "number code: first and last letter", "place of the first letter + place of the last letter", ["PEPPER", "SALT"], "GINGER", "A cook gives {} the number {} and {} the number {}. Which number does {} receive?")
num("M", "number code with two operations", "sum of the places + number of letters", ["PEN", "BOOK"], "PAPER", "A teacher writes {} as {} and {} as {}. As which number does the teacher write {}?"); num("M", "number code with two operations", "consonants added, vowels subtracted", ["SHIP", "BOAT"], "TRAIN", "For a traveller {} means {} and {} means {}. What does {} mean?")
@R(r"^(?=.*\b[A-Z]{3,}\b.*\d+.*\b[A-Z]{3,}\b.*\d+)(?!.*\bCode\b)(?!.*letter table)")
def _(m, o, d, data):
    t = re.findall(r"\b[A-Z]{3,}\b|\b\d+\b", m.string); pr = [(t[0], int(t[1])), (t[2], int(t[3]))]; return list({g(t[4]) for g in N.values() if all(g(a) == b for a, b in pr)})
# ---------- changed names
ANS = {"What is the colour of milk?": "white", "What do we wear on the feet in the rain?": "boots", "Where do fish live?": "water", "What do we use to cut cloth?": "scissors", "What do we drink when we are thirsty?": "water", "On what do trains run?": "rails", "What shines in the sky by day?": "sun", "What do we use to write on paper?": "pen", "What is the colour of fresh grass?": "green", "Which animal is the mother of a calf?": "cow", "Where do sick people stay for treatment?": "hospital", "What do bees make?": "honey"}
def names(d, concept, chain, q, stem):
    a = ANS[q]; N_ = dict(zip(chain, chain[1:])); r = N_[a]; w = [(a, "is the real answer before the names are changed")]+[(N_[r], "goes one step too far")]*(r in N_)+[(x, "is not the new name of "+a) for x in chain if x not in (a, r, N_.get(r))]
    add(d, concept, stem.format(", ".join(f"'{x}' is called '{y}'" for x, y in zip(chain[:-2], chain[1:-1]))+f" and '{chain[-2]}' is called '{chain[-1]}'")+" "+q, r.capitalize(), [(x.capitalize(), y) for x, y in w], f"Real answer: {a}. '{a}' is called '{r}'.", "words")
I1 = "Suppose {}."
names("E", "changed names: direct", ["red", "white", "blue", "black", "yellow", "brown"], "What is the colour of milk?", "On one painter's box the labels are wrong: {}."); names("E", "changed names: direct", ["pen", "knife", "spoon", "cup", "plate", "bowl"], "What do we use to write on paper?", "In a strange house {}.")
names("M", "changed names", ["cow", "tiger", "parrot", "snake", "camel", "goat"], "Which animal is the mother of a calf?", "In a children's play {}."); names("M", "changed names", ["school", "hospital", "bank", "station", "market", "temple"], "Where do sick people stay for treatment?", "In a new town plan {}.")
def names2(d, concept, prs, q, stem, two):
    """names given in mixed order; two: the answer must be followed for two steps"""
    N_ = dict(prs); a = ANS[q]; r = N_[N_[a]] if two else N_[a]; al = list(dict.fromkeys(x for p in prs for x in p)); w = [(a, "is the real answer, without any new name"), (N_[a], "stops after one change") if two else (N_.get(N_[a]), "goes one step too far")]+[(next((x for x, y in prs if y == a), None), f"is the thing that is now called '{a}' (reads the code backwards)")]+[(x, "does not stand in the right place of the chain") for x in al]
    w = [(x.capitalize(), y) for x, y in w if x and x != r]; add(d, concept, stem.format(", ".join(f"'{x}' is called '{y}'" for x, y in prs[:-1])+f" and '{prs[-1][0]}' is called '{prs[-1][1]}'")+" "+q, r.capitalize(), w, f"Real answer: {a}. {a} → {N_[a]}"+(f" → {r} (the second change is also made)." if two else "."), "words")
names2("M", "changed names in mixed order", [("rails", "wings"), ("water", "rails"), ("road", "water"), ("wings", "wheels"), ("wheels", "road")], "On what do trains run?", "For a story {}.", False); names2("M", "changed names in mixed order", [("honey", "salt"), ("milk", "honey"), ("sugar", "milk"), ("salt", "oil"), ("oil", "sugar")], "What do bees make?", "A joker says that {}.", False)
names2("D", "changed names, changed twice", [("sun", "moon"), ("moon", "star"), ("star", "cloud"), ("cloud", "rain"), ("rain", "sun")], "What shines in the sky by day?", "The names are changed, and then the new names are changed again by the same list: {}. After both changes, use the last name.", True); names2("D", "changed names, changed twice", [("needle", "pen"), ("scissors", "needle"), ("thread", "scissors"), ("pen", "button"), ("button", "thread")], "What do we use to cut cloth?", "A tailor changes the names of his things, and the next day he changes the new names again by the same list: {}. After both days, use the last name.", True)
@R(r"' is called '")
def _(m, o, d, data):
    t = m.string; N_ = dict(re.findall(r"'(\w+)' is called '(\w+)'", t)); q = next(x for x in ANS if t.endswith(x)); a = N_[ANS[q]]; return N_[a] if "use the last name" in t else a
# ---------- sentence codes
def sent(d, concept, sn, cd, ask, back=False, stem=""):
    """sn: sentences, cd: codes as lists of code words; unique solution is checked"""
    t = "; ".join(f"'{a}' is written as '{b}'" for a, b in zip(sn, cd)); S = [a.split() for a in sn]; C = [b.split() for b in cd]; sol = maps(S, C)
    r = {tuple(sorted(x[w] for w in ask.split())) if not back else next(k for k, v in x.items() if v == ask) for x in sol}; assert len(r) == 1, (ask, r); r = r.pop(); r = r if back else " ".join(r)
    M_ = sol[0]; al = sorted({c for c in (M_ if back else {v: 1 for v in M_.values()})}); tv = {v: k for k, v in M_.items()}
    if len(ask.split()) == 1: w = [(x, f"is the code of '{tv[x]}'" if not back and len({z[tv[x]] for z in sol}) == 1 else f"has the code '{M_[x]}'" if back and len({z[x] for z in sol}) == 1 else "does not stand in the same sentences") for x in al if x != r]
    K.rng.shuffle(w); add(d, concept, f"In a certain code {t}. "+(f"Which word has the code '{ask}'?" if back else f"What is the code for '{ask}'?"), r, w, "Compare the sentences that share the word: "+("the code" if back else f"'{ask}'")+" stands in "+" and ".join(str(i+1) for i, (a, b) in enumerate(zip(S, C)) if (ask in (b if back else a)))+f". Only '{r}' is common there"+" or is left over when the other words are known.", "words" if back else "code words")
def maps(S, C):
    W = sorted({w for s in S for w in s}); X = sorted({c for s in C for c in s}); dom = {w: [c for c in X if all((c in C[i]) == (w in S[i]) for i in range(len(S)))] for w in W}; out = []
    def go(i, M_):
        if i == len(W): out.append(dict(M_)); return
        for c in dom[W[i]]:
            if c not in M_.values(): M_[W[i]] = c; go(i+1, M_); del M_[W[i]]
    go(0, {}); return out
sent("M", "sentence code: common word", ["children like sweet mangoes", "mangoes grow in summer", "summer days are long"], ["pa ti ro ke", "ke mu so la", "la ve bi no"], "mangoes"); sent("M", "sentence code: common word", ["farmers need good rain", "good friends help always", "rain fills the river"], ["zu ka pi to", "re pi lo ga", "mi to su ne"], "good")
sent("M", "sentence code: find the word", ["birds fly very high", "high hills look green", "green birds sing"], ["da ro mi ta", "fu ta le wi", "wi ro pe"], "ro", True); sent("M", "sentence code: find the word", ["trains run on time", "time is never lost", "run fast but never stop"], ["xo be ni ga", "ga tu ya ho", "be cu so ho ri"], "ho", True)
sent("D", "sentence code: by elimination", ["we play chess daily", "they play cards", "we watch chess", "they watch films daily"], ["ne ro ta si", "ta gu mo", "ro vi ne", "vi gu lu si"], "daily"); sent("D", "sentence code: by elimination", ["bread and butter", "butter or jam", "jam and honey or milk"], ["lo si ta", "ta ku me", "me fa si ku wo"], "bread")
@R(r"^In a certain code '")
def _(m, o, d, data):
    t = m.string; pr = re.findall(r"'([a-z ]+)' is written as '([a-z ]+)'", t); sol = maps([a.split() for a, _ in pr], [b.split() for _, b in pr]); x = re.search(r"(?:code '(\w+)'|code for '(\w+)')\?", t)
    return list({next(k for k, v in s.items() if v == x[1]) if x[1] else s[x[2]] for s in sol})
# ---------- code table with conditions
TB = dict(zip("BAKETROMDU", "3#7@5&2%49")); CN = [(lambda w: w[0] in V and w[-1] in V, "If the first and the last letter are vowels, both get the code *."), (lambda w: w[0] not in V and w[-1] not in V, "If the first and the last letter are consonants, their two codes are exchanged.")]
def cond(d, w, i):
    b = [TB[c] for c in w]; c = b[:]
    hit = [f(w) for f, _ in CN]
    if hit[0]: c[0] = c[-1] = "*"
    if hit[1]: c[0], c[-1] = b[-1], b[0]
    r = "".join(c); b = "".join(b); alt = [(b, "uses the table only and forgets the condition"), (b[-1]+b[1:-1]+b[0], "exchanges the end codes, a condition that is not for this group"), ("*"+b[1:-1]+"*", "puts * at both ends, a condition that is not for this group"), (r[::-1], "written backwards"), (r[0]+r[2]+r[1]+r[3:], "second and third code exchanged"), (b[0]+b[1:-1][::-1]+b[-1], "middle codes turned round")]
    add(d, "letter table with conditions", "A letter table gives these codes: "+", ".join(f"{k} = {v}" for k, v in TB.items())+". "+" ".join(t for _, t in CN)+f" What is the code of {w}?", r, [x for x in alt if x[0] != r], f"Table: {b}. "+("First and last letter are vowels: both *." if hit[0] else "First and last letter are consonants: exchange the two codes." if hit[1] else "No condition applies.")+f" Code: {r}.", "symbol codes")
K.Q = [q for q in K.Q if q]
cond("D", "BATKOMR", 0) ; cond("D", "ETMKDU", 1)
@R(r"^A letter table gives these codes: (.+?)\. If .+ What is the code of ([A-Z]+)")
def _(m, o, d, data):
    T_ = dict(x.split(" = ") for x in m[1].split(", ")); w = m[2]; x = [T_[c] for c in w]
    if w[0] in V and w[-1] in V: x = ["*"]+x[1:-1]+["*"]
    elif w[0] not in V and w[-1] not in V: x[0], x[-1] = x[-1], x[0]
    return "".join(x)
lt("M", "opposite letters and one step", "opposite letters, then each letter +1", ["PLANT"], "FRUIT", "A gardener hides {} as {}. How does he hide {}?"); lt("M", "opposite letters and one step", "opposite letters, then each letter +1", ["NIGHT"], "DREAM", "In a sleep diary {} is noted as {}. How is {} noted?")
lt("M", "two letters change places", "first and last letter exchanged", ["PLANE"], "TRAIN", "A sign writer paints {} as {}. How does he paint {}?"); lt("M", "two letters change places", "first and last letter exchanged", ["DRIVER"], "GUARDS", "A printing fault turns {} into {}. Into what does the same fault turn {}?")
# digits: the code is given, the word is asked
def dback(d, ws, mp, code, right, wrong, stem):
    M_ = {c: x for w, n in zip(ws, mp) for c, x in zip(w, str(n))}; e = lambda w: "".join(M_[c] for c in w); assert e(right) == str(code) and len(set(M_.values())) == len(M_)
    add(d, "number code: find the word", stem.format(*[x for p in zip(ws, mp) for x in p], code), right, [(w, f"its code number would be {e(w)}") for w in wrong.split()], ", ".join(f"{v} = {k}" for k, v in sorted(M_.items(), key=lambda z: z[1]))+f". So {code} is {right}.", "words")
dback("M", ["STEAL", "PRICK"], [36274, 18905], 4762, "LATE", "TALE TEAL SEAT LEAP", "When {} is {} and {} is {}, which of these words is numbered {}?")
dback("M", ["SPARE", "CLOTH"], [24079, 63581], 2907, "SEAR", "EARS ARES PEAR SPAR", "A librarian numbers {} as {} and {} as {}. Which word gets the number {}?")
@R(r"which of these words is numbered|A librarian numbers")
def _(m, o, d, data):
    t = re.findall(r"\b[A-Z]{3,}\b|\b\d{3,}\b", m.string); M_ = {}
    for a, b in zip(t[:-1:2], t[1::2]): M_.update(zip(a, b))
    return [x for x in o.values() if "".join(M_[c] for c in x) == t[-1]]
H = {"places of the letters": lambda w: [P(c) for c in w], "places of the letters, from the last letter to the first": lambda w: [P(c) for c in w[::-1]], "places counted from Z = 1": lambda w: [27-P(c) for c in w], "places of the letters, each + 1": lambda w: [P(c)+1 for c in w], "places of the letters, each − 1": lambda w: [P(c)-1 for c in w], "places counted from Z = 1, from the last letter to the first": lambda w: [27-P(c) for c in w[::-1]]}
def plc(d, rule, a, q, stem):
    j = lambda v: "-".join(map(str, v)); r = H[rule](q); w = [(j(f(q)), f"uses '{n}'") for n, f in H.items() if f(q) != r]; K.rng.shuffle(w); add(d, "place numbers of the letters", stem.format(a, j(H[rule](a)), q), j(r), w, f"Rule: {rule}. {a} = {j(H[rule](a))}, {q} = {j(r)}.", "number rows")
plc("M", "places counted from Z = 1", "CAVE", "ROCK", "On a treasure map {} is marked {}. How is {} marked?"); plc("M", "places of the letters, from the last letter to the first", "JUG", "BOWL", "In a kitchen list {} is entered as {}. How is {} entered?")
@R(r"(treasure map|kitchen list)")
def _(m, o, d, data): a, q = re.findall(r"\b[A-Z]{3,}\b", m.string); v = re.search(r"\d+(?:-\d+)+", m.string)[0]; return ["-".join(map(str, f(q))) for f in H.values() if "-".join(map(str, f(a))) == v]
K.rules.append((re.compile(r"[A-Z]{3,}"), lambda m, o, d, data: isl(m, o)))
K.rules.sort(key=lambda r: 0 if ("letter table" in r[0].pattern and "(?!" not in r[0].pattern) or "librarian" in r[0].pattern or "treasure" in r[0].pattern else 1)
def core(s): return s
