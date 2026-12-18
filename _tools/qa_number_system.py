"""QA gates for the Number System set. Works from the FINAL PDF text (separate code path: brute force, no formulas
from the generator). usage: python qa_number_system.py <topic_folder> <pdf_name> <pyq_module>
Writes <topic_folder>/_work/qa.json and prints a summary."""
import sys, os, re, json, importlib, difflib
from fractions import Fraction as F
from math import factorial, isqrt
from collections import Counter
import pymupdf

folder, pdfname, pyqmod = sys.argv[1:4]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
meta = json.load(open(os.path.join(folder, "_work", "ns_set.json"), encoding="utf-8"))
TID = {q["no"]: q["tid"] for q in meta}          # only the template id is taken from the data file
DIFF = {q["no"]: q["diff"] for q in meta}

# ---------- 1. text from the PDF, with superscripts/subscripts marked ----------
doc = pymupdf.open(os.path.join(folder, pdfname))
def page_text(pg):
    out = []
    for b in pg.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            spans = ln["spans"]
            if not spans: continue
            big = max(s["size"] for s in spans); base = max(s["origin"][1] for s in spans if s["size"] == big)
            t = ""
            for s in spans:
                tx = s["text"]
                if s["size"] < 0.85*big and tx.strip():
                    if s["origin"][1] < base - 0.5: tx = f"^({tx.strip()})"
                    elif s["origin"][1] > base + 0.5: tx = f"_({tx.strip()})"
                t += tx
            out.append(t)
    return "\n".join(out)
full = "\n".join(page_text(p) for p in doc)
full = "\n".join(l for l in full.split("\n") if not l.strip().startswith("Topic19 Number System ·") and not re.match(r"^Page \d+$", l.strip()))
full = re.sub(r"\^\(([^)]*)\)\u2044_\(([^)]*)\)", r"\1/\2", full)          # stacked fractions -> a/b
body_txt = full[full.index("Section A"):]
qpart, rest = re.split(r"\nAnswer key\n", body_txt, maxsplit=1)
kpart = rest.split("\nExplanations\n")[0]

blocks = re.split(r"\n?Q(\d+)\.\s*\n?", qpart)
QS = {}
for i in range(1, len(blocks)-1, 2):
    n = int(blocks[i]); body = blocks[i+1]
    body = body.split("Section ")[0]
    m = re.split(r"\(([A-E])\)", body)
    stem = re.sub(r"\s+", " ", m[0]).strip()
    opts = {m[j]: re.sub(r"\s+", " ", m[j+1]).strip() for j in range(1, len(m)-1, 2)}
    QS[n] = dict(stem=stem, opts=opts)
KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", kpart)}

# ---------- 2. independent re-solve ----------
ints = lambda s: [int(x) for x in re.findall(r"(?<![\^\d])\d+(?!\))", s.replace(",", " , "))]
def allints(s): return [int(x) for x in re.findall(r"\d+", s)]
def pw(s): return [(int(a), int(b)) for a, b in re.findall(r"(\d+)\^\((\d+)\)", s)]
def divs(n): return [d for d in range(1, n+1) if n % d == 0]
def is_sq(n): return isqrt(n)**2 == n
def is_cube(n): c = round(n ** (1/3)); return any((c+k)**3 == n for k in (-1, 0, 1))
def tmin(t):
    h, m, ap = re.match(r"(\d+):(\d+)\s*([ap])", t).groups(); h = int(h) % 12 + (12 if ap == "p" else 0); return h*60 + int(m)
def tfmt(m):
    h, mm = divmod(m % 1440, 60); return f"{h % 12 or 12}:{mm:02d} {'a.m.' if h < 12 else 'p.m.'}"

