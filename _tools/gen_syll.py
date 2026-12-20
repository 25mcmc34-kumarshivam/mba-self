"""Syllogism. Statements are kept as (type, x, y): A all, E no, I some, O some-not, P 'all x being y is possible'.
The generator decides validity with Venn regions (every set of filled regions); the solver reads the printed sentences and tests real small worlds of people with properties."""
import re, random
from itertools import product, combinations
from collections import Counter
from lrkit import Kit, clean
NAME = "Syllogism"; SHORT = "syll"; KIT = K = Kit(7); add = K.add; R = K.rule
EASY_TEXT = "One diagram decides."
NOTE = ("<b>For questions with Conclusions I and II:</b> take the statements to be true even if they do not agree with known facts. Give answer 1 if only I follows; 2 if only II follows; 3 if either I or II follows; "
        "4 if neither follows; 5 if both follow. (The options are these answer numbers, in mixed order, as in the paper.)")
PATTERN = ("2024 Slot 1 LR: two statements, two conclusions and an answer code 1–5 that is not in the order of the options (all 5 PYQs), with one either-or case. "
           "Three statements, possibility, missing statement and 'which follows' come from the syllabus.")
SOLVER = "The solver gets only the text read back from the final PDF and tests the printed statements on all worlds built from up to 15 kinds of things; a conclusion follows only if it is true in every world"
W_ = "pens books tables chairs lamps clocks rivers hills roads trees birds fruits coins stamps boxes doors windows walls kites drums flutes shirts caps shoes bags ropes nails bricks tiles pots cups spoons plates maps globes flags boats trains buses wheels leaves stones clouds stars planets poets singers doctors lawyers farmers players painters writers dancers pilots teachers students judges sailors cooks tailors".split()
K.rng.shuffle(W_); pool = []
def noun(n):
    global pool
    if len(pool) < n: pool += W_
    r, pool = pool[:n], pool[n:]; return r
TX = {"A": "All {} are {}", "E": "No {} are {}", "I": "Some {} are {}", "O": "Some {} are not {}", "P": "All {} being {} is a possibility"}
# ---------- generator side: regions
def worlds(n):
    reg = [r for r in range(1, 1 << n)]
    for m in range(1, 1 << len(reg)):
        f = [r for i, r in enumerate(reg) if m >> i & 1]
        if all(any(r >> t & 1 for r in f) for t in range(n)): yield f
WC = {}
def tr(s, f):
    t, x, y = s; hx = [r for r in f if r >> x & 1]
    return all(r >> y & 1 for r in hx) if t == "A" else not any(r >> y & 1 for r in hx) if t == "E" else any(r >> y & 1 for r in hx) if t == "I" else any(not r >> y & 1 for r in hx)
def follows(st, cs, n):
    """list of truth rows: for every world in which the statements hold, the truth of every conclusion; P is true if some such world has it"""
    if n not in WC: WC[n] = list(worlds(n))
    w = [f for f in WC[n] if all(tr(s, f) for s in st)]; assert w
    return [[any(tr(("A",)+c[1:], g) for g in w) if c[0] == "P" else None for c in cs]] if 0 else [[(POS(c, w) if c[0] == "P" else tr(c, f)) for c in cs] for f in w]
def POS(c, w, M={}):
    k = (c, id(w));
    if k not in M: M[k] = any(tr(("A",)+c[1:], g) for g in w)
    return M[k]
def code(st, cs, n):
    t = follows(st, cs, n); a, b = all(r[0] for r in t), all(r[1] for r in t); return 5 if a and b else 1 if a else 2 if b else 3 if all(r[0] or r[1] for r in t) else 4
