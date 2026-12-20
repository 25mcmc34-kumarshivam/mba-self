"""MAH MBA CET 2024 Slot 1 (9 March 2024) Abstract Reasoning: PYQ data read from page images."""
PAPER = "MAH MBA CET 2024 · Slot 1 · Abstract Reasoning"
SOURCE = "MBA CET 2024 Slot 1 Abstract Reasoning.pdf (questions pp. 1–27, key p. 28, explanations pp. 29–32)"
LAB_N = ["2", "3", "1", "4", "5"]; LAB_L = ["(b)", "(c)", "(a)", "(d)", "(e)"]
DIR = {
 "analogy": ("Following question consists of two sets of figures. Figures A, B, C and D constitute the Problem Set while figures 1, 2, 3, 4 and 5 constitute the Answer Set. "
   "There is a definite relationship between figures A and B. Establish a similar relationship between figures C and D by selecting a suitable figure from the Answer Set that would replace the question mark (?) in fig (D).", LAB_N),
 "pair": ("In the following question, a related pair of figures (unnumbered) is followed by five other pairs of figures numbered as 1, 2, 3, 4 and 5. Out of the five numbered pairs, "
   "select the pair that has a relationship similar to that in the unnumbered pair.", LAB_N),
 "mirror": ("In following question, choose the correct mirror-image of the Fig. (X) from amongst the four alternatives (a), (b), (c) and (d) given along with it. "
   "If the correct mirror-image of the Fig. (X) is not there in the given alternatives (a), (b), (c) and (d) then choose option (e) None of these", LAB_L),
 "water": ("In following question, choose the correct water-image of the Fig. (X) from amongst the four alternatives (a), (b), (c) and (d) given along with it. "
   "If the correct water-image of the Fig. (X) is not there in the given alternatives (a), (b), (c) and (d) then choose option (e) None of these", LAB_L),
 "complete": ("In following question, select a figure from amongst the four alternatives (a), (b), (c) and (d), which when placed in the blank space of fig. (X) would complete the pattern. "
   "If the correct figure to complete the pattern of fig. (X) is not there in the given alternatives (a), (b), (c) and (d) then choose option (e) None of these.", LAB_L),
 "odd": ("In the following problem, out of the five figures marked (a), (b), (c), (d) and (e), four are similar in a certain manner. However, one figure is not like the other four. "
   "Choose the figure which is different from the rest.", LAB_L),
 "series4": ("Following question consists of four Problem Figures marked A, B, C and D and five Answer Figures marked 1, 2, 3, 4 and 5. "
   "Select a figure from amongst the Answer Figures which will continue the series established by the four Problem Figures.", LAB_N),
 "series5": ("The following question consists of five figures marked A, B, C, D and E (Problem Figures) followed by five other figures marked 1, 2, 3, 4 and 5 called the Answer Figures. "
   "Select a figure from amongst the Answer Figures which will continue the same series as established by the five Problem Figures.", LAB_N),
 "embed": ("In following question, you are given a fig. (X) followed by four alternative figures (a), (b), (c) and (d) such that fig. (X) is embedded in one of them. "
   "Trace out the alternative figure which contains fig. (X) as its part. If Fig. (X) is not embedded in the given alternatives (a), (b), (c) and (d) then choose option (e) None of these.", LAB_L),
}
TOPIC = {"analogy": "Figure Analogy", "pair": "Figure Analogy", "mirror": "Mirror Image", "water": "Water Image", "complete": "Pattern Completion",
         "odd": "Odd One Out", "series4": "Figure Series", "series5": "Figure Series", "embed": "Embedded Figure"}
