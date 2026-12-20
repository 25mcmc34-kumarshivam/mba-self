"""Solver for water images: flips the printed picture of (X) top to bottom and compares it with the printed options."""
import numpy as np, solve_mirror as S
G1 = S.G1.replace("left to right", "top to bottom"); LIM = S.LIM
def solve(x, V): return S.solve(x, V, np.flipud)
