"""Pair Formation: pairs of letters in a word or digits in a number; 30 question forms, two of each."""
import re, itertools
from lrkit import Kit, clean
NAME = "Pair Formation"; SHORT = "pair"; KIT = K = Kit(6); rng = K.rng
EASY_TEXT = "Short words and numbers."
PATTERN = ("No pattern in this paper: 2024 Slot 1 LR did not ask Pair Formation. The set follows the usual CET form of the topic: pairs of letters in a word with as many letters between them as in the alphabet, "
           "pairs of digits in a number, and words or numbers that are sorted or changed first.")
SOLVER = "The solver gets only the text read back from the final PDF; for every two letters it lists the letters between them in the word and in the alphabet and compares the two lists by length; changes of the word are carried out letter by letter"
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; P = AZ.index; VO = "AEIOU"
WORDS = """BRIGHT CLOUDY FRIEND GARDEN PLANET MARKET SILVER FLOWER BRANCH STREAM TEMPLE WINDOW CANDLE FOREST ISLAND JUNGLE KNIGHT PENCIL BASKET TRAVEL DOUBLE MONKEY SPRING CREDIT SCHOOL GOLDEN
PRODUCT HISTORY CAPTAIN MACHINE KINGDOM JOURNEY PROBLEM CULTURE TRAINED SPECIAL COMPANY OBSERVE FACTORY CHAPTER WEIGHTS PLASTIC DOLPHIN VOLTAGE REPUBLIC EDUCATION CUSTOMER DAUGHTER FLOURISH BLANKETS MOUNTAIN THOUSAND COMPLAINT
IMPORTANCE BACKGROUND DISCOUNTER PRODUCTIVE METALWORKING PATHFINDER DUPLICATE WORKINGS FORMULATE BIRTHDAYS PREVIOUS DOCUMENTS ORGANISED VERTICAL CHLORINE SHIPMENT DIPLOMAT HOSPITAL MOBILE FASTING TROUBLE QUICKLY DESPAIR NUMBERS HYDRATE OUTSIDER
MONEYBAG FLAMINGO PUBLISH SUBTRACT COMPUTE REACTION BLACKSMITH FORMIDABLE SYMPATHY WORLDS CONQUEST PLAYGROUND STRANGE DISTURB CONFUSE GRANITE FASHION DYNAMIC OXYGEN PRINCE COUPLE ANTIQUE BLUNDER CHARITY LODGING THURSDAY NIGHTMARE BANKRUPTCY DESTROY COMPARE PLEASURE GLIMPSE ZEALOUS JUSTICE
FLUCTUATE TRAMPOLINE UNIVERSAL DOMESTIC FARMHOUSE SIGNATURE LUMBERJACK CHARGES DEPARTING BEHAVIOUR WATERING SANDWICH PERSONAL CALENDAR ELDORADO MARIGOLD ACIDROPS PYTHON MAGNETIC HANDCRUMB""".split()
WORDS = [w for w in dict.fromkeys(WORDS) if len(set(w)) == len(w) and w not in ("HANDCRUMB", "ACIDROPS", "OBSERVE", "DISCOUNTER")]
def prs(t, way="both"): # generator: places
    v = [P(c) if c.isalpha() else int(c) for c in t]
    return [(t[i], t[j]) for i in range(len(v)) for j in range(i+1, len(v)) if (way != "back" and v[j]-v[i] == j-i) or (way != "fwd" and v[i]-v[j] == j-i)]
used = set()
def word(ok, lo=6, hi=9):
    c = [w for w in WORDS if lo <= len(w) <= hi and w not in used and ok(w)]
    if not c: raise AssertionError("no word")
    w = rng.choice(c); used.add(w); return w
def number(ok, n):
    for _ in range(200000):
        d = rng.sample("123456789", n); t = "".join(d)
        if t not in used and ok(t): used.add(t); return t
    raise AssertionError("no number")
show = lambda p: ", ".join(a+"–"+b for a, b in p) if p else "none"
W8 = ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"]
cnt = [0]
def ask(d, concept, stem, n, method, named=(), fmt="numbers"):
    """options are counts; named = [(count, mistake)]"""
    w = [(W8[x], y) for x, y in named if 0 <= x < 11 and x != n]; cnt[0] += 1
    if n: w.append((W8[n-1], "misses one"))
    w += [(W8[n+1], "counts one too many"), (W8[n+2], "counts two too many")]
    if n > 1: w.append((W8[n-2], "misses two"))
    w += [(W8[n+3], "counts three too many"), (W8[n+4], "counts four too many")]
    K.add(d, concept, stem, W8[n], w, method, "number words")
