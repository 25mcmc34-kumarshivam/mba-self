"""Logical Reasoning topic list = the syllabus Reasoning list without the four figure topics (Figure Matrix, Figure Counting, Dice and Cube, Abstract Reasoning), which have sets under the Abstract Reasoning paper."""
def T(name, hours, concepts, formulas, shortcuts, plan, mistakes):
    no = len(TOPICS)+1; slug = f"Topic{no:02d}_" + name.replace("&", "and").replace("-", " ").replace(" ", "_")
    TOPICS.append(dict(no=no, name=name, slug=slug, hours=hours, concepts=concepts, formulas=formulas, shortcuts=shortcuts, plan=plan, mistakes=mistakes))
TOPICS = []
T("Order & Ranking", 2, "Rank from either end; people between two persons; exchanges of places; tests on a row of digits.",
  "Total = left rank + right rank − 1. Rank from the other end = total − rank + 1. With k people between and no overlap: total = left + right + k.",
  "Write the rank from the same end for both persons first. In digit rows, mark each hit with a tick as you scan once.", "Day 1 rank formulas; day 2 exchanges and overlap cases; day 3 digit-row scans with a timer.",
  "Forgetting the +1 or −1; missing the overlap case; counting the first or last digit, which has only one neighbour.")
T("Direction & Distance", 2.5, "Left and right turns; net shift; turns through angles; shadows; final direction or distance.",
  "Net shift = East − West and North − South. Distance = √(x² + y²). Clockwise is right, anticlockwise is left.",
  "Keep two running totals (E−W, N−S). If one becomes 0 the answer is a plain subtraction. Add angles first, turn once.", "Day 1 turns only; day 2 net shift and 3-4-5, 5-12-13 triangles; day 3 angles and shadows.",
  "Turning left or right from the page and not from the person's facing; giving the direction of the start from the end.")
T("Inequality", 2, "Chains with >, ≥, =, ≤, <; coded symbols; two conclusions; either-or.",
  "A > B ≥ C gives A > C. Opposite signs on the way: no conclusion. '>' and '=' of the same pair with A ≥ B: either-or.",
  "Read the chain between the two letters only. One strict sign makes the whole result strict.", "Day 1 direct chains; day 2 coded symbols; day 3 either-or and timed sets.",
  "Writing ≥ when the chain has a strict sign; decoding symbols in a wrong order.")
T("Alpha Series", 2, "Terms of two to four letters; each letter position has its own step; steps that grow; letter-number terms.",
  "A = 1 … Z = 26. Step over Z: subtract 26 (+15 is the same as −11). Opposite letters add up to 27.",
  "Test the first letters only, then strike out options. Usually two positions decide.", "Learn EJOTY (5, 10, 15, 20, 25) on day 1; day 2 constant steps; day 3 growing and mixed steps.",
  "Off by one when counting; not wrapping after Z.")
T("Coding-Decoding", 3, "Letter shift; shift with an exception; letters to digits; swapped places; opposite letters; changed names; sentence codes.",
  "New position = old position + shift (mod 26). Opposite = 27 − position.",
  "Compare the first and last letter of word and code. For changed names: find the real answer first, then take its new name.", "Day 1 shifts; day 2 digits and swaps; day 3 names and sentence codes; day 4 mixed set.",
  "Using one example only when a second one shows an exception; going one step too far in changed names.")
T("Pair Formation", 1.5, "Pairs of letters in a word with as many letters between them as in the alphabet; pairs of digits in a number.",
  "Pair found when |place difference| = |alphabet difference|. Count forwards and backwards.",
  "Write the letter numbers under the word and scan differences from each letter.", "Day 1 words of 5–7 letters; day 2 longer words and digits; then five a day.",
  "Counting forward pairs only; counting one pair twice.")
T("Syllogism", 3, "All, Some, No, Some-not statements; two or three statements; two conclusions; either-or; possibility.",
  "All + All = All; All + No = No; Some + All = Some; Some + No = Some-not. 'No' and 'Some' can be turned round, 'All' turns into 'Some'.",
  "Draw one Venn diagram that tries to break the conclusion. Check either-or when both fail and the pair is No/Some.", "Day 1 the four statements; day 2 pairs; day 3 either-or; day 4 three statements.",
  "Using real-life knowledge; turning 'All' round; skipping the either-or check; mixing the answer code with the option letter.")
T("Blood Relation", 3, "Pointing and introducing; chains; coded relations; family sets with jobs.",
  "Generations: parent +1, child −1, spouse and brother/sister 0. The wife of my parents' only son is my wife (man speaking) or my brother's wife (woman speaking).",
  "Read the sentence from the end. Draw + for male, − for female, one line per generation.", "Day 1 single statements; day 2 pointing; day 3 coded relations; day 4 family sets.",
  "Guessing sex from a name or letter; losing one generation; answering the relation the wrong way round.")
T("Seating Arrangement", 4, "Rows, two rows, circle, square and rectangle tables; facing in or out; exchanges.",
  "Facing North: left is the left side of the page. Facing the centre: left is clockwise.",
  "Place the clue with a fixed seat first. Draw two cases side by side when needed.", "Day 1 rows; day 2 two rows; day 3 circles; day 4 mixed facing.",
  "Left and right for people facing you; treating 'second to the left' as 'next to'.")
T("Puzzles", 5, "Schedules and orders; floors; days and months; two or three features per person; small number puzzles.",
  "Write order clues as M < N < Q. Number puzzles: one letter, one equation.",
  "Draw a grid and use fixed clues first. For 'must be true' try to break each option. Give up a set after 5 minutes.", "Day 1 orders; day 2 floors and days; day 3 two features; day 4 three features; one set every day.",
  "Taking 'could be' as 'must be'; testing only one arrangement.")
