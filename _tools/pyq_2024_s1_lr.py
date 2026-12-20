"""MBA CET 2024 Slot 1 Logical Reasoning: all 75 questions, transcribed from the page images. KEY = official key (page 48)."""
PAPER = "MAH MBA CET 2024 · Slot 1 · Logical Reasoning"
SOURCE = "MBA CET 2024 Slot 1 Logical Reasoning (1).pdf (9 March 2024, 56 pages)"
KEY = "BAABDDDDCAACDDBAECBACBDCEBDCDAEBDBAABCBAAAACEDADADBADAEDAECDCCDBDACBDACCDBC"
NOTES = [
 "All 75 questions are images. I read them from enlarged page images. Pages 2, 3 and 10 are adverts and were ignored.",
 "The official key is on page 48 (taken by the publisher from the original response sheets).",
 "<b>Pages 49–56 ('Question-wise Answer Explanations') belong to another paper.</b> They explain different questions (its Q1 answer is the number 567, its Q7 counts cubes). Do not use them with this paper.",
 "Q6 is misprinted: 'the son of Y' son' should read 'the son of Y's son'. The key (Grandson) fits that reading.",
 "Q7: the direction says 'one out of the four given alternatives', but five are printed.",
 "Q10, 25, 27, 33, 39: the answer codes are printed out of order: A = 2, B = 3, C = 1, D = 4, E = 5. The Venn diagram questions do the same: A = (b), B = (c), C = (a), D = (d), E = (e).",
 "Q18: the girl is strictly a cousin's daughter; the paper calls this 'niece'. Q15 and Q30 use the usual reading (the son is Arun's own son; the daughter-in-law is the mother), since an uncle or aunt cannot be ruled out.",
 "Q48 has a weak rule: four numbers are one away from a perfect square (120, 168, 290, 728) and 380 is not.",
 "Q56 has no direction line. The printed page number 7 appears twice.",
]
D = "Solve the following question and mark the best possible option."
VEN = "Choose the Venn diagram which best illustrates the three given classes."
ANA = "There is a particular relationship given; a similar relationship has to be identified from the alternatives provided."
SYL = ("Two statements are given, followed by two conclusions numbered I and II. Take the statements to be true even if they seem to be at variance with commonly known facts. "
       "Give answer 1 if only I follows; 2 if only II follows; 3 if either I or II follows; 4 if neither follows; 5 if both follow.")
MID = "Five words are given. Which of them will come in the middle position if all of them are arranged alphabetically as in a dictionary?"
CHR = "A set of figures carrying certain characters is given. Assuming that the characters in each set follow a similar pattern, find the missing character (?)."
OLG = "Some groups of letters are given, all of which, except one, share a common feature while one is different. Choose the odd one out."
OLW = "Five words have been given, out of which four are alike in some manner, while the fifth one is different. Choose out the odd one."
GAP = "In the following letter series, some of the letters are missing, which are given in that order as one of the alternatives below it. Choose the correct alternative."
VO = ["(b)", "(c)", "(a)", "(d)", "(e)"]; SO = ["2", "3", "1", "4", "5"]
SET_A = ("<b>Q58–62.</b> A sales representative plans to visit each of six companies M, N, P, Q, R and S exactly once during the course of one day. She is setting up her schedule according to the following conditions: "
         "1. She must visit M before N and R. 2. She must visit N before Q. 3. The third company she visits must be P.")
SET_B = ("<b>Q63–67.</b> 1. P, Q, R, S, T and U are six members in a family in which there are two married couples. 2. T, a teacher, is married to the doctor who is mother of R and U. 3. Q, the lawyer, is married to P. "
         "4. P has one son and one grandson. 5. Of the two married ladies one is a housewife. 6. There is also one student and one male engineer in the family.")
SET_C = ("<b>Q68–72.</b> Six persons A, B, C, D, E and F are sitting in two rows, three in each. E is not at the end of any row. D is second to the left of F. "
         "C, the neighbour of E, is sitting diagonally opposite to D. B is the neighbour of F.")
SET_D = "<b>Q73–75.</b> The diagram given below shows the number of students who got distinction in three subjects out of 500 students. Study the diagram carefully and answer the questions that follow."
Q = []
def q(n, dir, stem, opts, topic, sub, diff, time, rule, trap, fig=None, intro=None):
    opts = opts if isinstance(opts, list) else [o.strip() for o in opts.split("|")]
    assert len(opts) == 5 and len(set(opts)) == 5 and n == len(Q)+1, n
    Q.append(dict(n=n, dir=dir, stem=stem, opts=opts, key=KEY[n-1], topic=topic, sub=sub, diff=diff, time=time, rule=rule, trap=trap, fig=fig, intro=intro))
