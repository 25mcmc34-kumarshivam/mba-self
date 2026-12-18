"""Shared engine for the 60-question topic sets.
A topic module (gen_<x>.py) defines NAME, SHORT, PATTERN, build(add) and SOLVE.
  build(add): calls add(tid, concept, fmt, stem, correct, wrong, method, p) -- tid starts with E/M/D (easy/medium/difficult)
  SOLVE[tid](p): an INDEPENDENT re-solve from the stored parameters (brute force / simulation where possible)
run_topic.py generates, builds the PDF and runs the QA gates."""
import re
from fractions import Fraction as F
from math import gcd, comb, factorial, isqrt

def lcm(*a):
    r = 1
    for x in a: r = r * x // gcd(r, x)
    return r
def hcf(*a):
    r = 0
    for x in a: r = gcd(r, x)
    return r

# ---------- formatting ----------
def num(x):
    if isinstance(x, float): x = F(x).limit_denominator(10**6)
    x = F(x)
    if x.denominator == 1: return str(x.numerator).replace("-", "−")
    return f"{float(x):.2f}".rstrip("0").rstrip(".").replace("-", "−")
def ind(n):
    """Indian digit grouping for whole numbers"""
    n = F(n)
    if n.denominator != 1: return num(n)
    neg = n < 0; s = str(abs(n.numerator)); head, tail = s[:-3], s[-3:]
    if head:
        parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("−" if neg else "") + s
def inr(x): return "Rs " + ind(x)
def pct(x): return num(x) + "%"
def rat(*a):
    a = [F(x) for x in a]; L = lcm(*[x.denominator for x in a]); b = [int(x * L) for x in a]; g = hcf(*b)
    return " : ".join(str(x // g) for x in b)
def fr(x):
    x = F(x); return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
def unit(x, u):
    n = num(x)
    if n == "1" and u.endswith("s") and u not in ("litres", "kg"): u = u[:-1]
    return f"{n} {u}"
def yrs(x): return unit(x, "years")
def hm(minutes):
    m = F(minutes); h, r = divmod(m, 60)
    if r.denominator != 1: return f"{num(m)} min"
    h, r = int(h), int(r)
    if h and r: return f"{h} hr {r} min"
    return f"{h} hr" if h else f"{r} min"

# ---------- distractors ----------
def pick(correct, cands, k=4):
    out, seen = [], {norm(str(correct))}
    dec = lambda v: bool(re.search(r"\d\.\d", str(v)))
    if not dec(correct):   # a whole-number answer gets whole-number distractors first, so decimals do not give it away
        cands = [c for c in cands if c[0] is not None and not dec(c[0])] + [c for c in cands if c[0] is not None and dec(c[0])]
    for v, why in cands:
        if v is None: continue
        if norm(str(v)) not in seen:
            seen.add(norm(str(v))); out.append((str(v), why))
        if len(out) == k: return out
    raise ValueError(f"not enough distractors for {correct}: {[c[0] for c in cands]}")

def norm(s): return re.sub(r"[^0-9a-z/√π\-]", "", re.sub(r"&\w+;|<[^>]+>", "", s.lower()).replace("−", "-"))

# ---------- answer matching (used by QA) ----------
def _num_in(o):
    t = re.sub(r"<[^>]+>", "", o).replace(",", "").replace("−", "-").replace("–", "-")
    m = re.fullmatch(r"\s*(?:Rs\.?\s*)?(-?\d+)\s*/\s*(\d+)\s*", t)
    if m: return F(int(m[1]), int(m[2])), None
    m = re.search(r"-?\d+(?:\.\d+)?", t)
    if not m: return None, None
    s = m.group(0); d = len(s.split(".")[1]) if "." in s else 0
    return F(s), d
def matches(sol, o):
    if isinstance(sol, dict) and "pctof" in sol:   # options written as 'a percent of b'
        m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:percent|%)\s*of\s*(\d+(?:\.\d+)?)\s*", o.replace(",", ""))
        return bool(m) and F(m[1]) * F(m[2]) / 100 == F(sol["pctof"])
    if isinstance(sol, str):
        return norm(sol) == norm(o)
    if isinstance(sol, tuple):
        got = [int(x) for x in re.findall(r"\d+", o)]
        if len(got) != len(sol) or ":" not in o: return False
        k = [F(x) for x in sol]
        return all(g * k[0] == got[0] * kk for g, kk in zip(got, k)) and hcf(*got) == 1
    v, d = _num_in(o)
    if v is None: return False
    s = F(sol) if not isinstance(sol, float) else F(sol).limit_denominator(10**9)
    if d is None or d == 0:
        return abs(s - v) < F(1, 10**6)
    return abs(F(round(float(s), d)).limit_denominator(10**d) - v) < F(1, 10**(d+2))

def slips(correct, ks=(2, 5, 3, 10)):
    """Arithmetic-slip distractors for a whole-number answer: the same text with the number moved by k."""
    m = re.search(r"\d[\d,]*(?:\.\d+)?", correct)
    if not m or "." in m.group(0) or ":" in correct or re.search(r"\d/\d", correct): return []
    v = int(m.group(0).replace(",", "")); out = []
    for k in ks:
        for w in (v + k, v - k):
            if w > 0:
                txt = ind(w) if "," in m.group(0) or w >= 100000 else str(w)
                t2 = correct[:m.start()] + txt + correct[m.end():]
                if w == 1: t2 = re.sub(r"\b1 (hours|years|days|minutes|seconds|weeks|months|men|women|pipes|workers)\b", lambda q: "1 " + q[1][:-1], t2)
                out.append((t2, f"slipped by {k}"))
    return out
def with_slips(add):
    """Wrap add() so whole-number answers always have enough whole-number distractors."""
    def add2(tid, concept, fmt, stem, correct, wrong, method, p):
        return add(tid, concept, fmt, stem, correct, list(wrong) + slips(correct), method, p)
    return add2
