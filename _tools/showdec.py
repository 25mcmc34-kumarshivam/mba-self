import json, sys, os
P = os.path.join("..", "MBA CET 2024 Slot 1 Quantitative Aptitude (1)", sys.argv[1], "_work")
qa = json.load(open(os.path.join(P, "qa.json"), encoding="utf-8")); S = [f for f in os.listdir(P) if f.endswith("_set.json")][0]
for q in json.load(open(os.path.join(P, S), encoding="utf-8")):
    if q["no"] in qa["decimal_giveaway"]: print(q["no"], q["tid"], list(q["options"].values()))