NS, CD, LV, DD, AN, BR, SY, OR, DW, CP, LS, AS, OO, CC, PZ, SA = ("Number Series", "Coding-Decoding", "Logical Venn-Diagram", "Direction & Distance", "Analogy", "Blood Relation", "Syllogism",
    "Order & Ranking", "Dictionary & Word Formation", "Character Puzzle", "Letter Series", "Alpha Series", "Odd One Out", "Clock & Calendar", "Puzzles", "Seating Arrangement")

q(1, "In the following question, a series is given with term/s missing. Choose the correct alternative to replace the question mark.", "13, 32, 24, 43, 35, ?, 46, 65, 57, 76", "52|54|45|55|51", NS, "two alternating steps", "easy", 30,
  "+19, −8, +19, −8 … so 35 + 19 = 54.", "looking for one constant difference instead of two alternating ones")
q(2, D, "If GOLD is coded as HOME, and COME is coded as DONE and CORD is coded as DOSE, how would you code SONS?", "TOOT|TOOS|TPOT|TONT|TOOP", CD, "letter shift with an exception", "easy", 40,
  "Consonants move one letter forward and vowels stay: S→T, O→O, N→O, S→T.", "moving the vowel O as well (TPOT)")
q(3, VEN, "Diseases, Leprosy, Scurvy", VO, LV, "choose the diagram", "easy", 20, "Leprosy and scurvy are two separate kinds of disease: two separate circles inside one circle, (b).", "option letter A is diagram (b), not (a)", "venn")
q(4, D, "Starting from a point P, Sachin walked 20 meters towards South. He turned left and walked 30 meters. He then turned left and walked 20 meters. He again turned left and walked 40 meters and reached a point Q. How far and in which direction is the point Q from the point P?",
  "20 meters East|10 meters West|20 meters West|10 meters North|110 meters West", DD, "distance and direction from the start", "medium", 50, "S 20, E 30, N 20, W 40. North-south cancels; 40 − 30 = 10 m West.", "adding all the distances (110), or losing left and right while facing South")
q(5, ANA, "18 : 30 :: 36 : ?", "62|64|54|66|68", AN, "number pair", "medium", 45, "2 × 18 − 6 = 30, so 2 × 36 − 6 = 66.", "using the ratio 3 : 5 (60 is not offered) or +12 (48 is not offered)")
q(6, D, "If X is the brother of the son of Y' son, how is X related to Y?", "Brother|Cousin|Son|Grandson|Uncle", BR, "single statement", "easy", 30, "Y's son's son is Y's grandson; his brother X is also a grandson.", "stopping one generation early (Son)")
q(7, "Three words are given, which have something in common among themselves. Choose one out of the four given alternatives, which mentions the quality common to the three given words.", "Couplet : Sonnet : Limerick",
  "Songs|Lyrics|Prose|Poetry|Prosaic", AN, "common quality of three words", "easy", 25, "All three are forms of poetry.", "'Lyrics' is close in meaning, but a limerick is not a lyric")
q(8, ANA, "Cattle : Fodder :: Fish : ?", "Hay|Insects|Feed|Plankton|Herbage", AN, "word pair: animal and its food", "easy", 25, "Cattle eat fodder; fish eat plankton.", "'Feed' is a general word, not the food special to fish")
q(9, ANA, "9 : 8 :: 16 : ?", "18|17|27|14|13", AN, "number pair: squares and cubes", "medium", 45, "3² : 2³, so 4² : 3³ = 27.", "reading 9 : 8 as 'minus 1' (15 is not offered)")
q(10, SYL, "Statements: Some men are educated. Educated persons prefer small families.<br/>Conclusions: I. All small families are educated. II. Some men prefer small families.", SO, SY, "two statements, two conclusions", "easy", 40,
  "Some men are educated and all educated prefer small families, so some men prefer them: II only, code 2.", "I turns the 'all' statement round; code 2 is option A")
