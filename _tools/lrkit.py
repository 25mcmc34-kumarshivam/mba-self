"""Small kit for the Logical Reasoning sets: collects questions, checks them, and solves them again from printed text.
add():  one question; wrong options are (text, named mistake) and are taken in order, duplicates and the right answer skipped.
rule(): solver for one wording; it gets the regex match on the text printed in the PDF and returns the answer
        (a value, a list of values, or a function that says if an option text is right)."""
import re, random
FULL = {"E": "easy", "M": "medium", "D": "difficult"}
def clean(t):
    t = re.sub(r"</?[A-Za-z][^>]*>", " ", re.sub(r"[\^_]\{(.*?)\}", r"\1", str(t))).replace("&nbsp;", " ").replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", t).strip()
def val(t): return re.sub(r"\s+", "", clean(t)).lower().rstrip(".").replace("−", "-")
class Kit:
    def __init__(s, seed=1): s.Q, s.SETS, s.rules, s.ERR, s.rng = [], {}, [], [], random.Random(seed)
    def add(s, d, concept, stem, correct, wrong, method, fmt="numbers", set=None, data=None, img=None, width=60):
        w, seen = [], {val(correct)}
        for x, y in wrong:
            if x is None or val(x) in seen: continue
            seen.add(val(x)); w.append((str(x), y))
            if len(w) == 4: break
        if len(w) < 4: s.ERR.append(f"only {len(w)} wrong options: {concept}: {correct} / {wrong}"); w += [(f"??{i}", "?") for i in range(4-len(w))]
        s.Q.append(dict(diff=FULL[d], concept=concept, fmt=fmt, stem=stem, correct=str(correct), wrong=w, method=method, set=set, data=data, img=img, width=width))
    def fset(s, sid, text, d="M", **kw): s.SETS[sid] = dict(directions=text, diff=FULL[d], **kw)
    def rule(s, rx, flags=0):
        def deco(f): s.rules.append((re.compile(rx, flags | re.S), f)); return f
        return deco
    def solve(s, stem, opts, directions=None, data=None):
        q = clean(stem); hit = None
        for rx, f in s.rules:
            m = rx.search(q)
            if m: hit = f(m, {L: clean(o) for L, o in opts.items()}, clean(directions) if directions else None, data); break
        else: raise AssertionError("no solver reads: "+q)
        if callable(hit): return [L for L, o in opts.items() if hit(clean(o))]
        hit = [val(x) for x in (hit if isinstance(hit, (list, set, tuple)) else [hit])]
        return [L for L, o in opts.items() if val(o) in hit]
def near(v, *d):
    """values close to v for slips"""
    return [v+x for x in d if v+x > 0]
def plural(n, w): return f"{n} {w}" + ("" if n == 1 else "s")
def ordn(n): return f"{n}" + ("th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))
def sup(n): return re.sub(r"(\d+)(\w+)", r"\1^{\2}", ordn(n))
def nums(s): return [int(x) for x in re.findall(r"\d+", clean(s))]
