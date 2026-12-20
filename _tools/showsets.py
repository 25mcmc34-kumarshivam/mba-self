import sys, importlib
M = importlib.import_module(sys.argv[1]); K = M.KIT; last = None
for q in K.Q:
    if q["set"] and q["set"] != last: print("\n##", K.SETS[q["set"]]["directions"]); last = q["set"]
    if q["set"]: print("-", q["stem"], "=>", q["correct"], "| W:", " / ".join(a+" ("+b+")" for a, b in q["wrong"]), "| M:", q["method"][:260])
