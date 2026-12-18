"""Generate, build and QA one topic set.
usage: python run_topic.py <gen_module> [paper_folder] [paper_label] [pyq_module] [seed]"""
import sys, os, re, json, random, importlib, difflib, subprocess
from collections import Counter
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qengine import pick, matches, norm
from topics_qa import BY_NAME

HERE = os.path.dirname(os.path.abspath(__file__))
modname = sys.argv[1]
paper = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "MBA CET 2024 Slot 1 Quantitative Aptitude (1)")
label = sys.argv[3] if len(sys.argv) > 3 else "MAH MBA CET 2024 Slot 1 QA"
pyqmod = sys.argv[4] if len(sys.argv) > 4 else "pyq_2024_s1_qa"
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 2024
M = importlib.import_module(modname)
T = BY_NAME[M.NAME]; folder = os.path.join(paper, T["slug"]); W = os.path.join(folder, "_work"); os.makedirs(W, exist_ok=True)
DIFF = {"E": "easy", "M": "medium", "D": "difficult"}; TIMES = getattr(M, "TIMES", {"easy": 30, "medium": 50, "difficult": 80})

# ---------------- generate ----------------
Qs, ERR = [], []
def add(tid, concept, fmt, stem, correct, wrong, method, p=None):
    try: w = pick(correct, wrong)
    except Exception as e: ERR.append((tid, str(e))); w = []
    try:
        sol = M.SOLVE[tid](p or {})
        if not __import__("qengine").matches(sol, str(correct)): ERR.append((tid, f"solver {sol!r} != correct {correct}"))
    except Exception as e: ERR.append((tid, f"solver error {e!r}"))
    Qs.append(dict(tid=tid, diff=DIFF[tid[0]], concept=concept, fmt=fmt, scenario="", stem=stem, correct=str(correct),
                   wrong=w, method=method, p=p or {}))
M.build(add)
if ERR:
    for e in ERR: print("  GEN", e)
    sys.exit(1)
cnt = Counter(q["diff"] for q in Qs)
assert cnt == {"easy": 10, "medium": 40, "difficult": 10}, cnt
assert max(Counter(q["tid"] for q in Qs).values()) <= 2, Counter(q["tid"] for q in Qs).most_common(3)
rng = random.Random(seed); order = []
FIXED = getattr(M, "FIXED", None)   # fixed option list (e.g. data-sufficiency codes): the key follows the content
def _order():
    out = []
    for d in ("easy", "medium", "difficult"):
        g = [q for q in Qs if q["diff"] == d]
        for _ in range(500):
            rng.shuffle(g)
            if all(g[i]["tid"] != g[i+1]["tid"] for i in range(len(g)-1)): break
        out += g
    return out
if FIXED:
    assert Counter(q["correct"] for q in Qs) == Counter({o: 12 for o in FIXED}), Counter(q["correct"] for q in Qs)
    best = None
    for _ in range(20000):
        o = _order(); ks = ["ABCDE"[FIXED.index(q["correct"])] for q in o]
        if all(not (ks[i] == ks[i+1] == ks[i+2]) for i in range(58)):
            pairs = sum(ks[i] == ks[i+1] for i in range(59))
            if best is None or pairs < best[0]: best = (pairs, o, ks)
            if pairs <= 6: break
    assert best, "no fixed-key order found"
    _, order, keys = best
else:
    order = _order()
    while True:
        keys = list("ABCDE" * 12); rng.shuffle(keys)
        if all(not (keys[i] == keys[i+1] == keys[i+2]) for i in range(58)) and sum(keys[i] == keys[i+1] for i in range(59)) <= 4: break
for i, (q, k) in enumerate(zip(order, keys), 1):
    q["no"], q["key"], q["time"] = i, k, TIMES[q["diff"]]
    q["why"] = {}
    if FIXED:
        q["options"] = dict(zip("ABCDE", FIXED)); wy = dict(q["wrong"])
        for L, v in q["options"].items():
            if L != k: q["why"][L] = wy[v]
        continue
    w = q["wrong"][:]; rng.shuffle(w)
    q["options"] = {k: q["correct"]}
    for L, (v, why) in zip([L for L in "ABCDE" if L != k], w): q["options"][L] = v; q["why"][L] = why
    q["options"] = dict(sorted(q["options"].items()))
