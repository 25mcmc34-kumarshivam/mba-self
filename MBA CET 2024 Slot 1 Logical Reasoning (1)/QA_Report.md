# QA_Report: MBA CET 2024 Slot 1 Logical Reasoning

## PYQ transcription (Steps 1-2)

- 75 questions, all images, read from enlarged page images. Adverts on pp. 2, 3 and 10 ignored.
- Second solution (`_tools/verify_pyq_2024_s1_lr.py`): 75/75 match the official key. Mismatches: none.
- 66 were solved in code by rule, search or full enumeration (syllogisms over every possible world; the three logic sets over every arrangement). The other 9 (Q3, 7, 8, 22, 31, 36, 45, 52, 55) depend on word meaning entered by hand.
- For the series, analogy and figure questions the rule was found by eye and then confirmed in code on the given terms. The code does not prove that no other rule exists.
- **Pages 49-56 (explanations) belong to another paper.** They describe other questions, and only 10 of their 75 answer letters equal this key. Not used.

Misprints and weak points in the paper (no key is affected):

- Q6: "the son of Y' son" should read "the son of Y's son".
- Q7: the direction says four alternatives; five are printed.
- Q15, Q30: the keyed answer needs the usual reading; another uncle or aunt in the family is not ruled out.
- Q18: the girl is strictly a cousin's daughter; the key calls her a niece.
- Q44: options C and D both give blocks of the right shape; only C also keeps the order of the doubled letters (c, b, a).
- Q48: weak rule (a perfect square plus or minus 1).
- Q56 has no direction line. The printed page number 7 appears twice.

Rendered pages checked: all 14 transcription pages and 6 analysis pages viewed as images.

## Notes on all topic sets

- **Answer keys.** The sets first shared one order of answer letters (only Blood Relation had its own). On the final check 21 sets were built again with a separate key for every topic. The questions and their order are the same, except that one wrong option in Topic 14 (a question on a common letter) is now another wrong letter. All gates were run again and passed; the 22 keys are all different.
- **Page images.** The question pages of every set were viewed as images before that rebuild. The explanation pages of Topics 04, 06, 11, 12, 13 and 22 were viewed only in part. After the rebuild, pages of Topics 15 and 21 were viewed again; the pages of all 22 PDFs were checked by code for cut-off, overlapping or missing text.

## Topic08_Blood_Relation

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.6 (Q6 vs PYQ Q56); none over 0.60. With the frame included: max 0.755 (Q12 vs PYQ Q56), 24 questions over 0.60 because the frame itself is the same. Frame: the fixed exam wording around the statement ('Pointing to ..., a man said', 'How is ... related to ...?') is left out on both sides |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 22 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 40 single questions and 4 family sets of 5. The questions were written by hand; `kin.py` reads the printed English, lists every family that fits and accepts an answer only if it holds in all of them.
- Found and fixed while building: 19 statements were too close to PYQs (the worst was one word away from PYQ Q56) and were reworded; the solver missed cases where an unnamed parent is the speaker, so it was corrected and all 60 were solved again.
- Limit of gate 1: the solver uses the same conventions as the set (a couple is one man and one woman, children belong to both, no second marriages).
- This paper asked no coded relations, letter chains or 'Cannot be determined'; those questions follow the syllabus.

## Topic21_Logical_Venn_Diagram

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. Word problems are solved from the printed text. For 'choose the diagram' the regions of every drawn diagram are found by testing points of the stored drawing and compared with example members of the three classes (entered by hand). For the number figures the solver uses the stored region values that are printed in the figure |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.588 (Q17 vs PYQ Q52); none over 0.60. With the frame included: max 0.488 (Q46 vs PYQ Q74), 0 questions over 0.60 because the frame itself is the same. Frame: the fixed direction 'Choose the Venn diagram …' is left out |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 20 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 20 'choose the diagram' questions, three figure sets of 5 (mixed shapes, two three-circle figures) and 25 word problems.
- Limit of gate 1: for the diagram questions the members of each class were entered by hand, and the figure values come from the stored data that also draws the figure. The word problems are solved from the printed text alone.
- Fixed while checking: one region of the mixed-shape figure was too small to read; diagram letters touched some circles.

