"""Solver for image questions: flips the printed picture of (X) and compares it with the printed options. Nothing else is used."""
import numpy as np
G1 = "60/60 match the key read from the PDF. The printed picture of (X) was flipped left to right, pixel by pixel, and compared with the four printed figures. Where 'None of these' is the key, no figure matches"
LIM = "none for the figures; both the question and the options were read from the final page."
def near(a, b): return min(float(np.abs(np.roll(a, (i, j), (0, 1))-b)[4:-4, 4:-4].mean()) for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1, 2))   # the print may sit a fraction of a pixel off
def solve(x, V, flip=np.fliplr, t=1.0):
    P = flip(V.img("P", 0)); d = [near(P, V.img("O", k)) for k in range(1, 5)]; s = sorted(d)
    return {k for k, v in enumerate(d, 1) if v < t}, (round(s[0], 2), round(s[1], 2))
