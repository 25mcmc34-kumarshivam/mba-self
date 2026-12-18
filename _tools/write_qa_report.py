"""Append one QA section per generated topic to <paper>/QA_Report.md, from each topic's _work/qa.json.
Sections already in the report (by '## <slug>' heading) are replaced, so the script can be re-run.
usage: python write_qa_report.py [paper_folder]"""
import sys, os, json, re, glob
HERE = os.path.dirname(os.path.abspath(__file__))
paper = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "MBA CET 2024 Slot 1 Quantitative Aptitude (1)")
SKIP = {"Topic17_DI", "Topic19_Number_System"}   # written by hand earlier (own generators and QA scripts)
NOTES = {
    "Topic01_Simplification": ["Gate 1 re-solves with exact fractions, so no rounding can hide a wrong key."],
    "Topic02_Ratio_and_Proportion": ["Duplicate options in two items fixed by adding named-error distractors."],
    "Topic06_Profit_and_Loss": ["M17 (gain from goods): the first version computed gain on the wrong base; fixed to gained/sold. M8 reworded (too close to a PYQ stem)."],
    "Topic08_Simple_Interest": ["E1, E2, M2 reworded (similarity over 0.60). M17 rebuilt on the instalment formula x = T(100 + 2r)/(200 + r)."],
    "Topic09_Compound_Interest": ["Seven stems reworded (similarity over 0.60). One answer (Rs 56,243.20) replaced by clean numbers."],
    "Topic11_Mixture_and_Alligation": ["M17 first gave a 0 : 1 answer; parameters changed."],
    "Topic12_Time_and_Work": ["M1 restructured (asks hours per day): the first version was PYQ Q18 with new numbers.", "Nine items re-parameterised so every answer is a whole number or common fraction."],
    "Topic13_Pipe_and_Cistern": ["M8 (leak capacity) was physically impossible and its solver repeated the same wrong formula, so gate 1 did not catch it. Rewritten with a brute-force solver; lesson: solvers now search, never restate the formula."],
    "Topic14_Time_Speed_Distance": ["M13 answer given in minutes; four items re-parameterised for clean answers."],
    "Topic15_Problem_on_Trains": ["D5 replaced by the 'platform equal to the train → 2t' trap; M9 solver searches a 0.1 m/s grid."],
    "Topic16_Boat_and_Stream": ["M1 restructured: the first version was PYQ Q35 with new numbers (similarity 0.63)."],
    "Topic18_DS": ["Options are the five standard codes in fixed order, so the key follows the content: 12 questions per code, order shuffled until no letter runs three times.",
                   "Gate 1 enumerates every case the stem allows (integers in a range) and tests whether each statement fixes the answer. It caught M13 (a principal grid that was too coarse made Statement I look sufficient)."],
    "Topic20_Algebra": ["M1 and M20 reworded (similarity 0.68 to PYQ Q22 and 0.68 to PYQ Q38)."],
    "Topic21_Geometry": ["Two answers with irregular decimals (arc 14.67 cm, altitude 9.6 cm) re-parameterised."],
    "Topic23_Trigonometry": ["Option comparison now keeps √, π and the minus sign, so '√3/2' and '3/2' (or '−1/2' and '1/2') can no longer count as the same answer."],
    "Topic24_Number_Series": ["Gate 2 is checked by rule (series type), not by digits, since every series stem is digits only."],
    "Topic26_Calendar": ["Gate 1 uses Python's calendar (datetime), separate from the odd-day reasoning in the explanations. It caught D5: a 7-year gap can be 0 odd days across 1900, so the question now names the years."],
    "Topic27_Probability": ["Card and bag stems reworded into new situations (similarity up to 0.68 to PYQ Q11 and Q23). Gate 1 enumerates every draw."],
    "Topic28_Permutation_and_Combination": ["Gate 1 enumerates every arrangement or selection with itertools."],
}
GENERAL = ("Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options "
           "(the answer ± k) were added and are named as such in the explanations.")
rp = os.path.join(paper, "QA_Report.md"); text = open(rp, encoding="utf-8").read()
for qa in sorted(glob.glob(os.path.join(paper, "Topic*", "_work", "qa.json"))):
    d = json.load(open(qa, encoding="utf-8")); slug = d.get("slug")
    if not slug: continue
    if slug in SKIP: continue
    sm = d["sim_max"]; kc = d["key_counts"]; dc = d["diff_counts"]
    ok = not d["fails"] and not d["skeleton_over"] and not d["sim_over"] and not d["decimal_giveaway"] and d["max_run"] <= 2
    sec = [f"## {slug}", "",
           ("Pattern: " + d["pattern"]), "",
           "| Gate | Result |", "|---|---|",
           f"| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | {60 - len(d['fails'])}/60 match the key; fails: {len(d['fails'])} |",
           f"| 2. Template check ({'by rule' if d.get('skel_by_rule') else 'digits → #'}) | max {d['skeleton_max']} per skeleton; over 2: {len(d['skeleton_over'])} |",
           f"| 3. Similarity to PYQ stems | max {sm[1]} (Q{sm[0]} vs PYQ Q{sm[2]}); over 0.60: {len(d['sim_over'])} |",
           f"| 4. Counts | easy {dc['easy']} · medium {dc['medium']} · difficult {dc['difficult']}; keys " + " · ".join(f"{k} {v}" for k, v in kc.items()) + f"; longest run {d['max_run']}; decimal give-aways {len(d['decimal_giveaway'])} |",
           f"| 5. Rendered pages | {d['pages']} pages; spot-checked as images |", "",
           f"Result: {'PASS' if ok else 'FAIL'}. {GENERAL}"]
    for n in NOTES.get(slug, []): sec.append(f"- {n}")
    block = "\n".join(sec) + "\n"
    pat = re.compile(rf"^## {re.escape(slug)}\n.*?(?=^## |\Z)", re.S | re.M)
    text = pat.sub(block + "\n", text) if pat.search(text) else text.rstrip("\n") + "\n\n" + block
open(rp, "w", encoding="utf-8").write(text)
print("written", rp)