nw = lambda m: lambda o: o
RULE = "each of which has as many {u} between them in the {t} as there are between them in the {a}"
BOTH = "in the forward and the backward direction"
# ---- solver
def gap(a, b):
    S = AZ if a.isalpha() else "0123456789"; i, j = sorted((S.index(a), S.index(b))); return len(S[i+1:j])
def count(t, way="both", ok=lambda a, b: True):
    S = AZ if t[0].isalpha() else "0123456789"; n = 0; out = []
    for (i, a), (j, b) in itertools.combinations(list(enumerate(t)), 2):
        if a == b or len(t[i+1:j]) != gap(a, b) or not ok(a, b): continue
        f = S.index(a) < S.index(b)
        if way == "both" or f == (way == "fwd"): n += 1; out.append(a+b)
    return n, out
num = lambda n: W8[n]
# ---- easy
for n in (1, 2):
    w = word(lambda w: len(prs(w)) == n, 5, 6); p = prs(w); ask("E", "pairs in a short word, both directions", f"How many pairs of letters in the word {w} have as many letters between them in the word as in the English alphabet? Count {BOTH}.", n, f"Compare each letter with every later letter: {show(p)}.", [(len(prs(w, 'fwd')), "counts forwards only")])
@K.rule(r"How many pairs of letters in the word (\w+) have as many letters between them in the word as in the English alphabet\? Count in the forward and the backward")
def _(m, o, d, x): return num(count(m[1])[0])
for n in (2, 1):
    t = number(lambda t: len(prs(t)) == n, 5); p = prs(t); ask("E", "pairs in a number of five digits", f"In the number {t}, how many pairs of digits have as many digits between them in the number as in the row 1 to 9? Count {BOTH}.", n, f"Compare each digit with every later digit: {show(p)}.", [(len(prs(t, 'fwd')), "counts forwards only")])
@K.rule(r"In the number (\d+), how many pairs of digits have as many digits between them in the number as in the row 1 to 9\? Count in the f")
def _(m, o, d, x): return num(count(m[1])[0])
stay = lambda t, rev=False: [a for a, b in zip(t, sorted(t, reverse=rev)) if a == b]
for n in (1, 2):
    w = word(lambda w: len(stay(w)) == n, 5, 6); s = stay(w); ask("E", "letters that keep their place", f"The letters of the word {w} are written in the order of the alphabet. How many letters stay in the same place?", n, f"{w} becomes {''.join(sorted(w))}. The same letter stands in the same place for: {', '.join(s)}.")
@K.rule(r"The letters of the word (\w+) are written in the order of the alphabet\. How many letters stay")
def _(m, o, d, x): a = list(m[1]); b = list(m[1]); b.sort(key=AZ.find); return num(sum(x == y for x, y in zip(a, b)))
for n in (2, 3):
    t = number(lambda t: len(stay(t)) == n, 6); s = stay(t); ask("E", "digits that keep their place", f"The digits of the number {t} are written from the smallest to the largest. How many digits stay in the same place?", n, f"{t} becomes {''.join(sorted(t))}. The same digit stands in the same place for: {', '.join(s)}.")
@K.rule(r"The digits of the number (\d+) are written from the smallest to the largest\. How many digits stay")
def _(m, o, d, x): s = sorted(map(int, m[1])); return num(sum(int(c) == k for c, k in zip(m[1], s)))
nb = lambda w: [(a, b) for a, b in zip(w, w[1:]) if abs(P(a)-P(b)) == 1]
for n, pool in ((1, 0), (2, 0)):
    w = word(lambda w: len(nb(w)) == n, 5, 9); p = nb(w); ask("E", "neighbours in the word and in the alphabet", f"In the word {w}, how many times do two letters stand side by side which are also side by side in the alphabet, in either order?", n, f"Side by side in both: {show(p)}.")
