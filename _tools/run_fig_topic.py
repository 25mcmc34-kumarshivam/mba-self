"""Generate, build and QA one figure-series topic set.
usage: python run_fig_topic.py <gen_module> [seed]
The solver sees ONLY the problem figures. It finds the rule of every attribute, builds its own next figure, draws it, and compares it with the five
answer figures cut out of the final PDF. It never reads the generator's answer."""
import sys, os, re, json, random, importlib, io
from collections import Counter
import numpy as np, pymupdf

from reportlab.pdfgen import canvas
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from figkit import Strip, draw_figure, PERIOD
from topics_ar import BY_NAME
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); PAPER = os.path.join(HERE, "..", "MBA CET 2024 Slot 1 Abstract Reasoning"); LABEL = "MAH MBA CET 2024 Slot 1 AR"
M = importlib.import_module(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2024
T = BY_NAME[M.NAME]; folder = os.path.join(PAPER, T["slug"]); W = os.path.join(folder, "_work"); os.makedirs(W, exist_ok=True)
DIFF = {"E": "easy", "M": "medium", "D": "difficult"}; TIMES = {"easy": 25, "medium": 45, "difficult": 70}
L2F = dict(zip("ABCDE", (2, 3, 1, 4, 5)))   # the paper's printed order of choices

# ---------------- generate ----------------
Qs = []
def q(tid, concept, n, S, method, wrong):
    assert len(wrong) == 4, tid
    ans = S(n); W_ = []
    for ch, why in wrong:
        g = [dict(e) for e in ans]; ids = {e["id"]: e for e in g}
        for (i, a), v in ch.items(): ids[i][a] = v
        W_.append((g, why))
    Qs.append(dict(tid=tid, diff=DIFF[tid[0]], concept=concept, problem=[S(i) for i in range(n)], answer=ans, wrong=W_, method=method))
M.build(q)
cnt = Counter(x["diff"] for x in Qs); assert cnt == {"easy": 10, "medium": 40, "difficult": 10}, cnt
assert max(Counter(x["tid"] for x in Qs).values()) <= 2
rng = random.Random(seed); order = []
for d in ("easy", "medium", "difficult"):
    g = [x for x in Qs if x["diff"] == d]
    while True:
        rng.shuffle(g)
        if all(g[i]["tid"] != g[i+1]["tid"] for i in range(len(g)-1)): break
    order += g
while True:
    keys = list("ABCDE"*12); rng.shuffle(keys)
    if all(not (keys[i] == keys[i+1] == keys[i+2]) for i in range(58)) and sum(keys[i] == keys[i+1] for i in range(59)) <= 4: break
for i, (x, k) in enumerate(zip(order, keys), 1):
    x.update(no=i, key=k, time=TIMES[x["diff"]]); w = x["wrong"][:]; rng.shuffle(w); x["opts"] = {L2F[k]: x["answer"]}; x["why"] = {}
    for f, (g, why) in zip([f for f in range(1, 6) if f != L2F[k]], w): x["opts"][f] = g; x["why"][f] = why
    x["opts"] = [x["opts"][f] for f in range(1, 6)]
json.dump([{k: v for k, v in x.items() if k not in ("wrong",)} for x in order], open(os.path.join(W, f"{M.SHORT}_set.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- PDF ----------------
pdfname = f"{T['slug'].split('_', 1)[1]}_60_Practice.pdf"; path = os.path.join(folder, pdfname); log = []
doc = Doc(path, f"{T['slug'].replace('_', ' ')} · {LABEL}", f"{M.NAME} practice set"); kc = Counter(keys); tot = sum(x["time"] for x in order); five = sum(len(x["problem"]) == 5 for x in order)
st = [Spacer(1, 10*mm), P(f"Topic {T['no']:02d} · {M.NAME}", "title"), Spacer(1, 2*mm), P(f"60 practice questions modelled on {LABEL}", "subtitle"), Spacer(1, 8*mm),
  table([["Item", "Details"], ["Questions", "60 (Q1–Q60), 5 options each, one correct answer"], ["Difficulty split", "Easy 10 (Q1–10) · Medium 40 (Q11–50) · Difficult 10 (Q51–60)"],
     ["Pattern followed", M.PATTERN], ["Figure formats", f"{60-five} questions with four problem figures (A–D), {five} with five (A–E)"], ["Answer key spread", " · ".join(f"{L}: {kc[L]}" for L in "ABCDE")],
     ["Time", f"Target {round(tot/60)} min ({TIMES['easy']} s easy, {TIMES['medium']} s medium, {TIMES['difficult']} s difficult). Exam average is 45 s per question."]], [38, 142]),
  Spacer(1, 6*mm), band("Method and tips"), Spacer(1, 2*mm),
  table([["Concepts", T["concepts"]], ["Rules", T["formulas"]], ["Shortcuts", T["shortcuts"]], ["Common mistakes", T["mistakes"]],
     ["Option order", "As in the paper, the letter is not the figure number: (A) = 2, (B) = 3, (C) = 1, (D) = 4, (E) = 5. First find the figure, then mark the letter."],
     ["How to use this set", "Do one block in one sitting with a timer. Read the explanation of every wrong and every guessed answer: each wrong figure comes from a named mistake."]], [38, 142], header=False), PageBreak()]
SEC = {"easy": ("Section A · Easy", "One element, one rule."), "medium": ("Section B · Medium", "CET level: usually two elements, or one element with a changing step."), "difficult": ("Section C · Difficult", "Two or three rules together or a hidden trap.")}
optline = "<font color='#555555' size='8.5'>Choices:</font>&nbsp;&nbsp;&nbsp; "+"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ".join(f"<b>({L})</b> {L2F[L]}" for L in "ABCDE"); cur = None
for x in order:
    head = []
    if x["diff"] != cur:
        cur = x["diff"]; nm, ds = SEC[cur]
        if cur != "easy": st.append(PageBreak())
        head = [band(nm, DIFF_COL[cur]), Spacer(1, 1.5*mm), P(f"<b>Directions:</b> The figures marked A, B, C, D (and E) on the left form a series. Select the answer figure (1 to 5) on the right that comes next. {ds} Time guide: {TIMES[cur]} s per question.", "dir"), Spacer(1, 3*mm)]
    st.append(KeepTogether(head+[Table([[P(f"<b>Q{x['no']}.</b>", "q"), [Strip(x["problem"], x["opts"], log=log, qno=x["no"]), Spacer(1, .4*mm), P(optline, "opt")]]], colWidths=[13*mm, 167*mm],
        style=[("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]), Spacer(1, 3*mm)]))
st += [PageBreak(), band("Answer key"), Spacer(1, 3*mm), table([[f"<b>Q{x['no']}</b>  {x['key']}" for x in order[r:r+10]] for r in range(0, 60, 10)], [18]*10, header=False, font_size=9), Spacer(1, 2*mm),
   P("Sections: Q1–10 easy · Q11–50 medium · Q51–60 difficult. The key gives the letter; the explanation also gives the figure number.", "note"), Spacer(1, 6*mm), band("Explanations"), Spacer(1, 2*mm),
   P("Each explanation gives the rule, then the mistake behind every wrong figure.", "note"), Spacer(1, 2*mm)]
F2L = {v: k for k, v in L2F.items()}
for x in order:
    st.append(KeepTogether([P(f"<b>Q{x['no']}</b> · <font color='#0f766e'><b>Answer ({x['key']}) Figure {L2F[x['key']]}</b></font> <font color='#555555' size='8'>· {x['diff']} · {x['concept']}</font>", "body"),
        P(f"<b>Method:</b> {x['method']}", "small"), P("<b>Why not the others:</b><br/>" + "<br/>".join(f"<b>({F2L[f]})</b> Figure {f}: {x['why'][f]}" for L in "ABCDE" for f in [L2F[L]] if f in x["why"]), "small"), Spacer(1, 3*mm)]))
doc.build(st)

# ---------------- independent solver: rule of every attribute from the problem figures alone ----------------
def modulus(e, a): return 8 if a in ("r", "w") else PERIOD.get(e.get("path")) if a == "p" else None
def hypos(seq, m):
    """all simple rules that fit the sequence: list of (name, next value)"""
    n = len(seq); H = []
    if len(set(map(str, seq))) == 1: return [("constant", seq[0])]
    for p in (2, 3, 4):
        if n > p and all(seq[i] == seq[i-p] for i in range(p, n)): H.append((f"period {p}", seq[n-p]))
    if all(isinstance(v, int) for v in seq):
        sub = [seq[i+1]-seq[i] for i in range(n-1)]
        if m: sub = [d % m for d in sub]
        nx = lambda d: (seq[-1]+d) % m if m else seq[-1]+d
        if len(set(sub)) == 1: H.append(("fixed step", nx(sub[0])))
        elif len(sub) >= 3:
            if all(sub[i] == sub[i-2] for i in range(2, len(sub))): H.append(("alternating step", nx(sub[-2])))
            dd = [(sub[i+1]-sub[i]) % m if m else sub[i+1]-sub[i] for i in range(len(sub)-1)]
            if len(set(dd)) == 1: H.append(("growing step", nx(sub[-1]+dd[0])))
    return H
def solve(prob):
    ids = [e["id"] for e in prob[0]]; assert all([e["id"] for e in f] == ids for f in prob)
    nxt = [dict(e) for e in prob[-1]]; sig = set(); union = []; left = []; amb = []
    for j, e0 in enumerate(prob[0]):
        sig.add("k:"+{"cir": "dots", "letter": "letter", "arrow": "arrow", "wheel": "wheel", "dots": "dots"}.get(e0["k"], e0["k"]))
        for a in e0:
            if a in ("id", "path"): continue
            seq = [f[j][a] for f in prob]; H = hypos(seq, modulus(e0, a))
            if not H: left.append((j, a, seq)); continue
            vals = {str(v) for _, v in H}; union.append((j, a, vals))
            if H[0][0] != "constant": sig.add(f"{a}:{H[0][0]}")
            if len(vals) > 1: amb.append((j, a, seq, H)); continue
            nxt[j][a] = H[0][1]
    for j, a, seq, H in amb:   # two simple rules fit: accept only if the value is fixed by the place of the element, for every element
        tab = {}
        for f in prob:
            for e in f: tab.setdefault(e.get("p"), set()).add(e[a])
        if None in tab or any(len(v) != 1 for v in tab.values()): raise ValueError(f"ambiguous {prob[0][j]['id']}.{a} {seq} {H}")
        nxt[j][a] = next(iter(tab[nxt[j]["p"]])); sig.add(a+":fixed by place")
    if left:   # joint rule: exactly one of these parts changes at each step, in order
        n = len(prob); attrs = {a for _, a, _ in left}; assert len(attrs) == 1, left; a = attrs.pop(); grp = [j for j in range(len(ids)) if prob[0][j]["k"] == prob[0][left[0][0]]["k"]]
        ch = [[g for g in grp if prob[i][g][a] != prob[i+1][g][a]] for i in range(n-1)]; assert all(len(c) == 1 for c in ch), ch
        pos = [grp.index(c[0]) for c in ch]; st_ = {(pos[i+1]-pos[i]) % len(grp) for i in range(len(pos)-1)}; assert len(st_) == 1, pos
        g = grp[(pos[-1]+st_.pop()) % len(grp)]; v2 = {f[h][a] for f in prob for h in grp}; assert len(v2) == 2
        for h in grp: nxt[h][a] = prob[-1][h][a]
        nxt[g][a] = (v2-{prob[-1][g][a]}).pop(); sig.add(a+":one part changes in turn")
    return nxt, sig

# ---------------- QA from the final PDF ----------------
def grey(pix): return np.array(Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L").resize((240, 240), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)), float)
def cell(page, r):
    z = r["z"]; y0 = page.rect.height-r["y"]-z; return grey(page.get_pixmap(dpi=300, clip=pymupdf.Rect(r["x"]+1, y0+1, r["x"]+z-1, y0+z-1)))
pdf = pymupdf.open(path); POS = {(r["q"], r["kind"], r["lab"]): r for r in log}; seen = {k: cell(pdf[r["page"]-1], r) for k, r in POS.items()}
dist = lambda a, b: float(np.abs(a-b).mean())
def overlay(preds):   # the solver's figure drawn at the place of each of the five printed answers: an exact match gives a difference of about 0
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=A4)
    for n, f in preds:
        for k in "12345":
            r = POS[(n, "O", k)]
            if f: draw_figure(c, f, r["x"], r["y"], r["z"])
        c.showPage()
    c.save(); return pymupdf.open(stream=b.getvalue(), filetype="pdf")
full = "\n".join(p.get_text() for p in pdf); ktxt = full[full.index("\nAnswer key\n"):full.index("\nExplanations\n")]; KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", ktxt)}
etxt = full[full.index("\nExplanations\n"):]; EX = {int(a): (b, int(f)) for a, b, f in re.findall(r"Q(\d+) · Answer \(([A-E])\) Figure (\d)", etxt)}
fails, mind, sims, far = [], [], [], []
PRED = []
for x in order:
    try: PRED.append(solve(x["problem"]))
    except Exception as e: PRED.append((None, set())); fails.append((x["no"], x["tid"], repr(e)))
OV = overlay([(x["no"], p) for x, (p, _) in zip(order, PRED)])
for x, (p, sig), pg in zip(order, PRED, OV):
    n = x["no"]; O = [seen[(n, "O", str(f))] for f in range(1, 6)]; P_ = [seen[(n, "P", "ABCDE"[j])] for j in range(len(x["problem"]))]
    dm = min(dist(O[i], O[j]) for i in range(5) for j in range(i)); mind.append((round(dm, 2), n, x["tid"]))
    if dm < 1.5: fails.append((n, x["tid"], f"two answer figures look alike ({dm:.2f})"))
    if any(dist(P_[i], P_[i+1]) < 1.5 for i in range(len(P_)-1)): fails.append((n, x["tid"], "two neighbouring problem figures look alike"))
    if p:
        ds = [dist(cell(pg, POS[(n, "O", str(f))]), O[f-1]) for f in range(1, 6)]; hit = [f for f in range(1, 6) if ds[f-1] < .3]; far.append((round(min(ds[f-1] for f in range(1, 6) if f != L2F[KEY[n]]), 2), round(ds[L2F[KEY[n]]-1], 2), n))
        if len(hit) != 1 or hit[0] != L2F[KEY[n]]: fails.append((n, x["tid"], f"solver figure matches {hit}, key {KEY[n]} = {L2F[KEY[n]]}", [round(d, 2) for d in ds]))
    if EX.get(n) != (KEY.get(n), L2F[KEY[n]]): fails.append((n, "key and explanation differ", EX.get(n)))
    s = max((len(sig & v)/len(sig | v), k) for k, v in M.PYQ_SIG.items()); sims.append((round(s[0], 2), n, s[1]))
skel = Counter(x["concept"] for x in order); seq = "".join(KEY[n] for n in sorted(KEY)); run = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", seq))
res = dict(topic=M.NAME, slug=T["slug"], pdf=pdfname, pages=pdf.page_count, n_questions=len(order), n_keys=len(KEY), fails=fails, skeleton_max=max(skel.values()), skeleton_over=[k for k, v in skel.items() if v > 2],
   sim_max=max(sims), sim_over=[s for s in sims if s[0] > .6], key_counts=dict(sorted(Counter(KEY.values()).items())), diff_counts=dict(cnt), max_run=run, min_option_difference=min(mind), solver_worst_match=max(b for _, b, _ in far), solver_nearest_wrong=min(far), four=60-five, five=five)
json.dump(res, open(os.path.join(W, "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
ok = not fails and not res["skeleton_over"] and not res["sim_over"] and len(KEY) == 60 and run <= 2
print(f"{T['slug']}: {'PASS' if ok else 'FAIL'} | pages {pdf.page_count} | fails {len(fails)} | skel max {res['skeleton_max']} | sim {max(sims)} | keys {res['key_counts']} | run {run} | closest options {sorted(mind)[:4]} | solver: worst match {res["solver_worst_match"]}, nearest wrong {min(far)} | 4/5 figs {60-five}/{five}")
for f in fails: print("  FAIL", f)
