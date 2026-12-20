# QA_Report: MBA CET 2024 Slot 1 Abstract Reasoning

## PYQ transcription (Steps 1-2)

- 25 questions, all scanned figures, read from enlarged page images. Adverts on pp. 2, 3 and 13 ignored.
- Second solution (`_tools/verify_pyq_2024_s1_ar.py`): 25/25 match the official key. Mismatches: none.
- How it was solved: Q3, Q4, Q9, Q10, Q13, Q22 and Q24 by flipping the scanned figure in code and comparing pixels with each option. Q11 was traced by eye only. Q20 was traced by eye and the outline tested on the pixels. The other 16 were read by eye, entered as data and solved by rule in code, so they depend on my reading of the figure.
- Q10 is the closest pixel result (0.96 against 0.94); arrows and hatching confirm option (a).
- The explanation pages belong to this paper. No unreadable parts.

Printed explanations or directions that do not fit the figure (the key is still right):

- Q2: Printed explanation says 'flipped top-bottom with shading reversed'. That describes Pair 5, not the keyed Pair 4. The figures show a 180° turn with shading reversed; the key is right.
- Q11: The direction says fig. (X) is embedded in an alternative. The drawing is the other way round: alternative (c) is embedded in (X).
- Q16: Printed explanation says the arrowhead of (a) stops short of the hatched line. In the scan it touches in every figure. The real difference is the position of the long tooth; the key is right.
- Q19: Printed explanation says D is the mirror of A. That figure (flag on the right, semicircle on the left) is not among the options. The arm-by-arm rule gives Fig 1; the key is right.
- Q20: Printed explanation says the shape is in (a) 'at the same size and angle'. It is the same size but turned 90° clockwise; the key is right.
- Q21: Printed explanation says the element is turned 180°. It is turned 90° clockwise; the key is right.

## Topic01_Figure_Series (trial)

30 rules x 2 questions; 30 questions with four problem figures and 30 with five.

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the problem figures, finds the rule of every element, draws its own next figure and compares it with the five answer figures cut from the final PDF. Worst match to the key 0.04 (0 = identical); nearest wrong figure 1.46. If two simple rules gave different answers, the question would fail |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ series questions (by rules and elements, since stems are only directions) | max 0.29 (Q45 vs PYQ Q14); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 18 pages viewed as images; no cut-off text or wrong symbols. Every pair of answer figures differs visibly (smallest difference 2.26, Q41) |

Limit of gate 1: the solver reads the stored data of the problem figures, not the printed picture of them. The answer figures are compared as printed.

Problems found and fixed during QA:

- Tail strokes on the arrow questions (Q41, Q48) were too small to tell apart; drawn larger.
- In Q44 the triangle on the rod pointed in or out without any rule; it now always points outwards.
- Nested shapes crossed each other (Q38) and the marker touched the polygon (Q60); sizes changed.
- The line of choices stood directly under figures A-E and could be misread; it now starts with 'Choices:'.
- In Q53 and Q58 a cycle of 3 and a cycle of 4 both fitted the shading of one symbol. The shading is fixed by the place in the stack, which leaves one answer; the solver now checks this link.

## Topic02_Figure_Analogy

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. A separate solver lists every simple rule that fits the given change (970 readings in all, up to 36 for one option), draws the results and compares them with the options cut from the final PDF. Only the keyed option is ever reached. Worst match to the key 0.01 (0 = identical); nearest wrong option 1.26 (Q59) |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | max 0.5 (Q49 vs PYQ Q21); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 18 pages viewed as images; smallest difference between two options 2.1 (Q23) |

Limit of gate 1: the solver reads the stored data of the question figures, not the printed picture of them. The options are compared as printed.

Formats as in the paper (2 : 3): 24 questions A : B :: C : ?, 36 questions 'pair with the same relation'.

Problems found and fixed during QA:

- In 13 questions a second reasonable rule also led to a wrong option (for example 'the shape always becomes a pentagon', or a diagonal mirror instead of a turn). The figures were changed until only the keyed option fits.
- The answer letters ran in the same order as in Topic 01; every topic now has its own shuffle.
- Shapes that touched or crossed were made smaller; the innermost of three nested shapes was made larger.

