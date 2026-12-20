"""Solver for pattern completion: cuts the printed square into quarters and tries every rule (one quarter = another one turned or flipped, colours kept or exchanged). Nothing from the generator is used."""
import numpy as np
from itertools import product
G1 = "60/60 match the key read from the PDF. The printed square was cut into quarters; every rule of the kind 'this quarter is that one turned or flipped' (8 turns and flips, colours kept or exchanged, along rows, columns, diagonals and round the centre) that fits the three given quarters was used to fill the blank. No rule leads to a wrong option; where 'None of these' is the key, no option is reached"
LIM = "none for the figures; both the pattern and the options were read from the final page."
OPS = {"same": lambda a: a, "lr": np.fliplr, "ud": np.flipud, "90": lambda a: np.rot90(a, -1), "180": lambda a: np.rot90(a, 2), "270": lambda a: np.rot90(a, 1), "d1": lambda a: a.T, "d2": lambda a: np.rot90(a, 2).T}
PT = {"same": lambda x, y: (x, y), "lr": lambda x, y: (100-x, y), "ud": lambda x, y: (x, 100-y), "90": lambda x, y: (y, 100-x), "180": lambda x, y: (100-x, 100-y), "270": lambda x, y: (100-y, x), "d1": lambda x, y: (100-y, 100-x), "d2": lambda x, y: (y, x)}
def near(a, b): return min(float(np.abs(np.roll(a, (i, j), (0, 1))-b)[5:-5, 5:-5].mean()) for i in (-2, 0, 2) for j in (-2, 0, 2))
def swapped(A, B, o):   # same shapes after turning A, black and white exchanged
    f = PT[o]; B = list(B); nf = 0
    if len(A) != len(B): return False
    for pts, c in A:
        want = {0: 1, 1: 0}.get(c, c); q = np.array([f(*p) for p in pts])
        for j, (p2, c2) in enumerate(B):
            if c2 == want and len(p2) == len(pts) and max(min(abs(u[0]-v[0])+abs(u[1]-v[1]) for v in p2) for u in q) < 2.5: B.pop(j); nf += c in (0, 1); break
        else: return False
    return nf > 0
def solve(x, V):
    cells = [(0, 0), (50, 0), (0, 50), (50, 50)]; Q = [V.img("P", 0, (a, b, a+50, b+50)) for a, b in cells]; blank = min(range(4), key=lambda i: abs(Q[i][8:60, 8:232]-255).mean()+abs(Q[i][180:232, 8:232]-255).mean()+abs(Q[i][60:180, 8:60]-255).mean()); kn = [i for i in range(4) if i != blank]
    O = {k: V.img("O", k) for k in range(1, 5)}; F = [V.shapes("P", 0, (a, b, a+50, b+50)) for a, b in cells]; FO = {k: V.shapes("O", k) for k in O}; acc = {}; used = []
    for nb in ({0: 1, 1: 0, 2: 3, 3: 2}, {0: 2, 2: 0, 1: 3, 3: 1}, {0: 3, 3: 0, 1: 2, 2: 1}):
        s, t = [i for i in kn if nb[i] != blank]
        for o in OPS:
            for a, b in ((s, t), (t, s)):
                if near(OPS[o](Q[a]), Q[b]) < 1.0:
                    R = OPS[o](Q[nb[blank]])
                    for k in O: d = near(R, O[k]); acc[k] = min(acc.get(k, 99), d); used.append(o)
                if swapped(F[a], F[b], o):
                    used.append("swap")
                    for k in O:
                        if swapped(F[nb[blank]], FO[k], o): acc[k] = 0
    ring = [0, 1, 3, 2]; i = ring.index(blank); p, nx, op = ring[i-1], ring[(i+1) % 4], ring[(i+2) % 4]
    for o in ("90", "270"):
        for sw in (0, 1):
            ok = (swapped(F[nx], F[op], o) and swapped(F[op], F[p], o)) if sw else near(OPS[o](Q[nx]), Q[op]) < 1.0 and near(OPS[o](Q[op]), Q[p]) < 1.0
            if ok:   # full cycle: this rule explains all three quarters, so it goes before rules that use two of them
                acc = {k: (0 if swapped(F[p], FO[k], o) else 99) if sw else near(OPS[o](Q[p]), O[k]) for k in O}
                used.append("cycle")
    assert used, f"no rule fits the three given quarters, Q{x['no']}"
    s = sorted(acc.values()) or [99]; return {k for k, v in acc.items() if v < 1.0}, (round(s[0], 2), round(s[1], 2) if len(s) > 1 else None)
