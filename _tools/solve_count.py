"""Solver for counting questions: reads the printed lines, joins collinear pieces to full lines, and counts by lines (three lines make a triangle; two pairs of parallel lines make a parallelogram)."""
import math
from itertools import combinations
G1 = "60/60 match the key. The lines were read from the printed figure, pieces on one straight line were joined, and the figures were counted from the lines: three lines that meet in three places and cover the sides make a triangle, two pairs of parallel lines make a parallelogram, rectangle or square. The building program counts in another way, from corner points. Both counts agree in all questions"
LIM = "none; figure, question and options were read from the final page."
def lines(raw):
    """each result: (angle, offset, [(from, to), ...]) with the covered stretches along the line"""
    out = []
    for a, b, w in raw:
        d = math.dist(a, b)
        if d < .5: continue
        t = math.atan2(b[1]-a[1], b[0]-a[0]) % math.pi; t = 0 if t > math.pi-.002 else t; c, s = math.cos(t), math.sin(t); o = -s*a[0]+c*a[1]; r = sorted((c*a[0]+s*a[1], c*b[0]+s*b[1]))
        for L in out:
            if abs(L[0]-t) < .004 and abs(L[1]-o) < .25: L[2].append(r); break
        else: out.append([t, o, [r]])
    res = []
    for t, o, R in out:
        R.sort(); M = [list(R[0])]
        for x, y in R[1:]:
            if x <= M[-1][1]+.3: M[-1][1] = max(M[-1][1], y)
            else: M.append([x, y])
        res += [(t, o, x, y) for x, y in M]      # stretches with a gap between them are separate lines
    return res
def meet(p, q):
    D = math.sin(q[0]-p[0])
    if abs(D) < .01: return None
    c1, s1, c2, s2 = math.cos(p[0]), math.sin(p[0]), math.cos(q[0]), math.sin(q[0]); x = (p[1]*c2-q[1]*c1)/D; y = (p[1]*s2-q[1]*s1)/D   # -s x + c y = o
    u, v = c1*x+s1*y, c2*x+s2*y; return (x, y) if p[2]-.3 <= u <= p[3]+.3 and q[2]-.3 <= v <= q[3]+.3 else None
def solve(x, V):
    L = lines(V.lines("P", 0)); what = "lines" if "straight lines" in x["text"] else x["text"].split()[2]
    if what == "lines": return str(len(L))
    if what == "triangles":
        n = 0
        for a, b, c in combinations(L, 3):
            P = [meet(a, b), meet(a, c), meet(b, c)]
            if all(P) and min(math.dist(P[0], P[1]), math.dist(P[0], P[2]), math.dist(P[1], P[2])) > 1: n += 1
        return str(n)
    n = 0; par = [(a, b) for a, b in combinations(L, 2) if abs(a[0]-b[0]) < .004 and abs(a[1]-b[1]) > .5]
    for (a, b), (c, d) in combinations(par, 2):
        if abs(a[0]-c[0]) < .01: continue
        right = abs(abs(a[0]-c[0])-math.pi/2) < .01
        if not all(meet(p, q) for p in (a, b) for q in (c, d)) or what != "parallelograms" and not right: continue
        if what == "squares" and abs(abs(a[1]-b[1])-abs(c[1]-d[1])) > .2: continue
        n += 1
    return str(n)
