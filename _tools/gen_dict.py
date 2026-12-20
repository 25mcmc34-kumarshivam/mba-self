"""Dictionary & Word Formation: order of five words, words from the letters of a word, common letters, n-letter rearrangements."""
import re
from collections import Counter
from lrkit import Kit, clean, ordn
NAME = "Dictionary & Word Formation"; SHORT = "dict"; KIT = K = Kit(14); add = K.add; SKEL_BY_RULE = False
EASY_TEXT = "Find the first letter that differs."
PATTERN = ("2024 Slot 1 LR: five words as options, asking for the middle, last or third word in dictionary order (5 PYQs), with long common starts such as Shr-, Ill-, Fi-. "
           "Word formation, letters shared by words and letter pairs come from the syllabus; this paper did not ask them.")
WORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "last"}
def diffpos(a, b):
    k = next((i for i in range(min(len(a), len(b))) if a[i].lower() != b[i].lower()), None); return k
def order(d, n, words, stem, concept):
    w = words.split(); s = sorted(w, key=str.lower); right = s[n-1]; assert len(set(map(str.lower, w))) == 5
    wrong = []
    for x in s:
        if x == right: continue
        k = diffpos(x, right); pre = right[:k] if k is not None else right
        rel = "before" if x.lower() < right.lower() else "after"
        why = f"comes {rel} {right}: " + (f"after '{pre}' the letter {x[k].upper()} is {'earlier' if rel == 'before' else 'later'} than {right[k].upper()}" if k is not None and pre else f"{x[0].upper()} is {'earlier' if rel == 'before' else 'later'} than {right[0].upper()}" if k is not None else "the shorter word stands first")
        wrong.append((x, why))
    add(d, concept, stem, right, wrong, "Order: "+", ".join(s)+".", "words")
Q1 = "Which of the following words will come {} in the dictionary?"
order("E", 1, "Market Marble Margin Marine Martyr", "If the five words are arranged as in a dictionary, which word will stand first?", "order: first word")
order("E", 5, "Plant Planet Plank Plane Plan", "Which of these words will be the last one in a dictionary?", "order: last word")
order("E", 3, "Candle Camel Cattle Castle Carpet", "Which word will be in the middle if the words are arranged in dictionary order?", "order: middle word")
order("E", 2, "Orange Orbit Orchid Order Organ", "Which word will come second when these words are put in dictionary order?", "order: second word")
order("M", 3, "Transit Transfer Translate Transmit Transform", "Which of the following will be the middle word in dictionary order?", "order: middle, long common start")
order("M", 3, "Contest Contempt Content Contend Context", "Five words have to be written in dictionary order. Which one will be third?", "order: middle, long common start")
order("M", 5, "Reserve Resemble Resent Reservoir Reside", "Which word will be written last if the five words are arranged alphabetically?", "order: last, long common start")
order("M", 5, "Prelude Premature Premier Premium Premise", "In a dictionary, after the other four words comes one of these words. Which one?", "order: last, long common start")
order("M", 4, "Strength Stretch Stress Strict Stream", "Which word will be at the fourth place in dictionary order?", "order: fourth word")
order("M", 4, "Bracket Brace Bracelet Brave Brass", "Arrange the words alphabetically. Which word will have exactly three words before it?", "order: fourth word")
order("M", 2, "Quarrel Quarry Quart Quarter Quartz", "Which word will have only one word before it in a dictionary?", "order: second, close words")
order("M", 2, "Interval Interview Intervene Interrupt Interpret", "Arranged as in a dictionary, which of these words will be second?", "order: second, close words")
order("M", 3, "Grieve Grim Grievance Grid Grill", "Two words will come before it and two after it in the dictionary. Which word is it?", "order: middle, short and long words")
order("M", 3, "Form Formal Format Formula Former", "Which of these words will occupy the central place in alphabetical order?", "order: middle, short and long words")
order("M", 1, "Dissolve Dissent Dissect Disserve Dissuade", "A page of a dictionary has these five words. Which one will be read first?", "order: first, close words")
order("M", 1, "Parallel Paralyse Parasite Parachute Paradise", "Which of the five words will be at the top of an alphabetical list?", "order: first, close words")
def rev(d, n, words, stem, concept):
    """counted from the end of the order"""
    w = words.split(); s = sorted(w, key=str.lower)[::-1]; right = s[n-1]
    add(d, concept, stem, right, [(x, f"is {ordn(s.index(x)+1)} from the end" + (f": this is the answer if you count from the start" if sorted(w, key=str.lower)[n-1] == x else "")) for x in s if x != right], "Dictionary order: "+", ".join(s[::-1])+".", "words")
