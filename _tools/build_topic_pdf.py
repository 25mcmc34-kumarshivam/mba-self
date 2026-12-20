"""Build the A4 practice-set PDF for one topic from its JSON set.
usage: python build_topic_pdf.py <topic_folder> <set_json_name> <topic_name> <paper_label> <pdf_name>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdfkit import *
from reportlab.platypus import CondPageBreak
import importlib
BY_NAME = importlib.import_module(os.environ.get('TOPICS', 'topics_qa')).BY_NAME
from collections import Counter

folder, jname, topic, paper, pdfname = sys.argv[1:6]
Q = json.load(open(os.path.join(folder, "_work", jname), encoding="utf-8"))
_mp = os.path.join(folder, "_work", jname.replace(".json", "_meta.json"))
META = json.load(open(_mp, encoding="utf-8")) if os.path.exists(_mp) else {}
SETS = META.get("sets", {})
TIMES = META.get("times", {"easy": 30, "medium": 50, "difficult": 80})
T = BY_NAME[topic]
tag = f"{T['slug'].replace('_', ' ')}"
doc = Doc(os.path.join(folder, pdfname), f"{tag} · {paper}", f"{topic} practice set")

dc = Counter(q["diff"] for q in Q); kc = Counter(q["key"] for q in Q)
tot = sum(q["time"] for q in Q)
fmts = Counter(q["fmt"] for q in Q)
st = [Spacer(1, 10*mm), P(f"Topic {T['no']:02d} · {topic}", "title"), Spacer(1, 2*mm),
      P(f"60 practice questions modelled on {paper}", "subtitle"), Spacer(1, 8*mm),
      table([["Item", "Details"],
             ["Questions", f"{len(Q)} (Q1–Q{len(Q)}), 5 options each, one correct answer"],
             ["Difficulty split", f"Easy {dc['easy']} (Q1–{dc['easy']}) · Medium {dc['medium']} (Q{dc['easy']+1}–{dc['easy']+dc['medium']}) · "
                                  f"Difficult {dc['difficult']} (Q{dc['easy']+dc['medium']+1}–{len(Q)})"],
             ["Pattern followed", META.get("pattern", "MAH-CET QA format: single-correct MCQ with options A–E, no negative marking. Medium questions follow the paper's "
                                  "concept mix (LCM/HCF, divisibility, remainders, unit digits) and its option styles: plain numbers, "
                                  "'which of the following numbers', 'only' versus combined options, percentages and fractions.")],
             ["Option formats used", ", ".join(f"{k} ({v})" for k, v in fmts.most_common())],
             ["Answer key spread", " · ".join(f"{L}: {kc[L]}" for L in "ABCDE")],
             ["Time", f"Target {tot//60} min ({TIMES['easy']} s easy, {TIMES['medium']} s medium, {TIMES['difficult']} s difficult). Exam average is 45 s per question."],
             ], [38, 142]),
      Spacer(1, 6*mm), band("Method and tips"), Spacer(1, 2*mm),
      table([["Concepts", T["concepts"]], ["Key formulas", T["formulas"]], ["Shortcuts", T["shortcuts"]],
             ["Common mistakes", T["mistakes"]],
             ["How to use this set", "Do one difficulty block in one sitting with a timer. Mark doubtful questions, check the key, then read the "
                                     "explanation of every wrong AND every guessed answer: each wrong option names the mistake that produces it."]],
            [38, 142], header=False),
      PageBreak()]

SEC = {"easy": ("Section A · Easy", META.get("easy_text", "One formula, one step."), TIMES["easy"]), "medium": ("Section B · Medium", "CET level: same concepts and formats as the paper.", TIMES["medium"]),
       "difficult": ("Section C · Difficult", "Two concepts or a hidden trap; harder than the paper.", TIMES["difficult"])}

def set_block(sid):
    d = SETS[sid]; out = [P(f"<b>Directions (Q{d['first']}–Q{d['last']}):</b> {d['directions']}", "body"), Spacer(1, 2*mm)]
    if d.get("title"): out.append(P(f"<b>{d['title']}</b>", "small"))
    if d.get("chart"): out += [Spacer(1, 1*mm), img(os.path.join(folder, "_work", d["chart"]), d.get("width", 150))]
    if d.get("table"): out += [Spacer(1, 1*mm), table(d["table"], d["table_widths"], font_size=8.5)]
    if d.get("note"): out += [Spacer(1, 1*mm), P(d["note"], "small")]
    out.append(Spacer(1, 3*mm))
    return out
cur_set = None

def opts_block(q):
    o = q["options"]
    short = all(len(v.replace("<frac>", "").replace("</frac>", "")) <= 11 and pdfmetrics.stringWidth(re.sub(r"<[^>]+>|[{}^]", "", v), ST["opt"].fontName, ST["opt"].fontSize) < 21.5*mm for v in o.values())
    if short:
        row = [Paragraph(mk(f"<b>({L})</b>&nbsp;&nbsp;{o[L]}"), ST["opt"]) for L in "ABCDE"]
        t = Table([row], colWidths=[33.4*mm]*5)
    else:
        t = Table([[Paragraph(mk(f"<b>({L})</b>&nbsp;&nbsp;{o[L]}"), ST["opt"])] for L in "ABCDE"], colWidths=[167*mm])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return t

cur = None
for q in Q:
    new_sec = q["diff"] != cur
    if new_sec:
        cur = q["diff"]; name, desc, sec = SEC[cur]
        if cur != "easy": st.append(CondPageBreak(90*mm) if not SETS else PageBreak())
        st += [band(name, DIFF_COL[cur]), Spacer(1, 1.5*mm),
               P(f"<b>Directions:</b> Solve the following questions and mark the best possible option. {desc} Time guide: {sec} s per question.", "dir"),
               *([P(META["note"], "dir")] if META.get("note") else []),
               Spacer(1, 3*mm)]
    head = []
    if q.get("set") and q["set"] != cur_set:
        if cur_set is not None and not new_sec: st.append(PageBreak())
        cur_set = q["set"]; head = set_block(cur_set)
    pic = [Table([["", img(os.path.join(folder, "_work", q["img"]), q.get("width", 60))]], colWidths=[13*mm, 167*mm], style=[("LEFTPADDING", (0, 0), (-1, -1), 0)])] if q.get("img") else []
    if pic: pic[0]._argW[1] = 167*mm; pic[0].hAlign = "LEFT"
    blk = head + [Table([[Paragraph(f"<b>Q{q['no']}.</b>", ST["q"]), P(q["stem"], "q")]], colWidths=[13*mm, 167*mm],
                 style=[("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]),
           *pic, Table([["", opts_block(q)]], colWidths=[13*mm, 167*mm], style=[("LEFTPADDING", (0, 0), (-1, -1), 0)]),
           Spacer(1, 4.5*mm)]
    st.append(KeepTogether(blk))

# answer key
st += [PageBreak(), band("Answer key"), Spacer(1, 3*mm)]
rows = []
for r in range(0, len(Q), 10):
    rows.append([f"<b>Q{q['no']}</b>  {q['key']}" for q in Q[r:r+10]])
st.append(table(rows, [18]*10, header=False, zebra=True, font_size=9))
st.append(Spacer(1, 2*mm))
st.append(P("Sections: Q1–10 easy · Q11–50 medium · Q51–60 difficult.", "note"))

# explanations
st += [Spacer(1, 6*mm), band("Explanations"), Spacer(1, 2*mm),
       P("Each explanation gives the correct method, then the mistake behind every wrong option.", "note"), Spacer(1, 2*mm)]
for q in Q:
    wrong = "<br/>".join(f"<b>({L})</b> {q['options'][L].rstrip('.')}: {q['why'][L]}" for L in "ABCDE" if L != q["key"])
    if q.get("ximg"): pass
    blk = [P(f"<b>Q{q['no']}</b> · <font color='#0f766e'><b>Answer ({q['key']}) {q['options'][q['key']]}</b></font> "
             f"<font color='#555555' size='8'>· {q['diff']} · {q['concept']}</font>", "body"),
           P(f"<b>Method:</b> {q['method']}", "small"),
           P(f"<b>Why not the others:</b><br/>{wrong}", "small"), Spacer(1, 3*mm)]
    st.append(KeepTogether(blk))
doc.build(st)
print("built", pdfname)