## Topic03_Odd_One_Out

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key read from the PDF. A separate property search measures counts, shapes, colours, directions, places, order and turned copies in all five figures and lists every property that four share and one lacks (175 found, up to 7 in one question). All of them point to the keyed figure. The 6 rotation questions (Q17, Q24, Q25, Q40, Q58, Q60) were also solved from the printed pixels alone |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | max 0.29 (Q44 vs PYQ Q16); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 18 pages viewed as images; smallest difference between two options 3.19 (Q41) |

Limit of gate 1: except for the rotation questions, the search reads the stored data of the figures, not the printed picture. The same search was used while building, to reject figures with a second possible answer, so it cannot show a property that is not on its list.

Problems found and fixed during QA:

- Only one figure had its circle on the left side (Q54), which gave a second possible answer. The search now also tests left, right, upper and lower half and shapes shared by four figures; the questions concerned were redrawn.
- The inner pentagon could hardly be read inside its triangle (Q19, Q49); sizes changed.
- Arrows, flags and stacked shapes that touched each other (Q33, Q36, Q45, Q50) were made smaller.

## Topic04_Mirror_Image

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key read from the PDF. The printed picture of (X) was flipped left to right, pixel by pixel, and compared with the four printed figures. Where 'None of these' is the key, no figure matches |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | max 0.5 (Q18 vs PYQ Q13); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 20 pages viewed as images; smallest difference between two options 1.83 (Q43) |

Limit of gate 1: none for the figures; both the question and the options were read from the final page.

Formats as in the paper: figure (X), four figures and 'None of these'. 'None of these' is right in 12 of 60 questions, so that all letters are equally frequent; in this paper it was never the key.

Problems found and fixed during QA:

- Some wrong figures had parts lying on top of each other, which gave them away. Such figures are now rejected.
- Two scenes were too close to questions of the paper (a double curved arrow, crossing arrows with a dot and a cross); they were replaced.
- Letters were printed in lower case in some explanations; corrected.

## Topic06_Water_Image

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key read from the PDF. The printed picture of (X) was flipped top to bottom, pixel by pixel, and compared with the four printed figures. Where 'None of these' is the key, no figure matches |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | max 0.36 (Q28 vs PYQ Q22); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 20 pages viewed as images; smallest difference between two options 2.23 (Q20) |

Limit of gate 1: none for the figures; both the question and the options were read from the final page.

Formats as in the paper: figure (X), four figures and 'None of these'. 'None of these' is right in 12 of 60 questions, so that all letters are equally frequent; in this paper it was never the key.

Problems found and fixed during QA:

- Some wrong figures had parts lying on top of each other, which gave them away. Such figures are now rejected.
- The hatched triangles and the box with an arm were too close to Q10 and Q22 of the paper; both scenes were redesigned.
- Letters were printed in lower case in some explanations; corrected.

## Topic05_Pattern_Completion

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key read from the PDF. The printed square was cut into quarters; every rule of the kind 'this quarter is that one turned or flipped' (8 turns and flips, colours kept or exchanged, along rows, columns, diagonals and round the centre) that fits the three given quarters was used to fill the blank. No rule leads to a wrong option; where 'None of these' is the key, no option is reached |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | max 0.38 (Q40 vs PYQ Q15); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 23 pages viewed as images; smallest difference between two options 3.41 (Q56) |

Limit of gate 1: none for the figures; both the pattern and the options were read from the final page.

Formats as in the paper: a square with one blank quarter, four small figures and 'None of these' (right in 12 of 60). Rules: mirror across the upright line, the level line or both, quarter turns, half turn, repeated squares, and black/white exchange.

Problems found and fixed during QA:

- Some wrong figures had lost their main lines and were nearly blank, so they could be rejected at a glance; replaced by closer mistakes.
- Parts called 'lower' or 'upper' were no longer lower or upper after a turn; they are now named by what they stand next to.
- A quarter-turn pattern can also be read as 'right square = left square turned', which gives another figure. That figure is never printed as an option.

