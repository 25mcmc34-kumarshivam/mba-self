"""Generate, build and QA one Logical Reasoning topic set. usage: python run_lr.py <gen_module> [seed]
The gen module gives NAME, SHORT, PATTERN, Q (hand-written or generated questions), SETS and solve(stem, options, directions):
solve() gets only the text taken back from the finished PDF and returns every option letter it finds right."""
import sys, os, re, json, random, importlib, difflib, subprocess
from collections import Counter
import pymupdf
from qengine import norm as _norm
from topics_lr import BY_NAME
from pyq_2024_s1_lr import Q as PYQ
HERE = os.path.dirname(os.path.abspath(__file__)); PAPER = "MBA CET 2024 Slot 1 Logical Reasoning (1)"; LABEL = "MAH MBA CET 2024 Slot 1 LR"
M = importlib.import_module(sys.argv[1])
if hasattr(M, "KIT"): M.Q, M.SETS = M.KIT.Q, M.KIT.SETS; assert not M.KIT.ERR, M.KIT.ERR
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2024
T = BY_NAME[M.NAME]; folder = os.path.join(HERE, "..", PAPER, T["slug"]); W = os.path.join(folder, "_work"); os.makedirs(W, exist_ok=True)
TIMES = getattr(M, "TIMES", {"easy": 25, "medium": 45, "difficult": 75}); DS = ("easy", "medium", "difficult")
plain = lambda s: re.sub(r"\s+", " ", re.sub(r"</?[A-Za-z][^>]*>", " ", re.sub(r"[\^_]\{(.*?)\}", r"\1", s)).replace("&nbsp;", " ")).strip()
norm = lambda s: re.sub(r"\s+", "", plain(s)).lower()          # symbols count too
cnt = Counter(q["diff"] for q in M.Q); assert cnt == {"easy": 10, "medium": 40, "difficult": 10}, cnt
assert max(Counter(q["concept"] for q in M.Q).values()) <= 2, Counter(q["concept"] for q in M.Q).most_common(4)
rng = random.Random(seed); order = []
for d in DS:
    g = [q for q in M.Q if q["diff"] == d and not q["set"]]; rng.shuffle(g)
    for _ in range(400):
        if all(g[i]["concept"] != g[i+1]["concept"] for i in range(len(g)-1)): break
        rng.shuffle(g)
    order += g
    for s in M.SETS: order += [q for q in M.Q if q["diff"] == d and q["set"] == s]
rng = random.Random(seed+7*T["no"])      # every topic gets its own key
while True:
    keys = list("ABCDE"*12); rng.shuffle(keys)
    if all(not (keys[i] == keys[i+1] == keys[i+2]) for i in range(58)) and sum(keys[i] == keys[i+1] for i in range(59)) <= 4: break
for i, (q, k) in enumerate(zip(order, keys), 1):
    q.update(no=i, key=k, time=TIMES[q["diff"]]); w = q["wrong"][:]; rng.shuffle(w); w = iter(w); q["options"], q["why"] = {}, {}
    for L in "ABCDE":
        if L == k: q["options"][L] = q["correct"]
        else: q["options"][L], q["why"][L] = next(w)