rev("M", 2, "Commerce Comment Command Commit Common", "If the words are arranged in the reverse of dictionary order, which word will be second?", "order: reverse")
rev("M", 4, "Physics Phrase Photo Phoenix Phonetic", "The words are written in the reverse of dictionary order. Which word will be fourth?", "order: reverse")
def nth(n):
    def f(m, o, d, data):
        s = sorted(o.values(), key=lambda x: x.lower()); return s[n-1] if n > 0 else s[n]
    return f
for rx, n in ((r"^If the five words are arranged.*stand first\?|^A page of a dictionary.*read first\?|top of an alphabetical list", 1), (r"^Which of these words will be the last one|be written last|^In a dictionary, after the other four", 5), (r"reverse of dictionary order.*be second\?", -2), (r"reverse of dictionary order.*be fourth\?", -4),
              (r"come second when|only one word before it|these words will be second\?", 2), (r"of them is in the middle|in the middle if|the middle word in|which one will be third|^Five words have to|^Two words will come before it|central place", 3), (r"at the fourth place|exactly three words before", 4)): K.rule(rx)(nth(n))
# ---------- a sixth word joins the list
def after(d, g, words, side, concept):
    w = words.split(); s = sorted(w+[g]); i = s.index(g); r = s[i+1] if side == "after" else s[i-1]; o = s[i-1] if side == "after" else s[i+1]
    add(d, concept, f"The five words below and the word {g} are put in dictionary order. Which word comes just {side} {g}?", r, [(x, f"comes just {'before' if side == 'after' else 'after'} {g}" if x == o else f"is number {s.index(x)+1} in the list, and {g} is number {i+1}") for x in w if x != r], "Order: "+", ".join(s)+".", "words")
after("M", "Station", "Statue Static Stature State Status", "after", "order: neighbour of a given word"); after("M", "Generous", "General Genetic Generate Genius Generic", "before", "order: neighbour of a given word")
@K.rule(r"^The five words below and the word (\w+) are put .+ just (after|before)")
def _(m, o, d, data): s = [x for x in o.values()]; s = [x for x in s if (x.lower() > m[1].lower()) == (m[2] == "after")]; return min(s, key=str.lower) if m[2] == "after" else max(s, key=str.lower)
def place(d, g, words, concept):
    w = words.split(); s = sorted(w+[g]); n = s.index(g)+1; P = [WORD[i].capitalize() for i in range(1, 6)]
    add(d, concept, f"The words {', '.join(w[:-1])} and {w[-1]} are already in a list in dictionary order. At which place must the word {g} be added?", P[n-1], [(P[i], f"would put {g} in front of {s[i+1] if i >= n-1 else s[i]}" if i < n-1 else f"would put {g} behind {s[i]}") for i in range(5) if i != n-1], "Order: "+", ".join(s)+".", "places")
place("M", "Proceed", "Procedure Process Proclaim Procure", "order: place of a new word"); place("M", "Concise", "Conceal Concert Conclude Concrete", "order: place of a new word")
@K.rule(r"^The words (.+) are already in a list in dictionary order\. At which place must the word (\w+) be")
def _(m, o, d, data): return WORD[1+sum(x.lower() < m[2].lower() for x in re.findall(r"[A-Z]\w+", m[1]))]
order("M", 3, "Economic Ecology Economist Economy Economise", "Words of the same family are to be put in dictionary order. Which of them is in the middle?", "order: same family of words")
order("M", 4, "Nationality National Nationalise Native Nationalist", "Words with nearly the same start are put in dictionary order. Which of them is at the fourth place?", "order: same family of words")
# ---------- words from the letters of a word
def can(w, src): return not Counter(w.upper())-Counter(src.upper())
def missing(w, src): return Counter(w.upper())-Counter(src.upper())
def reason(w, src, pos):
    m = missing(w, src)
    if not m: return f"can be formed from {src}"
    L, n = next(iter(m.items())); have = src.upper().count(L); return f"cannot be formed: {src} has " + (f"no {L}" if not have else f"only {'one' if have == 1 else 'two' if have == 2 else have} {L}, the word needs {have+n}")
