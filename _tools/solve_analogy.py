"""Independent solver for figure analogies. It never sees the rule, the key or the generator's operations.
From one given change (figure X -> figure Y) it lists EVERY simple rule that explains it, attribute by attribute, and applies each of them to another figure.
predictions(X, Y, Z) -> (list of possible results for Z, signature of the rules found)."""
from itertools import product, permutations
SQ8 = [(15, 85), (50, 85), (85, 85), (85, 50), (85, 15), (50, 15), (15, 15), (15, 50)]
D = [(f, r) for f in (0, 1) for r in range(8)]
NONE = {"flag", "ell", "rtri", "key"}


def comp(g, o):   # orientation o followed by g; each is (flip left-right, then turn r*45 clockwise)
    f, r = o; gf, gr = g
    if gf: f, r = 1-f, -r
    return f, (r+gr) % 8


def syms(d):      # turns and flips that leave the shape unchanged
    k, n = d["k"], d["n"]
    if k in ("cir", "ring", "dots", "bars", "petals"): return set(D)
    if k in ("sq", "plus", "cross"): return {(f, r) for f in (0, 1) for r in (0, 2, 4, 6)}
    if k == "wheel": return set(D)
    if k == "sector": return {(0, 0), (1, 1)}
    if k == "poly": return {(f, r) for f in (0, 1) for r in range(8) if r*n % 8 == 0}
    if k in ("cup", "rungs", "star", "semi", "pin", "hand", "handc") or k == "arrow" and not n: return {(0, 0), (1, 0)}
    assert k in NONE or k == "letter" and d["ch"] in "FGJR" or k == "arrow", k
    return {(0, 0)}


def canon(d, o): return min(comp(o, s) for s in syms(d))
def at(d): return (d["x"], d["y"])