jn = f"{M.SHORT}_set.json"
json.dump(order, open(os.path.join(W, jn), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
json.dump(dict(pattern=M.PATTERN, times=TIMES), open(os.path.join(W, jn.replace(".json", "_meta.json")), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
pdfname = f"{T['slug'].split('_', 1)[1]}_60_Practice.pdf"
r = subprocess.run([sys.executable, os.path.join(HERE, "build_topic_pdf.py"), folder, jn, M.NAME, label, pdfname], capture_output=True, text=True, encoding="utf-8")
if r.returncode: print(r.stdout, r.stderr); sys.exit(1)

# ---------------- QA from the final PDF ----------------
doc = pymupdf.open(os.path.join(folder, pdfname))
tag = T["slug"].replace("_", " ") + " ·"
full = "\n".join(p.get_text() for p in doc)
full = "\n".join(l for l in full.split("\n") if not l.strip().startswith(tag) and not re.match(r"^Page \d+$", l.strip()))
body = full[full.index("Section A"):]
qpart, rest = re.split(r"\nAnswer key\n", body, maxsplit=1)
kpart = rest.split("\nExplanations\n")[0]
blocks = re.split(r"\nQ(\d+)\.\s*\n?", "\n" + qpart)
QS = {}
for i in range(1, len(blocks)-1, 2):
    n = int(blocks[i]); b = re.split(r"\nSection [BC] ·", blocks[i+1])[0]
    m = re.split(r"\(([A-E])\)", b)
    QS[n] = dict(stem=re.sub(r"\s+", " ", m[0]).strip(), opts={m[j]: re.sub(r"\s+", " ", m[j+1]).strip() for j in range(1, len(m)-1, 2)})
KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", kpart)}
fails = []
for q in order:
    n = q["no"]; pq = QS.get(n)
    why = []
    if not pq: fails.append((n, "missing in PDF")); continue
    if norm(pq["stem"]) != norm(q["stem"]): why.append("stem text differs")
    if set(pq["opts"]) != set("ABCDE") or any(norm(pq["opts"][L]) != norm(q["options"][L]) for L in "ABCDE"): why.append("options differ")
    if KEY.get(n) != q["key"]: why.append("key differs")
    try:
        sol = M.SOLVE[q["tid"]](q["p"])
        hit = [L for L in "ABCDE" if matches(sol, pq["opts"].get(L, ""))]
        if hit != [KEY.get(n)]: why.append(f"re-solve {sol!r} matches {hit}, key {KEY.get(n)}")
    except Exception as e:
        why.append(f"solver error {e!r}")
    if len({norm(v) for v in pq["opts"].values()}) != 5: why.append("duplicate options")
    if why: fails.append((n, q["tid"], why, pq["opts"]))
skel = Counter(q["concept"] for q in order) if getattr(M, "SKEL_BY_RULE", False) else Counter(re.sub(r"\d+(\.\d+)?", "#", QS[n]["stem"]) for n in QS)
pyq = importlib.import_module(pyqmod).Q
cl = lambda s: re.sub(r"<[^>]+>", "", s).lower()
sims = []
for n in QS:
    best = max(((difflib.SequenceMatcher(None, cl(QS[n]["stem"]), cl(p["stem"])).ratio(), p["n"]) for p in pyq))
    sims.append((n, round(best[0], 3), best[1]))
dmix = [q["no"] for q in order if not re.search(r"\d\.\d", q["correct"]) and not re.search(r"\d\.\d", q["stem"]) and any(re.search(r"\d\.\d", v) and "%" not in v for v in q["options"].values())]
kc = Counter(KEY.values()); seq = "".join(KEY[n] for n in sorted(KEY))
maxrun = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", seq))
res = dict(topic=M.NAME, slug=T["slug"], pdf=pdfname, pages=doc.page_count, n_questions=len(QS), n_keys=len(KEY), fails=fails,
           skeleton_max=max(skel.values()), skeleton_over=[k for k, v in skel.items() if v > 2],
           sim_max=max(sims, key=lambda s: s[1]), sim_over=[s for s in sims if s[1] > 0.6],
           key_counts=dict(sorted(kc.items())), decimal_giveaway=dmix, diff_counts=dict(cnt), max_run=maxrun, pattern=M.PATTERN, skel_by_rule=getattr(M, "SKEL_BY_RULE", False))
json.dump(res, open(os.path.join(W, "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
ok = not fails and not dmix and not res["skeleton_over"] and not res["sim_over"] and len(QS) == 60 and len(KEY) == 60 and maxrun <= 2
print(f"{T['slug']}: {'PASS' if ok else 'FAIL'} | pages {doc.page_count} | resolve fails {len(fails)} | skel max {res['skeleton_max']} | "
      f"sim max {res['sim_max']} | dec-giveaway {dmix} | keys {res['key_counts']} | run {maxrun}")
for f in fails: print("  FAIL", f)
for s in res["sim_over"]: print("  SIM", s, QS[s[0]]["stem"][:90])
for s in res["skeleton_over"]: print("  SKEL", s[:90])