LINK = {"A": "All {} are {}", "E": "No {} are {}", "I": "Some {} are {}", "O": "Some {} are not {}"}
def derive(st, n, N_):
    """what the statements give for the pairs of words that do not stand together in a statement; strongest form only"""
    S = [s for s in st]; have = {frozenset(s[1:]) for s in S}; out = []
    for x, y in combinations(range(n), 2):
        if frozenset((x, y)) in have: continue
        c = [("A", x, y), ("A", y, x), ("E", x, y), ("I", x, y), ("O", x, y), ("O", y, x)]; t = follows(S, c, n); ok = {k: all(r[i] for r in t) for i, k in enumerate(c)}; g = []
        if ok[c[0]]: g.append(c[0])
        if ok[c[1]]: g.append(c[1])
        if not g and ok[c[2]]: g.append(c[2])
        if not g: g = [k for k in c[3:] if ok[k]]
        out.append(" and ".join(f"'{LINK[k[0]].format(N_[k[1]], N_[k[2]])}'" for k in g) if g else f"nothing certain about {N_[x]} and {N_[y]}")
    return "The statements together give "+"; ".join(out)+". " if out else "'No' can be turned round and 'All' becomes 'Some' when it is turned round. "
p_ = lambda s: (s[0], "abcd".index(s[1]), "abcd".index(s[2]))
def parse(t): return [p_(x) for x in t.split()]
NEG = {"A": "some {} are not {}", "E": "some {} are {}", "I": "no {} are {}", "O": "all {} are {}"}
def txt(s, N_): return TX[s[0]].format(N_[s[1]], N_[s[2]])
def reason(s, ok, N_, nm):
    if s[0] == "P": return f"{nm} follows: nothing in the statements forbids it." if ok else f"{nm} does not follow: the statements make it impossible."
    return f"{nm} is true in every diagram." if ok else f"{nm} fails in a diagram where {NEG[s[0]].format(N_[s[1]], N_[s[2]])}."
def two(d, concept, st, cs, n=3, want=None):
    S, C = parse(st), parse(cs); N_ = noun(n); a = code(S, C, n); t = follows(S, C, n); ok = [all(r[i] for r in t) for i in (0, 1)]; assert want in (None, a), (concept, a)
    r = [reason(C[i], ok[i], N_, ("I", "II")[i]) for i in (0, 1)]
    if a == 3: r.append("But one of the two must be true in every diagram: they say the opposite of each other.")
    say = {1: "I only", 2: "II only", 3: "either I or II", 4: "neither", 5: "both"}
    def w(k):
        b = {1: (1, 0), 2: (0, 1), 3: (0, 0), 4: (0, 0), 5: (1, 1)}[k]
        if k == 3: return "either-or needs two conclusions that cannot both fail" + ("; here both follow anyway" if a == 5 else "; here one follows alone" if a in (1, 2) else "; here both can fail together")
        if k == 4: return "overlooks the either-or pair" if a == 3 else "overlooks conclusion "+("I and II" if a == 5 else ("I", "II")[a-1])
        z = [f"{'I' if i == 0 else 'II'} does not follow" for i in (0, 1) if b[i] and not ok[i]]+[f"{'I' if i == 0 else 'II'} also follows" for i in (0, 1) if not b[i] and ok[i]]; return " and ".join(z)+(" alone; the pair is either-or" if a == 3 else "")
    add(d, concept, f"Statements: {'. '.join(txt(s, N_) for s in S)}.<br/>Conclusions: I. {txt(C[0], N_)}. II. {txt(C[1], N_)}.", a, [(k, f"'{say[k]}': "+w(k)) for k in range(1, 6) if k != a], derive(S, n, N_)+" ".join(r), "answer code")
