"""Build 00_Analysis.pdf and 01_PYQ_Transcription.pdf for one QA paper.
usage: python build_pyq_docs.py <paper_module> <out_folder>"""
import sys, os, json, importlib, re
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from topics_qa import TOPICS, BY_NAME

mod = importlib.import_module(sys.argv[1]); OUT = sys.argv[2]
WORK = os.path.join(OUT, "_work"); os.makedirs(WORK, exist_ok=True)
Q = mod.Q
ver = {r["n"]: r for r in json.load(open(os.path.join(WORK, "pyq_verify.json")))}

def opt_style(q):
    o = " ".join(q["opts"])
    if "only" in o: return "'only' vs combined"
    if "percent of" in o: return "expression options"
    if "<frac>" in o: return "fractions"
    if re.search(r"lakh|thousand", o): return "unit options"
    if ":" in o and "a.m" not in o: return "ratios"
    if q["topic"] == "Number Series": return "series terms"
    if re.search(r"[A-Za-z]{3,}", re.sub(r"Rs\.?|years|kg|sec|minute|min|hr|hour|dozens|a\.m|p\.m", "", o)): return "named choices"
    if re.search(r"Rs|years|kg|sec|min|dozens|a\.m|%|°", o): return "numbers with units"
    return "plain numbers"

def fmt_q(q):
    parts = []
    if q.get("dir"): parts.append(f"<i>{q['dir']}</i>")
    parts.append(q["stem"])
    parts.append("&nbsp;&nbsp;&nbsp; ".join(f"<b>({L})</b> {o}" for L, o in zip("ABCDE", q["opts"])))
    return "<br/>".join(parts)

# ---------------- charts used by the paper ----------------
charts = {}
if hasattr(mod, "BAR"):
    p = os.path.join(WORK, "pyq_bar.png")
    bar_chart(p, mod.BAR["years"], {k: mod.BAR[k] for k in "XYZ"}, "Production of paper (lakh tonnes) by companies X, Y and Z", "Lakh tonnes")
    charts["bar"] = p
if hasattr(mod, "PIE"):
    p = os.path.join(WORK, "pyq_pie.png")
    pie_chart(p, mod.PIE, "Distribution of area under food crops (degrees)")
    charts["pie"] = p

short = os.path.basename(OUT)

# =============== 01_PYQ_Transcription.pdf ===============
doc = Doc(os.path.join(OUT, "01_PYQ_Transcription.pdf"), f"{short} · PYQ transcription", "PYQ transcription")
st = [P(mod.PAPER, "title"), Spacer(1, 3*mm),
      P(f"Source: {mod.SOURCE} · 50 questions · 5 options each · official key from the paper's key page", "subtitle"),
      Spacer(1, 5*mm), band("Notes on the source"), Spacer(1, 2*mm)]
for n in mod.NOTES: st.append(P("• " + n, "small"))
st.append(Spacer(1, 2*mm))
mism = [n for n, r in ver.items() if not r["ok"]]
st.append(P(f"<b>Code re-solve:</b> every question was solved again in code (verify_pyq script). "
            f"Matches with the official key: {50-len(mism)}/50. Mismatches: {', '.join(map(str, mism)) or 'none'}.", "small"))
st.append(Spacer(1, 4*mm)); st.append(band("Question table"))
rows = [["No.", "Question and options", "Key", "Topic / subtopic", "Diff.", "Time", "Trap used", "OK"]]
setshown = set()
for q in Q:
    if q.get("set") in charts and q["set"] not in setshown:
        setshown.add(q["set"])
        doc_rows = rows
    rows.append([str(q["n"]), fmt_q(q), q["key"], f"<b>{q['topic']}</b><br/>{q['sub']}", q["diff"], f"{q['time']} s",
                 q["trap"], "✓" if ver[q["n"]]["ok"] else "✗"])
st.append(table(rows, [7, 68, 8, 27, 14, 10, 39, 7], font_size=7.2))
if charts:
    st.append(PageBreak()); st.append(band("Charts used in the paper (redrawn from the values read)"))
    if "bar" in charts: st += [Spacer(1, 3*mm), P("Q41–45", "h3"), img(charts["bar"], 160)]
    if "pie" in charts: st += [Spacer(1, 3*mm), P("Q46–50", "h3"), img(charts["pie"], 110)]
doc.build(st)

# =============== 00_Analysis.pdf ===============
by_topic = defaultdict(list)
for q in Q: by_topic[q["topic"]].append(q)
names_in_paper = [t["name"] for t in TOPICS if t["name"] in by_topic]
unknown = [k for k in by_topic if k not in BY_NAME]
assert not unknown, unknown

doc = Doc(os.path.join(OUT, "00_Analysis.pdf"), f"{short} · Analysis", "Analysis")
st = [P(mod.PAPER, "title"), Spacer(1, 2*mm), P("Paper analysis · syllabus alignment · preparation strategy", "subtitle"), Spacer(1, 5*mm)]

