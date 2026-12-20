"""Generate, build and QA a figure topic with a stem figure and (N) four figures + 'None of these', (F) five figures, or (T) five text options.
usage: python run_fig3.py <gen_module> <solver_module> [seed]
gen_module: NAME SHORT PATTERN FORMATS DIRS SEC PYQ_SIG KIND build(q);  q(tid, fmt, concept, stem, ans, wrong, method, sig, text, show, data)
solver_module: solve(x, V) -> set of accepted options (position 1-5) or a text answer; it gets the printed page (V) and never the key. G1, LIM: wording for the report."""
import sys, os, re, json, random, importlib, io
from collections import Counter
import numpy as np, pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from figkit import Row
from topics_ar import BY_NAME
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); PAPER = os.path.join(HERE, "..", "MBA CET 2024 Slot 1 Abstract Reasoning"); LABEL = "MAH MBA CET 2024 Slot 1 AR"
M = importlib.import_module(sys.argv[1]); SV = importlib.import_module(sys.argv[2]); T = BY_NAME[M.NAME]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2024+7*T["no"]
import figkit; figkit.FRAME = getattr(M, "FRAME", True)
folder = os.path.join(PAPER, T["slug"]); W = os.path.join(folder, "_work"); os.makedirs(W, exist_ok=True)
DIFF = {"E": "easy", "M": "medium", "D": "difficult"}; TIMES = getattr(M, "TIMES", {"easy": 25, "medium": 45, "difficult": 70})
PAPERORDER = dict(zip("ABCDE", (2, 3, 1, 4, 5))); PLAIN = dict(zip("ABCDE", range(1, 6)))
def l2f(x): return PLAIN if x["kind"] == "T" else PAPERORDER
def lab(x, i): return {"N": ["(a)", "(b)", "(c)", "(d)", "None of these"], "F": list("12345")}[x["kind"]][i-1] if x["kind"] != "T" else x["opts"][i-1]

Qs = []
def q(tid, fmt, concept, stem, ans, wrong, method, sig=(), text=None, show=None, data=None, kind=None, size=None):
    kind = kind or M.KIND; need = {"N": 4 if ans is None else 3, "F": 4, "T": 4}[kind]; assert len(wrong) == need, (tid, len(wrong))
    Qs.append(dict(tid=tid, fmt=fmt, diff=DIFF[tid[0]], concept=concept, stem=stem, answer=ans, wrong=wrong, method=method, sig=sorted(sig), text=text, show=show, data=data, kind=kind, size=size))
M.build(q)
cnt = Counter(x["diff"] for x in Qs); assert cnt == {"easy": 10, "medium": 40, "difficult": 10}, cnt
nn = sum(x["kind"] == "N" and x["answer"] is None for x in Qs); hasN = any(x["kind"] == "N" for x in Qs); assert not hasN or nn == 12, f"None of these is right in {nn} questions, not 12"
rng = random.Random(seed)
for attempt in range(200000):
    order = []
    for d in ("easy", "medium", "difficult"):
        for fm in M.DIRS:
            g = [x for x in Qs if x["diff"] == d and x["fmt"] == fm]
            for _ in range(500):
                rng.shuffle(g)
                if len(g) <= 4 or all(g[i]["tid"] != g[i+1]["tid"] for i in range(len(g)-1)): break
            order += g
    free = [x for x in order if not (x["kind"] == "N" and x["answer"] is None)]; pool = list("ABCD"*12 if hasN else "ABCDE"*12); rng.shuffle(pool); it = iter(pool)
    keys = ["E" if x["kind"] == "N" and x["answer"] is None else next(it) for x in order]
    if all(not (keys[i] == keys[i+1] == keys[i+2]) for i in range(58)) and sum(keys[i] == keys[i+1] for i in range(59)) <= 6: break
else: raise SystemExit("no key order found")
for i, (x, k) in enumerate(zip(order, keys), 1):
    kf = l2f(x)[k]; x.update(no=i, key=k, time=TIMES[x["diff"]]); w = x["wrong"][:]; rng.shuffle(w); o = {kf: x["answer"]}; x["why"] = {}; n = 5 if x["kind"] != "N" else 4
    for f, (g, why) in zip([f for f in range(1, n+1) if f != kf], w): o[f] = g; x["why"][f] = why
    x["opts"] = [o[f] for f in range(1, n+1)]
    if x["kind"] == "N" and kf != 5: x["why"][5] = f"figure {lab(x, kf)} is correct"
json.dump([{k: v for k, v in x.items() if k not in ("wrong", "answer")} for x in order], open(os.path.join(W, f"{M.SHORT}_set.json"), "w", encoding="utf-8"), ensure_ascii=False, default=lambda o: sorted(o) if isinstance(o, (set, frozenset)) else str(o))

