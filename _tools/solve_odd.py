"""Independent solver for odd-one-out figures. It knows no rule: it measures a long list of general properties in all five figures and
reports every property that four figures share and one does not. odd(figs) -> {figure index: [names of the properties that single it out]}."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from solve_analogy import syms, comp, SQ8
CURVED = {"cir", "semi", "ring"}
SIDES = {"sq": 4, "dia": 4, "star": 10}


def sides(d): return d["n"] if d["k"] == "poly" else SIDES.get(d["k"])
def shape(d): return (d["k"], d["n"] if d["k"] == "poly" else 0, d.get("ch"))
@lru_cache(None)
def _canon(k, n, ch, o): return min(comp(o, s) for s in syms(dict(k=k, n=n, ch=ch)))
def canon(d, o): return _canon(d["k"], d["n"], d.get("ch"), tuple(o))
def turns(d): return len({canon(d, (0, r)) for r in range(8)}) == 8     # every turn looks different: it shows a direction
def handed(d): return canon(d, (1, 0)) not in {canon(d, (0, r)) for r in range(8)}
def place(d): return SQ8.index((d["x"], d["y"])) if (d["x"], d["y"]) in SQ8 else None


def direction(d):   # direction of the top of the shape in steps of 45 degrees, if it has one
    if not turns(d) or d["k"] in ("poly", "dots", "bars"): return None
    f, r = d["o"]; return r % 8


def rot_class(F):   # the figure up to turns of the whole figure (45 degrees when all parts are central, else 90)
    out = []; central = all((d["x"], d["y"]) == (50, 50) for d in F)
    for g in range(0, 8, 1 if central else 2):
        T = []
        for d in F:
            x, y = d["x"]-50, d["y"]-50
            for _ in range(0 if central else g//2): x, y = y, -x
            T.append((shape(d), d["n"], d["s"], d["f"], x, y, canon(d, comp((0, g), d["o"]))))
        out.append(tuple(sorted(T, key=repr)))
    return min(out, key=repr)


def features(F):
    ids = {d["id"]: d for d in F}; L = sorted(ids); v = {}
    v["whole:same up to a turn"] = rot_class(F); v["number of parts"] = len(F); v["number of black parts"] = sum(d["f"] == 1 for d in F); v["number of grey parts"] = sum(d["f"] == 3 for d in F)
    v["curved outline"] = any(d["k"] in CURVED for d in F); S = [shape(d) for d in F]; v["number of different shapes"] = len(set(S))
    v["largest group of equal shapes"] = max(Counter(S).values())
    for i in L:
        d = ids[i]; v[f"shape {i}"] = shape(d); v[f"colour {i}"] = d["f"]; v[f"way {i}"] = canon(d, d["o"]); v[f"place {i}"] = (d["x"], d["y"]); n = d["n"] or sides(d)
        v[f"curved {i}"] = d["k"] in CURVED
        v[f"left half {i}"], v[f"right half {i}"], v[f"lower half {i}"], v[f"upper half {i}"] = d["x"] < 50, d["x"] > 50, d["y"] < 50, d["y"] > 50
        if n: v[f"count {i}"] = n; v[f"parity {i}"] = n % 2
        r = direction(d)
        if handed(d): v[f"hand {i}"] = d["o"][0]
        if r is not None:
            v[f"slant {i}"] = r % 2
            for j in L:
                c = ids[j]["f"]
                v[f"slant {i} + colour {j}"] = (r % 2) ^ (c == 1)
                if r % 2 == 0: v[f"upright {i} + colour {j}"] = (r//2 % 2) ^ (c == 1)
    for i, j in combinations(L, 2):
        a, b = ids[i], ids[j]; ra, rb, pa, pb = direction(a), direction(b), place(a), place(b); na, nb = a["n"] or sides(a), b["n"] or sides(b)
        v[f"same shape {i}{j}"] = shape(a) == shape(b); v[f"same colour {i}{j}"] = a["f"] == b["f"]; v[f"which colour {i}{j}"] = (a["f"], b["f"])
        if ra is not None and rb is not None: g = (rb-ra) % 8; v[f"gap {i}{j}"] = g; v[f"angle {i}{j}"] = min(g, 8-g)
        if handed(a) and handed(b): v[f"same hand {i}{j}"] = a["o"][0] == b["o"][0]
        for (u, ru, pu), (w, rw, pw) in (((i, ra, pa), (j, rb, pb)), ((j, rb, pb), (i, ra, pa))):
            if ru is not None and pw is not None: g = (pw-1-ru) % 8; v[f"{w} seen from {u}"] = (g, ids[u]["o"][0] if handed(ids[u]) else 0); v[f"{w} distance from {u}"] = min(g, 8-g)
        if pa is not None and pb is not None: g = (pb-pa) % 8; v[f"places {i}{j}"] = g; v[f"distance {i}{j}"] = min(g, 8-g)
        if na and nb: v[f"difference {i}{j}"] = na-nb; v[f"size of difference {i}{j}"] = abs(na-nb); v[f"sum {i}{j}"] = na+nb; v[f"ratio {i}{j}"] = round(na/nb, 4); v[f"parity of sum {i}{j}"] = (na+nb) % 2
    N = {i: ids[i]["n"] or sides(ids[i]) for i in L}
    if len(L) >= 3 and all(N.values()) and len(L) == 3:
        for i, j, k in permutations(L): v[f"{i} = {j} + {k}"] = N[i]-N[j]-N[k]
        v["total count"] = sum(N.values())
    # parts in a row, in a column or round the border: order and colour
    pos = [(d["x"], d["y"]) for d in F]; xs, ys = {p[0] for p in pos}, {p[1] for p in pos}
    if len(F) >= 3 and len(set(pos)) == len(F):
        bord = [d for d in F if place(d) is not None]
        seqs = [sorted(F, key=lambda d: (-d["y"], d["x"]))] if len(xs) == 1 or len(ys) == 1 else [sorted(bord, key=place)] if len(bord) >= 3 else []
        for q in seqs:
            S = [shape(d) for d in q]; v["order of shapes, cyclic"] = min((tuple(S[i:]+S[:i]) for i in range(len(S))), key=repr); v["order of shapes"] = tuple(S)
            C = [(shape(d), d["f"]) for d in q]; v["order of shapes and colours, cyclic"] = min((tuple(C[i:]+C[:i]) for i in range(len(C))), key=repr); v["colours in order"] = tuple(d["f"] for d in q)
            n = [sides(d) for d in q]; bl = [i for i, d in enumerate(q) if d["f"] == 1]
            if all(n) and len(bl) == 1: v["black one has most sides"] = n[bl[0]] == max(n); v["black one has fewest sides"] = n[bl[0]] == min(n)
    nest = [d for d in F if (d["x"], d["y"]) == (50, 50)]
    if len(nest) == len(F) >= 2: v["shape of the black part"] = tuple(sorted(shape(d) for d in F if d["f"] == 1))
    return v


def odd(figs):
    V = [features(F) for F in figs]; hit = {}
    for s in {shape(d) for F in figs for d in F}:   # four figures contain a shape and one does not, in any colour and by colour
        for v, F in zip(V, figs):
            v[f"contains {s}"] = any(shape(d) == s for d in F)
            for c in (0, 1, 3): v[f"contains {s} in colour {c}"] = any(shape(d) == s and d["f"] == c for d in F)
    for k in set.intersection(*(set(v) for v in V)):
        c = Counter(repr(v[k]) for v in V)
        if sorted(c.values()) == [1, 4]:
            one = next(x for x in c if c[x] == 1)
            if k.startswith("contains") and one == "True": continue   # four must share the shape; one figure with a shape of its own proves nothing
            hit.setdefault(next(i for i, v in enumerate(V) if repr(v[k]) == one), []).append(k)
    return hit
