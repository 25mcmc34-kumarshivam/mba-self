"""After a Logical Reasoning topic passes QA: QA_Report section + checklist. usage: python mark_lr.py <topic no> [notes file]"""
import sys, os, re, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); sys.path.insert(0, "_tools")
from topics_lr import TOPICS
A = "MBA CET 2024 Slot 1 Logical Reasoning (1)"; no = int(sys.argv[1]); T = TOPICS[no-1]; slug = T["slug"]
q = json.load(open(f"{A}/{slug}/_work/qa.json", encoding="utf-8")); notes = open(sys.argv[2], encoding="utf-8").read().strip() if len(sys.argv) > 2 else ""
assert not q["fails"] and not q["sim_over"] and not q["skeleton_over"] and q["max_run"] <= 2 and q["n_keys"] == 60, "QA not passed"
m, w = q["sim_max"], q["sim_raw"]; j = lambda d: " · ".join(f"{k} {v}" for k, v in d.items())
raw = f". With the frame included: max {w[1]} (Q{w[0]} vs PYQ Q{w[2]}), {q['sim_raw_over']} questions over 0.60 because the frame itself is the same. Frame: {q['frame']}" if q["frame"] else ""
sec = f"""## {slug}

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. {q.get('solver') or 'The solver gets only the text read back from the final PDF'} |
| 2. Template check ({'by rule, because the wording is fixed' if q.get('rulewise') else 'digits → #'}) | max {q['skeleton_max']} questions {'per rule' if q.get('rulewise') else 'with the same wording'} |
| 3. Similarity to all 75 PYQs | max {m[1]} (Q{m[0]} vs PYQ Q{m[2]}); none over 0.60{raw} |
| 4. Counts | {j(q['diff_counts'])}; keys {j(q['key_counts'])}; longest run {q['max_run']} |
| 5. Rendered pages checked | all {q['pages']} pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

{notes}
"""
p = f"{A}/QA_Report.md"; s = open(p, encoding="utf-8").read(); s = re.sub(rf"\n## {slug}\n.*?(?=\n## |\Z)", "", s, flags=re.S).rstrip()+"\n\n"+sec.rstrip()+"\n"; open(p, "w", encoding="utf-8").write(s)
p = "00_Checklist.md"; s = open(p, encoding="utf-8").read()
s, n = re.subn(rf"^\| {slug} \| (\d+) \| [^|]*\| [^|]*\| [^|]*\|", lambda m: f"| {slug} | {m[1]} | done, QA passed | 60 (10/40/10) | {slug}/{q['pdf']} |", s, flags=re.M); assert n == 1
i = s.index(f"## {A}.pdf"); sect = s[i:s.index("## Resume point")]; done = [t["name"] for t in TOPICS if f"| {t['slug']} |" in sect and re.search(rf"\| {t['slug']} \|[^|]*\| done", sect)]
s = re.sub(rf"(\| 2 \| {re.escape(A)}\.pdf \| )[^|]*\|", rf"\g<1>{'done' if len(done) == len(TOPICS) else f'in progress (Steps 1-3 done, {len(done)} of {len(TOPICS)} topic sets)'} |", s)
i = s.index("## Resume point"); s = s[:i]+f"""## Resume point

PDF #1 and PDF #3 done. PDF #2 (Logical Reasoning): Steps 1-3 done, {len(done)} of {len(TOPICS)} topic sets done ({', '.join(done)}). {'Next: PDF #4 (Verbal Ability), from Step 1.' if len(done) == len(TOPICS) else 'Next: one topic at a time, the rows marked todo in the table above.'} LR set tools: gen_<topic>.py (questions + solve()), run_lr.py <gen> (build and QA), mark_lr.py <no> <notes> (report and checklist), kin.py (kinship solver).
"""
open(p, "w", encoding="utf-8").write(s); print(slug, "marked;", len(done), "of", len(TOPICS))
