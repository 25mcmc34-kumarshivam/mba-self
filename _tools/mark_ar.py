"""After a figure topic passes QA: add or replace its QA_Report section and update the checklist. usage: python mark_ar.py <topic no> [notes file]"""
import sys, os, re, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, "_tools")
from topics_ar import TOPICS
A = "MBA CET 2024 Slot 1 Abstract Reasoning"; no = int(sys.argv[1]); T = next(t for t in TOPICS if t["no"] == no); slug = T["slug"]
q = json.load(open(f"{A}/{slug}/_work/qa.json", encoding="utf-8"))
assert not q["fails"] and not q["sim_over"] and not q["skeleton_over"] and q["max_run"] <= 2 and q["n_keys"] == 60, "QA not passed"
notes = open(sys.argv[2], encoding="utf-8").read().strip() if len(sys.argv) > 2 else ""
if q.get("g1"): g1, lim = f"| 1. Re-solve | {q['g1']} |", "Limit of gate 1: "+q["lim"]
elif q.get("pixel_rotation"):   # odd one out
    g1 = f"| 1. Re-solve | 60/60 match the key read from the PDF. A separate property search measures counts, shapes, colours, directions, places, order and turned copies in all five figures and lists every property that four share and one lacks ({q['rules_tried'][0]} found, up to {q['rules_tried'][1]} in one question). All of them point to the keyed figure. The {len(q['pixel_rotation'])} rotation questions (Q{', Q'.join(q['pixel_rotation'])}) were also solved from the printed pixels alone |"
    lim = "Limit of gate 1: except for the rotation questions, the search reads the stored data of the figures, not the printed picture. The same search was used while building, to reject figures with a second possible answer, so it cannot show a property that is not on its list."
else:
    g1 = f"| 1. Re-solve | 60/60 match the key. A separate solver lists every simple rule that fits the given change ({q['rules_tried'][0]} readings in all, up to {q['rules_tried'][1]} for one option), draws the results and compares them with the options cut from the final PDF. Only the keyed option is ever reached. Worst match to the key {q['solver_worst_match']} (0 = identical); nearest wrong option {q['solver_nearest_wrong'][0]} (Q{q['solver_nearest_wrong'][1]}) |"
    lim = "Limit of gate 1: the solver reads the stored data of the question figures, not the printed picture of them. The options are compared as printed."
sec = f"""## {slug}

| Gate | Result |
|---|---|
{g1}
| 2. Template check (by rule, because the wording is the same in every question) | max {q['skeleton_max']} questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | {f"max {q['sim_max'][0]} (Q{q['sim_max'][1]} vs PYQ Q{q['sim_max'][2]}); none over 0.60" if q['sim_max'] else 'this paper has no question of this type, so there is nothing to copy'} |
| 4. Counts | {' · '.join(f'{k} {v}' for k, v in q['diff_counts'].items())}; keys {' · '.join(f'{k} {v}' for k, v in q['key_counts'].items())}; longest run {q['max_run']} |
| 5. Rendered pages checked | all {q['pages']} pages viewed as images{f"; smallest difference between two options {q['min_option_difference'][0]} (Q{q['min_option_difference'][1]})" if q['min_option_difference'] else ''} |

{lim}
{chr(10)+notes+chr(10) if notes else ''}"""
p = f"{A}/QA_Report.md"; s = open(p, encoding="utf-8").read(); parts = re.split(r"(?m)^(?=## )", s)
parts = [x for x in parts if not x.startswith(f"## {slug}")]; open(p, "w", encoding="utf-8").write("".join(parts).rstrip()+"\n\n"+sec)
c = open("00_Checklist.md", encoding="utf-8").read()
c, n = re.subn(rf"(?m)^\| {slug} \| (\d+) \|.*$", lambda m: f"| {slug} | {m[1]} | done, QA passed | 60 (10/40/10) | {slug}/{q['pdf']} |", c); assert n == 1
done = len(re.findall(r"(?m)^\| Topic\d+_.*done", c[c.index(f"## {A}.pdf"):])); tot = len(TOPICS); nxt = next((t for t in TOPICS if re.search(rf"(?m)^\| {t['slug']} \| \d+ \| todo", c)), None)
c, n = re.subn(rf"(?m)^\| 3 \| {re.escape(A)}\.pdf \|.*$", f"| 3 | {A}.pdf | {'done' if done == tot else f'in progress ({done} of {tot} topic sets)'} | {A}/ |", c); assert n == 1
c = c[:c.index("## Resume point")]+f"""## Resume point

PDF #1 done. PDF #3 (Abstract Reasoning), started before #2 at the user's request: {done} of {tot} topic sets done. Next: {nxt['slug'] if nxt else 'PDF #2, Logical Reasoning, Steps 1-3'}. PDF #2 (Logical Reasoning) is still todo. Each finished set is committed and pushed with ship.sh. Tools: _tools/figkit.py (drawing), gen_*.py (rules), run_fig_topic.py (series), run_fig2.py <gen> <solver> (analogy, odd one out), run_fig3.py <gen> <solver> (Topics 04-10), mark_ar.py <no> (report and checklist), topics_ar.py, build_ar_docs.py.
"""
open("00_Checklist.md", "w", encoding="utf-8").write(c); print("marked", slug, f"{done}/{tot}", "next", nxt and nxt["slug"])
