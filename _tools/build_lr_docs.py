"""Build 00_Analysis.pdf and 01_PYQ_Transcription.pdf for a Logical Reasoning paper: python build_lr_docs.py <pyq_module> <out_folder>"""
import sys, os, json, importlib
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from topics_lr import TOPICS, BY_NAME
mod = importlib.import_module(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); W = os.path.join(OUT, "_work"); Q = mod.Q; N = len(Q)
ver = {r["n"]: r for r in json.load(open(os.path.join(W, "pyq_verify.json"), encoding="utf-8"))}; short = os.path.basename(OUT)
ok = sum(r["ok"] for r in ver.values())
CROP = {"venn": (16, .15, .55, .79, .65), "q13": (12, .155, .165, .725, .27), "q37": (27, .15, .148, .58, .457), "q38": (28, .155, .172, .725, .265),
        "q50": (35, .155, .19, .585, .43), "q54": (38, .16, .176, .72, .287), "q73": (46, .215, .23, .76, .412)}
WID = dict(venn=95, q13=82, q37=52, q38=82, q50=48, q54=80, q73=72)
import pymupdf
src = pymupdf.open(os.path.join(OUT, "..", short + ".pdf")); os.makedirs(os.path.join(W, "pyq"), exist_ok=True)
def fig(k):
    pg, x0, y0, x1, y1 = CROP[k]; r = src[pg-1].rect; p = os.path.join(W, "pyq", k + ".png")
    src[pg-1].get_pixmap(dpi=200, clip=pymupdf.Rect(r.width*x0, r.height*y0, r.width*x1, r.height*y1)).save(p); return img(p, WID[k])
nf = sum(r["method"] == "facts" for r in ver.values())
doc = Doc(os.path.join(OUT, "01_PYQ_Transcription.pdf"), f"{short} · PYQ transcription", "PYQ transcription")
st = [P(mod.PAPER, "title"), Spacer(1, 3*mm), P(f"Source: {mod.SOURCE} · {N} questions · 5 options each", "subtitle"), Spacer(1, 4*mm), band("Notes on the source"), Spacer(1, 2*mm)]
st += [P("• " + n, "small") for n in mod.NOTES]
st += [Spacer(1, 2*mm), P(f"<b>Second solution:</b> {ok}/{N} agree with the official key. {N-nf} were solved by rule, search or full enumeration in code. The other {nf} (Q" + ", ".join(str(n) for n, r in ver.items() if r["method"] == "facts")
       + ") depend on word meaning, which I entered by hand. Figures are cut from the scanned paper.", "small"), Spacer(1, 3*mm), band("Questions"), Spacer(1, 2*mm)]
for q in Q:
    parts = []
    if q["intro"]: parts += [P(q["intro"], "small"), Spacer(1, 1.5*mm)]
    if q["fig"] == "q73": parts += [fig("q73"), Spacer(1, 1*mm)]
    parts.append(P(f"<b>Q{q['n']}</b> · {q['topic']} · {q['sub']} · <font color='{DIFF_COL[q['diff']].hexval().replace('0x','#')}'>{q['diff']}</font> · {q['time']} s", "h3"))
    if q["dir"]: parts.append(P(q["dir"], "tiny"))
    parts.append(P(q["stem"], "small"))
    if q["fig"] and q["fig"] != "q73": parts += [Spacer(1, 1*mm), fig(q["fig"])]
    parts += [Spacer(1, 1*mm), P("&nbsp;&nbsp;&nbsp; ".join(f"<b>({L})</b> {o}" for L, o in zip("ABCDE", q["opts"])), "small"), Spacer(1, 1*mm),
        table([["Key", f"<b>{q['key']}</b> = {q['opts']['ABCDE'.index(q['key'])]} · second solution {'agrees ✓' if ver[q['n']]['ok'] else 'DIFFERS ✗'}"], ["Solution", q["rule"]], ["Trap", q["trap"]]], [18, 162], header=False, font_size=7.6), Spacer(1, 3*mm)]
    st.append(KeepTogether(parts))
doc.build(st)

by = defaultdict(list)
for q in Q: by[q["topic"]].append(q)
assert all(k in BY_NAME for k in by)
dc = Counter(q["diff"] for q in Q); kc = Counter(q["key"] for q in Q); tt = sum(q["time"] for q in Q)
doc = Doc(os.path.join(OUT, "00_Analysis.pdf"), f"{short} · Analysis", "Analysis")
st = [P(mod.PAPER, "title"), Spacer(1, 2*mm), P("Paper analysis · syllabus alignment · preparation strategy", "subtitle"), Spacer(1, 5*mm), band("a) Pattern"), Spacer(1, 2*mm),
  table([["Item", "This paper"], ["Section", f"Logical Reasoning: {N} questions (Q1–Q{N}). Q1–Q57 are single questions with types mixed; Q58–Q75 are four sets (5 + 5 + 5 + 3)."],
   ["Options", "5 per question, one correct. No 'None of these'."],
   ["Option order", "Coded answers are printed out of order. Syllogisms: A = 2, B = 3, C = 1, D = 4, E = 5. Venn diagrams: A = (b), B = (c), C = (a), D = (d), E = (e)."],
   ["Marking", "MAH-CET: +1 per correct answer, no negative marking (attempt all)"], ["Exam time", "Full paper 200 questions in 150 min, so 45 s per question on average"],
   ["Difficulty (my rating)", f"easy {dc['easy']} · medium {dc['medium']} · hard {dc['hard']}"], ["Estimated solving time", f"{tt//60} min {tt%60} s for all {N} (average {tt/N:.0f} s)"],
   ["Key spread", " · ".join(f"{L}: {kc[L]}" for L in "ABCDE")], ["Style", "Short one-step questions with many types. The hard ones are the number figures (Q13, 37, 50, 54), one letter series (Q44) and one odd number (Q48)."]], [40, 140]),
  Spacer(1, 4*mm), band("b) Alignment: syllabus topic → PYQ questions"), Spacer(1, 2*mm)]
