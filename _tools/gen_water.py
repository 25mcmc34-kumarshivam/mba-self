"""Topic 06 Water Image: 30 scenes x 2, the same scene kit as Mirror Image with other draws and the reflection below the figure."""
import gen_mirror as GM
from scenes import *
NAME = "Water Image"; SHORT = "water"; KIND = "N"; SIZES = (17.5, 17.5); FORMATS = "Arrows, arcs, grids, shading, shapes with parts, letters, digits and clocks. The water surface is horizontal, below the figure."
PATTERN = GM.PATTERN.replace("Q3, Q9 and Q13", "Q10 and Q22")
DIRS = {"N": "Select the correct water image of figure (X) from the figures (a) to (d). The water surface is horizontal, below the figure. If none of them is correct, choose 'None of these'."}
SEC = GM.SEC; Q = GM.PLAN
PLAN = {"E1": Q["E2"], "E2": Q["E1"], "E3": Q["E5"], "E4": ("flag with a white circle", one_flag), "E5": Q["M1"],
 "M1": ("three letters", letters), "M2": ("curved arrow round a flag", arcs), "M3": ("slanted lines in a grid", diag_grid), "M4": ("triangle with an upright line", tri_lines), "M5": ("strip with black parts and an arrow", strip), "M6": ("letters above an arrow", wordarrow), "M7": ("spiral with an arrow", spiral),
 "M8": ("two unequal arcs and a dot", arc_dots), "M9": ("rod with cross-bars", rungs), "M10": Q["M10"], "M11": Q["M8"], "M12": Q["M12"], "M13": Q["M13"], "M14": Q["M15"], "M15": Q["M7"], "M16": Q["M16"], "M17": ("two hands in a ring", hands2), "M18": Q["M18"], "M19": Q["M4"], "M20": Q["M2"],
 "D1": Q["D1"], "D2": Q["D2"], "D3": Q["D3"], "D4": Q["D4"], "D5": Q["D5"]}
NONE = {"E2": 1, "E5": 0, "M1": 1, "M4": 0, "M5": 1, "M8": 0, "M9": 1, "M13": 0, "M17": 1, "M19": 0, "D1": 1, "D4": 0}
PYQ_SIG = {10: {"k:prim", "n:5", "w:triangle", "w:lines", "w:arrow"}, 22: {"k:prim", "k:poly", "n:4", "w:box", "w:arm", "w:triangle"}}
def build(q): GM.build(q, PLAN, NONE, 1, "water")