# ---------------- PDF ----------------
pdfname = f"{T['slug'].split('_', 1)[1]}_60_Practice.pdf"; path = os.path.join(folder, pdfname); log = []
doc = Doc(path, f"{T['slug'].replace('_', ' ')} · {LABEL}", f"{M.NAME} practice set"); kc = Counter(keys); tot = sum(x["time"] for x in order)
ORD = {"N": "As in the paper, the letter is not the figure letter: (A) = (b), (B) = (c), (C) = (a), (D) = (d), (E) = None of these. First find the figure, then mark the letter.",
       "F": "As in the paper, the letter is not the figure number: (A) = 2, (B) = 3, (C) = 1, (D) = 4, (E) = 5. First find the figure, then mark the letter.", "T": None}[M.KIND]
st = [Spacer(1, 10*mm), P(f"Topic {T['no']:02d} · {M.NAME}", "title"), Spacer(1, 2*mm), P(f"60 practice questions {'modelled on' if not getattr(M, 'NOPYQ', 0) else 'for'} {LABEL}", "subtitle"), Spacer(1, 8*mm),
  table([["Item", "Details"], ["Questions", "60 (Q1–Q60), 5 options each, one correct answer"], ["Difficulty split", "Easy 10 (Q1–10) · Medium 40 (Q11–50) · Difficult 10 (Q51–60)"],
     ["Pattern followed", M.PATTERN], ["Question formats", M.FORMATS], ["Answer key spread", " · ".join(f"{L}: {kc[L]}" for L in "ABCDE")],
     ["Time", f"Target {round(tot/60)} min ({TIMES['easy']} s easy, {TIMES['medium']} s medium, {TIMES['difficult']} s difficult). Exam average is 45 s per question."]], [38, 142]),
  Spacer(1, 6*mm), band("Method and tips"), Spacer(1, 2*mm),
  table([["Concepts", T["concepts"]], ["Rules", T["formulas"]], ["Shortcuts", T["shortcuts"]], ["Common mistakes", T["mistakes"]]]+([["Option order", ORD]] if ORD else [])+
     [["How to use this set", "Do one block in one sitting with a timer. Read the explanation of every wrong and every guessed answer: each wrong option comes from a named mistake."]], [38, 142], header=False), PageBreak()]