# a) pattern
dc = Counter(q["diff"] for q in Q); keyc = Counter(q["key"] for q in Q)
tt = sum(q["time"] for q in Q)
st += [band("a) Pattern"), Spacer(1, 2*mm),
       table([["Item", "This paper"],
              ["Section", "Quantitative Aptitude: 50 questions (Q1–Q50)"],
              ["Options", "5 per question (A–E), single correct"],
              ["Marking", "MAH-CET: +1 per correct answer, no negative marking (all questions should be attempted)"],
              ["Exam time", "Full paper 200 questions in 150 min ⇒ 45 s per question on average; QA sets the pace"],
              ["Question layout", "40 stand-alone questions + 2 DI sets of 5 (bar graph Q41–45, pie chart Q46–50)"],
              ["Difficulty (my rating)", f"easy {dc['easy']} · medium {dc['medium']} · hard {dc.get('hard',0)}"],
              ["Estimated solving time", f"{tt//60} min {tt%60} s for all 50 at exam speed (avg {tt/50:.0f} s)"],
              ["Key spread", " · ".join(f"{L}: {keyc[L]}" for L in "ABCDE")],
              ["Special option styles", "'only' vs combined (Q21), expression options (Q8), unit options (Q44), fractions (Q11, Q23, Q47), "
                                         "two-item answers ('X and Z both', Q43; '2007 and 2010', Q45)"],
              ], [40, 140])]
st.append(P("Note: an advert inside the PDF says CET 2027 may move to 150 questions. That is the publisher's claim, not an official notice; "
            "check the official MAH-CET brochure.", "note"))

# b) alignment
st += [Spacer(1, 4*mm), band("b) Alignment: syllabus topic → PYQ questions"), Spacer(1, 2*mm)]
rows = [["Syllabus topic", "Q nos.", "Qs", "Share", "Difficulty", "Option style", "Typical traps", "Avg time"]]
for name in names_in_paper:
    qs = by_topic[name]; d = Counter(q["diff"] for q in qs)
    styles = sorted(set(opt_style(q) for q in qs))
    rows.append([name, ", ".join(str(q["n"]) for q in qs), str(len(qs)), f"{100*len(qs)/50:.0f}%",
                 " ".join(f"{k[0].upper()}{v}" for k, v in sorted(d.items())), ", ".join(styles),
                 "; ".join(q["trap"] for q in qs[:2]) + (" …" if len(qs) > 2 else ""),
                 f"{sum(q['time'] for q in qs)/len(qs):.0f} s"])
st.append(table(rows, [26, 20, 9, 11, 16, 22, 62, 14], font_size=7))
st.append(P("Difficulty: E = easy, M = medium, H = hard. 'Misc.' in the syllabus is split into Number Series, Clock, Calendar, "
            "Probability and Permutation & Combination.", "note"))

# share chart
plt = None
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.6, 3.4), dpi=200)
cnt = [len(by_topic[n]) for n in names_in_paper]
order = sorted(range(len(cnt)), key=lambda i: -cnt[i])
bars = ax.barh([names_in_paper[i] for i in order][::-1], [cnt[i] for i in order][::-1], color="#1f3a5f")
for b in bars: ax.text(b.get_width()+0.1, b.get_y()+b.get_height()/2, f"{int(b.get_width())}", va="center", fontsize=7)
ax.set_xlabel("Questions in this paper"); ax.tick_params(labelsize=7); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); p = os.path.join(WORK, "share.png"); fig.savefig(p); plt.close(fig)
st += [Spacer(1, 3*mm), img(p, 150)]

# c) gaps
gaps = [t for t in TOPICS if t["name"] not in by_topic]
st += [CondPageBreak(60*mm), Spacer(1, 3*mm), band("c) Syllabus gap: topics not asked in this paper"), Spacer(1, 2*mm)]
rows = [["Syllabus topic", "Status", "What to do"]]
for t in gaps:
    rows.append([t["name"], "no pattern in this paper", "Still build a full 60-question set from the syllabus; check the other slots for its pattern."])
st.append(table(rows, [45, 40, 95], font_size=7.8))

# d) strategy
st += [PageBreak(), band("d) Preparation strategy per topic"), Spacer(1, 2*mm)]
for t in TOPICS:
    n = len(by_topic.get(t["name"], []))
    blk = [P(f"{t['no']:02d}. {t['name']}  <font color='#555555' size='8'>({n} Q in this paper{'' if n else ' – no pattern in this paper'})</font>", "h3"),
           table([["Concepts", t["concepts"]], ["Formulas", t["formulas"]], ["Shortcuts", t["shortcuts"]],
                  ["Practice plan", t["plan"]], ["Common mistakes", t["mistakes"]]], [30, 150], header=False, font_size=7.8)]
    st.append(KeepTogether(blk))

# e) priority
st += [PageBreak(), band("e) Priority order by marks per hour of preparation"), Spacer(1, 2*mm),
       P("Marks per prep hour = questions in this paper ÷ estimated hours to reach exam level. "
         "Topics with 0 here still need a set; they are ordered by prep cost.", "note"), Spacer(1, 2*mm)]
pr = sorted(TOPICS, key=lambda t: (-len(by_topic.get(t["name"], []))/t["hours"], t["hours"]))
rows = [["Rank", "Topic", "Q in paper", "Prep hours", "Marks / prep hour", "Avg exam time / Q"]]
for i, t in enumerate(pr, 1):
    qs = by_topic.get(t["name"], [])
    rows.append([str(i), t["name"], str(len(qs)), str(t["hours"]), f"{len(qs)/t['hours']:.2f}",
                 f"{sum(q['time'] for q in qs)/len(qs):.0f} s" if qs else "–"])
st.append(table(rows, [12, 55, 22, 22, 32, 37], font_size=7.8))
doc.build(st)
print("built", OUT)
