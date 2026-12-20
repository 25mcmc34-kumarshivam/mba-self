"""Letter Series: gaps in a run of letters; 30 patterns, two of each. Solver: fills in every option and tests if the whole run is regular."""
import re, itertools
from lrkit import Kit, clean
NAME = "Letter Series"; SHORT = "lser"; KIT = K = Kit(15); rng = K.rng
EASY_TEXT = "Cut the series into equal blocks."
NOTE = "<b>All questions:</b> some letters of the series are missing. The options give the missing letters in the order of the gaps. Choose the option that makes the series regular."
PATTERN = ("2024 Slot 1 LR: two questions, 4 and 5 gaps, with letters a, b, c: one block repeated, and a block that changes its letters in a circle. "
           "Growing runs, mirrored blocks and runs with four letters follow the syllabus.")
SOLVER = "The solver gets only the text read back from the final PDF, writes the letters of every option into the gaps and tests the whole run for a repeated block, letters that change in a circle, turned or mirrored blocks and runs that grow or shrink; exactly one option may give a regular series"
# ---------- solver: is the run regular?
def runs(s): return [(k, len(list(g))) for k, g in itertools.groupby(s)]
def regular(s):
    n = len(s); out = set()
    for p in range(2, n//2+1):
        if all(s[i] == s[i-p] for i in range(p, n)): out.add(f"block of {p}")
        if n % p or p < 2: continue
        B = [s[i:i+p] for i in range(0, n, p)]
        if len(B) >= 3 and len(set(B)) > 1:
            m = {}; good = True                                     # every block is the one before it with the letters changed by one fixed table (a circle)
            for a, b in zip(B, B[1:]):
                for x, y in zip(a, b): good &= m.setdefault(x, y) == y
            if good and len(set(m.values())) == len(m) and all(x != y for x, y in m.items()) and p >= 3: out.add(f"changing block of {p}")
            for r in range(1, p):
                if all(b == a[r:]+a[:r] for a, b in zip(B, B[1:])): out.add(f"turned block of {p}")
            if all(b == a[::-1] for a, b in zip(B, B[1:])): out.add(f"mirrored block of {p}")
    R = runs(s); L = [c for c, _ in R]; C = [k for _, k in R]
    for q in (2, 3, 4):
        if len(R) >= 2*q+1 or (len(R) == 2*q and q > 2) or len(R) == 3*q:
            if all(L[i] == L[i-q] for i in range(q, len(L))):
                st = [C[i+q]-C[i] for i in range(q) if i+q < len(C)]
                if any(st) and all(abs(x) <= 1 for x in st) and all(C[i]-C[i-q] == st[i % q] for i in range(q, len(C))): out.add(f"growing runs, {q} letters")
    if len(R) >= 4 and len({b-a for a, b in zip(C, C[1:])}) == 1 and C[0] != C[1]:
        q = len(set(L))
        if all(L[i] == L[i % q] for i in range(len(L))): out.add("runs of growing length")
    return out
@K.rule(r"([a-z_ ]+)$")
def _(m, o, d, data):
    s = re.search(r"([a-z_](?: [a-z_])+)\s*$", m.string)[1].replace(" ", ""); r = []
    for x in o.values():
        assert len(x) == s.count("_"); it = iter(x); f = "".join(next(it) if c == "_" else c for c in s)
        if regular(f): r.append(x)
    return r
# ---------- generator
ASK = ["Which letters fill the gaps?", "Choose the letters that complete the series.", "Find the missing letters.", "Which group of letters makes the series regular?", "Put in the letters that are missing."]
cnt = [0]
def q(d, concept, full, bl, rule, gaps=4, avoid=()):
    """full: list of blocks; gaps are chosen so that exactly one filling of the same letters is regular among the options"""
    s = "".join(full); n = len(s); al = sorted(set(s)); assert regular(s), (concept, s)
    for _ in range(3000):
        g = sorted(rng.sample(range(1, n), gaps));
        if any(b-a == 1 and c-b == 1 for a, b, c in zip(g, g[1:], g[2:])): continue
        ed = list(itertools.accumulate(map(len, full))); blk = lambda i: next(k for k, e in enumerate(ed) if i < e)
        if max([blk(i) for i in g].count(k) for k in range(len(full))) > 2 and len(full) > 2: continue
        c = "".join(s[i] for i in g); w = []
        cand = [x for x in itertools.product(al, repeat=gaps) if 1 <= sum(a != b for a, b in zip(x, c)) <= 2]; rng.shuffle(cand); cand.sort(key=lambda x: sum(a != b for a, b in zip(x, c)))
        cand = cand[:6]+cand[-12:]; rng.shuffle(cand)
        if sorted(c) == sorted(c[::-1]) and c[::-1] != c: cand.insert(0, tuple(c[::-1]))
        for x in cand:
            f = list(s)
            for i, y in zip(g, x): f[i] = y
            f = "".join(f)
            if regular(f) or "".join(x) in [z[0] for z in w] or "".join(x) == c: continue
            j = next(j for j, (a, b) in enumerate(zip(x, c)) if a != b); k = blk(g[j]); st = ed[k]-len(full[k]); w.append(("".join(x), f"gap {j+1} must be {c[j]}; with {x[j]} the {['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth'][k]} block would be {f[st:ed[k]]} and not {full[k]}"))
            if len(w) == 4: break
        if len(w) == 4: break
    else: raise AssertionError(concept)
    sh = " ".join("_" if i in g else ch for i, ch in enumerate(s)); cnt[0] += 1
    K.add(d, concept, f"{ASK[cnt[0] % 5]}<br/>{sh}", c, w, f"{rule} The series: {' | '.join(full)}.", "letter groups")
rep = lambda b, k: [b]*k
def cyc(b, m, k):
    o = [b]
    for _ in range(k-1): o.append("".join(m.get(c, c) for c in o[-1]))
    return o
C3 = dict(zip("abc", "bca")); C4 = dict(zip("abcd", "bcda")); X3 = dict(zip("pqr", "qrp")); turn = lambda b, k, r=1: [b[(i*r) % len(b):]+b[:(i*r) % len(b)] for i in range(k)]
P = lambda b: f"The block {b} is repeated."
for b in ("abc", "xzy"): q("E", "block of three different letters", rep(b, 4), 0, P(b), 3)
for b in ("aab", "mnn"): q("E", "block of three with a double letter", rep(b, 4), 0, P(b), 3)
for b in ("aabb", "pqqp"): q("E", "block of four from two letters", rep(b, 3), 0, P(b), 3)
for b in ("abcd", "kmln"): q("E", "block of four different letters", rep(b, 3), 0, P(b), 3)
for b in ("ab", "ts"): q("E", "two letters by turns", rep(b, 6), 0, P(b), 4)
for b in ("abca", "xyyz"): q("M", "block of four from three letters", rep(b, 4), 0, P(b), 4)
for b in ("aabcb", "mnnpm"): q("M", "block of five from three letters", rep(b, 3), 0, P(b), 4)
for b in ("abbaa", "ssttt"): q("M", "block of five from two letters", rep(b, 3), 0, P(b), 4)
for b in ("aabbcc", "abccba"): q("M", "block of six from three letters", rep(b, 3), 0, P(b), 5)
for b in ("abacd", "wxyzz"): q("M", "block of five from four letters", rep(b, 3), 0, P(b), 4)
for b in ("abcdda", "pqrsrq"): q("M", "block of six from four letters", rep(b, 3), 0, P(b), 5)
for b, m, t in (("aab", C3, "a → b → c → a"), ("pqq", X3, "p → q → r → p")): q("M", "block of three that changes its letters", cyc(b, m, 5), 0, f"In every new block the letters change: {t}.", 4)
for b, m, t in (("aabb", C3, "a → b → c → a"), ("pqpr", X3, "p → q → r → p")): q("M", "block of four that changes its letters", cyc(b, m, 4), 0, f"In every new block the letters change: {t}.", 5)
for b, m, t in (("abb", C4, "a → b → c → d → a"), ("aba", C4, "a → b → c → d → a")): q("M", "changing block with four letters", cyc(b, m, 5), 0, f"In every new block the letters change: {t}.", 4)
for b in ("abcd", "pqrs"): q("M", "block that turns", turn(b, 4), 0, "In every new block the first letter goes to the end.", 5)
for b in ("aabc", "xyyz"): q("M", "block with a double letter that turns", turn(b, 5), 0, "In every new block the first letter goes to the end.", 5)
for b in ("abcd", "ppqr"): q("M", "mirrored blocks", [b, b[::-1], b, b[::-1]], 0, "Every block is the one before it, read backwards.", 5)
for b in ("aabcb", "xyzzy"[:4]+"w"): q("M", "mirrored blocks of five", [b, b[::-1], b, b[::-1]], 0, "Every block is the one before it, read backwards.", 5)
for a, b in (("a", "b"), ("m", "n")): q("M", "both runs grow", [a*i+b*i for i in range(1, 5)] if a == "a" else [a*i+b*i for i in range(4, 0, -1)], 0, "In every new block each run is one letter "+("longer." if a == "a" else "shorter."), 5)
for a, b, up in (("a", "b", 1), ("x", "y", 0)): q("M", "only one run grows", [a+b*i for i in (range(1, 6) if up else range(5, 0, -1))], 0, f"One {a}, then "+("one more " if up else "one less ")+f"{b} in every block.", 5)
for t in ("abcab", "pqrpq"): q("M", "runs of growing length", [c*(i+1) for i, c in enumerate(t)] if t[0] == "a" else [c*(5-i) for i, c in enumerate(t)], 0, "The letters go round in a circle and every run is one letter "+("longer." if t[0] == "a" else "shorter."), 5)
for a, b, c in (("a", "b", "c"), ("k", "l", "m")): q("M", "three letters, one run grows", [a+b*i+c for i in range(1, 5)] if a == "a" else [a*i+b+c for i in range(1, 5)], 0, "Only the run of one letter grows from block to block.", 5)
for a, b in (("a", "b"), ("s", "t")): q("M", "one run grows, the other shrinks", [a*i+b*(5-i) for i in range(1, 5)] if a == "a" else [a*(5-i)+b*i for i in range(1, 5)], 0, "From block to block one run gets one letter longer and the other one letter shorter.", 5)
for b in ("aabcbd", "mnmmop"): q("M", "block of six with a triple or double letter", rep(b, 3), 0, P(b), 5)
for b in ("abbcd", "ghhgk"): q("M", "block of five, cut after the fourth block", rep(b, 4), 0, P(b), 5)
for b in ("xyzx", "dcab"): q("M", "block of four, five times", rep(b, 5), 0, P(b), 5)
# difficult
for b in ("abacbca", "mnnpmpq"): q("D", "block of seven", rep(b, 3), 0, P(b), 6)
for b, m, t in (("aabcb", C3, "a → b → c → a"), ("ppqrq", X3, "p → q → r → p")): q("D", "block of five that changes its letters", cyc(b, m, 4), 0, f"In every new block the letters change: {t}.", 6)
for b in ("aabbcd", "xyxzzw"): q("D", "block of six that turns by two", turn(b, 4, 2), 0, "In every new block the first two letters go to the end.", 6)
for a, b, c in (("a", "b", "c"), ("r", "s", "t")): q("D", "three runs grow together", [a*i+b*i+c*i for i in range(1, 4)] if a == "a" else [a*i+b*i+c*i for i in range(3, 0, -1)], 0, "In every new block all three runs are one letter "+("longer." if a == "a" else "shorter."), 6)
for b in ("abcabd", "ssttuv"): q("D", "mirrored blocks of six", [b, b[::-1], b, b[::-1]], 0, "Every block is the one before it, read backwards.", 6)
SIM = "tokens"; SKEL_BY_RULE = True
def core(s): return re.sub(r"^.*[?.]", " ", clean(s))
FRAME = "the sentence before the series is left out, the letters of the series are compared"