q(11, D, "Rajan is sixth from the left end and Vinay is tenth from the right end in a row of boys. If there are eight boys between Rajan and Vinay, how many boys are there in the row?", "24|25|23|26|27", OR, "total in a row", "easy", 35,
  "6 + 8 + 10 = 24.", "subtracting 1 or 2 although nobody is counted twice")
q(12, "Arrange the given words in alphabetical order and choose the one that comes at the second place.", "(the five options are the words)", "Shudder|Shroud|Shrub|Shuffle|Shuttle", DW, "nth word in order", "easy", 30, "Shroud, Shrub, Shudder, Shuffle, Shuttle.",
  "putting 'Shu' before 'Shr'")
q(13, CHR, "Three crosses of five boxes (see figure)", "19|27|5|89|127", CP, "number crosses", "hard", 75, "Top × right + left × bottom: 5×15 + 6×3 = 93; 18×1 + 4×8 = 50; 7×5 + 9×6 = 89.", "trying sums of all four numbers only", "q13")
q(14, D, "How many 8s are there in the following number series, each of which is exactly divisible by its immediately preceding and also divisible by immediately succeeding numbers?<br/>8 2 4 5 1 7 2 8 4 8 4 2 2 8 2 6 9 8 4 5 4 8 3 2 8 4 3 1 8 3",
  "2|3|1|4|5", OR, "number sequence test", "medium", 60, "2 <b>8</b> 4, 4 <b>8</b> 4, 2 <b>8</b> 2, 2 <b>8</b> 4: four.", "counting the first 8, which has no number before it, or 8s with only one good neighbour")
q(15, D, "Arun said, \"This girl is the wife of the grandson of my mother.\" Who is Arun to the girl?", "Grandfather|Father-in-law|Father|Husband|Brother", BR, "pointing / introducing", "easy", 35, "The grandson of Arun's mother is Arun's son; the girl is his wife, so Arun is her father-in-law.",
  "answering from the girl's side or taking the grandson as Arun himself")
q(16, GAP, "c_ bbb _ _ abbbb _ abbb_", "abccb|abacb|aabcb|bacbb|bcbcb", LS, "fill the gaps: repeated block", "medium", 45, "cabbbb | cabbbb | cabbbb: the missing letters are a, b, c, c, b.", "choosing after checking only the first gap")
q(17, "Arrange the given words in alphabetical order and choose the one that comes last.", "(the five options are the words)", "Illusion|Illuminate|Illiterate|Illiteracy|Illustrate", DW, "last word in order", "easy", 30, "… Illuminate, Illusion, Illustrate: 'Illust' comes after 'Illusi'.",
  "stopping at the fifth letter, where three words are still equal")
q(18, D, "Pointing to a photograph, a person tells his friend, \"She is the granddaughter of the elder brother of my father.\" How is the girl in the photograph related to this man?", "Sister|Aunt|Niece|Sister-in-law|Maternal aunt", BR, "pointing / introducing", "medium", 40,
  "Father's elder brother is the uncle; his child is the man's cousin; the cousin's daughter is a niece.", "taking the granddaughter as the same generation (Sister)")
q(19, D, "If DELHI is coded as 73541 and CALCUTTA as 82589662, how can CALICUT be coded?", "5978213|8251896|5279431|8543691|7354182", CD, "letters to digits", "easy", 35, "Read the digits off: C8 A2 L5 I1 C8 U9 T6.", "taking I from the wrong word")
q(20, D, "Laxman went 15 kms to the west from his house, then turned left and walked 20 kms. He then turned East and walked 25 kms and finally turning left covered 20 kms. How far was he from his house?", "10 kms|40 kms|5 kms|80 kms|1 kms", DD, "distance from the start", "easy", 40,
  "W 15, S 20, E 25, N 20: 25 − 15 = 10 km.", "adding all the legs (80)")
q(21, D, "Rohit walked 25 meters towards South. Then he turned to his left and walked 20 meters. He then turned to his left and walked 25 meters. He again turned to his right and walked 15 metres. At what distance is he from the starting point and in which direction?",
  "35 meters North|40 meters East|35 meters East|60 meters East|70 meters East", DD, "distance and direction from the start", "medium", 45, "S 25, E 20, N 25, E 15: 20 + 15 = 35 m East.", "turning left instead of right at the last step (5 m)")