def form(d, src, right, others, neg, concept, stem):
    o = others.split(); assert can(right, src) != neg and all(can(x, src) == neg for x in o), [(x, can(x, src)) for x in [right]+o]
    add(d, concept, stem.format(src), right, [(x, reason(x, src, neg)) for x in o], reason(right, src, neg)[0].upper()+reason(right, src, neg)[1:]+(". The other four use only letters of the word." if neg else ". Check the letters one by one, with their number."), "words")
NO = "Which of the following words cannot be formed from the letters of the word {}?"; YES = "Which word can be formed from the letters of the word {}, using each letter only as often as it occurs?"
form("E", "GARDEN", "READY", "GRADE RANGE DANGER DEAN", True, "formation: cannot be formed, easy", "Which of the following words cannot be formed from the letters of the word {}?")
form("E", "THOUSAND", "SOUTH", "SOUTHERN HANDLE STOOD DUSTY", False, "formation: can be formed, easy", "Which word can be formed from the letters of the word {}?")
form("M", "CONSTITUTION", "STATION", "SUCTION NOTION TUITION TONIC", True, "formation: cannot be formed", "One of the five words cannot be made from the letters of {}. Which one is it?")
form("M", "ADMINISTRATION", "MINISTER", "STATION TRADITION MARTIAN RATION", True, "formation: cannot be formed", "Four of the words can be made from the letters of {}. Which one cannot?")
form("M", "ENVIRONMENT", "MOVEMENT", "ENTER INVENTOR MINT VENOM", True, "formation: letter used too often", "The letters of {} are printed on cards, one letter on each card. Which word cannot be made with these cards?")
form("M", "PHARMACEUTICAL", "PRACTICE", "HEATER PATIENT HAMMER TEACHER", False, "formation: can be formed", "Which word can be formed from the letters of the word {}, using each letter only as often as it occurs?")
form("M", "CONVERSATION", "OVATION", "RESERVE SERVICES VERSIONS NATIONAL", False, "formation: can be formed", "Only one of these words is made completely of letters of {}, no letter being used too often. Which one?")
form("D", "INDEPENDENCE", "DEEPENED", "PENDING DEPENDENT DEFEND PENANCE", False, "formation: repeated letters", "A child has letter blocks that spell {}, and nothing else. Which word can the child build?")
form("D", "ACCOMMODATION", "COMMODITY", "COMMA ACTION AMMO DOMAIN", True, "formation: repeated letters", "From the letters of {} four of these words can be built, one cannot. Which one cannot?")
@K.rule(r"(cannot be formed|cannot be made|Which one cannot|which word cannot|Which word cannot)")
def _(m, o, d, data):
    s = re.findall(r"\b[A-Z]{5,}\b", m.string)[0]; return [w for w in o.values() if Counter(w)-Counter(s)]
@K.rule(r"(can be formed|made completely of letters|can the child build)")
def _(m, o, d, data):
    s = re.findall(r"\b[A-Z]{5,}\b", m.string)[0]; return [w for w in o.values() if not Counter(w)-Counter(s)]
# ---------- one word made of given letter numbers
def pick(d, src, idx, word, concept):
    L = "".join(src[i-1] for i in idx); import itertools
    c = word[0]; wr = [(x, y) for x, y in ((word[1], f"is the second letter of {word}"), (word[-1], f"is the last letter of {word}"), (word[2], f"is the third letter of {word}"), (src[0], f"is the first letter of {src}"), (L[0], "is the first chosen letter before they are rearranged"), (L[-1], "is the last chosen letter before they are rearranged"), (word[3], f"is the fourth letter of {word}")) if x != c]
    assert sorted(L) == sorted(word)
    ps = ", ".join(ordn(i).replace("st", "^{st}").replace("nd", "^{nd}").replace("rd", "^{rd}").replace("th", "^{th}") for i in idx[:-1])+" and "+ordn(idx[-1]).replace("st", "^{st}").replace("nd", "^{nd}").replace("rd", "^{rd}").replace("th", "^{th}")
    add(d, concept, f"The {ps} letters of the word {src} are used, each once, to make one English word that names {HINT[word]}. What is the first letter of this word?", c, wr, f"The letters are {', '.join(L)}. They make {word}.", "letters", data=dict(word=word))
