"""QA gates for the DI set, working from the FINAL PDF text. Answers are recomputed here with separate code
(floating point, written independently of gen_di.py) from the chart data (the same data the charts were drawn from).
usage: python qa_di.py <topic_folder> <pdf_name> <pyq_module>"""
import sys, os, re, json, importlib, difflib
from collections import Counter
import pymupdf

folder, pdfname, pyqmod = sys.argv[1:4]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(folder, "_work")
meta = json.load(open(os.path.join(W, "di_set_meta.json"), encoding="utf-8"))
items = json.load(open(os.path.join(W, "di_set.json"), encoding="utf-8"))
TID = {q["no"]: (q["set"], q["tid"]) for q in items}
DIFF = {q["no"]: q["diff"] for q in items}

# ---------- PDF text ----------
doc = pymupdf.open(os.path.join(folder, pdfname))
full = "\n".join(p.get_text() for p in doc)
full = "\n".join(l for l in full.split("\n") if not l.strip().startswith("Topic17 DI ·") and not re.match(r"^Page \d+$", l.strip()))
body = full[full.index("Section A"):]
qpart, rest = re.split(r"\nAnswer key\n", body, maxsplit=1)
kpart = rest.split("\nExplanations\n")[0]
qpart = re.sub(r"Directions \(Q\d+–Q\d+\):.*?(?=\nQ\d+\.)", "", qpart, flags=re.S)
blocks = re.split(r"\nQ(\d+)\.\s*\n?", "\n" + qpart)
QS = {}
for i in range(1, len(blocks)-1, 2):
    n = int(blocks[i]); b = blocks[i+1].split("Section ")[0]
    m = re.split(r"\(([A-E])\)", b)
    QS[n] = dict(stem=re.sub(r"\s+", " ", m[0]).strip(), opts={m[j]: re.sub(r"\s+", " ", m[j+1]).strip() for j in range(1, len(m)-1, 2)})
KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", kpart)}

