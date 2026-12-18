"""mark a topic done in 00_Checklist.md from its qa.json: python mark.py <slug> [<slug>...]"""
import sys, os, json, re
H = os.path.dirname(os.path.abspath(__file__)); CL = os.path.join(H, "..", "00_Checklist.md")
PA = os.path.join(H, "..", "MBA CET 2024 Slot 1 Quantitative Aptitude (1)")
s = open(CL, encoding="utf-8").read()
for slug in sys.argv[1:]:
    q = json.load(open(os.path.join(PA, slug, "_work", "qa.json"), encoding="utf-8"))
    ok = not q["fails"] and not q["sim_over"] and not q["skeleton_over"] and not q.get("decimal_giveaway") and q["max_run"] <= 2
    s, n = re.subn(rf"^\| {slug} \| (\d+) \| [^|]*\| [^|]*\| [^|]*\|", lambda m: f"| {slug} | {m[1]} | {'done, QA passed' if ok else 'built, QA FAILED'} | 60 (10/40/10) | {slug}/{q['pdf']} |", s, flags=re.M)
    assert n == 1, slug
    print(slug, "ok" if ok else "FAILED")
open(CL, "w", encoding="utf-8").write(s)