def solve(n, stem, opts):
    t = TID[n]; a = allints(stem)
    if t == "E1": x, y = a[:2]; return next(k for k in range(max(x, y), x*y+1) if k % x == 0 and k % y == 0)
    if t == "E2": x, y = a[:2]; return max(d for d in range(1, min(x, y)+1) if x % d == 0 and y % d == 0)
    if t == "E3":
        pat = re.search(r"(\d+\*\d+)", stem).group(1); return next(d for d in range(10) if int(pat.replace("*", str(d))) % 9 == 0)
    if t == "E4": return a[0] % a[1]
    if t == "E5": b, e = pw(stem)[0]; return pow(b, e, 10)
    if t == "E6": return len(divs(a[0]))
    if t == "E7":
        P, h = a[:2]; return next(x*y//h for x in range(h, P+1, h) if P % x == 0 for y in [P//x] if __import__("math").gcd(x, y) == h)
    if t == "E8": N, d = a[1], a[2]; return sum(1 for k in range(1, N+1) if k % d == 0)
    if t == "E9": d, q, r = a[:3]; return d*q + r
    if t == "E10": return [v for v in opts.values() if int(v) > 1 and all(int(v) % p for p in range(2, int(v)))][0]
    if t == "M1":
        iv = allints(stem.split("minutes")[0].split("intervals of")[1])
        start = tmin(re.search(r"together at (\d+:\d+ [ap])", stem).group(1))
        k = 1
        while any(k % v for v in iv): k += 1
        return tfmt(start + k)
    if t == "M2":
        dv = a[:-1]; r = a[-1]
        return next(k for k in range(r+1, 10**6) if all(k % d == r for d in dv))
    if t == "M3": xs = a[:3]; return max(d for d in range(1, min(xs)+1) if len({x % d for x in xs}) == 1)
    if t == "M4": x, y, r1, r2 = a[:4]; return max(d for d in range(max(r1, r2)+1, min(x, y)+1) if x % d == r1 and y % d == r2)
    if t == "M5a":
        h, r = a[0], a[1:4]; nums = [h*k for k in r]; return next(m for m in range(max(nums), 10**6, max(nums)) if all(m % v == 0 for v in nums))
    if t == "M5b":
        p, q, L = a[:3]
        for k in range(1, L+1):
            x, y = p*k, q*k
            if next(m for m in range(y, x*y+1, y) if m % x == 0) == L: return x + y
    if t == "M6":
        h, L, x = a[:3]
        return next(y for y in range(h, L+1, h) if __import__("math").gcd(x, y) == h and x*y//h == L)
    if t in ("M7a", "M7b"):
        fam = [int(str(k)*2) for k in (range(100, 1000) if t == "M7a" else range(10, 100))]
        cands = sorted({int(x) for v in opts.values() for x in re.findall(r"\d+", v)})
        always = {d for d in cands if all(f % d == 0 for f in fam)}
        for L, v in opts.items():
            nums = {int(x) for x in re.findall(r"\d+", v)}
            if nums == always: return v
    if t == "M8":
        pat = re.search(r"number (\S+) is divisible by (\d+)", stem); tm, D = pat.group(1), int(pat.group(2))
        s = [(x, y) for x in range(10) for y in range(10) if int(tm.replace("x", str(x)).replace("y", str(y))) % D == 0]
        assert len(s) == 1; return sum(s[0])
    if t in ("M9a", "M9b"):
        d = 11 if t == "M9a" else 12; good = [v for v in opts.values() if int(v) % d == 0]; assert len(good) == 1; return good[0]
    if t == "M10": (b, e), m = pw(stem)[0], a[-1]; return pow(b, e, m)
    if t in ("M11",):
        d1, r1, d2 = a[:3]; rs = {(d1*k + r1) % d2 for k in range(1, 50)}; assert len(rs) == 1; return rs.pop()
    if t == "M12":
        u = 1
        for b, e in pw(stem): u = u * pow(b, e, 10) % 10
        return u
    if t == "M13":
        N = int(re.search(r"1 to (\d+)", stem).group(1)); c0 = int(re.search(r"\+ (\d+) end", stem).group(1))
        c = sum(1 for i in range(1, N+1) if (i*i + c0) % 10 == 0); return F(100*c, N)
    if t == "M14": N, x, y = a[1:4]; return sum(1 for i in range(1, N+1) if i % x == 0 or i % y == 0)
    if t == "M15": s = str(factorial(a[0])); return len(s) - len(s.rstrip("0"))
    if t == "M16":
        N, d = a[:2]; add = "added" in stem
        return next(k for k in range(0, d+1) if ((N + k) if add else (N - k)) % d == 0)
    if t == "M17":
        dv = a
        if "largest" in stem: return next(k for k in range(9999, 999, -1) if all(k % v == 0 for v in dv))
        return next(k for k in range(10000, 99999) if all(k % v == 0 for v in dv))
    if t == "M18a": return sum(1 for d in divs(a[0]) if d % 2 == 0)
    if t == "M18b": return sum(divs(a[0]))
    if t == "M19":
        fr = [F(int(p), int(q)) for p, q in re.findall(r"(\d+)/(\d+)", stem)]
        Lc = 1
        for f in fr: Lc = Lc * f.denominator // __import__("math").gcd(Lc, f.denominator)
        ii = [int(f * Lc) for f in fr]
        if "HCF" in stem:
            g = 0
            for v in ii: g = __import__("math").gcd(g, v)
            return F(g, Lc)
        m = 1
        for v in ii: m = m * v // __import__("math").gcd(m, v)
        return F(m, Lc)
    if t == "M20a": return next(m for m in range(1, a[0]+1) if is_sq(a[0]*m))
    if t == "M20b": return next(m for m in divs(a[0]) if is_cube(a[0]//m))
    if t == "M21": lo, hi, x, y = a[:4]; return sum(1 for i in range(lo+1, hi) if i % x == 0 and i % y == 0)
    if t == "D1":
        nums = a; extra = None
        if "also divisible by" in stem: extra = nums[-1]; nums = nums[:-1]
        k = len(nums)//2; dv, rs = nums[:k], nums[k:]
        return next(N for N in range(1, 10**7) if all(N % d == r for d, r in zip(dv, rs)) and (extra is None or N % extra == 0))
    if t == "D2":
        d1, r1 = a[0], a[1]; d2 = a[-1]
        sq = "N^(2)" in stem; mult = None if sq else int(re.search(r"(\d+)N is", stem).group(1))
        rs = {(((d1*k + r1)**2) if sq else mult*(d1*k + r1)) % d2 for k in range(1, 60)}; assert len(rs) == 1; return rs.pop()
    if t == "D3": N, x, y, z = a[1:5]; return sum(1 for i in range(1, N+1) if (i % x == 0 or i % y == 0) and i % z)
    if t == "D4":
        base, n = a[0], a[1]; f = factorial(n); k = 0
        while f % base == 0: f //= base; k += 1
        return k
    if t == "D5":
        tot, h = a[0], a[1]; g = __import__("math").gcd
        if "sum" in stem: return sum(1 for x in range(h, tot//2+1, h) if x < tot-x and g(x, tot-x) == h)
        return sum(1 for x in range(h, isqrt(tot)+1, h) if tot % x == 0 and x < tot//x and g(x, tot//x) == h)
    raise KeyError(t)

def same(sol, opt):
    o = opt.replace(" ", "")
    if isinstance(sol, F):
        if o.endswith("%"): o = o[:-1]
        try: return F(o) == sol
        except Exception: return False
    if isinstance(sol, str): return re.sub(r"\s", "", sol) == o
    return o.isdigit() and int(o) == sol

rows, fails = [], []
for n in sorted(QS):
    q = QS[n]
    try:
        sol = solve(n, q["stem"], q["opts"])
        hit = [L for L, v in q["opts"].items() if same(sol, v)]
    except Exception as e:
        sol, hit = f"ERROR {e!r}", []
    ok = hit == [KEY.get(n)] and len(q["opts"]) == 5 and len(set(q["opts"].values())) == 5
    rows.append(dict(n=n, tid=TID[n], sol=str(sol), hit=hit, key=KEY.get(n), ok=ok))
    if not ok: fails.append(n)

# ---------- 3. skeleton (template) check ----------
skel = Counter(re.sub(r"\d+", "#", QS[n]["stem"]) for n in QS)
over = {k: v for k, v in skel.items() if v > 2}

# ---------- 4. similarity with PYQ stems ----------
pyq = importlib.import_module(pyqmod).Q
def clean(s): return re.sub(r"<[^>]+>|\^\(|\)", "", s).lower()
sims = []
for n in QS:
    best = max(((difflib.SequenceMatcher(None, clean(QS[n]["stem"]), clean(p["stem"])).ratio(), p["n"]) for p in pyq))
    sims.append((n, round(best[0], 3), best[1]))
high = [s for s in sims if s[1] > 0.60]

# ---------- 5. counts and runs ----------
kc = Counter(KEY.values()); dc = Counter(DIFF.values())
seq = [KEY[n] for n in sorted(KEY)]
maxrun = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", "".join(seq)))
res = dict(n_questions=len(QS), n_keys=len(KEY), fails=fails, rows=rows, skeleton_max=max(skel.values()), skeleton_over=over,
           sim_max=max(sims, key=lambda s: s[1]), sim_over=high, key_counts=dict(sorted(kc.items())), diff_counts=dict(dc),
           max_run=maxrun, superscripts=len(re.findall(r"\^\(", qpart)))
json.dump(res, open(os.path.join(folder, "_work", "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"questions parsed {len(QS)}, keys {len(KEY)}; re-solve failures: {fails}")
for r in rows:
    if not r["ok"]: print("  FAIL", r)
print("skeleton max", max(skel.values()), "over 2:", over)
print("PYQ similarity max", res["sim_max"], "over 0.60:", high)
print("keys", res["key_counts"], "max run", maxrun, "diff", dict(dc), "superscripts found", res["superscripts"])
