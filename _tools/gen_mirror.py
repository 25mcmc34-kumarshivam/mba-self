"""Topic 04 Mirror Image: 30 scenes x 2. 'None of these' is right in 12 questions."""
import random
import scenes as S
from scenes import *
SIZES = (17.5, 17.5); NAME = "Mirror Image"; SHORT = "mirror"; KIND = "N"; W = 0
PATTERN = "MAH-CET format, as in Q3, Q9 and Q13 of the paper: figure (X), four figures (a) to (d) and 'None of these'. Choices are printed in the paper's own order: (A) b, (B) c, (C) a, (D) d, (E) None of these."
FORMATS = "Arrows, arcs, grids, shading, shapes with parts, letters, digits and clocks. The mirror stands upright beside the figure."
DIRS = {"N": "Select the correct mirror image of figure (X) from the figures (a) to (d). The mirror is vertical. If none of them is correct, choose 'None of these'."}
SEC = {"easy": "One or two parts.", "medium": "CET level: several parts; one wrong detail in each wrong figure.", "difficult": "Many parts or letters; most wrong figures differ in one part only."}
PLAN = {"E1": ("arrow and one marker", arrow_dot), "E2": ("two letters", letters2), "E3": ("slanted lines in a grid", diag_grid), "E4": ("flag or key with a marker", one_flag), "E5": ("shaded cells in a 3 × 3 grid", shade_grid),
 "M1": ("two shapes in corners", two_corners), "M2": ("wheel with shaded parts", wheel), "M3": ("three letters", letters), "M4": ("clock without figures", clock), "M5": ("curved arrow round a flag", arcs), "M6": ("parallel slanted arrows with two shapes", cross_arrows), "M7": ("shape inside an open or closed outline", nested),
 "M8": ("three semicircles", semis), "M9": ("comb with teeth of different length", comb), "M10": ("zigzag line with two ends", zigzag), "M11": ("staircase with flag and circle", stairs), "M12": ("hatched shapes, arrow and dot", hatched), "M13": ("tall box with arm and inner shapes", machine), "M14": ("black petals and flag", petals),
 "M15": ("open line round an open box", octopen), "M16": ("dots in a square pattern", dots9), "M17": ("bent arrows", bent), "M18": ("four digits", digits), "M19": ("house with details", house), "M20": ("rod with two ends and a flag", rod_ends),
 "D1": ("four different corner shapes", corners4), "D2": ("five letters", letters5), "D3": ("three flags of different colour", flags3), "D4": ("letters mixed with digits", lettdig), "D5": ("shaded cells in a 4 × 4 grid", shade_grid4)}
NONE = {"E3": 1, "E4": 0, "M2": 1, "M5": 0, "M8": 1, "M10": 0, "M13": 1, "M16": 0, "M18": 1, "M20": 0, "D2": 1, "D3": 0}
PYQ_SIG = {3: {"k:prim", "k:poly", "k:cross", "n:4", "w:arrow", "w:dot", "w:cross", "arrows cross"}, 9: {"k:prim", "n:5", "w:cell"}, 13: {"k:prim", "k:arrow", "n:3", "w:arc", "w:arrow", "two arcs"}}


def build(q, plan=None, none=None, w=0, name="mirror"):
    for tid, (concept, sc) in (plan or PLAN).items():
        for v in (0, 1):
            g = random.Random(f"{name}-{tid}-{v}"); nn = (none or NONE).get(tid) == v; F, N, R, wrong = S.make(g, sc, w, nn, tid[0])
            q(tid, "N", concept, [("(X)", to_draw(F))], None if nn else to_draw(R), wrong, S.method(F, N, w)+(f" Every printed figure has a mistake. The correct {name} image is:" if nn else ""), sig=S.sig(F, N), show=[("correct", to_draw(R))] if nn else None)