@K.rule(r"In the word (\w+), how many times do two letters stand side by side which are also side by side in the alphabet")
def _(m, o, d, x): return num(sum((a+b in AZ) or (b+a in AZ) for a, b in zip(m[1], m[1][1:])))
# ---- medium
def both_named(t): return [(len(prs(t, "fwd")), "counts forwards only"), (len(prs(t, "back")), "counts backwards only")]
for n in (3, 4):
    w = word(lambda w: len(prs(w)) == n and min(len(prs(w, "fwd")), len(prs(w, "back"))) > 0, 7, 9); p = prs(w); ask("M", "pairs in a word, both directions", f"How many such pairs of letters are there in the word {w}, each of which has as many letters between them in the word ({BOTH}) as they have between them in the English alphabetical order?", n, f"Forwards: {show(prs(w, 'fwd'))}. Backwards: {show(prs(w, 'back'))}.", both_named(w))
@K.rule(r"How many such pairs of letters are there in the word (\w+), each of which has as many letters between them in the word \(in the forward and the backward")
def _(m, o, d, x): return num(count(m[1])[0])
for n in (2, 3):
    w = word(lambda w: len(prs(w, "fwd")) == n and len(prs(w)) > n, 7, 9); ask("M", "pairs in a word, forward only", f"Reading only from left to right, how many pairs of letters in {w} have as many letters between them in the word as they have in the alphabet?", n, f"Forwards: {show(prs(w, 'fwd'))}. The backward pairs ({show(prs(w, 'back'))}) do not count.", [(len(prs(w)), "counts the backward pairs as well"), (len(prs(w, "back")), "counts backwards only")])
@K.rule(r"Reading only from left to right, how many pairs of letters in (\w+)")
def _(m, o, d, x): return num(count(m[1], "fwd")[0])
for n in (1, 2):
    w = word(lambda w: len(prs(w, "back")) == n and len(prs(w)) > n, 7, 10); ask("M", "pairs in a word, backward only", f"Read the word {w} from right to left only. How many pairs of letters have the same number of letters between them in the word and in the alphabet (A to Z)?", n, f"From right to left: {show([(b, a) for a, b in prs(w, 'back')])}. The other pairs ({show(prs(w, 'fwd'))}) are read from left to right.", [(len(prs(w)), "counts both directions"), (len(prs(w, "fwd")), "counts forwards only")])
@K.rule(r"Read the word (\w+) from right to left only")
def _(m, o, d, x): return num(count(m[1][::-1], "fwd")[0])
for n in (3, 5):
    t = number(lambda t: len(prs(t)) == n, 8 if n == 5 else 7); ask("M", "pairs of digits, both directions", f"How many such pairs of digits are there in the number {t}, each of which has as many digits between them in the number ({BOTH}) as when the digits 1 to 9 are written in order?", n, f"Forwards: {show(prs(t, 'fwd'))}. Backwards: {show(prs(t, 'back'))}.", both_named(t))
@K.rule(r"How many such pairs of digits are there in the number (\d+), each of which")
def _(m, o, d, x): return num(count(m[1])[0])
isv = lambda c: c in VO
def sub(ok): return lambda w: [p for p in prs(w) if ok(*p)]
CC, VC = sub(lambda a, b: not isv(a) and not isv(b)), sub(lambda a, b: isv(a) != isv(b))
for n in (1, 2):
    w = word(lambda w: len(CC(w)) == n and len(prs(w)) > n, 7, 10); ask("M", "pairs of two consonants", f"In {w}, count only the pairs of two consonants that have as many letters between them in the word as in the alphabet, {BOTH}. How many are there?", n, f"All pairs: {show(prs(w))}. Two consonants: {show(CC(w))}.", [(len(prs(w)), "counts the pairs with a vowel as well")])
@K.rule(r"In (\w+), count only the pairs of two consonants")
def _(m, o, d, x): return num(count(m[1], ok=lambda a, b: a not in VO and b not in VO)[0])
for n in (1, 2):
    w = word(lambda w: len(VC(w)) == n and len(prs(w)) > n, 7, 10); ask("M", "pairs of a vowel and a consonant", f"How many pairs made of one vowel and one consonant in the word {w} are as far apart in the word as in the alphabet ({BOTH})?", n, f"All pairs: {show(prs(w))}. One vowel and one consonant: {show(VC(w))}.", [(len(prs(w)), "counts all pairs")])