## Topic14_Dictionary_and_Word_Formation

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF |
| 2. Template check (digits → #) | max 1 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.5 (Q13 vs PYQ Q72); none over 0.60. With the frame included: max 0.618 (Q13 vs PYQ Q66), 2 questions over 0.60 because the frame itself is the same. Frame: in this topic the stem is mostly the fixed question 'Which word will come … in the dictionary'; these fixed words are left out |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 24 of the 60 questions are dictionary-order questions as in the paper (middle, last, fourth …); the rest (word formation, common letters, arrangements) follow the syllabus.
- Found and fixed while checking: in one 'letter for all the gaps' question a second option also fitted (TEAT is a word). The word list was extended and both questions of this type were changed.
- Limit of gate 1: for 'gap' and 'one word from chosen letters' the solver uses a hand-made word list.

## Topic01_Order_and_Ranking

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.556 (Q57 vs PYQ Q11); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 30 question types, two of each with different numbers and scenes. The solver reads the printed text and counts on a real row of places (or tries all orders), not with the formulas of the explanations.
- Fixed while checking: five stems were too close to PYQ Q11 (up to 0.68) and were reworded.

## Topic02_Direction_and_Distance

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.586 (Q34 vs PYQ Q4); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 30 question types, two of each. The solver reads the directions and lengths from the printed text and adds them up as complex numbers; the generator uses a table of turns.
- Fixed while checking: three stems were too close to PYQ Q4 and Q57 (up to 0.68) and were reworded.

## Topic17_Analogy

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. Word questions: the solver looks the printed words up in a hand-made relation table, so facts of language are checked by hand only. Number and letter questions: it tries a family of rules on the printed pair and needs exactly one option reached by any rule that fits |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.333 (Q4 vs PYQ Q9); none over 0.60. With the frame included: max 0.903 (Q47 vs PYQ Q9), 26 questions over 0.60 because the frame itself is the same. Frame: the stems are short rows of symbols, so the items (numbers, words, letter groups) are compared one by one; 'with the frame' means the plain comparison of characters, where colons, spaces and the fixed format count too |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 15 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 18 word questions, 24 number questions, 10 letter groups, 8 pairs and sets. Because the stems are only symbols, gate 2 counts the rule and not the wording, and gate 3 compares the items.
- Where a second simple rule also fits a number pair, its answer is never among the options.
- Limit of gate 1: meanings of words come from a hand-made relation table.

## Topic18_Odd_One_Out

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. Number and letter sets: the solver tests the printed items against a list of common properties, and every property that splits them 4 to 1 must point to the key. Words: it looks them up in a hand-made table of classes, so facts of language are checked by hand only |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.316 (Q27 vs PYQ Q1); none over 0.60. With the frame included: max 0.536 (Q31 vs PYQ Q23), 0 questions over 0.60 because the frame itself is the same. Frame: the stems are short rows of symbols, so the items (numbers, words, letter groups) are compared one by one; 'with the frame' means the plain comparison of characters, where colons, spaces and the fixed format count too |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 20 number sets, 12 letter sets, 16 word sets, 12 pairs and mixed sets. Number and letter sets are searched: no other common property (from a list of about 60) may point to another member.
- Found and fixed while checking: 'Kennel' among Herd, Flock, Pack, Swarm had two readings (it is also a word for a group of dogs); replaced.
- Limit of gate 1: classes of words come from a hand-made table. Gate 2 counts the rule, gate 3 compares the items, because the wording is the same in all questions, as in the paper.

## Topic05_Coding_Decoding

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, learns the rule from the printed examples out of a family of about 150 rules, and needs exactly one option that fits a rule which explains all examples |
| 2. Template check (digits → #) | max 1 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.582 (Q7 vs PYQ Q35); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 15 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 60 different stems; in gate 1 the solver learns the rule from the printed example and finds exactly one option for every rule that explains the example.
- In the 'changed names' questions the real answer (milk is white, fish live in water …) comes from a small fact table.

## Topic07_Syllogism

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF and tests the printed statements on all worlds built from up to 15 kinds of things; a conclusion follows only if it is true in every world |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.536 (Q1 vs PYQ Q39); none over 0.60. With the frame included: max 0.658 (Q26 vs PYQ Q25), 28 questions over 0.60 because the frame itself is the same. Frame: the fixed words (Statements, Conclusions, All, No, Some, are, not) are left out, the terms are compared |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 18 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 48 questions use the form of the paper (answer code 1–5 in mixed order); the other 12 ask for a conclusion, a missing statement or a count.
- Validity is proved by testing every possible diagram (generator) and, on the printed text, every world of things (solver). Every group named in a statement is taken to have at least one member, the usual rule in this exam.
- Gate 2 counts the form (rule), because the wording of syllogisms is fixed; gate 3 compares the terms without the fixed words.

## Topic10_Puzzles

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF: it reads the clues, finds all arrangements by its own search and tests every option; number puzzles are solved by trying all numbers |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.46 (Q11 vs PYQ Q11); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 20 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 20 small number puzzles and 8 sets of five: halls in order, week days, floors with pets, months, town and job, stack of boxes, day + game + colour, seven speakers.
- For every set the number of arrangements is proved: 5 sets have exactly one, 3 sets have several (for 'must be', 'except' and 'if … then' questions, as in the paper).
- Questions that only repeat a clue are excluded by code.

## Topic09_Seating_Arrangement

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF: it puts the persons on real coordinates, takes left and right from the direction each one faces, finds all arrangements by its own search and needs exactly one; then it tests every option |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.504 (Q2 vs PYQ Q70); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 21 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 12 sets of five: rows of 5 and 7 (North, South), circles of 5 to 8 (centre, outside), two rows of three (form of the paper) and of four, square table, and two difficult sets with mixed facing.
- Found and fixed while checking: in the two mixed sets the clues first allowed 2 and 4 arrangements, because the generator assumed that at least two persons face each way. Now the clues alone give exactly one arrangement in all 12 sets.

## Topic19_Character_Puzzle

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The stem and the options are read back from the final PDF; the solver gets only the characters of the figure in their places, tries several hundred rules on the complete figures, and needs exactly one option that fits a rule which works for all of them |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.456 (Q4 vs PYQ Q62); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 24 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- All figures are drawn by code from the data of the question: crosses, L-shapes, triangles, squares, circles with four and six sectors, wheels, matrices with 3 and 4 numbers, letters in boxes.
- The rules of the five PYQs (for example top × right + left × bottom) are not used again; the same kinds of figures carry other rules.
- A second rule that also fits the complete figures can exist, as always in this topic; its answer is never among the options (tested against the whole rule family).

## Topic15_Letter_Series

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, writes the letters of every option into the gaps and tests the whole run for a repeated block, letters that change in a circle, turned or mirrored blocks and runs that grow or shrink; exactly one option may give a regular series |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.286 (Q33 vs PYQ Q60); none over 0.60. With the frame included: max 0.429 (Q47 vs PYQ Q44), 0 questions over 0.60 because the frame itself is the same. Frame: the sentence before the series is left out, the letters of the series are compared |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 30 patterns: repeated blocks of 2 to 7 letters, blocks that change their letters in a circle (both PYQ forms), turned and mirrored blocks, growing and shrinking runs.
- Every option is put into the gaps; exactly one gives a regular series under all tested kinds of regularity.

## Topic16_Number_Series

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, puts every option into the gap and tests the series against a family of rules (steps, steps by turns, mixed series, second and third differences, factors, factor and step, powers, primes, sums of terms, digit rules); exactly one option may fit |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.444 (Q27 vs PYQ Q9); none over 0.60. With the frame included: max 0.473 (Q45 vs PYQ Q1), 0 questions over 0.60 because the frame itself is the same. Frame: the sentence before the series is left out, the terms are compared |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 30 rules, two of each. Every option is put into the gap; only one fits any rule of the family.
- Found and fixed while checking: in a series of primes the wrong option 28 also gave a rule (two mixed series); it was replaced. The program now rejects such options itself.

## Topic04_Alpha_Series

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, puts every option into the gap and tests each letter or number position against a family of rules (fixed step, steps that change evenly, steps by turns, two mixed series, primes, vowels, factors, number made from the letters); exactly one option may make all positions regular |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.2 (Q8 vs PYQ Q44); none over 0.60. With the frame included: max 0.485 (Q9 vs PYQ Q6), 0 questions over 0.60 because the frame itself is the same. Frame: the sentence before the series is left out, the terms are compared |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 17 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 30 patterns with terms of one to four letters, letters with numbers and mixed series; lower-case terms of three letters keep the form of the PYQ.
- Every option is put into the gap; exactly one makes all letter and number positions regular. Wrong options change one position (wrong step, wrong way, miscount) or reverse the letters.

## Topic22_Clock_and_Calendar

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF; it finds weekdays with the Python calendar, counts days one by one, and runs the hands of the clock through the time in small steps |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.32 (Q2 vs PYQ Q73); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- 30 question forms: weekdays after days, months and years, leap years, same calendar, dates, angles, mirror time, hands together, wrong clocks, striking clock.
- Weekdays are checked with the Python calendar; hand positions by running the clock in steps of 1/11 minute.
- While building, an older tool file of the QA Clock set (gen_clock.py) was overwritten for a few minutes and then restored from git; no PDF was touched. The tool of this set is gen_lclock.py.

## Topic06_Pair_Formation

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF; for every two letters it lists the letters between them in the word and in the alphabet and compares the two lists by length; changes of the word are carried out letter by letter |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.387 (Q1 vs PYQ Q72); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- No pattern in this paper: the 2024 Slot 1 paper did not ask this topic; the set follows the usual CET form.
- 30 question forms: both directions, one direction, digits, only consonants, sorted or changed words, finding the pair. Words have no repeated letter, so every count is clear.

## Topic03_Inequality

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, decodes the symbols, tries every possible order of the letters (with equal values allowed) and keeps the orders in which all statements are true; a conclusion follows when it is true in all of them |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.48 (Q33 vs PYQ Q66); none over 0.60. With the frame included: max 0.571 (Q33 vs PYQ Q53), 0 questions over 0.60 because the frame itself is the same. Frame: the list of code signs is left out |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 19 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- No pattern in this paper: the 2024 Slot 1 paper did not ask this topic; the set follows the usual CET forms.
- The five verdicts of the two-conclusion questions (only I, only II, either, neither, both) are the key about equally often.
- Found and fixed while building: in "extra statement" questions the conclusion itself was offered as the answer; such options are no longer allowed.
- The PDF tools read "<" as the start of a tag; they now print and read it as a sign.

## Topic20_Sign_Replacement

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, changes the signs and numbers as the question says and works the line out with its own parser (brackets, then × and ÷, then + and −); for 'which makes it true' it tries every option |
| 2. Template check (by rule, because the wording is fixed) | max 2 questions per rule |
| 3. Similarity to all 75 PYQs | max 0.381 (Q6 vs PYQ Q73); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 16 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- No pattern in this paper: the 2024 Slot 1 paper did not ask this topic; the set follows the usual CET forms.
- 30 question forms: coded signs, exchanged signs, exchanged numbers, signs in gaps, true and false equations, new operations, finding the code from examples.
- The generator works with exact fractions; the solver has its own parser. Where a pair or a row of signs is asked, all options are tried.

## Topic11_Input_Output

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF; it tests about 70 rules on the printed example, keeps those that give every printed step, and builds the steps of the new input by a closed formula; all rules that fit the example must give the same answer |
| 2. Template check (digits → #) | max 2 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.33 (Q14 vs PYQ Q73); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 22 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- No pattern in this paper: the 2024 Slot 1 paper did not ask this topic; the set follows the usual CET form.
- 12 machines with 5 questions each: words, numbers and mixed lines; one or two items a step; left end, right end, both ends, exchange of two items, steps that also change the numbers.
- The example fixes the rule: about 70 rules were tested on each example, and all that fit it give the same steps for the new input.

## Topic12_Data_Sufficiency

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. The solver gets only the text read back from the final PDF, turns every statement into a condition, lists all situations that fit (orders, seats, families, codes, dates) and tests if the asked value is the same in all of them; the key of each item was set separately by hand |
| 2. Template check (digits → #) | max 1 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.493 (Q10 vs PYQ Q24); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 26 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- No pattern in this paper: the 2024 Slot 1 paper did not ask this topic; the set follows the usual CET form with the five standard answers (each answer is right 12 times).
- The key of every item was set by hand; the solver reads the printed statements, lists all situations that fit and tests whether the asked value is the same in all of them. Both agree on all 60.
- The number form of Data Sufficiency is in the Quantitative Aptitude folder (Topic 18).

## Topic13_Critical_Reasoning

| Gate | Result |
|---|---|
| 1. Re-solve | 60/60 match the key. Critical Reasoning has no formula, so the second check is a blind one: the 60 questions were answered again from the text of the finished PDF, without the key and without the explanations, and the two sets of answers were compared by code. This is a second reading by the same author, not a proof |
| 2. Template check (digits → #) | max 1 questions with the same wording |
| 3. Similarity to all 75 PYQs | max 0.459 (Q21 vs PYQ Q39); none over 0.60 |
| 4. Counts | easy 10 · medium 40 · difficult 10; keys A 12 · B 12 · C 12 · D 12 · E 12; longest run 2 |
| 5. Rendered pages checked | all 25 pages checked by code (nothing outside the margins, no missing signs, no overlapping text); page images viewed in part, see the note at the top of the topic sets |

- No pattern in this paper: the 2024 Slot 1 paper did not ask this topic; the set follows the usual CET forms.
- This is the only LR set whose answers cannot be computed. All 60 questions were written by hand and answered a second time from the PDF text; the two sets of answers agree. Both readings are by the same author, so treat a doubtful answer here as open to discussion.
