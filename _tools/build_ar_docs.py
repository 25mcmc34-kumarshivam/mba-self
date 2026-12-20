"""Build 00_Analysis.pdf and 01_PYQ_Transcription.pdf for an Abstract Reasoning paper: python build_ar_docs.py <pyq_module> <out_folder>"""
import sys, os, json, importlib
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from topics_ar import TOPICS, BY_NAME
mod = importlib.import_module(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); W = os.path.join(OUT, "_work"); Q = mod.Q; N = len(Q)
ver = {r["n"]: r for r in json.load(open(os.path.join(W, "pyq_verify.json"), encoding="utf-8"))}; short = os.path.basename(OUT)
ok = sum(r["ok"] for r in ver.values())
doc = Doc(os.path.join(OUT, "01_PYQ_Transcription.pdf"), f"{short} · PYQ transcription", "PYQ transcription")
st = [P(mod.PAPER, "title"), Spacer(1, 3*mm), P(f"Source: {mod.SOURCE} · {N} questions · 5 options each", "subtitle"), Spacer(1, 4*mm), band("Notes on the source"), Spacer(1, 2*mm)]
st += [P("• " + n, "small") for n in mod.NOTES]
st += [Spacer(1, 2*mm), P(f"<b>Second solution:</b> {ok}/{N} agree with the official key. Mirror, water and two completion questions were checked by flipping the scanned figure in code "
       "and comparing pixels. The other figures were read by eye, entered as data and solved by rule in code; Q11 was traced by eye and Q20 traced by eye and tested on the pixels.", "small"), Spacer(1, 3*mm), band("Questions"), Spacer(1, 2*mm)]
for q in Q:
    head = f"<b>Q{q['n']}</b> · {q['topic']} · {q['sub']} · <font color='{DIFF_COL[q['diff']].hexval().replace('0x','#')}'>{q['diff']}</font> · {q['time']} s"
    st.append(KeepTogether([P(head, "h3"), P(q["stem"], "tiny"), Spacer(1, 1.5*mm), img(os.path.join(W, "pyq", f"q{q['n']:02d}.png"), 118), Spacer(1, 1*mm),
        P("&nbsp;&nbsp;&nbsp;&nbsp; ".join(f"<b>({L})</b> {o}" + (" None of these" if o == "(e)" and q["topic"] != "Odd One Out" else "") for L, o in zip("ABCDE", q["opts"])), "small"),
        table([["Official key", f"<b>{q['key']}</b> = figure {q['opts']['ABCDE'.index(q['key'])]} · second solution {'agrees ✓' if ver[q['n']]['ok'] else 'DIFFERS ✗'}"],
               ["Rule", q["rule"]], ["Trap", q["trap"]]], [24, 156], header=False, font_size=7.6), Spacer(1, 3*mm)]))
doc.build(st)

by = defaultdict(list)
for q in Q: by[q["topic"]].append(q)
assert all(k in BY_NAME for k in by)
dc = Counter(q["diff"] for q in Q); kc = Counter(q["key"] for q in Q); tt = sum(q["time"] for q in Q)
doc = Doc(os.path.join(OUT, "00_Analysis.pdf"), f"{short} · Analysis", "Analysis")
st = [P(mod.PAPER, "title"), Spacer(1, 2*mm), P("Paper analysis · syllabus alignment · preparation strategy", "subtitle"), Spacer(1, 5*mm), band("a) Pattern"), Spacer(1, 2*mm),
  table([["Item", "This paper"], ["Section", f"Abstract Reasoning: {N} questions (Q1–Q{N}), types mixed, each with its own direction"],
   ["Options", "5 per question. Mirror, water, completion and embedded questions have four figures plus (e) 'None of these'; it was never the answer here."],
   ["Option order", "Figure numbers are printed out of order: A = 2/(b), B = 3/(c), C = 1/(a), D = 4/(d), E = 5/(e). The same in all 25 questions."],
   ["Marking", "MAH-CET: +1 per correct answer, no negative marking (attempt all)"],
   ["Exam time", "Full paper 200 questions in 150 min, so 45 s per question on average"],
   ["Difficulty (my rating)", f"easy {dc['easy']} · medium {dc['medium']} · hard {dc['hard']}"],
   ["Estimated solving time", f"{tt//60} min {tt%60} s for all {N} (average {tt/N:.0f} s)"], ["Key spread", " · ".join(f"{L}: {kc[L]}" for L in "ABCDE")],
   ["Figure style", "Small black-and-white line figures: arrows, arcs, triangles, dots, half-shaded shapes, hatching. Wrong figures usually differ from the right one in a single detail."]], [40, 140]),
  Spacer(1, 4*mm), band("b) Alignment: figure type → PYQ questions"), Spacer(1, 2*mm)]
rows = [["Topic", "Q nos.", "Qs", "Share", "Difficulty", "Option style", "Typical traps", "Avg time"]]
names = [t["name"] for t in TOPICS if t["name"] in by]
for n in names:
    qs = by[n]; d = Counter(q["diff"] for q in qs)
    style = "pairs or single figures 1–5" if n == "Figure Analogy" else "five figures 1–5" if n == "Figure Series" else "five figures (a)–(e)" if n == "Odd One Out" else "four figures + None of these"
    rows.append([n, ", ".join(str(q["n"]) for q in qs), str(len(qs)), f"{100*len(qs)/N:.0f}%", " ".join(f"{k[0].upper()}{d[k]}" for k in ("easy", "medium", "hard") if d[k]), style,
                 "; ".join(q["trap"] for q in qs[:2]), f"{sum(q['time'] for q in qs)/len(qs):.0f} s"])
st += [table(rows, [26, 20, 9, 11, 17, 24, 59, 14], font_size=7), P("Difficulty: E = easy, M = medium, H = hard. The syllabus lists 'Abstract Reasoning' as one topic. I split it by figure type so that each type gets its own set.", "note")]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
o = sorted(names, key=lambda n: len(by[n])); fig, ax = plt.subplots(figsize=(6.6, 2.5), dpi=200)
b = ax.barh(o, [len(by[n]) for n in o], color="#1f3a5f")
for r in b: ax.text(r.get_width()+.06, r.get_y()+r.get_height()/2, f"{int(r.get_width())}", va="center", fontsize=7)
ax.set_xlabel("Questions in this paper", fontsize=7); ax.tick_params(labelsize=7); ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True)); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); p = os.path.join(W, "share.png"); fig.savefig(p); plt.close(fig)
st += [Spacer(1, 3*mm), img(p, 140), CondPageBreak(50*mm), Spacer(1, 3*mm), band("c) Syllabus gap: figure topics not asked in this paper"), Spacer(1, 2*mm),
  table([["Syllabus topic", "Status", "What to do"]] + [[t["name"], "no pattern in this paper", "Still gets a 60-question set from the syllabus; check the other slots for its pattern."] for t in TOPICS if t["name"] not in by], [45, 40, 95], font_size=7.8),
  P("These three are in the syllabus Reasoning list and use figures. The non-figure reasoning topics belong to the Logical Reasoning paper.", "note"),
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