HINT = {"TIGER": "an animal", "RIVER": "flowing water", "PLANET": "a body that goes round a star", "CAMEL": "an animal", "TABLE": "a piece of furniture", "MANGO": "a fruit", "ORANGE": "a fruit", "PARROT": "a bird"}
pick("M", "REGISTRATION", [4, 1, 3, 2, 6], "TIGER", "one word from chosen letters")
pick("M", "COMPLEMENTARY", [1, 11, 3, 6, 5], "CAMEL", "one word from chosen letters")
pick("D", "INTERPOLATE", [9, 2, 6, 8, 3, 4], "PLANET", "one word from chosen letters, longer")
pick("D", "DEMONSTRATING", [4, 8, 9, 12, 13, 2], "ORANGE", "one word from chosen letters, longer")
BANK = "TIGER RIVER PLANET CAMEL TABLE MANGO ORANGE PARROT".split()
@K.rule(r"^The (.+) letters of the word ([A-Z]+) are used, each once")
def _(m, o, d, data):
    L = sorted(m[2][int(x)-1] for x in re.findall(r"(\d+)", m[1])); w = [w for w in BANK if sorted(w) == L]; assert len(w) == 1; return w[0][0]
# ---------- position after rearranging the letters of one word
def same(d, w, concept):
    s = sorted(w); n = sum(a == b for a, b in zip(w, s)); NM = ["None", "One", "Two", "Three", "Four", "Five", "Six"]
    add(d, concept, f"If the letters of the word {w} are arranged in alphabetical order, how many letters will not change their place?", NM[n], [(NM[k], "places counted wrongly; compare "+w+" with "+"".join(s)) for k in sorted(range(7), key=lambda k: (abs(k-n), k)) if k != n][:4], f"{w} becomes {''.join(s)}. " + (f"Same place: {', '.join(a for a, b in zip(w, s) if a == b)}." if n else "No place has the same letter."), "counts")
same("M", "BLANKET", "letters that keep their place"); same("M", "DOLPHIN", "letters that keep their place")
@K.rule(r"^If the letters of the word ([A-Z]+) are arranged in alphabetical order, how many")
def _(m, o, d, data): return ["None", "One", "Two", "Three", "Four", "Five", "Six"][sum(m[1][i] == sorted(m[1])[i] for i in range(len(m[1])))]
def kth(d, w, k, side, concept):
    s = "".join(sorted(w)); r = s[k-1] if side == "left" else s[-k]
    wr = [(s[-k] if side == "left" else s[k-1], "counts from the wrong end"), (w[k-1], "counts in the word before it is arranged"), (s[k] if side == "left" else s[-k-1], "goes one place too far"), (s[k-2] if side == "left" else s[-k+1], "stops one place early"), (w[-k], "counts from the end of the word before it is arranged"), (s[0], "takes the first letter")]
    add(d, concept, f"The letters of {w} are written in alphabetical order from left to right. Which letter is {ordn(k).replace('th', '^{th}').replace('rd', '^{rd}')} from the {side}?", r, [x for x in wr if x[0] != r], f"Alphabetical order: {' '.join(s)}.", "letters")