q(22, VEN, "Citizens, Educated, Men", VO, LV, "choose the diagram", "medium", 30, "Both educated people and men are citizens, and the two groups overlap: (c).", "drawing educated people inside men; option letter B is diagram (c)", "venn")
q(23, OLG, "1) HKI&nbsp;&nbsp; 2) UXV&nbsp;&nbsp; 3) CFD&nbsp;&nbsp; 4) MQN&nbsp;&nbsp; 5) GJH", "UXV|CFD|HKI|MQN|GJH", OO, "letter group", "easy", 35, "+3, −2 in the others; M→Q is +4.", "question number 4 is option D here, but the orders differ for the rest")
q(24, ANA, "DWH is related to WDS in the same way as FUL is related to ……?……", "OFU|FOU|UFO|ELV|WDS", AN, "letter group: opposite letters", "medium", 45, "Each letter is replaced by its opposite (A↔Z): F→U, U→F, L→O.", "right letters in the wrong order (FOU, OFU)")
q(25, SYL, "Statements: All windows are doors. No door is wall.<br/>Conclusions: I. No window is wall. II. No wall is door.", SO, SY, "two statements, two conclusions", "easy", 35, "All + No gives 'No window is wall'; 'No' can be turned round. Both, code 5.", "missing that 'No A is B' can be turned round")
q(26, D, "Bharati is 8 ranks ahead of Divya who ranks twenty-sixth in a class of 42. What is Bharati's rank from the last?", "24^{th}|25^{th}|9^{th}|34^{th}|8^{th}", OR, "rank from the other end", "easy", 40, "Bharati is 18th from the top; 42 − 18 + 1 = 25th from the last.", "forgetting the +1 (24th) or adding 8 to 26 (34th)")
q(27, SYL, "Statements: No gentleman is poor. All gentlemen are rich.<br/>Conclusions: I. No poor man is rich. II. No rich man is poor.", SO, SY, "two statements, two conclusions", "medium", 45, "The statements only speak about gentlemen. Other rich men may be poor: neither, code 4.", "using everyday meaning (rich is not poor)")
q(28, "In the following question, a series is given with term/s missing. Choose the correct alternative to replace the question mark.", "11, 10, ?, 100, 1001, 1000, 10001", "110|111|101|11|10", NS, "two mixed series", "easy", 30, "Odd places 11, 101, 1001, 10001; even places 10, 100, 1000.", "reading it as binary or as one series")
q(29, OLG, "1) BdEg&nbsp;&nbsp; 2) PrSu&nbsp;&nbsp; 3) KmNp&nbsp;&nbsp; 4) TwXz&nbsp;&nbsp; 5) HjKm", "PrSu|KmNp|BdEg|TwXz|HjKm", OO, "letter group with capitals", "medium", 40, "Steps +2, +1, +2 in the others; T→w is +3.", "looking at capitals only, which are the same in all five")
q(30, D, "Pointing out to a lady, a girl said, \"She is the daughter-in-law of the grandmother of my father's only son.\" How is the lady related to the girl?", "Mother|Aunt|Sister-in-law|Mother-in-law|Cousin", BR, "pointing / introducing", "medium", 45,
  "Father's only son is the girl's brother; his grandmother's daughter-in-law is the girl's mother.", "taking the daughter-in-law as the brother's wife")
q(31, VEN, "Sun, Moon, Stars", VO, LV, "choose the diagram", "medium", 30, "The Sun is a star; the Moon is not: (e).", "making three separate things of them", "venn")
q(32, MID, "(the five options are the words)", "Finish|First|Firmament|Fissure|Fiscal", DW, "middle word in order", "easy", 35, "Finish, Firmament, <b>First</b>, Fiscal, Fissure.", "'Firs' and 'Fisc' are easy to swap")
q(33, SYL, "Statements: All young scientists are open-minded. No open-minded men are superstitious.<br/>Conclusions: I. No scientist is superstitious. II. No young people are superstitious.", SO, SY, "two statements, two conclusions", "medium", 45,
  "Only people who are both young and scientists are covered: neither, code 4.", "stretching 'young scientists' to all scientists or all young people")
q(34, D, "Find the number which when added to itself 13 times, gives 112.", "9|8|7|11|6", PZ, "number puzzle", "medium", 35, "The number plus 13 more of it is 14x = 112, x = 8.", "taking 13x = 112, which has no whole answer")
q(35, D, "If 'sand' is called 'air', 'air' is called 'plateau', 'plateau' is called 'well', 'well' is called 'island', and 'island' is called 'sky', then from where will a woman draw water?", "Island|Sky|Well|Air|Sand", CD, "changed names", "easy", 30,
  "Water comes from a well, and 'well' is called 'island'.", "answering with the real word, or following the chain twice")
