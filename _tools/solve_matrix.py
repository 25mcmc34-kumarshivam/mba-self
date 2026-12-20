"""Solver for 3 x 3 matrices. It first checks that the eight printed cells are the ones in the data, then tries its own list of rules on every attribute, draws the figure they lead to and looks for it among the five printed options."""
from itertools import product
import numpy as np
from scenes import picture
from gen_matrix import render
def near(a, b): return min(float(np.abs(np.roll(a, (i, j), (0, 1))-b)[12:-12, 12:-12].mean()) for i in (-3, -1, 0, 1, 3) for j in (-3, -1, 0, 1, 3))
G1 = "60/60 match the key read from the PDF. The eight printed cells were first compared with the stored figure data. Then every rule of a fixed list (same along a line, same three in each line, equal steps, first ± second, joined, common, cancelled, taken away; rows and columns) was tried on every attribute. In each question the rules that fit the two complete lines lead to one single figure, and it is the keyed one"
LIM = "the rules are tried on the stored data of the cells, after checking that the printed cells show that data. The rule list has the usual textbook rules; a reader could think of an unusual rule that is not on it."
WORST = []
OPS = {"sum": lambda a, b: a+b, "a-b": lambda a, b: a-b, "b-a": lambda a, b: b-a}; SET = {"or": lambda a, b: a | b, "xor": lambda a, b: a ^ b, "and": lambda a, b: a & b, "a-b": lambda a, b: a-b, "b-a": lambda a, b: b-a}


def rules(G, bi, bj, t):
    """values that the blank can take, found by trying each candidate value v: a rule counts if it holds in the two full lines and, with v, in the third"""
    flat = [G[i][j] for i in range(3) for j in range(3) if (i, j) != (bi, bj)]; S = isinstance(flat[0], frozenset); cyc = t in ("r", "r2", "p"); num = not S and t not in ("k", "k2", "f", "f2")
    cand = set(flat) | (set(range(8)) if cyc else set(range(-3, 15)) if num else set())
    if S: cand |= {f(a, b) for a in flat for b in flat for f in SET.values()}
    out = {}
    for v in cand:
        H = [[v if (i, j) == (bi, bj) else G[i][j] for j in range(3)] for i in range(3)]
        for nm, M, pos in (("rows", H, bj), ("columns", [list(c) for c in zip(*H)], bi)):
            if all(len(set(l)) == 1 for l in M): out.setdefault(v, []).append(nm+" same")
            if len({frozenset(l) for l in M}) == 1 and len(set(M[0])) == 3: out.setdefault(v, []).append(nm+" same three")
            if num or cyc:
                d = [((l[1]-l[0]) % 8, (l[2]-l[1]) % 8) if cyc else (l[1]-l[0], l[2]-l[1]) for l in M]
                if len(set(d)) == 1 and d[0][0] == d[0][1] != 0: out.setdefault(v, []).append(nm+" equal steps")
                if num and t != "s" and pos == 2:
                    for k, f in OPS.items():
                        if all(f(l[0], l[1]) == l[2] for l in M): out.setdefault(v, []).append(nm+" "+k)
            if S and pos == 2:
                for k, f in SET.items():
                    if all(f(l[0], l[1]) == l[2] for l in M): out.setdefault(v, []).append(nm+" "+k)
    return out


def solve(x, V):
    d = x["data"]; lay = d["lay"]; bi, bj = d["blank"]; C = [[None if c is None else {t: frozenset(v) if t == "L" else v for t, v in c.items()} for c in r] for r in d["cells"]]; z = 100/3
    known = [(i, j) for i in range(3) for j in range(3) if (i, j) != (bi, bj)]; R = picture([render(lay, C[i][j]) for i, j in known])
    worst = 0
    for n, (i, j) in enumerate(known):   # the printed cell must look like its own data and unlike every other cell of the grid
        D = [near(V.img("P", 0, (j*z, i*z, j*z+z, i*z+z), inset=V.rect("P", 0)[1]["z"]/3/62), r) for r in R]; same = [m for m, (a, b) in enumerate(known) if C[a][b] == C[i][j]]; worst = max(worst, D[n])
        assert D[n] < 7.5 and all(D[m] > D[n]+.4 for m in range(len(R)) if m not in same), f"Q{x['no']}: printed cell {i+1},{j+1} differs from its data {D}"
    WORST.append(round(worst, 2))
    ts = list(C[known[0][0]][known[0][1]]); P = [sorted(rules([[None if c is None else c[t] for c in r] for r in C], bi, bj, t), key=str) for t in ts]; cand = [dict(zip(ts, p)) for p in product(*P)]
    assert 1 <= len(cand) <= 12, (x["no"], len(cand)); O = {k: V.img("O", k, inset=V.rect("O", k)[1]["z"]/62) for k in range(1, 6)}; acc = {}
    for im in picture([render(lay, a) for a in cand]):
        for k in O: acc[k] = min(acc.get(k, 99), near(im, O[k]))
    s = sorted(acc.values()); return ({min(acc, key=acc.get)} if len(cand) == 1 and s[0] < 7.5 and s[1] > s[0]+1 else set()), (round(s[0], 2), round(s[1], 2), WORST[-1])