kth("E", "JOURNALIST", 4, "right", "place after arranging the letters"); kth("E", "BACKGROUND", 3, "left", "place after arranging the letters")
@K.rule(r"^The letters of ([A-Z]+) are written in alphabetical order from left to right\. Which letter is (\d+) ?\w\w from the (left|right)")
def _(m, o, d, data): s = sorted(m[1]); k = int(m[2]); return s[k-1] if m[3] == "left" else s[len(s)-k]
# ---------- letters common to words
def common(d, ws, concept, stem):
    w = ws.split(); c = set(w[0]).intersection(*w[1:]); assert len(c) == 1, c; c = c.pop()
    cnt = Counter(x for a in w for x in set(a)); pool = [x for x, _ in cnt.most_common() if x != c]
    add(d, concept, stem.format(", ".join(w[:-1])+" and "+w[-1]), c, [(x, "is missing in "+next(a for a in w if x not in a)) for x in pool], f"{c} is the only letter that stands in all {'three' if len(w) == 3 else 'four' if len(w) == 4 else 'five'} words.", "letters")
common("E", "BIRD CLOUD DANCE", "letter common to words, easy", "Which letter is common to the words {}?")
common("E", "STONE GLOVE CROWD", "letter common to words, easy", "Which letter occurs in each of the words {}?")
common("M", "PLASTIC MIRACLE CHAPTER SCHOOL", "letter common to words", "Only one letter is used in all the words {}. Which letter is it?")
common("M", "KITCHEN BLANKET MONKEY SKULL", "letter common to words", "Which single letter can be found in every one of the words {}?")
@K.rule(r"words ([A-Z]{3,}(?:, [A-Z]+)+ and [A-Z]+)[.?]")
def _(m, o, d, data):
    w = re.findall(r"[A-Z]+", m[1]); return [x for x in o.values() if all(x in a for a in w)]
# ---------- a letter that can stand at the gap
def gap(d, parts, ans, wrong, concept, stem):
    add(d, concept, stem.format(", ".join(parts)), ans, wrong, "The words are "+", ".join(p.replace("_", ans) for p in parts)+".", "letters", data=dict(words=WORDS))
WORDS = set("TEAT LEAR BARD DUSK TUSK HUSK MUSK RUSK BUSK CRANE FLAME SHIRT SKIRT SPORT SHORT SNORT PLANT PLANE GRAPE DRAPE CRATE GRATE PLATE SLATE BRAIN TRAIN DRAIN GRAIN STONE ATONE CRIME PRIME GRIME PRICE SLICE SPICE CLOCK BLOCK FLOCK BLAME SHAME FRAME GRACE TRACE BRACE PLACE SPACE BRIDE PRIDE SLIDE GLIDE GRAIL TRAIL FRAIL BRICK TRICK PRICK CRICK CLICK SLICK FLICK BOAT COAT GOAT MOAT BOLD COLD GOLD HOLD FOLD MOLD SOLD TOLD BEAR DEAR FEAR GEAR HEAR NEAR PEAR REAR SEAR TEAR WEAR YEAR BEAT HEAT MEAT NEAT PEAT SEAT FEAT BOOK COOK HOOK LOOK NOOK TOOK ROOK BAKE CAKE FAKE LAKE MAKE RAKE TAKE WAKE SAKE BARK DARK HARK LARK MARK PARK BALL CALL FALL GALL HALL MALL TALL WALL BILL FILL GILL HILL KILL MILL PILL SILL TILL WILL TEN TIN TAN TON PAN PEN PIN PUN FAN FIN FUN FEN LAMP CAMP DAMP RAMP TAMP VAMP RICE DICE LICE MICE NICE VICE BEND FEND LEND MEND REND SEND TEND WEND DUST BUST GUST JUST LUST MUST RUST CORD FORD LORD WORD WARD CARD HARD LARD BAND HAND LAND SAND WAND TAIL FAIL HAIL JAIL MAIL NAIL PAIL RAIL SAIL BAIL WAIL".split())
def gapset(d, ends, ans, concept, stem):
    """one letter that makes a word with every ending: checked with the word list above"""
    ok = lambda x, e: x+e in WORDS; assert all(ok(ans, e) for e in ends), ans
    good = [x for x in "ABCDEFGHIJKLMNOPRSTVWY" if all(ok(x, e) for e in ends)]
    c = sorted((x for x in "BCDFGHJLMNPRSTW" if x not in good), key=lambda x: -sum(ok(x, e) for e in ends))
    add(d, concept, stem.format(", ".join("_"+e for e in ends)), ans, [(x, f"{x}{next(e for e in ends if not ok(x, e))} is not a word") for x in c], "The words are "+", ".join(ans+e for e in ends)+".", "letters", data=dict(ok=True))