q(36, VEN, "Protons, Electrons, Atoms", VO, LV, "choose the diagram", "easy", 25, "Protons and electrons are separate parts of atoms: (b).", "option letter A is diagram (b)", "venn")
q(37, "Find the missing character (?) in the following.", "One cross-shaped figure (see figure)", "11|12|10|13|14", CP, "single figure, go round", "hard", 80, "Clockwise from 5, add the next inner number: 5 + 3 = 8, 8 + 4 = <b>12</b>, 12 + 1 = 13.", "pairing each inner number only with its own outer one", "q37")
q(38, CHR, "Three L-shaped figures (see figure)", "21|61|16|81|91", CP, "number L-shapes", "medium", 60, "Left = 2 × top ÷ right: 168 ÷ 12 = 14, 162 ÷ 9 = 18, 176 ÷ 11 = 16.", "dividing top by right only (8 is not offered)", "q38")
q(39, SYL, "Statements: No magazine is cap. All caps are cameras.<br/>Conclusions: I. No camera is magazine. II. Some cameras are magazines.", SO, SY, "either-or", "medium", 50, "Neither is certain, but 'No' and 'Some' of the same pair cover every case: either, code 3.", "marking 'neither' without the either-or check")
q(40, D, "If 'rain' is 'water', 'water' is 'road', 'road' is 'cloud', 'cloud' is 'sky', 'sky' is 'sea' and 'sea' is 'path', where do aeroplanes fly?", "Sea|Cloud|Road|Water|Rain", CD, "changed names", "easy", 30, "Aeroplanes fly in the sky, and 'sky' is 'sea'.", "going one step back (Cloud)")
q(41, D, "Which is the third number to the left of the number which is exactly in the middle of the following sequence of numbers?<br/>1 2 3 4 5 6 7 8 9 2 4 6 8 9 7 5 3 1 9 8 7 6 5 4 3 2 1", "4|5|3|6|7", OR, "number sequence position", "easy", 45,
  "27 numbers, so the middle is the 14th (9); third to its left is the 11th, 4.", "miscounting the middle by one")
q(42, "An alphabet series is given with term/s missing. Choose the correct alternative to replace the question mark.", "ejo&nbsp;&nbsp; tyd&nbsp;&nbsp; ins&nbsp;&nbsp; xch&nbsp;&nbsp; ?", "mrw|msx|nrw|nsx|nsw", AS, "three-letter terms", "medium", 50,
  "Every letter moves +15 (the same as −11): x→m, c→r, h→w.", "getting two letters right and the third one off by one")
q(43, MID, "(the five options are the words)", "Spouse|Squash|Sport|Sporadic|Sprout", DW, "middle word in order", "easy", 35, "Sporadic, Sport, <b>Spouse</b>, Sprout, Squash.", "placing 'Spr' before 'Spo'")
q(44, GAP, "ccbab _ caa _ bccc _ a _", "bbba|baab|babb|babc|baaa", LS, "fill the gaps: changing block", "hard", 70, "Blocks of four: ccba, bbca, aabc, ccba, b…: a double letter followed by the other two letters.", "looking for one block that repeats exactly")
q(45, OLW, "1. Mew&nbsp;&nbsp; 2. Howl&nbsp;&nbsp; 3. Bark&nbsp;&nbsp; 4. Grunt&nbsp;&nbsp; 5. Shout", "Howl|Bark|Mew|Grunt|Shout", OO, "word group", "easy", 20, "The others are animal sounds.", "the numbers 1–5 and the options A–E are in different orders")
q(46, D, "Ramakant walks northwards. After a while, he turns to his right and a little further to his left. Finally, after walking a distance of one kilometre, he turns to his left again. In which direction is he moving now?", "South|East|North|West|North-west", DD, "final direction", "easy", 30,
  "N → right E → left N → left W.", "counting the turns but not the direction faced at each turn")
q(47, MID, "(the five options are the words)", "Hillock|Hawker|Heaven|Hilt|History", DW, "middle word in order", "easy", 30, "Hawker, Heaven, <b>Hillock</b>, Hilt, History.", "'Hill' and 'Hilt' swapped")
q(48, "Five numbers are given. Out of these, four are alike in a certain way, while one is different. Choose the one which is different from the rest four.", "1) 120&nbsp;&nbsp; 2) 168&nbsp;&nbsp; 3) 290&nbsp;&nbsp; 4) 380&nbsp;&nbsp; 5) 728", "168|290|120|380|728", OO, "number group", "hard", 60,
  "11² − 1, 13² − 1, 17² + 1, 27² − 1; 380 is not next to a square.", "taking 290 as odd because it is +1, not −1")