T("Input-Output", 2.5, "Words or numbers moved step by step: one a step, two a step, both ends, with an operation.",
  "Steps needed ≤ number of elements − 1; an element already in place costs no step.",
  "Compare input and last step first, then step I. Jump to the asked step.", "Day 1 one a step; day 2 both ends; day 3 with operations on the numbers.",
  "Counting a step for an element already in place; sorting words wrongly.")
T("Data Sufficiency", 2.5, "Reasoning questions with two statements: ranking, relations, directions, codes, order.",
  "Test I alone, II alone, then both. A definite 'no' is also sufficient.",
  "Do not solve; only ask whether the answer is the only one.", "Day 1 learn the answer codes; day 2 ranking and relations; day 3 mixed.",
  "Carrying statement I into the test of II; the quantitative form is in the QA Topic 18 set.")
T("Critical Reasoning", 3, "Assumption, conclusion, strengthen, weaken, inference, course of action, cause and effect.",
  "Assumption test: say the opposite; if the argument falls, it was assumed.",
  "Find the conclusion first. Reject options with 'only', 'all', 'never' unless the text says so.", "Day 1 assumption; day 2 strengthen and weaken; day 3 inference and course of action.",
  "Using outside knowledge; choosing a true sentence that does not touch the argument.")
T("Dictionary & Word Formation", 1.5, "Dictionary order (first, second, middle, last word); words made from the letters of a word; a letter common to words.",
  "Compare letter by letter; a shorter word comes before a longer one with the same start.",
  "Underline the first letter that differs and sort by that letter only. For the middle word find the two smallest and stop.", "Day 1 ordering; day 2 word formation; then ten a day at 25 s.",
  "Swapping neighbours such as -rs- and -sc-; using a letter twice.")
T("Letter Series", 2, "Gaps in a run of a, b, c: one block repeated, blocks that change in a cycle, growing blocks.",
  "Length with gaps filled ÷ 3, 4, 5 or 6 gives the likely block length.",
  "Count the letters first, cut into blocks, then test the options.", "Day 1 equal blocks; day 2 cyclic blocks; day 3 growing blocks.",
  "Stopping after the first gap fits.")
T("Number Series", 2, "Two alternating steps; two mixed series; growing differences; × and +; squares and cubes.",
  "Differences first, then second differences, then ratios.",
  "If terms go up and down, read every second term. The larger set of missing and wrong terms is QA Topic 24.", "Day 1 alternating and mixed; day 2 differences; day 3 ratios and powers.",
  "Forcing one rule on a mixed series.")
T("Analogy", 2.5, "Word pairs (food, sound, place, tool, worker); number pairs; letter groups; quality common to three words.",
  "Number pairs: n², n³, 2n ± k, n² ± 1. Letters: equal step or opposite letters.",
  "Make a sentence with the pair and put the third word into it. Test a number rule on the given pair first.", "Day 1 word pairs; day 2 number pairs; day 3 letters and common quality.",
  "Accepting a general word when a special one is offered; turning the pair round.")
T("Odd One Out", 2.5, "Words, numbers, letter groups, pairs.",
  "Numbers: prime, square ± 1, cube, divisibility, digit sum. Letters: equal steps.",
  "Find what four share; do not look for the odd one directly. Match the numbers 1–5 with the options A–E with care.", "Day 1 words; day 2 letter groups; day 3 numbers.",
  "Choosing by a feature that splits 3–2.")
T("Character Puzzle", 4, "Crosses, L-shapes, circles with spokes, matrices; one rule for all figures.",
  "Try in this order: a + b, a × b, a × b ± c × d, sum ÷ k, digits read as one number.",
  "Start with the largest number. Test a rule on figure 1 and confirm it on figure 2 before using it.", "Day 1 matrices; day 2 crosses and L-shapes; day 3 circles; day 4 mixed, 80 s limit each.",
  "Using a rule that fits only one figure; trying rows only and not columns.")
T("Sign Replacement", 2, "Signs exchanged or coded; which signs make the equation true; signs and numbers exchanged.",
  "Order of work: ÷ and × before + and −, from left to right.",
  "Change all signs in one go, then calculate. Reject options that make fractions.", "Day 1 coded signs; day 2 exchange; day 3 balance the equation.",
  "Calculating left to right without the order of work; changing only one of the two signs.")
T("Logical Venn-Diagram", 2.5, "Choose the diagram for three classes; numbers in two or three circles; regions described in words.",
  "Total = only one + exactly two + all three. n(A∪B∪C) = ΣA − ΣAB + ABC.",
  "Ask for each pair: inside, separate or overlapping? For numbers, fill the centre first.", "Day 1 diagrams; day 2 reading regions; day 3 two- and three-circle sums.",
  "Reading 'two subjects' as 'at least two'; mixing diagram letters with option letters.")
T("Clock & Calendar", 2.5, "Day after some days; odd days; leap years; same calendar; angle of the hands; mirror time; gain and loss.",
  "Odd days: ordinary year 1, leap year 2, month of 31 days 3. Angle = |30h − 5.5m|.",
  "Remove whole weeks at once. Deeper work is in QA Topics 25 (Clock) and 26 (Calendar).", "Day 1 odd days; day 2 clock angles; day 3 mixed.",
  "Forgetting 29 February; counting the first day.")
BY_NAME = {t["name"]: t for t in TOPICS}