gapset("M", ["ICE", "AMP", "USK", "ARK"], "D", "one letter for several gaps", "One letter completes all the words {}. Which letter is it?")
gapset("M", ["ILL", "EAT", "OLD", "AND"], "H", "one letter for several gaps", "Which letter can be put before each of the endings {} to make a word every time?")
@K.rule(r"(?:all the words|each of the endings) ((?:_ ?[A-Z]+(?:, )?)+)")
def _(m, o, d, data): e = re.findall(r"[A-Z]+", m[1]); return [x for x in o.values() if all(x+z in WORDS for z in e)]
# ---------- rank of a word among the arrangements of its letters
from itertools import permutations
def rank(d, w, concept):
    P = sorted({"".join(p) for p in permutations(w)}); r = P.index(w)+1; o = [(r-1, "gives the number of arrangements before it"), (r+1, "counts the word itself twice"), (len(P)-r+1, "counts from the end"), (len(P), "gives the number of all arrangements")]
    st = []; left = sorted(w)
    from math import factorial as F
    for i, ch in enumerate(w[:-1]):
        k = left.index(ch); st.append(f"{k} × {F(len(w)-1-i)}"); left.remove(ch)
    add(d, concept, f"All the arrangements of the letters of {w} are written in dictionary order, whether they have a meaning or not. At which place does {w} itself stand?", ordn(r), [(ordn(a), b) for a, b in o]+[(ordn(r+2), "counts two smaller letters too many at the end")], f"Smaller letters left at each place: {' + '.join(st)} = {r-1} arrangements come before. Place = {r}.", "places")
rank("D", "MILK", "place of a word among all arrangements"); rank("D", "TRACK", "place of a word among all arrangements")
@K.rule(r"^All the arrangements of the letters of ([A-Z]+) .+ At which place")
def _(m, o, d, data): w = m[1]; n = sum(1 for p in permutations(w) if "".join(p) < w); return ordn(n+1)
def at(d, letters, k, concept):
    P = ["".join(p) for p in permutations(sorted(letters))]; r = P[k-1]; n = len(P)
    add(d, concept, f"All the arrangements of the letters {', '.join(letters)} are written in dictionary order. Which one is {ordn(k).replace('th', '^{th}')} in the list?", r, [(P[k], "is one place too far"), (P[k-2], "is one place too early"), (P[n-k], "is counted from the end"), (P[k+1], "is two places too far"), (P[k-3], "is two places too early")], f"Each first letter covers {n//len(letters)} arrangements. Number {k} is {r}.", "letter groups")
at("D", "ABDE", 15, "arrangement at a given place"); at("D", "CEIRT", 50, "arrangement at a given place")
@K.rule(r"^All the arrangements of the letters ((?:[A-Z], )+[A-Z]) are written in dictionary order\. Which one is (\d+)")
def _(m, o, d, data): L = re.findall("[A-Z]", m[1]); P = sorted("".join(p) for p in permutations(L)); return P[int(m[2])-1]
# ---------- meaningless words, order by a changed rule
def revword(d, words, n, concept):
    w = words.split(); s = sorted(w, key=lambda x: x[::-1]); r = s[n-1]; nd = sorted(w)
    add(d, concept, f"Each of the five words is read backwards, and the results are put in dictionary order. Which word gives the {WORD[n] if n != 3 else 'middle'} entry of the list?", r.capitalize(), [(x.capitalize(), f"read backwards it is {x[::-1]}, number {i+1} in the list" + ("; it has the asked place if the words are read forwards" if nd[n-1] == x else "")) for i, x in enumerate(s) if x != r], "Backwards, in order: "+", ".join(x[::-1] for x in s)+".", "words")