## Topic07_Embedded_Figure

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key read from the PDF. The lines of the outline and of the large figures were read from the printed page; the outline was moved over each figure in half steps and in all four turns, and a place counts only if every side is covered by printed lines. Exactly one figure passes, or none where 'None of these' is the key |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | max 0.5 (Q32 vs PYQ Q20); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 26 pages viewed as images; smallest difference between two options 4.25 (Q9) |

Limit of gate 1: none for the figures; all lines were read from the final page. Outlines turned over are not accepted, as the directions say.

Two formats, as in the paper: find the figure that contains the outline (45 questions, as Q20) and find the outline that is contained in the figure (15 questions, as Q11). 'None of these' is right in 12 of 60. The directions say that the outline may be turned but is not turned over.

Problems found and fixed during QA:

- Only wrong figures had loose line ends, which gave them away; some correct figures now have one too.
- The same outline was shown twice in the same position in a few pairs; the second one is now turned or mirrored.
- Two outlines had too few close look-alikes for the second format and were used in the first format only.

## Topic08_Figure_Matrix

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key read from the PDF. The eight printed cells were first compared with the stored figure data. Then every rule of a fixed list (same along a line, same three in each line, equal steps, first ± second, joined, common, cancelled, taken away; rows and columns) was tried on every attribute. In each question the rules that fit the two complete lines lead to one single figure, and it is the keyed one |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | this paper has no question of this type, so there is nothing to copy |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 22 pages viewed as images; smallest difference between two options 2.65 (Q45) |

Limit of gate 1: the rules are tried on the stored data of the cells, after checking that the printed cells show that data. The rule list has the usual textbook rules; a reader could think of an unusual rule that is not on it.

This paper has no question of this type, so the set has no pattern from this paper. It uses the paper's style of one problem figure with five answer figures and the option order 2, 3, 1, 4, 5.

Problems found and fixed during QA:

- Seven shapes in one cell touched each other; their places were changed.
- The easy flag questions had turns of 135°; now 45° or 90° only.
- Clumsy rule sentences in the explanations were rewritten.

## Topic09_Figure_Counting

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The lines were read from the printed figure, pieces on one straight line were joined, and the figures were counted from the lines: three lines that meet in three places and cover the sides make a triangle, two pairs of parallel lines make a parallelogram, rectangle or square. The building program counts in another way, from corner points. Both counts agree in all questions |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | this paper has no question of this type, so there is nothing to copy |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 20 pages viewed as images |

Limit of gate 1: none; figure, question and options were read from the final page.

This paper has no question of this type, so the set has no pattern from this paper. It uses the standard exam form: one line figure and five numbers.

Problems found and fixed during QA:

- Two questions had the same figure (drawn by two different recipes), and two more were nearly the same. Both were replaced, and the count by size is now different for every figure.
- One medium figure (56 triangles) was too hard for 45 seconds and was made simpler.
- Figures have no box around them, because a box could be counted as a square.

## Topic10_Dice_and_Cube

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. Views: the labels were read from the printed faces, all 720 ways to label a dice were tried, and every dice that fits all views gives the same answer. Open dice: read from the page and folded with vectors. Painted cubes and stacks: the unit faces were read from the printed figure, the solid was rebuilt and every small cube was checked one by one. The building program works in another way (rolling a dice, formulas) |
| 2. Template check (by rule, because the wording is the same in every question) | max 2 questions per rule |
| 3. Similarity to the PYQ questions of this type (by parts and changes) | this paper has no question of this type, so there is nothing to copy |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 20 pages viewed as images |

Limit of gate 1: which faces are painted is read from the wording by key words; everything else is read from the figure.

This paper has no question of this type, so the set has no pattern from this paper. It uses the standard exam forms: views of a dice, open dice, painted cubes and cube stacks.

Problems found and fixed during QA:

- One planned question type was impossible (two common faces in the same places fix the whole dice); it was replaced by two common faces in different places.
- The top number of the dice towers, which the answer needs, was too small; the towers were drawn again.
- One question stood alone on a page; the figures were made a little smaller.
