# QA_Report: MBA CET 2024 Slot 1 Quantitative Aptitude (1)

## PYQ transcription (Steps 1-2)

- 50 questions read visually from page images (question text is image-only).
- Re-solved in code (`_tools/verify_pyq_2024_s1_qa.py`): 50/50 match the official key. Mismatches: none.
- Misprint: Q35 says 'go 5 in stationary water' (unit km missing). Read as 5 km.
- Q19: option E (20) was easy to miss in the layout; it is present and is the key.
- Explanation pages (pp. 32-37) belong to a different paper (their Q1 is an AP sum, their Q41-45 a rent/tuition caselet). Not used.
- Ads on pp. 2, 3, 9 ignored.

## Topic19_Number_System (trial)

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate brute-force path, `_tools/qa_number_system.py`) | 60/60 match the key; exactly one option correct in each; 5 distinct options each |
| 2. Template check (digits → #) | max 2 questions per skeleton; none over 2 |
| 3. Similarity to PYQ stems | max 0.58 (Q29 vs PYQ Q14); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | 15 pages viewed as images: superscripts (11 found in text layer), fractions, tables, key and explanations display correctly; no cut-off text |

Problems found and fixed during QA:

- 5 stems were more than 60% similar to PYQ wording (e.g. 'Which one of the following numbers is divisible by 11?' vs PYQ Q34). Restructured: egg-carton count, 'leaves no remainder', rod lengths, n² + 1 ending in 0, 'exactly two factors'.
- Several first-choice numbers produced duplicate distractors or a non-unique digit pair (divisible by 72/88). Replaced with numbers that give one solution and five distinct options.
- One distractor formula for the bells question repeated the subject ('Three church bells three bells ring'); wording fixed.

## Topic17_DI

12 data sets × 5 questions: easy = table, pie (%); medium = 2 grouped bars, single bar, income/expenditure bars, 3 pies in degrees, pie (%) + ratio table; difficult = growth-rate line graph, pie (%) + ratio table.

| Gate | Result |
|---|---|
| 1. Re-solve (separate float code path, `_tools/qa_di.py`) | 60/60: exactly one option matches the key; 5 distinct options each. Stems, options and key read from the final PDF text; numbers re-solved from the chart data JSON, the same data the charts were drawn from |
| 2. Template check (digits → #) | max 1 per skeleton |
| 3. Similarity to PYQ stems | max 0.59 (Q34 vs PYQ Q45); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | 21 pages viewed: every chart value labelled, each set (chart + 5 Qs) on one page, key and explanations fine |

Limitation: chart values exist only as images, so gate 1 cannot read them from the PDF text. It recomputes from the stored chart data; the charts were checked by eye against that data.

Problems found and fixed during QA:

- 6 stems were 0.60–0.74 similar to PYQ DI wording ("By what percentage…", "ratio of the average…"). Reworded.
- 3 distractors collided with other options (yield, IT/Sales staff, unit options). Replaced with other named errors.
- Line-graph labels overlapped the lines and the minus sign rendered as a hyphen; labels moved and boxed, true minus used.
- A set's last question spilled onto a near-empty page; pies shrunk and each set starts on a new page.

## Topic01_Simplification

Pattern: PYQ Q17, Q25, Q33 (3 marks): find-the-missing-term with 4-digit numbers, a decimal word problem (cloth cut into pieces) and a product with a power (112 × 5⁴). Medium questions use BODMAS, roots, powers, fractions, recurring decimals and algebraic identities in new structures; options are close whole numbers.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.579 (Q8 vs PYQ Q33); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 15 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Gate 1 re-solves with exact fractions, so no rounding can hide a wrong key.

## Topic02_Ratio_and_Proportion

Pattern: PYQ Q4 and Q13 (2 marks): money divided in a three-term ratio and then re-divided, and a pass : fail ratio that changes when some candidates move; options are amounts and ratios. Medium questions use ratio combining, proportionals, income/expenditure, coins, componendo–dividendo and changes to both terms.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.583 (Q30 vs PYQ Q38); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Duplicate options in two items fixed by adding named-error distractors.

## Topic03_Ages

Pattern: PYQ Q6 and Q32 (2 marks): a chained relation (operations on one age give another) and a constant-difference 'n years ago k times' problem; options in years. Medium questions use these two ideas in new structures, plus ratio-shift, sum/product and average-of-family questions that CET asks in other slots.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.589 (Q29 vs PYQ Q32); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic04_Partnership

Pattern: PYQ Q5 and Q40 (2 marks): profit-sharing ratio when partners join late or add/withdraw capital mid-way; options are three-term ratios with near-miss values. Medium questions use capital × time in new structures (unknown time, unknown capital, working-partner commission, charity first, grazing rent).

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.481 (Q51 vs PYQ Q38); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic05_Percentage

Pattern: PYQ Q7 and Q8 (2 marks): 'a number exceeds p% of itself by k' and an expression whose value is matched to options written as 'x percent of y'. Medium questions use base changes, successive changes, elections, pass marks, consumption and error questions; options are numbers, percentages and 'x percent of y'.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.539 (Q27 vs PYQ Q47); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic06_Profit_and_Loss

Pattern: PYQ Q9, Q15, Q26 (3 marks): overall profit % when lots are sold at different margins, 'sell n items for Rs a at a loss — how many for Rs b to gain', and 'two buying rates, one selling rate, total gain → quantity'. Medium questions use these ideas in new structures plus false weights, equal selling prices, price gaps and chains of resale.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.589 (Q43 vs PYQ Q9); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M17 (gain from goods): the first version computed gain on the wrong base; fixed to gained/sold. M8 reworded (too close to a PYQ stem).

## Topic07_Discount

Pattern: No pattern in this paper: 2024 Slot 1 QA has no discount question. This set follows the syllabus and the usual CET level: marked price, single and successive discounts, mark-up with discount, 'buy x get y free' and the discount that still leaves a profit.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.469 (Q43 vs PYQ Q9); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic08_Simple_Interest

Pattern: PYQ Q36 (2 marks): present worth of a sum due after some years at simple interest. Medium questions use present worth / true discount in new structures plus the core SI relations: amount after two periods, rate changes, doubling time, split investments and instalments.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.596 (Q20 vs PYQ Q36); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- E1, E2, M2 reworded (similarity over 0.60). M17 rebuilt on the instalment formula x = T(100 + 2r)/(200 + r).

## Topic09_Compound_Interest

Pattern: PYQ Q3 (2 marks): compound interest for a part-year period with quarterly compounding (rate per quarter, number of quarters). Medium questions use half-yearly/quarterly compounding, CI − SI gaps, amounts after two periods, rate from growth and equal instalments, with clean powers.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.591 (Q25 vs PYQ Q36); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Seven stems reworded (similarity over 0.60). One answer (Rs 56,243.20) replaced by clean numbers.

## Topic10_Average

Pattern: PYQ Q10 and Q28 (2 marks): required average for the remaining period, and a new member raising the average (answer with units: items, kg). Medium questions use total = average × count in new structures: replacement, wrong entry corrected, overlapping groups, weighted groups, innings and consecutive numbers.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.569 (Q16 vs PYQ Q42); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic11_Mixture_and_Alligation

Pattern: PYQ Q24 (2 marks): two grades mixed and the mixture sold at a price that includes a profit; find the mixing ratio (remove the profit first, then alligate). Medium questions use alligation of prices, concentrations and speeds, replacement (draw-and-refill), and mixing two mixtures.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.485 (Q15 vs PYQ Q28); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M17 first gave a 0 : 1 answer; parameters changed.

## Topic12_Time_and_Work

Pattern: PYQ Q18 (2 marks): man-hours with a relative efficiency (B is a fraction as efficient as A, works different hours per day). Medium questions use efficiency ratios, hours-per-day changes, M1D1H1 = M2D2H2, joining/leaving workers and wages shared by work done.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.534 (Q13 vs PYQ Q18); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M1 restructured (asks hours per day): the first version was PYQ Q18 with new numbers.
- Nine items re-parameterised so every answer is a whole number or common fraction.

## Topic13_Pipe_and_Cistern

Pattern: PYQ Q12 (2 marks): a set of identical filling pipes and emptying pipes; given the time to fill with all open, find how many are of each kind. Medium questions use net rates with inlets and leaks, pipes opened or closed part-way, capacity from flow rates and pipes compared by efficiency.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.496 (Q6 vs PYQ Q35); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M8 (leak capacity) was physically impossible and its solver repeated the same wrong formula, so gate 1 did not catch it. Rewritten with a brute-force solver; lesson: solvers now search, never restate the formula.

## Topic14_Time_Speed_Distance

Pattern: PYQ Q16 (2 marks): ratio of speeds when distance and time are both scaled (speed = distance ÷ time). Medium questions use speed ratios from distance/time changes, average speed, late/early arrival, relative speed (meeting and overtaking) and unit conversion.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.475 (Q22 vs PYQ Q35); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M13 answer given in minutes; four items re-parameterised for clean answers.

## Topic15_Problem_on_Trains

Pattern: PYQ Q29 (2 marks): from a platform crossing (platform length, time, speed in km/h) find the train's length and then its time to pass a pole. Medium questions use poles, platforms, bridges, men walking, two trains in the same or opposite direction and km/h ↔ m/s conversion.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.507 (Q9 vs PYQ Q29); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- D5 replaced by the 'platform equal to the train → 2t' trap; M9 solver searches a 0.1 m/s grid.

## Topic16_Boat_and_Stream

Pattern: PYQ Q35 (2 marks): upstream and downstream speeds found from distance ÷ time (one leg in minutes), then still-water speed and a time in still water. Medium questions use u = b − s and d = b + s in both directions, round trips, stream speed from times and average speed.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.588 (Q7 vs PYQ Q35); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M1 restructured: the first version was PYQ Q35 with new numbers (similarity 0.63).

## Topic18_DS

Pattern: No pattern in this paper: the 2024 Slot 1 QA paper asked no data-sufficiency question. The set follows the syllabus: a question with two statements, answered with the standard five codes, over equations, ages, numbers, divisibility, averages, profit, interest, work, speed and geometry. Hidden traps: integers, signs, and statements that only look new.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.477 (Q17 vs PYQ Q29); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 22 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Options are the five standard codes in fixed order, so the key follows the content: 12 questions per code, order shuffled until no letter runs three times.
- Gate 1 enumerates every case the stem allows (integers in a range) and tests whether each statement fixes the answer. It caught M13 (a principal grid that was too coarse made Statement I look sufficient).

## Topic20_Algebra

Pattern: PYQ Q22 and Q39 (1–2 marks): a number put through operations (double, add, treble) equal to a value, and a two-item purchase ax + by = total with whole-number counts. Medium questions use linear equations in one and two variables, positive-integer solutions, consecutive numbers, digit problems, simple quadratics and sum/product of roots.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.551 (Q36 vs PYQ Q22); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- M1 and M20 reworded (similarity 0.68 to PYQ Q22 and 0.68 to PYQ Q38).

## Topic21_Geometry

Pattern: No pattern in this paper: the 2024 Slot 1 QA paper asked no geometry question. The set follows the syllabus: angles and parallel lines, triangles (angle sum, exterior angle, Pythagoras, similarity, special triangles), polygons, circles (chords, tangents, angles in a semicircle) and coordinate distance.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.595 (Q15 vs PYQ Q44); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Two answers with irregular decimals (arc 14.67 cm, altitude 9.6 cm) re-parameterised.

## Topic22_Mensuration

Pattern: No pattern in this paper: the 2024 Slot 1 QA paper asked no mensuration question. The set follows the syllabus: perimeter and area of rectangles, squares, triangles, circles, paths and sectors; volume and surface area of cubes, cuboids, cylinders, cones and spheres; melting and recasting; percentage change in area.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.477 (Q4 vs PYQ Q19); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 15 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic23_Trigonometry

Pattern: No pattern in this paper: the 2024 Slot 1 QA paper asked no trigonometry question. The set follows the syllabus: standard-angle values, ratios from one given ratio, identities, complementary angles, and heights and distances (elevation, depression, shadows, ladders).

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.6 (Q6 vs PYQ Q33); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 15 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Option comparison now keeps √, π and the minus sign, so '√3/2' and '3/2' (or '−1/2' and '1/2') can no longer count as the same answer.

## Topic24_Number_Series

Pattern: PYQ Q1, Q20, Q37 (3 marks): 'find the wrong number' in a 7–8 term series; the options are terms of the series. Rules used: ÷ by decreasing numbers, ÷ 4 with a planted error, ×2 + 1 / ×3 + 1 alternation. Medium questions: 10 wrong-term and 10 missing-term series with new rules (×a ± b, growing differences, n² / n³ ± k, alternating operations, Fibonacci-type, prime gaps).

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (by rule) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.46 (Q17 vs PYQ Q20); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 14 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Gate 2 is checked by rule (series type), not by digits, since every series stem is digits only.

## Topic25_Clock

Pattern: PYQ Q2 and Q30 (2 marks): counting hand positions (right angles in a day) and a watch that gains a fixed amount per interval; options are counts and clock times ('11 : 36 a.m.'). Medium questions add angles at a given time, coincide/opposite/right-angle times between two hours, faulty clocks (gain/loss per day), mirror images and striking clocks.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.589 (Q2 vs PYQ Q2); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 17 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.

## Topic26_Calendar

Pattern: No pattern in this paper: the 2024 Slot 1 QA paper asked no calendar question. The set follows the syllabus: odd days, leap years, the day of the week for a date, repeating calendars and day counts across months.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.557 (Q53 vs PYQ Q2); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 16 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Gate 1 uses Python's calendar (datetime), separate from the odd-day reasoning in the explanations. It caught D5: a 7-year gap can be 0 odd days across 1900, so the question now names the years.

## Topic27_Probability

Pattern: PYQ Q11 and Q23 (1–2 marks): a single card from a 52-card pack meeting an either/or condition, and two balls drawn together from a bag of three colours, both of one colour (nCr ÷ nCr). Medium questions use cards, dice, coins and bags with 'or', 'and', 'at least one' and complement.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.576 (Q58 vs PYQ Q23); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 15 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Card and bag stems reworded into new situations (similarity up to 0.68 to PYQ Q11 and Q23). Gate 1 enumerates every draw.

## Topic28_Permutation_and_Combination

Pattern: PYQ Q31 (2 marks): choose a committee from two groups with an 'at least' condition, adding the cases case by case (nCr × nCr). Medium questions use selection with conditions, arrangements of letters and people, digits, together/apart rules and the factorial basics.

| Gate | Result |
|---|---|
| 1. Re-solve from final PDF text (separate SOLVE code path: search or enumeration, not the generator's formula) | 60/60 match the key; fails: 0 |
| 2. Template check (digits → #) | max 2 per skeleton; over 2: 0 |
| 3. Similarity to PYQ stems | max 0.523 (Q23 vs PYQ Q2); over 0.60: 0 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2; decimal give-aways 0 |
| 5. Rendered pages | 15 pages; spot-checked as images |

Result: PASS. Wrong options: every one is a named error. Where a whole-number answer needed more, 'slipped by k' options (the answer ± k) were added and are named as such in the explanations.
- Gate 1 enumerates every arrangement or selection with itertools.