q(49, D, "If 3^{rd} December, 2000 was Sunday, what day was 3^{rd} January, 2001?", "Wednesday|Thursday|Tuesday|Friday|Saturday", CC, "day after some days", "easy", 35, "December has 31 days: 31 = 4 weeks + 3 days, Sunday + 3 = Wednesday.", "using 30 days (Tuesday)")
q(50, "A matrix of certain characters is given. These characters follow a certain trend, row-wise or column-wise. Find out this trend and choose the missing character (?).", "4 × 4 number matrix (see figure)", "10|12|9|15|17", CP, "number matrix", "hard", 80,
  "In every column the first three numbers add up to 4 × the last: 8 + 9 + ? = 32, ? = 15.", "working along the rows, where there is no rule", "q50")
q(51, D, "A certain number of horses and an equal number of men are going somewhere. Half of the owners are on their horses' back while the remaining ones are walking along leading their horses. If the number of legs walking on the ground is 70, how many horses are there?", "12|14|10|16|18", PZ, "number puzzle", "medium", 50,
  "n horses have 4n legs and n/2 men walk on n legs: 5n = 70, n = 14.", "counting the legs of the riders too (6n)")
q(52, "Three words are related in some way. The relationship among the words in the question can best be represented by one of the five diagrams (a), (b), (c), (d) and (e) given below. Choose the correct answer.", "Men, Rodents, Living beings", VO, LV, "choose the diagram", "easy", 20,
  "Men and rodents are separate groups of living beings: (b).", "option letter A is diagram (b)", "venn")
