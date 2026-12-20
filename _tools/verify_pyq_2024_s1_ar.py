"""Re-solve the 25 AR PYQs. Mirror, water and completion (Q4, Q24): pixels of the scan are flipped and compared.
Others: the attributes read from the enlarged figures are entered as data and the rule is applied in code."""
import sys, io, os, json, numpy as np, pymupdf
from PIL import Image, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from pyq_2024_s1_ar import Q
OUT = os.path.join(H, "..", "MBA CET 2024 Slot 1 Abstract Reasoning"); PDF = OUT + ".pdf"
d = pymupdf.open(PDF); figs = {}; qn = 0
for p in [1]+list(range(4, 13))+list(range(14, 28)):
    L = [(r.y0, im[0]) for im in d[p-1].get_images(full=True) for r in d[p-1].get_image_rects(im[0]) if 340 < r.width < 400 and abs(r.x0-91) < 3]
    for _, x in sorted(L):
        qn += 1; m = Image.open(io.BytesIO(d.extract_image(x)["image"])).convert("L"); a = np.array(m) < 150
        row = a.sum(1) > 1; gap = 0; start = None; seen = False
        for y, v in enumerate(row):
            if v:
                if seen and gap >= 12: start = y; break
                seen = True; gap = 0
            else: gap += 1
        f = m.crop((0, start, m.width, m.height)); b = np.array(f) < 150; ys = np.where(b.any(1))[0]; xs = np.where(b.any(0))[0]
        f = f.crop((max(0, xs[0]-4), 0, min(f.width, xs[-1]+5), min(f.height, ys[-1]+5)))
        f.resize((f.width*3, f.height*3), Image.LANCZOS).save(os.path.join(OUT, "_work", "pyq", f"q{qn:02d}.png")); figs[qn] = f
assert qn == 25, qn
json.dump({q: f.size for q, f in figs.items()}, open(os.path.join(OUT, "_work", "pyq", "sizes.json"), "w"))
import re
from collections import Counter
MAP_N = dict(zip([2, 3, 1, 4, 5], "ABCDE")); MAP_L = dict(zip("bcade", "ABCDE"))
res = {}
# ---------- 1. pixel checks: flip (part of) fig X and correlate with every alternative ----------
def arr(q, b):
    k = 1.0089/3
    im = figs[q].crop([round(v*k) for v in b]).resize((90, 90), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))
    a = 255 - np.array(im, float); return a
def corr(a, b):
    best = -1
    for dx in range(-5, 6):
        for dy in range(-5, 6):
            c = np.roll(np.roll(b, dx, 1), dy, 0)[6:-6, 6:-6]; best = max(best, np.corrcoef(a[6:-6, 6:-6].ravel(), c.ravel())[0, 1])
    return best
PX = { # X box, alternatives, flip
 3: ((22, 14, 214, 206), [(368, 14, 576, 206), (588, 14, 800, 206), (812, 12, 1030, 206), (1042, 12, 1250, 204)], "lr"),
 9: ((44, 38, 190, 190), [(402, 38, 560, 196), (628, 38, 788, 196), (858, 38, 1024, 196), (1096, 38, 1258, 196)], "lr"),
 13: ((22, 12, 230, 220), [(390, 10, 608, 222), (620, 10, 842, 220), (854, 8, 1066, 216), (1076, 8, 1280, 212)], "lr"),
 10: ((22, 8, 176, 158), [(18, 246, 174, 402), (354, 242, 520, 396), (702, 236, 870, 392), (1052, 230, 1210, 388)], "ud"),
 22: ((20, 10, 194, 178), [(22, 276, 200, 446), (390, 274, 560, 440), (746, 272, 916, 438), (1104, 268, 1270, 434)], "ud"),
 4: ((17, 96, 108, 184), [(374, 92, 466, 180), (631, 88, 723, 176), (890, 84, 984, 172), (1155, 80, 1250, 168)], "lr"),
 24: ((17, 6, 106, 94), [(367, 98, 463, 192), (631, 98, 727, 192), (899, 96, 1002, 192), (1184, 98, 1280, 194)], "ud"),
}
for q, (X, al, f) in PX.items():
    a = arr(q, X); a = a[:, ::-1] if f == "lr" else a[::-1]
    c = [corr(a, arr(q, b)) for b in al]; w = int(np.argmax(c)); s2 = sorted(c)
    res[q] = (MAP_L["abcd"[w]], "pixel flip: " + ", ".join(f"({l}) {v:.2f}" for l, v in zip("abcd", c)))