def gpos(g, p):
    x, y = p[0]-50, p[1]-50
    if g[0]: x = -x
    if g[1] % 2:
        return p if (x, y) == (0, 0) else None
    for _ in range(g[1]//2): x, y = y, -x
    return x+50, y+50


def shape(d): return (d["k"], d["n"], d.get("ch"))
COL = (0, 3, 1)


def figure_key(F): return tuple(sorted((shape(d), d["s"], d["f"], at(d), canon(d, d["o"])) for d in F))


def dedupe(H):
    out = {}
    for name, v in H: out.setdefault(repr(sorted(v.items())), (name, v))
    return list(out.values())


def predictions(X, Y, Z):
    ix, iy = [d["id"] for d in X], [d["id"] for d in Y]; A = {d["id"]: d for d in X}; B = {d["id"]: d for d in Y}; C = {d["id"]: d for d in Z}
    if set(C) != set(A): return [], set()
    sig = {"k:own shapes"} | {"k:"+d["k"] for d in X if d["k"] in ("arrow", "flag", "wheel", "dots", "letter", "semi", "cross", "hand")}
    old = [i for i in iy if i in A]; new = [i for i in iy if i not in A]
    if len(iy) < len(ix): sig.add("part removed")
    if new: sig.add("part added")
    # ---- shapes: whole-figure rules
    SH = []
    if all(shape(A[i]) == shape(B[i]) for i in old): SH.append(("same", {i: shape(C[i]) for i in old}))
    else:
        for p in permutations(ix, len(old)):
            if all(shape(A[j]) == shape(B[i]) for i, j in zip(old, p)): SH.append(("shapes:exchange", {i: shape(C[j]) for i, j in zip(old, p)}))
        for opt in product(("add", "mul", "const", "role"), repeat=len(old)):
            v = {}
            for i, how in zip(old, opt):
                a, b, c = shape(A[i]), shape(B[i]), shape(C[i])
                if a == b:
                    if how != "const": break
                    v[i] = c; continue
                if how == "const": v[i] = b
                elif how == "role":
                    m = [j for j in ix if shape(A[j]) == b]
                    if not m: break
                    v[i] = shape(C[m[0]])
                elif a[0] == b[0] == c[0] and a[1]:
                    nn = c[1]+b[1]-a[1] if how == "add" else c[1]*b[1]/a[1]
                    if nn != int(nn) or nn < 1: break
                    v[i] = (c[0], int(nn), c[2])
                else: break
            else: SH.append(("count:changed", v))
    # ---- fill: whole-figure rules
    FI = []; fa = lambda i: A[i]["f"]; fb = lambda i: B[i]["f"]
    if all(fa(i) == fb(i) for i in old): FI.append(("same", {i: C[i]["f"] for i in old}))
    else:
        for nm, mp in (("exchange", {0: 1, 1: 0, 3: 3}), ("cycle", {COL[i]: COL[(i+1) % 3] for i in range(3)}), ("cycle", {COL[i]: COL[(i-1) % 3] for i in range(3)})):
            if all(mp[fa(i)] == fb(i) for i in old): FI.append(("fill:"+nm, {i: mp[C[i]["f"]] for i in old}))
            if all(mp[fa(i)] == fb(i) or fa(i) == fb(i) for i in old): FI.append(("fill:one part", {i: mp[C[i]["f"]] if fa(i) != fb(i) else C[i]["f"] for i in old}))
        for p in permutations(ix, len(old)):
            if all(fa(j) == fb(i) for i, j in zip(old, p)): FI.append(("fill:moves", {i: C[j]["f"] for i, j in zip(old, p)}))
        FI.append(("fill:one part", {i: fb(i) if fa(i) != fb(i) else C[i]["f"] for i in old}))
    # ---- size
    SZ = [("same", {i: C[i]["s"] for i in old})] if all(A[i]["s"] == B[i]["s"] for i in old) else [("size:changed", {i: B[i]["s"] if A[i]["s"] != B[i]["s"] else C[i]["s"] for i in old}), ("size:changed", {i: round(C[i]["s"]*B[i]["s"]/A[i]["s"], 3) for i in old})]
    # ---- place and turn: one movement of the whole figure if that explains it, otherwise part by part
    moved = [k for k, v in SH if k == "shapes:exchange"]   # when shapes travel, an upright shape stays upright
    GE = []
    def fits(i, g, p, o): return canon(B[i], comp(g, A[i]["o"])) == canon(B[i], B[i]["o"]) and p == at(B[i])
    glob = [g for g in D if all(fits(i, g, gpos(g, at(A[i])), None) for i in old)]
    if (0, 0) in glob: glob = [(0, 0)]
    for g in glob:
        if all(gpos(g, at(C[i])) for i in old):
            GE.append(("same" if g == (0, 0) else f"whole:turn {min(g[1], 8-g[1])*45}" if not g[0] else "whole:flip", {i: (gpos(g, at(C[i])), comp(g, C[i]["o"])) for i in old}))
    if glob and glob != [(0, 0)] and any(at(A[i]) != at(B[i]) for i in old): sig.add("place:changed")
    if not glob:
        per = []
        for i in old:
            a, b, c = A[i], B[i], C[i]; O = [g for g in D if canon(b, comp(g, a["o"])) == canon(b, b["o"])]
            if (0, 0) in O: O = [(0, 0)]
            if at(a) == at(b): Ps = [at(c)]
            else:
                Ps = [at(b)] + [at(C[j]) for j in ix if j != i and at(A[j]) == at(b)] + [p for g in D if gpos(g, at(a)) == at(b) for p in [gpos(g, at(c))] if p]
                if at(a) in SQ8 and at(b) in SQ8 and at(c) in SQ8: Ps.append(SQ8[(SQ8.index(at(c))+SQ8.index(at(b))-SQ8.index(at(a))) % 8])
                sig.add("place:changed")
            if O != [(0, 0)]: sig.add("part:turn" if any(not g[0] for g in O) else "part:flip")
            per.append([(p, comp(g, c["o"])) for p in dict.fromkeys(Ps) for g in O])
        for ch in product(*per): GE.append(("parts", dict(zip(old, ch))))
    # ---- new parts: a copy of an old part's shape, or a fixed new shape
    NW = [[]]
    for i in new:
        b = B[i]; src = [j for j in ix if shape(A[j]) == shape(b)]; shp = {shape(C[j]) for j in src} | {shape(b)}; fl = {b["f"]} | {C[j]["f"] for j in src if A[j]["f"] == b["f"]}
        NW = [w+[dict(b, k=s[0], n=s[1], ch=s[2], f=f)] for w in NW for s in shp for f in fl]
    out = {}
    for (a, sh), (b, fi), (c, sz), (d, ge), nw in product(dedupe(SH), dedupe(FI), dedupe(SZ), dedupe(GE), NW):
        F = [dict(C[i], k=sh[i][0], n=sh[i][1], ch=sh[i][2], f=fi[i], s=sz[i], x=ge[i][0][0], y=ge[i][0][1], o=ge[i][1]) for i in old]+[dict(w) for w in nw]
        F.sort(key=lambda t: -t["s"] if new else 0); out.setdefault(figure_key(F), F)
    sig |= {n for H in (SH, FI, SZ, GE) for n, _ in H if n not in ("same", "parts")}
    return list(out.values()), sig