# easy
two("E", "all + all", "Aab Abc", "Aac Aca", want=1); two("E", "all + all", "Aab Abc", "Ica Aac", want=5); two("E", "all + no", "Aab Ebc", "Eac Iac", want=1); two("E", "all + no", "Aab Ebc", "Aca Eca", want=2)
two("E", "some + all", "Iab Abc", "Iac Aac", want=1); two("E", "some + all", "Iab Abc", "Aca Ica", want=2); two("E", "one statement turned round", "Aab", "Iba Aba", 2, 1); two("E", "one statement turned round", "Eab", "Eba Oab", 2, 5)
two("E", "no + all", "Eab Acb", "Eac Eca", want=5); two("E", "no + all", "Eab Acb", "Ica Eac", want=2)
# medium, form of the paper
two("M", "some + no", "Iab Ebc", "Oac Oca", want=1); two("M", "some + no", "Iab Ebc", "Eac Oac", want=2); two("M", "all + some: no link", "Aab Ibc", "Iac Aca", want=4); two("M", "all + some: no link", "Aab Ibc", "Iac Ica", want=4)
two("M", "either-or", "Aab Ibc", "Iac Eac", want=3); two("M", "either-or", "Iab Ibc", "Eac Ica", want=3); two("M", "all + all from the same first word", "Aba Abc", "Iac Aac", want=1); two("M", "all + all from the same first word", "Aba Abc", "Aca Ica", want=2)
two("M", "no + no", "Eab Ebc", "Eac Iac", want=3); two("M", "no + no", "Eab Ebc", "Eac Aac", want=4); two("M", "all + no, last word shared", "Aab Ecb", "Eca Oac", want=5); two("M", "all + no, last word shared", "Aab Ecb", "Iac Eac", want=2)
two("M", "some + some", "Iab Ibc", "Iac Icb", want=2); two("M", "some + some", "Iab Ibc", "Iba Aac", want=1); two("M", "no + some", "Eab Ibc", "Oca Oac", want=1); two("M", "no + some", "Eab Ibc", "Oac Eac", want=4)
two("M", "all + all, last word shared", "Aab Acb", "Iac Aca", want=4); two("M", "all + all, last word shared", "Aab Acb", "Iac Eac", want=3); two("M", "some-not + all", "Oab Acb", "Oac Oca", want=1); two("M", "some-not + all", "Oab Acb", "Eac Oac", want=2)
two("M", "all + no with one statement turned round", "Aab Ebc", "Iba Eac", want=5); two("M", "all + no with one statement turned round", "Aab Ebc", "Oba Eca", want=2); two("M", "some + all from the same first word", "Iab Aac", "Ibc Icb", want=5); two("M", "some + all from the same first word", "Iab Aac", "Abc Icb", want=2)
two("M", "no + all, first word shared", "Eab Abc", "Oca Eac", want=1); two("M", "no + all, first word shared", "Eab Abc", "Oac Oca", want=2); two("M", "three statements in a chain", "Aab Abc Ecd", "Ead Ica", 4, 5); two("M", "three statements in a chain", "Iab Abc Ecd", "Ead Oad", 4, 2)
two("M", "three statements, broken chain", "Aab Ibc Ecd", "Obd Iac", 4, 1); two("M", "three statements, broken chain", "Iab Ibc Icd", "Iad Icb", 4, 2); two("M", "possibility", "Iab Ibc", "Pac Iac", want=1); two("M", "possibility", "Aab Ebc", "Pca Pba", want=2)
two("M", "possibility that is blocked", "Eab Acb", "Pac Pbc", want=2); two("M", "possibility that is blocked", "Iab Ebc", "Pab Pac", want=1)
# which conclusion follows / does not follow
def pick(d, concept, st, opts, n, neg=False):
    """first option is the key"""
    S, C = parse(st), parse(opts); N_ = noun(n); t = follows(S, C, n); ok = [all(r[i] for r in t) for i in range(5)]; assert ok == ([not neg]+[neg]*4), (concept, ok)
    q = ("Four of the conclusions follow from the statements. Which one does <b>not</b> follow?" if neg else "Which of the conclusions follows from the statements?")
    add(d, concept, f"Statements: {'. '.join(txt(s, N_) for s in S)}.<br/>{q}", txt(C[0], N_), [(txt(c, N_), "is true in every diagram" if neg else f"fails in a diagram where {NEG[c[0]].format(N_[c[1]], N_[c[2]])}" if c[0] != "P" else "is made impossible by the statements") for c in C[1:]], derive(S, n, N_)+reason(C[0], not neg, N_, f"'{txt(C[0], N_)}'")+(" The other four are true in every diagram." if neg else ""), "conclusions")