@K.rule(r"How many pairs made of one vowel and one consonant in the word (\w+)")
def _(m, o, d, x): return num(count(m[1], ok=lambda a, b: (a in VO) != (b in VO))[0])
for k in (3, 4):
    w = word(lambda w: len(prs(w)) == k, 6, 9); o = [word(lambda v: len(prs(v)) < k, 6, 9) for _ in range(4)]; K.add("M", "word with the most pairs", f"In which of these words do {'the most' if k == 3 else 'the greatest number of'} pairs of letters have as many letters between them as in the alphabet ({BOTH})?", w, [(v, f"has only {len(prs(v))}: {show(prs(v))}" if prs(v) else "has no such pair") for v in o], f"{w} has {k}: {show(prs(w))}. Every other word has fewer.", "words")
@K.rule(r"In which of these words do the (?:most|greatest number of) pairs of letters")
def _(m, o, d, x): b = max(count(v)[0] for v in o.values()); return [v for v in o.values() if count(v)[0] == b]
for k in (0, 2):
    w = word(lambda w: len(prs(w)) == k, 6, 8); o = [word(lambda v: len(prs(v)) != k and len(prs(v)) < 4, 6, 8) for _ in range(4)]; K.add("M", "word with a given number of pairs", f"Pairs of letters that stand as far apart as in the alphabet are counted in both directions. Which word has {'no such pair at all' if k == 0 else 'exactly two such pairs'}?", w, [(v, f"has {len(prs(v))}: {show(prs(v))}" if prs(v) else "has no such pair") for v in o], f"{w}: {show(prs(w))}.", "words")
@K.rule(r"counted in both directions\. Which word has (no such pair at all|exactly two such pairs)")
def _(m, o, d, x): return [v for v in o.values() if count(v)[0] == (0 if m[1][0] == "n" else 2)]
for n in (0, 2):
    w = word(lambda w: len(stay(w, True)) == n, 7, 9); s = stay(w, True); ask("M", "letters in reverse order", f"The letters of {w} are arranged from Z towards A. How many letters are in the same place as before?", n, f"{w} becomes {''.join(sorted(w, reverse=True))}. Same place: {', '.join(s) or 'no letter'}.", [(len(stay(w)), "arranges them from A to Z")])
@K.rule(r"The letters of (\w+) are arranged from Z towards A\. How many letters are in the same place")
def _(m, o, d, x): b = sorted(m[1], key=lambda c: -AZ.find(c)); return num(sum(x == y for x, y in zip(m[1], b)))
for n in (1, 3):
    t = number(lambda t: len(stay(t, True)) == n and len(stay(t)) != n, 7); s = stay(t, True); ask("M", "digits in falling order", f"If the digits of {t} are written in falling order, for how many digits does the place not change?", n, f"{t} becomes {''.join(sorted(t, reverse=True))}. Same place: {', '.join(s)}.", [(len(stay(t)), "writes the digits in rising order")])
@K.rule(r"If the digits of (\d+) are written in falling order")
def _(m, o, d, x): b = sorted(map(int, m[1]))[::-1]; return num(sum(int(c) == k for c, k in zip(m[1], b)))
nx = lambda c, k: AZ[(P(c)+k) % 26]
ch1 = lambda w: "".join(nx(c, 1) if isv(c) else c for c in w)
for n in (2, 3):
    w = word(lambda w: len(prs(ch1(w))) == n and len(prs(w)) != n and len(set(ch1(w))) == len(w), 6, 9); c = ch1(w); ask("M", "pairs after a change of the vowels", f"Every vowel of the word {w} is replaced by the next letter of the alphabet; the consonants stay. How many pairs of letters in the new group have as many letters between them as in the alphabet ({BOTH})?", n, f"{w} becomes {c}. Pairs: {show(prs(c))}.", [(len(prs(w)), "counts the pairs of the old word"), (len(prs(c, "fwd")), "counts forwards only")])
