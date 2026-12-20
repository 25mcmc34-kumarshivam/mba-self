"""Quick check of a gen module before the PDF is built: counts, option faults, and the solver on the source text."""
import sys, importlib
from collections import Counter
M = importlib.import_module(sys.argv[1]); K = M.KIT; e = list(K.ERR)
for q in K.Q:
    o = dict(zip("ABCDE", [q["correct"]]+[w[0] for w in q["wrong"]]))
    try: h = K.solve(q["stem"], o, K.SETS[q["set"]]["directions"] if q["set"] else None, q["data"])
    except Exception as x: h = repr(x)[:200]
    if h != ["A"]: e.append(f"{q['concept']}: solver {h} {o} | {q['stem'][:260]}")
d = Counter(q["diff"] for q in K.Q); c = Counter(q["concept"] for q in K.Q)
print(dict(d), "single:", [x for x in c if c[x] == 1], "over 2:", [x for x in c if c[x] > 2]); [print("ERR", x) for x in e]
bad = e or d != {"easy": 10, "medium": 40, "difficult": 10} or max(c.values()) > 2; sys.exit(1 if bad else 0)