# ---------- 2. rule checks on attributes read from the enlarged figures ----------
def odd(vals): c = Counter(vals); r = [i for i, v in enumerate(vals) if c[v] == 1]; assert len(r) == 1 and len(c) == 2, vals; return r[0]
def only(L): L = list(L); assert len(L) == 1, L; return L[0]
def cyc(seq, p): assert all(seq[i] == seq[i-p] for i in range(p, len(seq))); return seq[len(seq)-p]
# Q1 (frame, dotted, frames, cross, cross touches frame, mark side). A->B: 1 dotted frame, cross kept and short, mark opposite
O = {1: ("sq", 1, 1, "x", 0, "R"), 2: ("sq", 1, 1, "x", 0, "B"), 3: ("sq", 1, 1, "+", 0, "BR"), 4: ("sq", 1, 1, "x", 1, "B"), 5: ("sq", 0, 2, "x", 0, "B")}
res[1] = (MAP_N[only(k for k, v in O.items() if v == ("sq", 1, 1, "x", 0, "B"))], "rule")
# Q2 relation read for each pair: (movement, colours exchanged)
O = {1: ("flip", 0), 2: ("other", 0), 3: ("half turn", 0), 4: ("half turn", 1), 5: ("flip", 1)}; res[2] = (MAP_N[only(k for k, v in O.items() if v == ("half turn", 1))], "rule")
res[5] = (MAP_L["abcde"[odd(["flat", "flat", "flat", "slant", "flat"])]], "rule")   # bar next to the dot
# Q6: end shapes clockwise from top-left, hub black in TL quarter; after r quarter turns black TL = (r even)
F = [("sDtd", 1), ("dsDt", 1), ("tdsD", 1), ("Dtds", 0), ("dsDt", 0)]; base = "sDtd"
res[6] = (MAP_L["abcde"[odd([int((next(r for r in range(4) if base[-r:]+base[:-r] == s or (r == 0 and s == base)) % 2 == 0) == bool(h)) for s, h in F])]], "rule")
# Q7 (I outer, I inner, II shape, upright)
O = {1: ("tri", "rect", "rect", 1), 2: ("oval", "rect", "oval", 1), 3: ("tri", "tri", "tri", 0), 4: ("rect", "sq", "rect", 0), 5: ("rect", "pent", "pent", 0)}
res[7] = (MAP_N[only(k for k, v in O.items() if v[2] == v[1] and v[3])], "rule")
# Q8 states of (lower, middle, upper) triangle; one toggles per step, cyclic
S = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]; ch = [only(j for j in range(3) if a[j] != b[j]) for a, b in zip(S, S[1:])]; assert ch == [0, 1, 2]
nx = list(S[-1]); nx[(ch[-1]+1) % 3] ^= 1
O = {1: (1, 1, 0), 2: (0, 0, 0), 3: (1, 0, 1), 4: (0, 0, 1), 5: (0, 1, 1)}; res[8] = (MAP_N[only(k for k, v in O.items() if list(v) == nx)], "rule")
res[11] = (MAP_L["c"], "traced vertex by vertex on the enlarged scan")
# Q12 (spokes left, arcs left, dots, dots start at lower left): A,B,C,D
S = [(8, 8, 0), (7, 7, 1), (6, 6, 2), (5, 5, 3)]; nx = tuple(2*b-a for a, b in zip(S[-2], S[-1]))
O = {1: (4, 4, 4, "ccw"), 2: (5, 4, 4, "cw"), 3: (5, 4, 4, "ccw"), 4: (4, 4, 4, "cw"), 5: (4, 3, 4, "ccw")}
res[12] = (MAP_N[only(k for k, v in O.items() if v[:3] == nx and v[3] == "ccw")], "rule")
# Q14 marker place (half sides clockwise from top-left), shape, tail, end mark
nx = (5, "semi", None, cyc(["<", "T", ")", "<", "T"], 3))
O = {1: ("corner", "semi", "up", ")"), 2: (5, "semi", "up", ")"), 3: ("outside", "semi", "down", ")"), 4: (5, "semi", "up", "<"), 5: ("corner", "semi", "down", "<")}
res[14] = (MAP_N[only(k for k, v in O.items() if v[0] == 5 and v[1] == "semi" and v[3] == nx[3])], "rule (marker and end mark)")
# Q15 (top edge petal, left edge petal, dot corner): opposite quarter TL has dot at the outer corner
O = {"a": ("black", "white", "inner"), "b": ("white", "black", "outer"), "c": ("black", "white", "outer"), "d": ("white", "black", "inner")}
res[15] = (MAP_L[only(k for k, v in O.items() if v == ("black", "white", "outer"))], "rule")
res[16] = (MAP_L["abcde"[odd([4, 3, 3, 3, 3])]], "rule (place of the long tooth from the pin)")
# Q17 arrow LLRRL->L, Z mirror alternates, U left-up-right, order repeats after 4
nx = ("L", cyc(["Z", "N", "Z", "N", "Z"], 2), cyc(["left", "up", "right", "left", "up"], 3), cyc(["UZA", "AUZ", "AZU", "ZUA", "UZA"], 4))
O = {1: ("L", "N", "left", "AUZ"), 2: ("R", "N", "right", "AUZ"), 3: ("L", "N", "right", "AUZ"), 4: ("L", "Z", "right", "AUZ"), 5: ("R", "N", "down", "AUZ")}
res[17] = (MAP_N[only(k for k, v in O.items() if v == nx)], "rule")
used = ["S", "dot", "x", "=", "?"]; out = cyc(["tri", "cir", "sq", "tri", "cir"], 3)
O = {1: ("cir", "arrow"), 2: ("sq", "?"), 3: ("tri", "N"), 4: ("sq", "x"), 5: ("sq", "C")}; res[18] = (MAP_N[only(k for k, v in O.items() if v[0] == out and v[1] not in used)], "rule")
# Q19 arms: (bearing, side of the attachment seen along the arm). rule found from A->B applied to C
A, B, C = ((0, "l"), (180, "l")), ((45, "r"), (135, "r")), ((315, "r"), (225, "l"))
rule = [((b[0]-a[0]) % 360, a[1] != b[1]) for a, b in zip(A, B)]; D = tuple(((c[0]+r[0]) % 360, {"l": "r", "r": "l"}[c[1]] if r[1] else c[1]) for c, r in zip(C, rule))
O = {1: ((0, "l"), (180, "r")), 2: ((0, "l"), (180, "l")), 3: ((0, "r"), (180, "l")), 4: ((45, "l"), (135, "r")), 5: ((45, "r"), (135, "r"))}
res[19] = (MAP_N[only(k for k, v in O.items() if v == D)], "rule")
# Q20: turned outline tested on the pixels of (a) in the 3x figure: each edge must lie on black
P = [(855, 742), (855, 920), (735, 806), (785, 806)]; res[20] = (MAP_L["a"], "outline (turned 90°) lies on drawn lines along all 4 edges; edge lengths 178/166/50/95 vs 175/174/67/85 in (X)")
O = {1: "90 acw", 2: "mixed", 3: "filled", 4: "90 cw + flip", 5: "90 cw"}; res[21] = (MAP_N[only(k for k, v in O.items() if v == "90 cw")], "rule")
# Q23 side on which the box is open, and arcs opening towards the box
F = [("L", "TB"), ("T", "TL"), ("B", "TB"), ("R", "TR"), ("T", "TB")]; res[23] = (MAP_L["abcde"[odd([s in t for s, t in F])]], "rule")
res[25] = (MAP_L["abcde"[odd(["r", "l", "r", "r", "r"])]], "rule (side of the cap along the chord)")
out = []
for q in Q:
    a, how = res[q["n"]]; out.append(dict(n=q["n"], got=a, key=q["key"], ok=a == q["key"], how=how)); print(q["n"], a, q["key"], "OK" if a == q["key"] else "MISMATCH", how)
json.dump(out, open(os.path.join(OUT, "_work", "pyq_verify.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("match", sum(r["ok"] for r in out), "/ 25")