OS = {"Order & Ranking": "numbers", "Direction & Distance": "distance + direction", "Coding-Decoding": "codes or words", "Syllogism": "codes 1–5, out of order", "Blood Relation": "relations", "Seating Arrangement": "letters, groups of 2–3",
      "Puzzles": "letters, orders, numbers", "Dictionary & Word Formation": "the five words", "Letter Series": "groups of 4–5 letters", "Alpha Series": "three-letter terms", "Number Series": "numbers", "Analogy": "words, numbers, letters",
      "Odd One Out": "the five items, reordered", "Character Puzzle": "numbers", "Logical Venn-Diagram": "diagram codes; percentages", "Clock & Calendar": "days"}
rows = [["Topic", "Q nos.", "Qs", "Share", "Difficulty", "Option style", "Typical traps", "Avg time"]]
names = [t["name"] for t in TOPICS if t["name"] in by]
for n in names:
    qs = by[n]; d = Counter(q["diff"] for q in qs)
    style = OS[n]
    rows.append([n, ", ".join(str(q["n"]) for q in qs), str(len(qs)), f"{100*len(qs)/N:.0f}%", " ".join(f"{k[0].upper()}{d[k]}" for k in ("easy", "medium", "hard") if d[k]), style,
                 "; ".join(q["trap"] for q in sorted(qs, key=lambda q: -q["time"])[:2]), f"{sum(q['time'] for q in qs)/len(qs):.0f} s"])
st += [table(rows, [30, 27, 8, 11, 16, 24, 50, 14], font_size=7), P("Difficulty: E = easy, M = medium, H = hard. Q63–67 (family set) is counted under Blood Relation and Q34, Q51 (number puzzles) under Puzzles.", "note")]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
o = sorted(names, key=lambda n: len(by[n])); fig, ax = plt.subplots(figsize=(6.6, 3.9), dpi=200)
b = ax.barh(o, [len(by[n]) for n in o], color="#1f3a5f")
for r in b: ax.text(r.get_width()+.06, r.get_y()+r.get_height()/2, f"{int(r.get_width())}", va="center", fontsize=7)
ax.set_xlabel("Questions in this paper", fontsize=7); ax.tick_params(labelsize=7); ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True)); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); p = os.path.join(W, "share.png"); fig.savefig(p); plt.close(fig)
st += [Spacer(1, 3*mm), img(p, 140), CondPageBreak(50*mm), Spacer(1, 3*mm), band("c) Syllabus gap: syllabus topics not asked in this paper"), Spacer(1, 2*mm),
  table([["Syllabus topic", "Status", "What to do"]] + [[t["name"], "no pattern in this paper", "Still gets a 60-question set from the syllabus; check the other slots for its pattern."] for t in TOPICS if t["name"] not in by], [45, 40, 95], font_size=7.8),
  P("Figure Matrix, Figure Counting, Dice and Cube and Abstract Reasoning are also in the syllabus Reasoning list. They use figures and already have their sets under the Abstract Reasoning paper. "
    "Number Series, Data Sufficiency, Clock and Calendar also have a quantitative set under the QA paper; the sets here follow the reasoning style.", "note"),
  PageBreak(), band("d) Preparation strategy per topic"), Spacer(1, 2*mm)]
for t in TOPICS:
    n = len(by.get(t["name"], []))
    st.append(KeepTogether([P(f"{t['no']:02d}. {t['name']}  <font color='#555555' size='8'>({n} Q in this paper{'' if n else ' – no pattern in this paper'})</font>", "h3"),
      table([["Concepts", t["concepts"]], ["Rules / formulas", t["formulas"]], ["Shortcuts", t["shortcuts"]], ["Practice plan", t["plan"]], ["Common mistakes", t["mistakes"]]], [30, 150], header=False, font_size=7.8)]))
pr = sorted(TOPICS, key=lambda t: (-len(by.get(t["name"], []))/t["hours"], t["hours"]))
st += [CondPageBreak(90*mm), Spacer(1, 3*mm), band("e) Priority order by marks per hour of preparation"), Spacer(1, 2*mm), P("Marks per prep hour = questions in this paper ÷ my estimate of the hours needed to reach exam level.", "note"), Spacer(1, 2*mm),
  table([["Rank", "Topic", "Q in paper", "Prep hours", "Marks / prep hour", "Avg exam time / Q"]] + [[str(i), t["name"], str(len(by.get(t["name"], []))), str(t["hours"]), f"{len(by.get(t['name'], []))/t['hours']:.2f}",
     f"{sum(q['time'] for q in by[t['name']])/len(by[t['name']]):.0f} s" if t["name"] in by else "–"] for i, t in enumerate(pr, 1)], [12, 55, 22, 22, 32, 37], font_size=7.8)]
doc.build(st)
for t in pr: print(t["name"], len(by.get(t["name"], [])), round(len(by.get(t["name"], []))/t["hours"], 2))
print(dc, kc, tt)
