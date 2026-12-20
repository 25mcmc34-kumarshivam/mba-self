"""Closed shapes (circle, square, triangle, rectangle): drawing, and finding the regions by testing points."""
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
plt.rcParams["font.family"] = "DejaVu Sans"
def C(x, y, r): return ("c", x, y, r)
def R(x0, y0, x1, y1): return ("p", (x0, y0), (x1, y0), (x1, y1), (x0, y1))
def T(*pts): return ("p",)+pts
def inside(s, X, Y):
    if s[0] == "c": return (X-s[1])**2+(Y-s[2])**2 < s[3]**2
    P = s[1:]; sg = []
    for (x0, y0), (x1, y1) in zip(P, P[1:]+P[:1]): sg.append((x1-x0)*(Y-y0)-(y1-y0)*(X-x0) > 0)
    return np.all(sg, 0) | ~np.any(sg, 0)
def box(sh):
    xs, ys = [], []
    for s in sh:
        if s[0] == "c": xs += [s[1]-s[3], s[1]+s[3]]; ys += [s[2]-s[3], s[2]+s[3]]
        else: xs += [p[0] for p in s[1:]]; ys += [p[1] for p in s[1:]]
    return min(xs), max(xs), min(ys), max(ys)
def grid(sh, n=240):
    x0, x1, y0, y1 = box(sh); m = .05*max(x1-x0, y1-y0); X, Y = np.meshgrid(np.linspace(x0-m, x1+m, n), np.linspace(y0-m, y1+m, n)); return X, Y, np.stack([inside(s, X, Y) for s in sh])
def patterns(sh, small=.004):
    """the sets of shapes that really meet, read from the geometry"""
    X, Y, M = grid(sh); code = sum(M[i].astype(int) << i for i in range(len(sh))); v, c = np.unique(code, return_counts=True)
    return {frozenset(i for i in range(len(sh)) if k >> i & 1) for k, z in zip(v, c) if k and z > small*code.size*.1}
def centre(sh, pat):
    """roomiest point of one region"""
    X, Y, M = grid(sh, 200); m = np.ones(X.shape, bool)
    for i in range(len(sh)): m &= M[i] if i in pat else ~M[i]
    if not m.any(): return None
    k = np.pad(m, 1); d = np.zeros(X.shape); cur = k
    while cur.any():
        d += cur[1:-1, 1:-1]; n = cur.copy(); n[1:-1, 1:-1] = cur[1:-1, 1:-1] & cur[:-2, 1:-1] & cur[2:, 1:-1] & cur[1:-1, :-2] & cur[1:-1, 2:] & cur[:-2, :-2] & cur[2:, 2:] & cur[:-2, 2:] & cur[2:, :-2]
        n[0] = n[-1] = 0; n[:, 0] = n[:, -1] = 0; cur = n
    best = d >= d.max()-.5; return X[best].mean(), Y[best].mean(), d.max()*(X[0, 1]-X[0, 0])
def put(ax, sh, lw=1.1):
    for s in sh: ax.add_patch(Circle((s[1], s[2]), s[3], fill=False, lw=lw) if s[0] == "c" else Polygon(s[1:], fill=False, lw=lw))
    x0, x1, y0, y1 = box(sh); ax.set_xlim(x0-.08, x1+.08); ax.set_ylim(y0-.08, y1+.08); ax.set_aspect("equal"); ax.axis("off")
def strip(path, diagrams, letters="abcde"):
    fig, axs = plt.subplots(1, len(diagrams), figsize=(6.6, 1.35), dpi=200)
    for ax, d, l in zip(axs, diagrams, letters): put(ax, d, .9); ax.set_xlim(-1.28, 1.28); ax.set_ylim(-1.5, 1.08); ax.text(0, -1.38, f"({l})", fontsize=8, ha="center", va="center")
    fig.subplots_adjust(0, 0, 1, 1, .02); fig.savefig(path); plt.close(fig)
def numbers(path, sh, vals, names, size=(3.6, 3.1), fs=8.5):
    """vals: pattern -> text; names: (text, x, y, align) for every shape; every region gets its number"""
    fig, ax = plt.subplots(figsize=size, dpi=200); put(ax, sh)
    for p, v in vals.items():
        x, y, r = centre(sh, p); assert r > .07, ("region too small", p, r); ax.text(x, y, str(v), ha="center", va="center", fontsize=fs)
    for t, x, y, a in names: ax.text(x, y, t, ha=a, va="center", fontsize=fs, fontweight="bold")
    ax.set_xlim(*[f(ax.get_xlim()[i], *[n[1]+(0 if n[3] != ("left", "right")[1-i] else (-.0 if i else 0)) for n in names]) for i, f in ((0, min), (1, max))])
    fig.savefig(path, bbox_inches="tight", pad_inches=.06); plt.close(fig)