q(53, D, "If LBAEHC is the code for BLEACH, then which of the following is coded as NBOLZKMH?", "LOBNHMKZ|OCPMALNI|OBNKZLHM|BNLOKZHM|MANKYJLG", CD, "swapped pairs, find the word", "medium", 40, "Letters change places in pairs: NB OL ZK MH → BN LO KZ HM.", "coding by letter shift; the answer is not a real word")
q(54, CHR, "Three circles with six spokes (see figure)", "622|631|262|824|484", CP, "numbers round a circle", "hard", 80, "Read three-digit numbers: 915 − 364 = 551, 789 − 543 = 246, 863 − 241 = 622.", "adding the six digits; in the second figure the lower number is the larger one", "q54")
q(55, OLW, "1. Calf&nbsp;&nbsp; 2. Cub&nbsp;&nbsp; 3. Piglet&nbsp;&nbsp; 4. Duckling&nbsp;&nbsp; 5. Hireling", "Cub|Piglet|Calf|Duckling|Hireling", OO, "word group", "easy", 25, "The others are young animals; a hireling is a hired person.", "'-ling' makes hireling look like duckling")
q(56, "", "Introducing a man, a woman said, \"His wife is the only daughter of my father.\" How is that man related to the woman?", "Father-in-law|Maternal uncle|Brother|Husband|Grandfather", BR, "pointing / introducing", "easy", 30, "The only daughter of her father is the woman herself, so the man is her husband.", "thinking of a sister although 'only' rules it out")
q(57, D, "A man is facing north-west. He turns 90° in the clockwise direction and then 135° in the anticlockwise direction. Which direction is he facing now?", "West|North|East|South|North-west", DD, "turning through angles", "easy", 35, "Net turn 45° anticlockwise from north-west: West.", "turning clockwise for the net 45° (North)")
q(58, "", "The sales representative could visit any of the following companies immediately after P except:", "R|Q|S|N|M", PZ, "ordering puzzle set", "medium", 45, "M comes before N, R and Q, so only S could stand with M before P; M must be 1st or 2nd.", "testing one schedule only", intro=SET_A)
q(59, "", "Which of the following must be true of the sales representative's schedule?", "She visits N before R.|She visits P before M.|She visits M before Q.|She visits P before S.|She visits Q before R.", PZ, "ordering puzzle set: must be true", "medium", 45, "M before N and N before Q give M before Q.", "'could be true' taken as 'must be true'")
q(60, "", "If the sales representative visits Q immediately before R and immediately after S, she must visit Q:", "second|fourth|first|fifth|sixth", PZ, "ordering puzzle set: extra condition", "medium", 60, "The block S Q R must follow P: M N P S Q R, so Q is fifth.", "placing the block before P")
q(61, "", "Which of the following could be the order in which the sales representative visits the six companies?", "Q,N,P,R,S,M|M,R,N,Q,P,S|M,S,P,N,R,Q|P,S,M,R,Q,N|P,R,M,N,Q,S", PZ, "ordering puzzle set: possible order", "easy", 35, "Only M,S,P,N,R,Q has P third, M before N and R, and N before Q.", "checking only one condition")
q(62, "", "If the sales representative visits S first, which company must she visit second?", "N|P|M|Q|R", PZ, "ordering puzzle set: extra condition", "easy", 35, "P is third and everybody else needs M earlier, so M is second.", "choosing N without checking M before N")
q(63, "", "How is P related to R?", "Mother|Sister|Grandfather|Grandmother|Husband", BR, "family set", "medium", 70, "P is the housewife, wife of Q and mother of T, who is the father of R.", "sex of P comes only from clue 5", intro=SET_B)
q(64, "", "How is R related to U?", "Sister|Brother or Sister|Brother|Wife|Mother", BR, "family set: not decided", "medium", 40, "R and U are the engineer (male) and the student (female), but not which is which.", "fixing R as the male engineer")
q(65, "", "Who among the following is the female doctor?", "Q|R|P|S|T", BR, "family set", "easy", 25, "The doctor is married to T and is the mother of R and U: S.", "taking T, the teacher, as the doctor")
q(66, "", "Which of the following is true about the granddaughter in the family?", "She is a student|She is an engineer|She is a lawyer|Data inadequate|She is a teacher", BR, "family set", "medium", 35, "The engineer is male, so the granddaughter is the student.", "choosing 'data inadequate' because her name is not known")
q(67, "", "Who among the following is the housewife?", "Q|S|P|T|U", BR, "family set", "easy", 30, "The married ladies are S (doctor) and P or Q; Q is the lawyer, so P.", "taking Q as the wife")
q(68, "", "Which of the following are in one of the two rows?", "CEB|DBF|FBC|AEF|ABF", SA, "two rows of three", "medium", 60, "D is second to the left of F with B between: D B F; the other row is A E C.", "putting C and D in one row", intro=SET_C)
q(69, "", "Which of the following are sitting diagonally opposite to each other?", "D and A|A and C|F and C|A and F|A and B", SA, "two rows of three", "medium", 35, "C is diagonal to D, so C faces F and A faces D; A and F are diagonal.", "mixing 'opposite' with 'diagonally opposite'")
q(70, "", "Who is sitting in between D and F?", "B|C|A|E|Either A or C", SA, "two rows of three", "easy", 20, "D B F.", "reading 'second to the left' as 'next to'")
q(71, "", "After interchanging seat with E, who will be the neighbours of D in the new position?", "F and B|Only B|C and A|Only A|Only C", SA, "two rows of three: exchange", "medium", 35, "D takes the middle of the other row, between A and C.", "giving the new neighbours of E")
q(72, "", "Which of the following are in the same row?", "E and D|C and B|A and E|A and B|C and D", SA, "two rows of three", "easy", 20, "A E C are in one row.", "using the facing person as a row neighbour")
q(73, "", "What is the percentage of students who got distinction?", "35%|40%|28%|38%|46%", LV, "numbers in a Venn diagram", "medium", 50, "42 + 47 + 50 + 12 + 15 + 13 + 11 = 190; 190 ÷ 500 = 38%.", "leaving out the middle 11 (35.8%)", "q73", intro=SET_D)
q(74, "", "What is the percentage of students who got distinction in two subjects?", "10%|8%|9%|12%|15%", LV, "numbers in a Venn diagram", "medium", 40, "Exactly two: 12 + 15 + 13 = 40; 8%.", "adding the 11 who have all three (10.2%, near option A)")
q(75, "", "The percentage of students with distinction marks in Mathematics is", "18.6%|19.2%|17.8%|20.6%|23.7%", LV, "numbers in a Venn diagram", "medium", 40, "50 + 15 + 13 + 11 = 89; 89 ÷ 500 = 17.8%.", "taking 'only Mathematics' (10%)")
assert len(Q) == 75