# ---------- independent answers ----------
def solve(sid, tid):
    d = meta["sets"][sid]["data"]
    if sid == "S1":
        a, b = d["y2022"], d["y2023"]
        return {"TB-total": sum(b), "TB-pctinc": (b[0]-a[0])/a[0]*100, "TB-diff": b[3]-a[2], "TB-avg": sum(a)/5, "TB-ratio": (a[1], b[4])}[tid]
    if sid == "S2":
        p, T = d["parts"], d["total"]
        return {"PP-amount": p["Food"]*T/100, "PP-angle": p["Education"]*3.6, "PP-diff": (p["Rent"]-p["Transport"])*T/100,
                "PP-ratio": (p["Savings"], p["Education"]), "PP-pctof": p["Transport"]/p["Food"]*100}[tid]
    if sid in ("S3", "S9"):
        s = d["series"]; k = list(s); y = d["years"]
        if tid == "GB-ratioavg": return (sum(s[k[0]][2:])/3, sum(s[k[1]][2:])/3)
        if tid == "GB-pctinc": return (s[k[1]][4]/s[k[1]][0]-1)*100
        if tid == "GB-tie":
            t = {n: sum(v) for n, v in s.items()}; lo = min(t.values()); return "TIE:" + ",".join(sorted(n[-1] for n in t if t[n] == lo))
        if tid == "GB-unit": return ("THOUSAND", (s[k[2]][3]-s[k[1]][0])*1000)
        if tid == "GB-maxpct":
            r = s[k[2]]; c = [abs(r[i]/r[i-1]-1) for i in range(1, 5)]; return str(y[1+c.index(max(c))])
        tot = [sum(v[i] for v in s.values()) for i in range(5)]
        if tid == "GB-avg": return sum(s[k[1]])/5*100
        if tid == "GB-count": return sum(1 for a, c in zip(s[k[0]], s[k[2]]) if a > c)
        if tid == "GB-yrpct": return tot[4]/tot[1]*100
        if tid == "GB-yratio": return (tot[0], tot[3])
        if tid == "GB-share": return s[k[2]][4]/tot[4]*100
    if sid == "S4":
        p, T = d["parts"], d["total"]
        if tid == "PD-amount": return p["Marketing"]/360*T
        if tid == "PD-pctof": return p["R&D"]/p["Salaries"]*100
        if tid == "PD-combo":
            from itertools import combinations
            return "SET:" + "|".join(sorted("+".join(sorted(c)) for c in combinations(p, 2) if p[c[0]]+p[c[1]] == 90))
        if tid == "PD-newangle": return p["Marketing"]*1.5/1.2
        if tid == "PD-diff": return (p["Raw material"]-p["Taxes"])/360*T
    if sid == "S5":
        v, y = d["values"], d["years"]; av = sum(v)/len(v)
        if tid == "SB-avg": return av
        if tid == "SB-above": return sum(x > av for x in v)
        if tid == "SB-pctdec": return (v[3]-v[4])/v[3]*100
        if tid == "SB-maxpct": g = [v[i]/v[i-1] for i in range(1, 6)]; return str(y[1+g.index(max(g))])
        if tid == "SB-ratio": return (v[0]+v[1], v[4]+v[5])
    if sid == "S6":
        p, T, r = d["parts"], d["total"], d["ratio"]
        n = {k: p[k]*T/100 for k in p}; b = {k: n[k]*r[k][0]/sum(r[k]) for k in p}; g = {k: n[k]-b[k] for k in p}
        return {"PR-girls": g["Arts"], "PR-diffin": b["Science"]-g["Science"], "PR-sum": b["Commerce"]+b["Law"],
                "PR-most": max(g, key=g.get), "PR-pct": g["Management"]/b["Law"]*100}[tid]
    if sid == "S7":
        I, E, y = d["income"], d["expenditure"], d["years"]
        if tid == "IE-maxpct": pp = [(i-e)/e for i, e in zip(I, E)]; return str(y[pp.index(max(pp))])
        if tid == "IE-avg": return sum(E)/5
        if tid == "IE-pctinc": return (I[4]-I[0])/I[0]*100
        if tid == "IE-count": return sum(i-e > 20 for i, e in zip(I, E))
        if tid == "IE-ratio": return (I[0]+I[1], E[3]+E[4])
    if sid == "S8":
        p, T, yl = d["parts"], d["total"], d["yields"]
        area = {k: v/360*T for k, v in p.items()}; prod = {k: area[k]*yl[k] for k in yl}
        return {"CR-area": area["Rice"], "CR-prod": prod["Wheat"], "CR-pct": prod["Rice"]/prod["Wheat"]*100,
                "CR-least": min(prod, key=prod.get), "CR-yield": 15*prod["Pulses"]/area["Sugarcane"]}[tid]
    if sid == "S10":
        p, pr = d["parts"], d["printing"]; unit = pr/p["Printing"]
        if tid == "BK-amount": return unit*p["Paper"]
        if tid == "BK-pctmore": return (p["Royalty"]-p["Promotion"])/p["Promotion"]*100
        if tid == "BK-mp": return unit*360/d["copies"]*1.25
        if tid == "BK-same": return "SET:" + "|".join(sorted(k for k in p if p[k] == p["Binding"] and k != "Binding"))
        if tid == "BK-newangle": np_ = p["Paper"]*0.8; return np_/(360-p["Paper"]+np_)*360
    if sid == "S11":
        def rev(b, g):
            out = []
            for x in g: b = b*(1+x/100); out.append(b)
            return out
        M, N, y = rev(d["baseM"], d["gM"]), rev(d["baseN"], d["gN"]), d["years"]
        if tid == "LG-chain": return M[2]
        if tid == "LG-fall": return "SET:" + "|".join(str(y[i]) for i in range(5) if (N[i] < (N[i-1] if i else d["baseN"])))
        if tid == "LG-overall": return (N[4]/N[0]-1)*100
        if tid == "LG-ratio": return (M[1], N[1])
        if tid == "LG-count": return sum(m > n for m, n in zip(M, N))
    if sid == "S12":
        p, T, r = d["parts"], d["total"], d["ratio"]
        n = {k: p[k]*T/100 for k in p}; f = {k: n[k]*r[k][0]/sum(r[k]) for k in p}; m = {k: n[k]-f[k] for k in p}
        if tid == "EM-femalepct": return sum(f.values())/T*100
        if tid == "EM-diff": return m["IT"]-f["Sales"]
        if tid == "EM-share": return max(p, key=lambda k: f[k]/n[k])
        if tid == "EM-angle": return (n["Sales"]+m["Production"]/3)/T*360
        if tid == "EM-ratio": return (sum(f.values()), sum(m.values()))
    raise KeyError((sid, tid))