@K.rule(r"Every vowel of the word (\w+) is replaced by the next letter of the alphabet; the consonants stay")
def _(m, o, d, x): t = m[1].translate(str.maketrans("AEIOU", "BFJPV")); return num(count(t)[0])
hv = lambda w: w[len(w)//2:]+w[:len(w)//2]
for n in (2, 1):
    w = word(lambda w: len(w) % 2 == 0 and len(prs(hv(w))) == n and len(prs(w)) != n, 6, 10); c = hv(w); ask("M", "pairs after the halves change places", f"The first half and the second half of the word {w} change places. How many pairs of letters now have as many letters between them as in the alphabet, {BOTH}?", n, f"{w} becomes {c}. Pairs: {show(prs(c))}.", [(len(prs(w)), "counts the pairs of the old word"), (len(prs(c, "fwd")), "counts forwards only")])
@K.rule(r"The first half and the second half of the word (\w+) change places")
def _(m, o, d, x): k = len(m[1])//2; return num(count("".join(m[1][(i+k) % (2*k)] for i in range(2*k)))[0])
for hi in (0, 1):
    w = word(lambda w: len(prs(w)) in (1, 2) and len(prs(w, "back" if hi else "fwd")) >= 1, 7, 9); good = prs(w); a, b = prs(w, "back" if hi else "fwd")[0]; bad = [(w[i], w[j]) for i in range(len(w)) for j in range(i+1, len(w)) if (w[i], w[j]) not in good]; rng.shuffle(bad); bad.sort(key=lambda p: abs(abs(P(p[0])-P(p[1]))-abs(w.index(p[0])-w.index(p[1]))))
    g = lambda x, y: (abs(w.index(x)-w.index(y))-1, abs(P(x)-P(y))-1); K.add("M", "finding the pair", f"Which {'two letters' if hi else 'pair of letters'} of the word {w} have exactly as many letters between them in the word as in the alphabet?", f"{a} and {b}", [(f"{x} and {y}", f"{g(x, y)[0]} between them in the word, {g(x, y)[1]} in the alphabet") for x, y in bad], f"{a} and {b}: {g(a, b)[0]} letters between them in the word and {g(a, b)[1]} in the alphabet.", "letter pairs")
@K.rule(r"Which (?:two letters|pair of letters) of the word (\w+) have exactly as many")
def _(m, o, d, x): return [v for v in o.values() if len(m[1][min(m[1].index(v[0]), m[1].index(v[-1]))+1:max(m[1].index(v[0]), m[1].index(v[-1]))]) == gap(v[0], v[-1])]
for hi in (0, 1):
    w = word(lambda w: len(prs(w)) == 4, 7, 12); good = prs(w); bad = sorted([(w[i], w[j]) for i in range(len(w)) for j in range(i+1, len(w)) if (w[i], w[j]) not in good], key=lambda p: (abs(abs(P(p[0])-P(p[1]))-abs(w.index(p[0])-w.index(p[1]))), p)); a, b = bad[hi]
    g = lambda x, y: (abs(w.index(x)-w.index(y))-1, abs(P(x)-P(y))-1); K.add("M", "finding the pair that fails", f"Four of the following pairs of letters of the word {w} have as many letters between them in the word as in the alphabet. Which pair does not?", f"{a} and {b}", [(f"{x} and {y}", f"{g(x, y)[0]} between them in the word and {g(x, y)[1]} in the alphabet, so it is such a pair") for x, y in good], f"{a} and {b}: {g(a, b)[0]} letters between them in the word, but {g(a, b)[1]} in the alphabet.", "letter pairs")
@K.rule(r"Four of the following pairs of letters of the word (\w+) have as many letters between them in the word as in the alphabet\. Which pair does not")
def _(m, o, d, x): return [v for v in o.values() if abs(m[1].index(v[0])-m[1].index(v[-1]))-1 != gap(v[0], v[-1])]
op = lambda w: [(w[i], w[j]) for i in range(len(w)) for j in range(i+1, len(w)) if P(w[i])+P(w[j]) == 25]
for n in (1, 2):
    w = word(lambda w: len(op(w)) == n, 7, 10); ask("M", "pairs of opposite letters", f"A and Z, B and Y, C and X, and so on, are opposite letters. How many pairs of opposite letters does the word {w} contain?", n, f"Opposite letters have places that add up to 27: {show(op(w))}.")
@K.rule(r"are opposite letters\. How many pairs of opposite letters does the word (\w+) contain")
def _(m, o, d, x): R = dict(zip(AZ, AZ[::-1])); return num(sum(R[c] in m[1] for c in m[1])//2)
t10 = lambda t, s: [(t[i], t[j]) for i in range(len(t)) for j in range(i+1, len(t)) if int(t[i])+int(t[j]) == s]
for n, s in ((3, 10), (2, 9)):
    t = number(lambda t: len(t10(t, s)) == n, 7); ask("M", "pairs of digits with a given sum", f"How many pairs of digits of the number {t} add up to {s}? Each pair is counted once.", n, f"Sum {s}: {show(t10(t, s))}.")
@K.rule(r"How many pairs of digits of the number (\d+) add up to (\d+)")
def _(m, o, d, x): return num(sum(int(a)+int(b) == int(m[2]) for a, b in itertools.combinations(m[1], 2)))
g2 = lambda w, k: [p for p in prs(w) if abs(P(p[0])-P(p[1])) == k+1]
for n, k in ((1, 2), (2, 1)):
    w = word(lambda w: len(g2(w, k)) == n and len(prs(w)) > n, 7, 11); ask("M", "pairs with a fixed number of letters between", f"How many pairs of letters of the word {w} have exactly {'two letters' if k == 2 else 'one letter'} between them in the word and also exactly {'two letters' if k == 2 else 'one letter'} between them in the alphabet, in either direction?", n, f"All pairs with equal distance: {show(prs(w))}. With {k} between: {show(g2(w, k))}.", [(len(prs(w)), "counts pairs with any distance")])
@K.rule(r"How many pairs of letters of the word (\w+) have exactly (two|one) letters? between them in the word and also")
def _(m, o, d, x): k = {"two": 2, "one": 1}[m[2]]; return num(sum(gap(m[1][i], m[1][i+k+1]) == k for i in range(len(m[1])-k-1)))
cp = lambda w: "".join(c if isv(c) else nx(c, -1) for c in w)
for n in (1, 3):
    w = word(lambda w: len(prs(cp(w))) == n and len(prs(w)) != n and len(set(cp(w))) == len(w), 6, 9); c = cp(w); ask("M", "pairs after a change of the consonants", f"In the word {w} every consonant is replaced by the letter just before it in the alphabet and the vowels are kept. Counting {BOTH}, how many pairs of letters are now as far apart as in the alphabet?", n, f"{w} becomes {c}. Pairs: {show(prs(c))}.", [(len(prs(w)), "counts the pairs of the old word"), (len(prs(c, "fwd")), "counts forwards only")])
@K.rule(r"In the word (\w+) every consonant is replaced by the letter just before it")
def _(m, o, d, x): return num(count(re.sub(r"[^AEIOU]", lambda z: AZ[AZ.find(z[0])-1], m[1]))[0])
mv = lambda t: t[2:]+t[:2]
for n in (2, 3):
    t = number(lambda t: len(prs(mv(t))) == n and len(prs(t)) != n, 7); c = mv(t); ask("M", "pairs of digits after a move", f"The first two digits of the number {t} are moved to the end without changing their order. How many pairs of digits in the new number have as many digits between them as in the row 1 to 9, {BOTH}?", n, f"{t} becomes {c}. Pairs: {show(prs(c))}.", [(len(prs(t)), "counts the pairs of the old number"), (len(prs(c, "fwd")), "counts forwards only")])
@K.rule(r"The first two digits of the number (\d+) are moved to the end")
def _(m, o, d, x): l = list(m[1]); l.append(l.pop(0)); l.append(l.pop(0)); return num(count("".join(l))[0])
vc = lambda w: "".join(sorted(c for c in w if isv(c)))+"".join(sorted(c for c in w if not isv(c))); kp = lambda w: [a for a, b in zip(w, vc(w)) if a == b]
for n in (1, 2):
    w = word(lambda w: len(kp(w)) == n and len(stay(w)) != n, 6, 9); ask("M", "vowels first, then consonants", f"The vowels of the word {w} are written first in the order of the alphabet, and then the consonants in the order of the alphabet. For how many letters is the place the same as in the word?", n, f"{w} becomes {vc(w)}. Same place: {', '.join(kp(w))}.", [(len(stay(w)), "arranges all letters together")])
@K.rule(r"The vowels of the word (\w+) are written first in the order of the alphabet")
def _(m, o, d, x): b = sorted(m[1], key=lambda c: (c not in "AEIOU", c)); return num(sum(p == q for p, q in zip(m[1], b)))
# ---- difficult
srt = lambda w: "".join(sorted(w))
for n in (3, 4):
    w = word(lambda w: len(prs(srt(w))) == n and len(prs(w)) != n, 7, 9); c = srt(w); ask("D", "pairs after sorting", f"The letters of the word {w} are first arranged in the order of the alphabet. How many pairs of letters in the new arrangement have as many letters between them as in the alphabet?", n, f"{w} becomes {c}. Only letters that follow each other without a gap can match: {show(prs(c))}.", [(len(prs(w)), "counts the pairs of the old word")])
@K.rule(r"The letters of the word (\w+) are first arranged in the order of the alphabet\. How many pairs")
def _(m, o, d, x): return num(count("".join(c for c in AZ if c in m[1]))[0])
sw = lambda w: "".join(w[i+1]+w[i] for i in range(0, len(w), 2))
for n in (2, 3):
    w = word(lambda w: len(w) % 2 == 0 and len(prs(sw(w))) == n and len(prs(w)) != n, 8, 10); c = sw(w); ask("D", "pairs after an exchange of neighbours", f"In the word {w} the first and second letters are interchanged, also the third and fourth, and so on. How many pairs of letters then have as many letters between them as in the alphabet ({BOTH})?", n, f"{w} becomes {c}. Pairs: {show(prs(c))}.", [(len(prs(w)), "counts the pairs of the old word"), (len(prs(c, "fwd")), "counts forwards only")])
@K.rule(r"In the word (\w+) the first and second letters are interchanged, also the third and fourth")
def _(m, o, d, x): l = list(m[1]); l[::2], l[1::2] = l[1::2], l[::2]; return num(count("".join(l))[0])
eo = lambda t: "".join(str(int(c)+1) if int(c) % 2 else str(int(c)-1) for c in t)
for n in (2, 4):
    t = number(lambda t: len(prs(eo(t))) == n and len(prs(t)) != n and "9" not in t and len(set(eo(t))) == 7, 7); c = eo(t); ask("D", "pairs of digits after two operations", f"In the number {t}, 1 is added to every odd digit and 1 is taken from every even digit. How many pairs of digits in the new number have as many digits between them as when the digits 1 to 9 are written in order ({BOTH})?", n, f"{t} becomes {c}. Pairs: {show(prs(c))}.", [(len(prs(t)), "counts the pairs of the old number"), (len(prs(c, "fwd")), "counts forwards only")])
@K.rule(r"In the number (\d+), 1 is added to every odd digit and 1 is taken from every even digit")
def _(m, o, d, x): return num(count("".join({"1": "2", "3": "4", "5": "6", "7": "8", "2": "1", "4": "3", "6": "5", "8": "7"}[c] for c in m[1]))[0])
for n in (4, 5):
    w = word(lambda w: len(prs(w)) == n, 9, 12); ask("D", "pairs in a long word", f"Count all pairs of letters in the long word {w} which have the same number of letters between them in the word and in the alphabet, {BOTH}. How many are there?", n, f"Forwards: {show(prs(w, 'fwd'))}. Backwards: {show(prs(w, 'back'))}.", both_named(w))
@K.rule(r"Count all pairs of letters in the long word (\w+)")
def _(m, o, d, x): return num(count(m[1])[0])
for n in (2, 2):
    w = word(lambda w: len(prs(w)) == n and len(set(sum(prs(w), ()))) == 4, 7, 9); p = prs(w); L = [c for q in p for c in q]; r = sum(P(c)+1 for c in L); s1 = sum(P(c)+1 for c in p[0]); s2 = sum(P(c)+1 for c in p[1])
    K.add("D", "sum of the places of the paired letters", f"Find the pairs of letters in {w} that are as far apart in the word as in the alphabet ({BOTH}). What is the sum of the places of all these letters in the alphabet (A = 1)?", str(r), [(str(s1), f"finds only the pair {show(p[:1])}"), (str(s2), f"finds only the pair {show(p[1:])}"), (str(r-4), "starts with A = 0"), (str(r+4), "starts with A = 2"), (str(r+1), "slip of 1 in adding"), (str(r-1), "slip of 1 in adding")], f"Pairs: {show(p)}. Places: {' + '.join(str(P(c)+1) for c in L)} = {r}.")
@K.rule(r"Find the pairs of letters in (\w+) that are as far apart in the word as in the alphabet")
def _(m, o, d, x): c, l = count(m[1]); return str(sum(AZ.index(y)+1 for q in l for y in q))
SIM = "tokens"; SKEL_BY_RULE = True