# n, type, key, subtopic, difficulty, seconds, rule found by me, trap, page
R = [
(1,"analogy","A","A : B :: C : ?","medium",35,"Double frame becomes one dotted frame, the inner frame goes, the cross stays short, and the small mark moves to the opposite region. C's circle goes from top to bottom.","Fig 4 is identical except that the cross touches the dotted frame",1),
(2,"pair","D","pair with the same relation","hard",50,"II is I turned 180° with black and white exchanged. Pair 4 does exactly this.","Pair 5 is a top-bottom flip with colours exchanged, not a half turn",4),
(3,"mirror","A","arrows and markers","easy",25,"Left and right exchange: dot and cross move to the other side, arrowheads keep their height.","(d) has the dot on the right but the cross at the wrong height",5),
(4,"complete","B","missing quadrant","medium",35,"The figure is symmetric about its vertical centre line, so the blank is the mirror of the lower-left quarter.","(a) has the slant line rising the wrong way",6),
(5,"odd","D","bars on a rod","medium",40,"In four figures the cross-bar next to the black dot is horizontal. In (d) it is slanted.","Arrow directions and bar order also vary and attract attention",7),
(6,"odd","A","rotated pinwheel","hard",55,"All are rotations of one figure; on each 90° turn the black quarters of the hub must swap. In (b) the arms turned but the hub did not.","(b) and (e) look alike; only the hub shading differs",8),
(7,"pair","C","pair with the same relation","easy",25,"The outer shape is removed and the inner shape is drawn large, upright. Pair 1.","Pair 5 enlarges the inner shape but turns it upside down",9),
(8,"series4","E","parts change one by one","hard",55,"One triangle of the chain turns at each step in the order lower, middle, upper; next the lower triangle turns back.","Fig 4 turns the middle triangle instead of the lower one",9),
(9,"mirror","D","lines in a 2×2 grid","easy",15,"The two crossed cells go from top-left/bottom-right to top-right/bottom-left.","(b) and (c) have a single diagonal, not a cross",10),
(10,"water","C","arrow and hatching","medium",35,"Top and bottom exchange; left and right stay. The horizontal-lined triangle goes to the top, the arrow at the top points right.","(b) exchanges the hatching but not the arrows",11),
(11,"embed","B","outline inside a line figure","hard",60,"Outline (c) can be traced inside fig. (X) without turning it.","(a) has corners that meet no line of (X)",12),
(12,"series4","C","parts removed, parts added","medium",45,"One eighth of the wheel goes at each step (spoke first, then its arc) and one dot is added anticlockwise round the rim.","Figs 2 and 3 have the right number of dots but have lost the arc as well",14),
(13,"mirror","A","curved arrows","medium",30,"Arcs and arrows exchange left and right. The central arrow pointed down-left, so it now points down-right.","(d) is right except that the central arrow is reversed",15),
(14,"series5","A","marker moves round an open box","hard",60,"The black marker moves clockwise half a side each step, square at corners and semicircle at mid-sides; the end mark repeats after three figures and the tail bar changes its slant.","Figs 1 and 5 place the marker at the corner; Fig 4 has the wrong end mark",16),
(15,"complete","B","missing quadrant","medium",40,"The half-petals on the blank's edges must be black above and white at the left; the dot is at the outer corner, as in the opposite quarter.","(a) is right except that the dot is in the inner corner",17),
(16,"odd","C","comb with an arrow and a pin","hard",55,"In four figures the long tooth is third from the pin end; in (a) it is fourth.","Every figure is turned by a different angle, which hides the tooth count",18),
(17,"series5","B","three stacked symbols","hard",60,"The arrow keeps its direction for two figures, then reverses; Z changes to its mirror form each time; the U opens left, up, right in turn; the order of the stack repeats after four figures.","Fig 2 is right except for the arrow; Fig 4 is right except for the Z",19),
(18,"series5","E","outer cycle, inner always new","easy",30,"Outer shapes repeat triangle, circle, square. The inner symbol is always new, so the next is a square with an unused symbol.","Figs 2 and 4 are squares but reuse '?' and '×'",20),
(19,"analogy","C","A : B :: C : ?","hard",60,"The upper arm turns 45° clockwise, the lower arm 45° anticlockwise, and the flag and the semicircle change to the other side of their arms.","Fig 2 is right except that the semicircle is on the other side",21),
(20,"embed","C","outline inside a line figure","hard",60,"The outline is in (a) against the right edge, at the same size but turned 90° clockwise.","No option has it in the same position, so (e) looks right",22),
(21,"pair","E","pair with the same relation","medium",45,"II is one of the two equal elements of I, turned 90° clockwise. Pair 5.","Pair 1 turns the element anticlockwise",23),
(22,"water","C","box with projections","easy",25,"Top and bottom exchange and the side arm stays on the left.","(c) is the 180° turn: its arm has gone to the right",24),
(23,"odd","C","arcs round an open box","medium",45,"The arc facing the open side of the box opens towards the box in four figures. In (a) it opens away.","(a), (c) and (e) have the same four arcs; only the box differs",25),
(24,"complete","B","missing quadrant","medium",35,"The blank is the top-bottom mirror of the upper-left quarter: small bar at the top-left and a split peak at the bottom.","(a) is right except that the small bar is missing",26),
(25,"odd","A","chord and shaded cap","medium",40,"Four figures are rotations of one another. (b) is the mirror image.","All five look like plain rotations",27),
]
Q = []
for n, ty, key, sub, diff, t, rule, trap, pg in R:
    d, labs = DIR[ty]
    Q.append(dict(n=n, type=ty, dir="", stem=d, opts=labs, key=key, topic=TOPIC[ty], sub=sub, diff=diff, time=t, rule=rule, trap=trap, page=pg))
KEY_EXPL = {  # printed explanation vs figure
 2: "Printed explanation says 'flipped top-bottom with shading reversed'. That describes Pair 5, not the keyed Pair 4. The figures show a 180° turn with shading reversed; the key is right.",
 16: "Printed explanation says the arrowhead of (a) stops short of the hatched line. In the scan it touches in every figure. The real difference is the position of the long tooth; the key is right.",
 19: "Printed explanation says D is the mirror of A. That figure (flag on the right, semicircle on the left) is not among the options. The arm-by-arm rule gives Fig 1; the key is right.",
 20: "Printed explanation says the shape is in (a) 'at the same size and angle'. It is the same size but turned 90° clockwise; the key is right.",
 21: "Printed explanation says the element is turned 180°. It is turned 90° clockwise; the key is right.",
 11: "The direction says fig. (X) is embedded in an alternative. The drawing is the other way round: alternative (c) is embedded in (X).",
}
NOTES = ["All questions are scanned figures; they were read from enlarged page images. Pages 2, 3 and 13 are adverts and were ignored.",
 "Options are printed in a mixed order in every question: A = 2 or (b), B = 3 or (c), C = 1 or (a), D = 4 or (d), E = 5 or (e). Mark the letter, not the figure number.",
 "The explanation pages belong to this paper. The key is right for all 25 questions, but the printed reasoning does not fit the figure in Q2, Q16, Q19, Q20 and Q21."] + [f"Q{n}: {t}" for n, t in sorted(KEY_EXPL.items())]