SEC = {"easy": "Section A · Easy", "medium": "Section B · Medium", "difficult": "Section C · Difficult"}; cur = None; S0, O0 = getattr(M, "SIZES", (20, 20))
def optline(x): sp = "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "; F = l2f(x); return ("<font color='#555555' size='8.5'>Choices:</font>&nbsp;&nbsp;&nbsp; " if x["kind"] != "T" else "")+sp.join(f"<b>({L})</b> {lab(x, F[L])}" for L in "ABCDE")
for x in order:
    head = []
    if x["diff"] != cur:
        if cur: st.append(PageBreak())
        cur = x["diff"]; fm = None; head = [band(SEC[cur], DIFF_COL[cur]), Spacer(1, 1.5*mm), P(f"{M.SEC[cur]} Time guide: {TIMES[cur]} s per question.", "dir"), Spacer(1, 1.5*mm)]
    if x["fmt"] != fm:
        fm = x["fmt"]; g = [y["no"] for y in order if y["diff"] == cur and y["fmt"] == fm]; head += [P(f"<b>Directions (Q{g[0]}{'–Q'+str(g[-1]) if len(g) > 1 else ''}):</b> {M.DIRS[fm]}", "dir"), Spacer(1, 2.5*mm)]
    s0, o0 = x["size"] or (S0, O0); body = [P(x["text"], "q"), Spacer(1, 1*mm)] if x["text"] else []
    if x["stem"] or x["kind"] != "T": body += [Row(x["stem"], x["opts"] if x["kind"] != "T" else [], s0*mm, o0*mm, log=log, qno=x["no"], labs=["(a)", "(b)", "(c)", "(d)"] if x["kind"] == "N" else list("12345"), ogap=getattr(M, "OGAP", 0)*mm), Spacer(1, .4*mm)]
    st.append(KeepTogether(head+[Table([[P(f"<b>Q{x['no']}.</b>", "q"), body+[P(optline(x), "opt")]]], colWidths=[12*mm, 168*mm],
        style=[("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]), Spacer(1, 1.6*mm)]))
st += [PageBreak(), band("Answer key"), Spacer(1, 3*mm), table([[f"<b>Q{x['no']}</b>  {x['key']}" for x in order[r:r+10]] for r in range(0, 60, 10)], [18]*10, header=False, font_size=9), Spacer(1, 2*mm),
   P("Sections: Q1–10 easy · Q11–50 medium · Q51–60 difficult."+(" The key gives the letter; the explanation also gives the figure." if M.KIND != "T" else ""), "note"), Spacer(1, 6*mm), band("Explanations"), Spacer(1, 2*mm),
   P("Each explanation gives the method, then the mistake behind every wrong option.", "note"), Spacer(1, 2*mm)]
def named(x, i): return lab(x, i) if x["kind"] == "T" or (x["kind"] == "N" and i == 5) else f"Figure {lab(x, i)}"
for x in order:
    F = l2f(x); b = [P(f"<b>Q{x['no']}</b> · <font color='#0f766e'><b>Answer ({x['key']}) {named(x, F[x['key']])}</b></font> <font color='#555555' size='8'>· {x['diff']} · {x['concept']}</font>", "body"), P(f"<b>Method:</b> {x['method']}", "small")]
    if x["show"]: b += [Spacer(1, 1*mm), Row(x["show"], [], getattr(M, "SHOWZ", 17)*mm, 0)]
    st.append(KeepTogether(b+[P("<b>Why not the others:</b><br/>" + "<br/>".join(f"<b>({L})</b> {named(x, F[L])}: {x['why'][F[L]]}" for L in "ABCDE" if F[L] in x["why"]), "small"), Spacer(1, 3*mm)]))
doc.build(st)

# ---------------- QA from the final PDF ----------------
pdf = pymupdf.open(path); POS = {(r["q"], r["kind"], r["lab"]): r for r in log}
def grey(pix, blur=1.6): return np.array(Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L").resize((240, 240), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)), float)
class View:
    """What is printed for one question: pictures (240 x 240) and vector lines (0-100 box, y up) of each cell, and the text of the options."""
    def __init__(s, n): s.n = n
    def rect(s, kind, j): r = POS[(s.n, kind, str(j))]; page = pdf[r["page"]-1]; return page, r, pymupdf.Rect(r["x"], page.rect.height-r["y"]-r["z"], r["x"]+r["z"], page.rect.height-r["y"])
    def has(s, kind, j): return (s.n, kind, str(j)) in POS
    def img(s, kind, j, sub=(0, 0, 100, 100), inset=1, blur=1.6):   # sub = part of the cell in per cent (x0, y0 from the top)
        page, r, R = s.rect(kind, j); z = r["z"]/100; q = pymupdf.Rect(R.x0+sub[0]*z+inset, R.y0+sub[1]*z+inset, R.x0+sub[2]*z-inset, R.y0+sub[3]*z-inset); k = 14
        m = page.get_pixmap(matrix=pymupdf.Matrix(k, k), clip=q+(-1, -1, 1, 1)); I = Image.frombytes("RGB", (m.width, m.height), m.samples).convert("L").filter(ImageFilter.GaussianBlur(1.6*k*q.width/240))   # exact box, no rounding to whole pixels
        return np.array(I.transform((240, 240), Image.EXTENT, (q.x0*k-m.x, q.y0*k-m.y, q.x1*k-m.x, q.y1*k-m.y), Image.BICUBIC), float)
    def lines(s, kind, j):
        page, r, R = s.rect(kind, j); out = []; z = r["z"]/100; big = R+(-.6, -.6, .6, .6)
        if not hasattr(View, "cache"): View.cache = {}
        if page.number not in View.cache: View.cache[page.number] = page.get_drawings()
        f = lambda p: ((p.x-R.x0)/z, (R.y1-p.y)/z)
        for d in View.cache[page.number]:
            if not big.contains(d["rect"]): continue
            for it in d["items"]:
                if it[0] == "l": out.append((f(it[1]), f(it[2]), d.get("width")))
                elif it[0] == "re": a = it[1]; c = [f(p) for p in (a.tl, a.tr, a.br, a.bl)]; out += [(c[i], c[(i+1) % 4], d.get("width")) for i in range(4)]
        return out
    def shapes(s, kind, j, sub=(0, 0, 100, 100)):   # every drawn shape in (part of) a cell: points on a 0-100 box (y up) and fill 0 white, 1 black, None line
        page, r, R = s.rect(kind, j); z = r["z"]/100; q = pymupdf.Rect(R.x0+sub[0]*z, R.y0+sub[1]*z, R.x0+sub[2]*z, R.y0+sub[3]*z); out = []; s.lines(kind, j)
        for d in View.cache[page.number]:
            if not (q+(-.4, -.4, .4, .4)).contains(d["rect"]) or d["rect"].width > .99*q.width and d["rect"].height > .99*q.height and len(d["items"]) == 1 and d["items"][0][0] == "re": continue
            P = [(100*(p.x-q.x0)/q.width, 100*(q.y1-p.y)/q.height) for it in d["items"] for p in (it[1:] if it[0] != "re" else (it[1].tl, it[1].tr, it[1].br, it[1].bl)) if isinstance(p, pymupdf.Point)]
            if max(p[0] for p in P) > 99.5 and min(p[0] for p in P) > 99.2 or max(p[0] for p in P) < .8 or min(p[1] for p in P) > 99.2 or max(p[1] for p in P) < .8: continue   # middle lines
            f = d.get("fill"); out.append((P, None if f is None else 1 if f[0] < .1 else 0 if f[0] > .9 else 3))
        return out
dist = lambda a, b: float(np.abs(a-b).mean())
full = "\n".join(p.get_text() for p in pdf); ktxt = full[full.index("\nAnswer key\n"):full.index("\nExplanations\n")]; KEY = {int(a): b for a, b in re.findall(r"Q(\d+)\s+([A-E])", ktxt)}
etxt = full[full.index("\nExplanations\n"):]; EX = {int(a): b for a, b in re.findall(r"Q(\d+) · Answer \(([A-E])\)", etxt)}
qtxt = re.sub(r"Topic\d+ [^\n]*\nPage \d+|Page \d+", "", full[:full.index("\nAnswer key\n")]); part = re.split(r"\nQ(\d+)\.", qtxt); BLOCK = {int(a): b for a, b in zip(part[1::2], part[2::2])}
def printed(n): t = re.sub(r"\s+", " ", BLOCK[n]); t = t[t.rindex("(A)"):]; return {a: b.strip() for a, b in re.findall(r"\(([A-E])\) (.*?)(?= \([A-E]\) |$| Section [BC] ·| Directions)", t)}
fails, mind, sims, margins = [], [], [], []
for x in order:
    n = x["no"]; F = l2f(x); kf = F[KEY[n]]; clean = {k: v for k, v in x.items() if k not in ("answer", "wrong", "key", "why", "method", "show", "sig")}; r = SV.solve(clean, View(n)); m = None
    if isinstance(r, tuple): r, m = r
    if x["kind"] == "T":
        op = printed(n)
        if len(op) != 5 or len(set(op.values())) != 5: fails.append((n, x["tid"], "printed options", op))
        hit = [L for L, v in op.items() if v == str(r)]
        if hit != [KEY[n]]: fails.append((n, x["tid"], f"solver finds {r}, key {KEY[n]} = {op.get(KEY[n])}"))
    else:
        acc = sorted(r) or ([5] if x["kind"] == "N" else [])
        if acc != [kf]: fails.append((n, x["tid"], f"solver accepts {acc}, key {KEY[n]} = {kf}", m))
        O = [View(n).img("O", k) for k in range(1, len(x["opts"])+1)]; dm = min(dist(O[i], O[j]) for i in range(len(O)) for j in range(i)); mind.append((round(dm, 2), n, x["tid"]))
        if dm < 1.2: fails.append((n, x["tid"], f"two options look alike ({dm:.2f})"))
    if m is not None: margins.append((m, n))
    if EX.get(n) != KEY[n]: fails.append((n, "key and explanation differ", EX.get(n)))
    if M.PYQ_SIG: s = max((len(set(x["sig"]) & v)/len(set(x["sig"]) | v), k) for k, v in M.PYQ_SIG.items()); sims.append((round(s[0], 2), n, s[1]))
skel = Counter(x["concept"] for x in order); seq = "".join(KEY[n] for n in sorted(KEY)); run = max(len(m.group(0)) for m in re.finditer(r"(.)\1*", seq))
res = dict(topic=M.NAME, slug=T["slug"], pdf=pdfname, pages=pdf.page_count, n_questions=len(order), n_keys=len(KEY), fails=fails, skeleton_max=max(skel.values()), skeleton_over=[k for k, v in skel.items() if v > 2],
   sim_max=max(sims) if sims else None, sim_over=[s for s in sims if s[0] > .6], key_counts=dict(sorted(Counter(KEY.values()).items())), diff_counts=dict(cnt), max_run=run, min_option_difference=min(mind) if mind else None,
   margins=margins, g1=SV.G1, lim=SV.LIM, formats=dict(Counter(x["fmt"] for x in order)))
json.dump(res, open(os.path.join(W, "qa.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
ok = not fails and not res["skeleton_over"] and not res["sim_over"] and len(KEY) == 60 and run <= 2 and len(set(res["key_counts"].values())) == 1
print(f"{T['slug']}: {'PASS' if ok else 'FAIL'} | pages {pdf.page_count} | fails {len(fails)} | skel max {res['skeleton_max']} | sim {sorted(sims)[-5:]} | keys {res['key_counts']} | run {run} | closest options {sorted(mind)[:5]} | {res['formats']}")
if margins: print("  margins (match, nearest other):", sorted(margins, key=str)[:3], sorted(margins, key=str)[-3:])
for f in fails: print("  FAIL", f)