pick("M", "which conclusion follows", "Aab Ibc", "Icb Iac Aac Eac Oac", 3) ; pick("M", "which conclusion follows", "Iab Ebc", "Oac Iac Oca Eac Aab", 3)
pick("M", "which conclusion does not follow", "Aab Abc", "Aca Aac Iac Ica Icb", 3, True); pick("M", "which conclusion does not follow", "Eab Acb", "Abc Eac Eca Oac Ibc", 3, True)
# missing statement
def miss(d, concept, given, concl, opts, n):
    """the first option makes the conclusion valid"""
    G, c, O = parse(given), p_(concl), parse(opts); N_ = noun(n); ok = []
    for o in O:
        try: ok.append(all(r[0] for r in follows(G+[o], [c], n)))
        except AssertionError: ok.append("clash")
    assert ok[0] is True and not any(x is True for x in ok[1:]), (concept, ok)
    why = lambda o, k: "cannot be true together with the given statement" if k == "clash" else f"with it, {NEG[c[0]].format(N_[c[1]], N_[c[2]])} is still possible"
    add(d, concept, f"Given: {'. '.join(txt(s, N_) for s in G)}.<br/>Which further statement makes the conclusion '{txt(c, N_)}' certain?", txt(O[0], N_), [(txt(o, N_), why(o, k)) for o, k in zip(O[1:], ok[1:])], f"Join '{txt(O[0], N_)}' to the given statement{'s' if len(G) > 1 else ''}: "+(lambda z: z[0].lower()+z[1:])(derive(G+[O[0]], n, N_))+"The conclusion is then true in every diagram.", "statements")
miss("M", "missing statement", "Aab", "Eac", "Ebc Ibc Obc Acb Icb", 3); miss("M", "missing statement", "Iab", "Iac", "Abc Acb Ibc Obc Icb", 3)
# difficult
two("D", "three statements with either-or", "Aab Ibc Ecd", "Ead Iad", 4, 3); two("D", "three statements with either-or", "Iab Abc Icd", "Ibd Edb", 4, 3)
two("D", "possibility with three statements", "Iab Abc Ecd", "Pad Pca", 4, 2); two("D", "possibility with three statements", "Eab Abc Icd", "Pac Pdb", 4, 5)
pick("D", "three statements: which conclusion follows", "Aab Abc Ecd", "Oba Odb"[:0]+"Eda Aca Iad Abd Oba", 4); pick("D", "three statements: which conclusion follows", "Iab Abc Ecd", "Oad Ead Aac Oca Ibd", 4)
miss("D", "missing statement with two given", "Aab Icd", "Oda"[:0]+"Oda", "Ecb Ebd Ebd"[:0]+"Ecb Abc Ibc Eac Adb"[:0]+"Ecb Abc Ibc Ocb Adc", 4); miss("D", "missing statement with two given", "Iab Edc", "Oad", "Abc Acb Ibc Obd Adb", 4)
def count(d, concept, st, cs, n):
    S, C = parse(st), parse(cs); N_ = noun(n); t = follows(S, C, n); ok = [all(r[i] for r in t) for i in range(4)]; k = sum(ok); NW = ["None", "Only one", "Only two", "Only three", "All four"]; R_ = ("I", "II", "III", "IV")
    add(d, concept, f"Statements: {'. '.join(txt(s, N_) for s in S)}.<br/>How many of these conclusions follow? "+" ".join(f"{a}. {txt(c, N_)}." for a, c in zip(R_, C)), NW[k], [(NW[j], f"counts {abs(j-k)} conclusion{'s' if abs(j-k) > 1 else ''} too {'many' if j > k else 'few'}") for j in range(5) if j != k], derive(S, n, N_)+" ".join(reason(c, o, N_, a) for a, c, o in zip(R_, C, ok)), "how many")
