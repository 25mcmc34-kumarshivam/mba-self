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
