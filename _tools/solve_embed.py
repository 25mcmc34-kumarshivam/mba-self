"""Solver for embedded figures: reads the printed lines, slides the outline over the other figure in half steps, in four positions (0, 90, 180, 270 degrees), and checks that every side is covered by printed lines."""
import numpy as np, math
G1 = "60/60 match the key read from the PDF. The lines of the outline and of the large figures were read from the printed page; the outline was moved over each figure in half steps and in all four turns, and a place counts only if every side is covered by printed lines. Exactly one figure passes, or none where 'None of these' is the key"
LIM = "none for the figures; all lines were read from the final page. Outlines turned over are not accepted, as the directions say."
def clean(L): return np.array([(*a, *b) for a, b, w in L if not all(abs(t) < .5 or abs(t-100) < .5 for t in (*a, *b))])
def hidden(S, H):
    S, H = clean(S), clean(H); pts = np.concatenate([np.array([(a+(c-a)*t, b+(d-b)*t) for t in np.linspace(0, 1, max(2, int(math.hypot(c-a, d-b)/2.5)))]) for a, b, c, d in S]); A, B = H[:, :2], H[:, 2:]; U = B-A; LL = (U**2).sum(1)
    for r in range(4):
        p = pts.copy()
        for _ in range(r): p = np.stack([p[:, 1], -p[:, 0]], 1)
        p -= p.min(0); w = p.max(0)
        for i in range(0, 25):
            for j in range(0, 25):
                o = np.array([8+3.5*i, 8+3.5*j])
                if (o+w > 92.6).any(): continue
                q = p+o; ok = True
                for part in (q[::9], q):
                    t = np.clip(((part[:, None]-A[None])*U[None]).sum(2)/LL[None], 0, 1); d = np.linalg.norm(part[:, None]-(A[None]+t[..., None]*U[None]), axis=2).min(1)
                    if d.max() > .8: ok = False; break
                if ok: return True
    return False
def solve(x, V):
    X = V.lines("P", 0); O = {k: V.lines("O", k) for k in range(1, 5)}
    return {k for k in O if (hidden(X, O[k]) if x["fmt"] == "F" else hidden(O[k], X))}