sets = {s: dict(v, first=min(q["no"] for q in order if q["set"] == s), last=max(q["no"] for q in order if q["set"] == s)) for s, v in M.SETS.items()}
if hasattr(M, "draw"): M.draw(W, order)
jn = f"{M.SHORT}_set.json"; json.dump(order, open(os.path.join(W, jn), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(dict(pattern=M.PATTERN, times=TIMES, sets=sets, easy_text=getattr(M, "EASY_TEXT", "One idea, one step."), note=getattr(M, "NOTE", "")), open(os.path.join(W, jn.replace(".json", "_meta.json")), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
pdfname = f"{T['slug'].split('_', 1)[1]}_60_Practice.pdf"
r = subprocess.run([sys.executable, os.path.join(HERE, "build_topic_pdf.py"), folder, jn, M.NAME, LABEL, pdfname], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, TOPICS="topics_lr", PYTHONIOENCODING="utf-8"))
if r.returncode: print(r.stdout, r.stderr); sys.exit(1)
# ---------------- read everything back from the PDF
doc = pymupdf.open(os.path.join(folder, pdfname)); tag = T["slug"].replace("_", " ")+" ·"
full = "\n".join(l for p in doc for l in p.get_text().split("\n") if not l.strip().startswith(tag) and not re.match(r"^Page \d+$", l.strip()))
qpart, rest = re.split(r"\nAnswer key\n", full[full.index("Section A"):], maxsplit=1); kpart = rest.split("\nExplanations\n")[0]
DIR = {int(a): re.sub(r"\s+", " ", t).strip() for a, _, t in re.findall(r"\nDirections \(Q(\d+)–Q(\d+)\):(.*?)(?=\nQ\d+\.)", qpart, re.S)}
bl = re.split(r"\nQ(\d+)\.\s*\n?", "\n"+qpart); QS = {}
for i in range(1, len(bl)-1, 2):
    b = re.split(r"\nSection [BC] ·|\nDirections \(Q", bl[i+1])[0]; m = re.split(r"\(([A-E])\)", b)
    QS[int(bl[i])] = dict(stem=re.sub(r"\s+", " ", m[0]).strip(), opts={m[j]: re.sub(r"\s+", " ", m[j+1]).strip() for j in range(1, len(m)-1, 2)})
KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", kpart)}; EXP = {int(a): b for a, b in re.findall(r"Q(\d+) · Answer \(([A-E])\)", rest)}; fails = []
for q in order:
    n, pq, bad = q["no"], QS.get(q["no"]), []
    if not pq: fails.append((n, "missing in PDF")); continue
    if norm(pq["stem"]) != norm(q["stem"]): bad.append("stem text differs")
    if set(pq["opts"]) != set("ABCDE") or any(norm(pq["opts"][L]) != norm(q["options"][L]) for L in "ABCDE"): bad.append("options differ")
    if not KEY.get(n) == EXP.get(n) == q["key"]: bad.append("key differs")
    if len({norm(v) for v in pq["opts"].values()}) != 5: bad.append("duplicate options")
    dr = None
    if q["set"]:
        dr = DIR.get(sets[q["set"]]["first"])
        if not dr or norm(dr) != norm(M.SETS[q["set"]]["directions"]): bad.append("directions differ")
    try:
        hit = M.KIT.solve(pq["stem"], pq["opts"], dr, q["data"]) if hasattr(M, "KIT") else M.solve(pq["stem"], pq["opts"], dr) if dr else M.solve(pq["stem"], pq["opts"])
        if hit != [KEY.get(n)]: bad.append(f"re-solve gives {hit}, key {KEY.get(n)}")
    except Exception as e: bad.append(f"solver error {e!r}")
    if bad: fails.append((n, q["concept"], bad, pq))
rulewise = getattr(M, "SKEL_BY_RULE", False)
skel = Counter(q["concept"] for q in order) if rulewise else Counter(re.sub(r"\d+", "#", (f"[set {q['set']}] " if q["set"] else "")+plain(q["stem"])) for q in order)
cl = lambda s: plain(s).lower(); sims = []; raw = []
for q in order:                                      # set questions are compared with their directions, short stems alone prove nothing
    intro = ""
    for p in PYQ:
        intro = p["intro"] or (intro if p["n"] > 58 else "")
        A = (M.SETS[q["set"]]["directions"] if q["set"] else "")+" "+q["stem"]; B = (intro if q["set"] else "")+" "+p["stem"]; f = lambda x, y: round(difflib.SequenceMatcher(None, cl(x), cl(y), autojunk=False).ratio(), 3)
        raw.append((q["no"], f(A, B), p["n"]))
        if not q["set"] and hasattr(M, "core"): A, B = M.core(plain(q["stem"])), M.core(plain(p["stem"]))
        if getattr(M, "SIM", "") == "tokens":                  # short stems made of symbols: compare the items, not the characters
            tk = lambda s: re.findall(r"[a-z]+|\d+", re.sub(r"(?<![\w])\d\) ", " ", cl(s))); g = lambda a, b, *_: round(difflib.SequenceMatcher(None, tk(a), tk(b), autojunk=False).ratio(), 3); sims.append((q["no"], g(A, B), p["n"]))
        else: sims.append((q["no"], f(A, B), p["n"]))
kc = Counter(KEY.values()); seq = "".join(KEY[n] for n in sorted(KEY)); run = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", seq))
over = sorted({s[0] for s in sims if s[1] > .6}); top = max(sims, key=lambda s: s[1])
res = dict(topic=M.NAME, slug=T["slug"], pdf=pdfname, pages=doc.page_count, n_keys=len(KEY), fails=fails, skeleton_max=max(skel.values()), skeleton_over=[k for k, v in skel.items() if v > 2], sim_max=top, sim_over=over, sim_raw=max(raw, key=lambda s: s[1]), sim_raw_over=len({s[0] for s in raw if s[1] > .6}), frame=getattr(M, 'FRAME', ''), rulewise=rulewise, solver=getattr(M, 'SOLVER', ''),
           key_counts=dict(sorted(kc.items())), diff_counts=dict(cnt), max_run=run, n_sets=len(sets), formats=dict(Counter(q["fmt"] for q in order)))
json.dump(res, open(os.path.join(W, "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
ok = not fails and not res["skeleton_over"] and not over and len(QS) == len(KEY) == 60 and run <= 2 and set(kc.values()) == {12}
print(f"{T['slug']}: {'PASS' if ok else 'FAIL'} | pages {doc.page_count} | fails {len(fails)} | skeleton max {res['skeleton_max']} | sim max {top} | keys {dict(kc)} | run {run}")
for f in fails: print("  FAIL", f)
for n in over: print("  SIM", max((s for s in sims if s[0] == n), key=lambda s: s[1]))