count("D", "how many conclusions follow", "Aab Ibc Acd", "Ibd Iad Idb Abd", 4); count("D", "how many conclusions follow", "Eab Abc Acd", "Ibd Oda Ead Acb", 4)
# ---------- solver side: worlds of things with properties, from the printed words
def rd(s):
    for rx, t in ((r"^All (\w+) being (\w+) is a possibility$", "P"), (r"^All (\w+) are (\w+)$", "A"), (r"^No (\w+) are (\w+)$", "E"), (r"^Some (\w+) are not (\w+)$", "O"), (r"^Some (\w+) are (\w+)$", "I")):
        m = re.match(rx, s.strip().rstrip("."))
        if m: return t, m[1], m[2]
    raise AssertionError(s)
def truth(s, W):
    t, x, y = s
    if t == "A": return {k for k in W if x in k} <= {k for k in W if y in k}
    if t == "E": return not any(x in k and y in k for k in W)
    if t == "I": return any(x in k and y in k for k in W)
    return any(x in k and y not in k for k in W)
def models(st, extra):
    T_ = sorted({w for s in st+extra for w in s[1:]}); kinds = [frozenset(c) for r in range(1, len(T_)+1) for c in combinations(T_, r)]
    kinds = [k for k in kinds if all(truth(s, [k]) for s in st if s[0] in "AE")]           # All/No statements are tests on each kind of thing
    for m in range(1, 1 << len(kinds)):
        W = [k for i, k in enumerate(kinds) if m >> i & 1]
        if all(any(t in k for k in W) for t in T_) and all(truth(s, W) for s in st if s[0] in "IO"): yield W
def test(st, cs):
    M_ = list(models(st, cs)); assert M_; P_ = {c: any(truth(("A",)+c[1:], w) for w in M_) for c in cs if c[0] == "P"}; return [[P_[c] if c[0] == "P" else truth(c, w) for c in cs] for w in M_]
sts = lambda t: [rd(x) for x in t.strip().rstrip(".").split(". ")]
@R(r"^Statements: (.+?) ?Conclusions: I\. (.+?)\. II\. (.+?)\.$")
def _(m, o, d, data):
    t = test(sts(m[1]), [rd(m[2]), rd(m[3])]); a, b = all(x[0] for x in t), all(x[1] for x in t); return str({(1, 1): 5, (1, 0): 1, (0, 1): 2}.get((int(a), int(b)), 3 if all(x[0] or x[1] for x in t) else 4))
@R(r"^Statements: (.+?) ?(Which of the conclusions follows|Four of the conclusions follow)")
def _(m, o, d, data): c = list(o.values()); t = test(sts(m[1]), [rd(x) for x in c]); z = [all(r[i] for r in t) for i in range(5)]; return [x for x, k in zip(c, z) if k == (m[2][0] == "W")]
@R(r"^Given: (.+?) ?Which further statement makes the conclusion '(.+?)' certain")
def _(m, o, d, data):
    r = []
    for x in o.values():
        M_ = list(models(sts(m[1])+[rd(x)], [rd(m[2])]))
        if M_ and all(truth(rd(m[2]), w) for w in M_): r.append(x)
    return r
@R(r"^Statements: (.+?) ?How many of these conclusions follow\? I\. (.+?)\. II\. (.+?)\. III\. (.+?)\. IV\. (.+?)\.$")
def _(m, o, d, data): t = test(sts(m[1]), [rd(m[i]) for i in range(2, 6)]); return ["None", "Only one", "Only two", "Only three", "All four"][sum(all(r[i] for r in t) for i in range(4))]
SKEL_BY_RULE = True
def core(s): return re.sub(r"Statements:|Conclusions:|\bI\b|\bII\b|\b(All|No|Some|are|not|is)\b", " ", s)
FRAME = "the fixed words (Statements, Conclusions, All, No, Some, are, not) are left out, the terms are compared"