def val(o):
    t = o.replace(",", "").replace("Rs", "").replace("crore", "").replace("lakh", "").replace("%", "").replace("°", "").strip()
    try: return float(t)
    except ValueError: return None

def same(sol, o):
    if isinstance(sol, tuple) and sol and sol[0] == "THOUSAND":
        return val(o) == sol[1]
    if isinstance(sol, tuple):
        m = re.fullmatch(r"(\d+) : (\d+)", o)
        return bool(m) and abs(int(m[1])*sol[1] - int(m[2])*sol[0]) < 1e-6 and \
               __import__("math").gcd(int(m[1]), int(m[2])) == 1
    if isinstance(sol, str) and sol.startswith("TIE:"):
        letters = re.findall(r"\b([PQR])\b", o); return sorted(letters) == sol[4:].split(",") and "both" in o
    if isinstance(sol, str) and sol.startswith("SET:"):
        want = set(sol[4:].split("|"))
        got = set(x.strip() for x in re.split(r",| and |\+", o.replace(" both", "").replace(" only", "")))
        if "+" in sol: got = {"+".join(sorted(x.strip() for x in o.split(" and ")))}
        return got == want and not (len(want) > 1 and "only" in o)
    if isinstance(sol, str): return o.strip() == sol
    v = val(o)
    return v is not None and abs(v - sol) <= 0.006 * max(1, abs(sol)) and abs(v - round(sol, 2)) < 0.006

rows, fails = [], []
for n in sorted(QS):
    sid, tid = TID[n]; q = QS[n]
    try:
        sol = solve(sid, tid); hit = [L for L, o in q["opts"].items() if same(sol, o)]
    except Exception as e:
        sol, hit = f"ERROR {e!r}", []
    ok = hit == [KEY.get(n)] and len(q["opts"]) == 5 and len(set(q["opts"].values())) == 5
    rows.append(dict(n=n, tid=tid, sol=str(sol), hit=hit, key=KEY.get(n), ok=ok))
    if not ok: fails.append(n)

skel = Counter(re.sub(r"\d+", "#", QS[n]["stem"]) for n in QS)
pyq = importlib.import_module(pyqmod).Q
clean = lambda s: re.sub(r"<[^>]+>", "", s).lower()
sims = [(n, round(max(difflib.SequenceMatcher(None, clean(QS[n]["stem"]), clean(p["stem"])).ratio() for p in pyq), 3),
         max(pyq, key=lambda p: difflib.SequenceMatcher(None, clean(QS[n]["stem"]), clean(p["stem"])).ratio())["n"]) for n in QS]
kc = Counter(KEY.values()); seq = "".join(KEY[n] for n in sorted(KEY))
maxrun = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", seq))
res = dict(n_questions=len(QS), n_keys=len(KEY), fails=fails, rows=rows, skeleton_max=max(skel.values()),
           skeleton_over={k: v for k, v in skel.items() if v > 2}, sim_max=max(sims, key=lambda s: s[1]),
           sim_over=[s for s in sims if s[1] > 0.6], key_counts=dict(sorted(kc.items())), diff_counts=dict(Counter(DIFF.values())), max_run=maxrun)
json.dump(res, open(os.path.join(W, "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"parsed {len(QS)} questions, {len(KEY)} keys; failures {fails}")
for r in rows:
    if not r["ok"]: print("  FAIL", r, QS[r["n"]]["opts"])
print("skeleton max", res["skeleton_max"], "| PYQ sim max", res["sim_max"], "over:", res["sim_over"])
print("keys", res["key_counts"], "max run", maxrun, "diff", res["diff_counts"])