revword("D", "GARLAND ISLAND HUSBAND ERRAND BRIGAND", 3, "order of reversed words")
revword("M", "RELATION POSITION EDITION CAUTION AMBITION", 2, "order of reversed words")
@K.rule(r"^Each of the five words is read backwards.+ gives the (\w+) entry")
def _(m, o, d, data): return sorted(o.values(), key=lambda x: x.lower()[::-1])[{"first": 0, "second": 1, "middle": 2, "fourth": 3, "last": 4}[m[1]]]
def between(d, a, b, right, wrong, concept):
    assert a < right < b and not any(a < x < b for x in wrong)
    add(d, concept, f"The first word on a page of a dictionary is {a.capitalize()} and the last word is {b.capitalize()}. Which of these words is on this page?", right.capitalize(), [(x.capitalize(), f"comes {'before '+a.capitalize() if x < a else 'after '+b.capitalize()}") for x in wrong], f"{a.capitalize()} < {right.capitalize()} < {b.capitalize()}.", "words")
between("M", "harbour", "harmony", "harmful", ["harass", "haste", "harness", "happen"], "word between two guide words")
between("M", "silence", "simple", "similar", ["signal", "since", "sight", "sincere"], "word between two guide words")
@K.rule(r"^The first word on a page of a dictionary is (\w+) and the last word is (\w+)\.")
def _(m, o, d, data): a, b = m[1].lower(), m[2].lower(); return [x for x in o.values() if a < x.lower() < b]
# ---------- letter pairs and correct full order
def seqn(d, words, concept):
    w = words.split(); s = sorted(w); num = {x: i+1 for i, x in enumerate(w)}; key = lambda l: ", ".join(str(num[x]) for x in l)
    swaps = []
    for i in range(4): t = s[:]; t[i], t[i+1] = t[i+1], t[i]; swaps.append((key(t), f"puts {t[i].capitalize()} before {t[i+1].capitalize()}"))
    add(d, concept, "Put the words in dictionary order. Which order of the numbers is correct?<br/>"+"&nbsp;&nbsp; ".join(f"{i}. {x.capitalize()}" for i, x in enumerate(w, 1)), key(s), swaps, "Order: "+", ".join(x.capitalize() for x in s)+".", "number orders")
seqn("M", "detail detain deter detect detach", "full order by numbers"); seqn("M", "vacate vacant vaccine vacuum vague", "full order by numbers")
seqn("D", "observe obstacle obstruct obscure obsess", "full order by numbers, long start")
@K.rule(r"^Put the words in dictionary order")
def _(m, o, d, data): w = dict((x.lower(), a) for a, x in re.findall(r"(\d)\. (\w+)", m.string)); return ", ".join(w[x] for x in sorted(w))
# ---------- count of pairs/vowels after a change
def vowelplace(d, w, concept):
    nxt = lambda c: chr((ord(c)-65+1) % 26+65); prv = lambda c: chr((ord(c)-65-1) % 26+65); V = "AEIOU"
    t = [nxt(c) if c in V else prv(c) for c in w]; s = "".join(sorted(t)); n = sum(c in V for c in t)
    add(d, concept, f"In the word {w} every vowel is replaced by the next letter and every consonant by the letter just before it in the alphabet. How many vowels does the new group have?", n, [(sum(c in V for c in w), "counts the vowels of the word itself"), (n+1, "counts one letter too many"), (n-1 if n else n+2, "misses one new vowel" if n else "counts two letters too many"), (len(w)-n, "counts the consonants"), (n+2, "counts two letters too many"), (n+3, "counts the changed vowels as well")], f"{w} becomes {''.join(t)}: {n} vowels.", "counts")
vowelplace("M", "FABRICS", "change the letters, then count"); vowelplace("M", "JOBLESS", "change the letters, then count")
@K.rule(r"^In the word ([A-Z]+) every vowel is replaced by the next letter")
def _(m, o, d, data): return sum((x := ord(c)+(1 if c in "AEIOU" else -1)) in map(ord, "AEIOU") for c in m[1])
def core(s): return re.sub(r"(?i)\b(which|of|the|following|words?|will|come|in|dictionary|order|arranged)\b", "", s)
FRAME = "in this topic the stem is mostly the fixed question 'Which word will come … in the dictionary'; these fixed words are left out"
if __name__ == "__main__":
    print(Counter(q["diff"] for q in K.Q)); print([x for x in Counter(q["concept"] for q in K.Q).items() if x[1] != 2])
