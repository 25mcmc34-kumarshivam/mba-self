"""Generate, build and QA one figure topic whose questions have their own stem cells (analogy; later topics can reuse it).
usage: python run_fig2.py <gen_module> <solver_module> [seed]
gen_module: NAME SHORT PATTERN FORMATS DIRS SEC PYQ_SIG build(q) to_draw(fig);  q(tid, fmt, concept, stem, answer cells, wrong, method)
solver_module: predictions(X, Y, Z) -> every result that some simple rule taken from X -> Y gives for Z. The solver never sees rule or key."""
import sys, os, re, json, random, importlib, io
from collections import Counter
import numpy as np, pymupdf
from reportlab.pdfgen import canvas
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from figkit import Cells, draw_figure
from topics_ar import BY_NAME
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); PAPER = os.path.join(HERE, "..", "MBA CET 2024 Slot 1 Abstract Reasoning"); LABEL = "MAH MBA CET 2024 Slot 1 AR"
M = importlib.import_module(sys.argv[1]); SV = importlib.import_module(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2024
T = BY_NAME[M.NAME]; seed += 0 if len(sys.argv) > 3 else 7*T["no"]   # every topic gets its own shuffle
folder = os.path.join(PAPER, T["slug"]); W = os.path.join(folder, "_work"); os.makedirs(W, exist_ok=True)
DIFF = {"E": "easy", "M": "medium", "D": "difficult"}; TIMES = {"easy": 25, "medium": 45, "difficult": 70}
L2F = dict(zip("ABCDE", (2, 3, 1, 4, 5))); F2L = {v: k for k, v in L2F.items()}; LAB = getattr(M, "LAB", list("12345")); ODD = hasattr(SV, "odd")

# ---------------- generate ----------------
Qs = []
def q(tid, fmt, concept, stem, ans, wrong, method):
    assert len(wrong) == 4, tid; Qs.append(dict(tid=tid, fmt=fmt, diff=DIFF[tid[0]], concept=concept, stem=stem, answer=ans, wrong=wrong, method=method))
M.build(q)
cnt = Counter(x["diff"] for x in Qs); assert cnt == {"easy": 10, "medium": 40, "difficult": 10}, cnt
assert max(Counter(x["tid"] for x in Qs).values()) <= 2
rng = random.Random(seed); order = []
for d in ("easy", "medium", "difficult"):
    for fm in M.DIRS:
        g = [x for x in Qs if x["diff"] == d and x["fmt"] == fm]
        while True:
            rng.shuffle(g)
            if len(g) <= 4 or all(g[i]["tid"] != g[i+1]["tid"] for i in range(len(g)-1)): break
        order += g
while True:
    keys = list("ABCDE"*12); rng.shuffle(keys)
    if all(not (keys[i] == keys[i+1] == keys[i+2]) for i in range(58)) and sum(keys[i] == keys[i+1] for i in range(59)) <= 4: break
for i, (x, k) in enumerate(zip(order, keys), 1):
    x.update(no=i, key=k, time=TIMES[x["diff"]]); w = x["wrong"][:]; rng.shuffle(w); o = {L2F[k]: x["answer"]}; x["why"] = {}
    for f, (g, why) in zip([f for f in range(1, 6) if f != L2F[k]], w): o[f] = g; x["why"][f] = why
    x["opts"] = [o[f] for f in range(1, 6)]
json.dump([{k: v for k, v in x.items() if k not in ("wrong", "answer")} for x in order], open(os.path.join(W, f"{M.SHORT}_set.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- PDF ----------------
pdfname = f"{T['slug'].split('_', 1)[1]}_60_Practice.pdf"; path = os.path.join(folder, pdfname); log = []
doc = Doc(path, f"{T['slug'].replace('_', ' ')} · {LABEL}", f"{M.NAME} practice set"); kc = Counter(keys); tot = sum(x["time"] for x in order)
st = [Spacer(1, 10*mm), P(f"Topic {T['no']:02d} · {M.NAME}", "title"), Spacer(1, 2*mm), P(f"60 practice questions modelled on {LABEL}", "subtitle"), Spacer(1, 8*mm),
  table([["Item", "Details"], ["Questions", "60 (Q1–Q60), 5 options each, one correct answer"], ["Difficulty split", "Easy 10 (Q1–10) · Medium 40 (Q11–50) · Difficult 10 (Q51–60)"],
     ["Pattern followed", M.PATTERN], ["Question formats", M.FORMATS], ["Answer key spread", " · ".join(f"{L}: {kc[L]}" for L in "ABCDE")],
     ["Time", f"Target {round(tot/60)} min ({TIMES['easy']} s easy, {TIMES['medium']} s medium, {TIMES['difficult']} s difficult). Exam average is 45 s per question."]], [38, 142]),
  Spacer(1, 6*mm), band("Method and tips"), Spacer(1, 2*mm),
  table([["Concepts", T["concepts"]], ["Rules", T["formulas"]], ["Shortcuts", T["shortcuts"]], ["Common mistakes", T["mistakes"]],
     ["Option order", getattr(M, "ORDER", "As in the paper, the letter is not the figure number: (A) = 2, (B) = 3, (C) = 1, (D) = 4, (E) = 5. First find the figure, then mark the letter.")],
     ["How to use this set", getattr(M, "HOWTO", "Do one block in one sitting with a timer. Read the explanation of every wrong and every guessed answer: each wrong figure comes from a named mistake.")]], [38, 142], header=False), PageBreak()]
SEC = {"easy": "Section A · Easy", "medium": "Section B · Medium", "difficult": "Section C · Difficult"}
optline = "<font color='#555555' size='8.5'>Choices:</font>&nbsp;&nbsp;&nbsp; "+"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ".join(f"<b>({L})</b> {LAB[L2F[L]-1]}" for L in "ABCDE"); cur = None
for x in order:
    head = []; two = len(x["opts"][0]) > 1
    if x["diff"] != cur:
        if cur: st.append(PageBreak())
        cur = x["diff"]; fm = None; head = [band(SEC[cur], DIFF_COL[cur]), Spacer(1, 1.5*mm), P(f"{M.SEC[cur]} Time guide: {TIMES[cur]} s per question.", "dir"), Spacer(1, 1.5*mm)]
    if x["fmt"] != fm:
        fm = x["fmt"]; g = [y["no"] for y in order if y["diff"] == cur and y["fmt"] == fm]; head += [P(f"<b>Directions (Q{g[0]}–Q{g[-1]}):</b> {M.DIRS[fm]}", "dir"), Spacer(1, 2.5*mm)]
    D = [(l, M.to_draw(f) if f else None) for l, f in x["stem"]]; O = [[M.to_draw(f) for f in o] for o in x["opts"]]
    cell = Cells(D, O, 16*mm if ODD else 12.3*mm if two else 15.4*mm, gap=5*mm if two else 7*mm, ogap=2.4*mm if two else 0, log=log, qno=x["no"], optlab=LAB)
    st.append(KeepTogether(head+[Table([[P(f"<b>Q{x['no']}.</b>", "q"), [cell, Spacer(1, .4*mm), P(optline, "opt")]]], colWidths=[12*mm, 168*mm],
        style=[("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]), Spacer(1, 3*mm)]))
st += [PageBreak(), band("Answer key"), Spacer(1, 3*mm), table([[f"<b>Q{x['no']}</b>  {x['key']}" for x in order[r:r+10]] for r in range(0, 60, 10)], [18]*10, header=False, font_size=9), Spacer(1, 2*mm),
   P("Sections: Q1–10 easy · Q11–50 medium · Q51–60 difficult. The key gives the letter; the explanation also gives the figure.", "note"), Spacer(1, 6*mm), band("Explanations"), Spacer(1, 2*mm),
   P(getattr(M, "EXNOTE", "Each explanation gives the rule, then the mistake behind every wrong figure."), "note"), Spacer(1, 2*mm)]
for x in order:
    nm = "Pair" if len(x["opts"][0]) > 1 else "Figure"
    st.append(KeepTogether([P(f"<b>Q{x['no']}</b> · <font color='#0f766e'><b>Answer ({x['key']}) {nm} {LAB[L2F[x['key']]-1]}</b></font> <font color='#555555' size='8'>· {x['diff']} · {x['concept']}</font>", "body"),
        P(f"<b>Method:</b> {x['method']}", "small"), P(f"<b>{getattr(M, 'WHYHEAD', 'Why not the others:')}</b><br/>" + "<br/>".join(f"<b>({L})</b> {nm} {LAB[L2F[L]-1]}: {x['why'][L2F[L]]}" for L in "ABCDE" if L2F[L] in x["why"]), "small"), Spacer(1, 3*mm)]))
doc.build(st)

# ---------------- QA from the final PDF ----------------
def grey(pix): return np.array(Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L").resize((240, 240), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)), float)
def cell(page, r):
    z = r["z"]; y0 = page.rect.height-r["y"]-z; return grey(page.get_pixmap(dpi=300, clip=pymupdf.Rect(r["x"]+1, y0+1, r["x"]+z-1, y0+z-1)))
pdf = pymupdf.open(path); POS = {(r["q"], r["kind"], r["lab"]): r for r in log}; seen = {k: cell(pdf[r["page"]-1], r) for k, r in POS.items()}
dist = lambda a, b: float(np.abs(a-b).mean())
full = "\n".join(p.get_text() for p in pdf); ktxt = full[full.index("\nAnswer key\n"):full.index("\nExplanations\n")]; KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", ktxt)}
etxt = full[full.index("\nExplanations\n"):]; EX = {int(a): (b, LAB.index(f)+1) for a, b, f in re.findall(r"Q(\d+) · Answer \(([A-E])\) (?:Figure|Pair) (\d|\([a-e]\))", etxt)}
fails, mind, sims, jobs, sigs, nrules = [], [], [], [], {}, []
for x in order:   # possible results of every simple rule, for each option
    if ODD: break
    n = x["no"]; S = [f for _, f in x["stem"]]
    if len(x["opts"][0]) > 1: todo = [(k, o[0]) for k, o in enumerate(x["opts"], 1)]
    else: todo = [(k, S[2]) for k in range(1, 6)]
    for k, Z in todo:
        P_, sg = SV.predictions(S[0], S[1], Z); sigs.setdefault(n, sg); nrules.append(len(P_))
        if not P_: fails.append((n, x["tid"], f"solver finds no rule for option {k}"))
        jobs += [(n, k, M.to_draw(p)) for p in P_]
b = io.BytesIO(); c = canvas.Canvas(b, pagesize=A4)   # every predicted figure is drawn exactly where the option is printed
last = lambda n: len(order[n-1]["opts"][0])-1
for n, k, f in jobs: r = POS[(n, "O", f"{k}.{last(n)}")]; draw_figure(c, f, r["x"], r["y"], r["z"]); c.showPage()
c.save(); OV = pymupdf.open(stream=b.getvalue(), filetype="pdf"); best = {}
for (n, k, f), pg in zip(jobs, OV):
    v = dist(cell(pg, POS[(n, "O", f"{k}.{last(n)}")]), seen[(n, "O", f"{k}.{last(n)}")]); best[(n, k)] = min(v, best.get((n, k), 999))
good, far = [], []
def turned(a, b):   # smallest pixel difference between figure a and the turned positions of figure b (about the centre of the box), from the printed page
    A = np.array(a, float); B = Image.fromarray(b.astype("uint8")); yy, xx = np.mgrid[:240, :240]; disc = (yy-119.5)**2+(xx-119.5)**2 < 117**2
    return min(float(np.abs(A-np.array(B.rotate(-45*k, Image.BICUBIC, fillcolor=255), float))[disc].mean()) for k in range(8))
PIX = {}
for x in order if ODD else []:
    n = x["no"]; kf = L2F[KEY[n]]; h = SV.odd([o[0] for o in x["opts"]]); nrules.append(sum(map(len, h.values()))); sigs[n] = set().union(*(M.kinds(o[0]) for o in x["opts"])) | set(h.get(kf-1, []))
    if set(h) != {kf-1}: fails.append((n, x["tid"], f"property search points to {h}, key {KEY[n]} = {LAB[kf-1]}"))
    O = [seen[(n, "O", f"{k}.0")] for k in range(1, 6)]; mind.append((round(min(dist(O[i], O[j]) for i in range(5) for j in range(i)), 2), n, x["tid"])); good.append(0); far.append((0, n))
    if mind[-1][0] < 1.5: fails.append((n, x["tid"], "two figures look alike", mind[-1][0]))
    if "turned figure" in x["concept"]:   # rotation questions: solved a second time from the printed pixels alone
        avg = [np.median([turned(O[i], O[j]) for j in range(5) if j != i]) for i in range(5)]; s = sorted(avg); PIX[n] = (round(s[3], 2), round(s[4], 2))
        if int(np.argmax(avg)) != kf-1 or s[4] < 1.3*s[3]: fails.append((n, x["tid"], "pixel rotation test", [round(a, 2) for a in avg]))
    if EX.get(n) != (KEY[n], kf): fails.append((n, "key and explanation differ", EX.get(n)))
    s = max((len(sigs[n] & v)/len(sigs[n] | v), k) for k, v in M.PYQ_SIG.items()); sims.append((round(s[0], 2), n, s[1]))
for x in order if not ODD else []:
    n = x["no"]; ds = {k: best.get((n, k), 999) for k in range(1, 6)}; hit = [k for k in ds if ds[k] < .3]; kf = L2F[KEY[n]]; good.append(round(ds[kf], 2)); far.append((round(min(v for k, v in ds.items() if k != kf), 2), n))
    if hit != [kf]: fails.append((n, x["tid"], f"solver accepts {hit}, key {KEY[n]} = {kf}", {k: round(v, 2) for k, v in ds.items()}))
    m = last(n)+1; dm = min(max(dist(seen[(n, "O", f"{i}.{j}")], seen[(n, "O", f"{h}.{j}")]) for j in range(m)) for i in range(1, 6) for h in range(1, i)); mind.append((round(dm, 2), n, x["tid"]))
    if dm < 1.5: fails.append((n, x["tid"], f"two options look alike ({dm:.2f})"))
    if m > 1:
        for k in range(1, 6):
            if dist(seen[(n, "O", f"{k}.0")], seen[(n, "O", f"{k}.1")]) < 1.5: fails.append((n, x["tid"], f"I and II of option {k} look alike"))
            if dist(seen[(n, "O", f"{k}.0")], seen[(n, "P", "0")]) < 1.5: fails.append((n, x["tid"], f"option {k} starts with the same figure as the given pair"))
    elif min(dist(seen[(n, "P", "0")], seen[(n, "P", "1")]), dist(seen[(n, "P", "0")], seen[(n, "P", "2")])) < 1.5: fails.append((n, x["tid"], "A, B and C not distinct"))
    if EX.get(n) != (KEY[n], kf): fails.append((n, "key and explanation differ", EX.get(n)))
    s = max((len(sigs[n] & v)/len(sigs[n] | v), k) for k, v in M.PYQ_SIG.items()); sims.append((round(s[0], 2), n, s[1]))
skel = Counter(x["concept"] for x in order); seq = "".join(KEY[n] for n in sorted(KEY)); run = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", seq))
res = dict(topic=M.NAME, slug=T["slug"], pdf=pdfname, pages=pdf.page_count, n_questions=len(order), n_keys=len(KEY), fails=fails, skeleton_max=max(skel.values()), skeleton_over=[k for k, v in skel.items() if v > 2],
   sim_max=max(sims), sim_over=[s for s in sims if s[0] > .6], key_counts=dict(sorted(Counter(KEY.values()).items())), diff_counts=dict(cnt), max_run=run, min_option_difference=min(mind), solver_worst_match=max(good), solver_nearest_wrong=min(far),
   pixel_rotation=PIX, rules_tried=[sum(nrules), max(nrules)], formats=dict(Counter(x["fmt"] for x in order)))
json.dump(res, open(os.path.join(W, "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
ok = not fails and not res["skeleton_over"] and not res["sim_over"] and len(KEY) == 60 and run <= 2
print(f"{T['slug']}: {'PASS' if ok else 'FAIL'} | pages {pdf.page_count} | fails {len(fails)} | skel max {res['skeleton_max']} | sim {sorted(sims)[-5:]} | keys {res['key_counts']} | run {run} | closest options {sorted(mind)[:4]} | worst match {max(good)} | nearest wrong {sorted(far)[:4]} | readings {sum(nrules)} max {max(nrules)} | {res['formats']} | {PIX}")
for f in fails: print("  FAIL", f)
