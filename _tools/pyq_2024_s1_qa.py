# Transcription of "MBA CET 2024 Slot 1 Quantitative Aptitude (1).pdf" (9 March 2024, Slot I).
# Read visually from the page images (the question text is embedded as pictures).
# Markup: <super>..</super> for powers, <frac>a/b</frac> for stacked fractions (rendered by pdfkit).
# time = estimated seconds for a prepared candidate; diff = easy / medium / hard.

SOURCE = "MBA CET 2024 Slot 1 Quantitative Aptitude (1).pdf"
PAPER = "MAH MBA CET 2024, 9 March 2024, Slot I: Quantitative Aptitude"

BAR = {  # Q41-45: paper production (lakh tonnes), read from the bar chart
    "years": [2006, 2007, 2008, 2009, 2010],
    "X": [30, 45, 25, 50, 40],
    "Y": [25, 35, 35, 40, 50],
    "Z": [35, 40, 45, 35, 35],
}
PIE = {  # Q46-50: land under food crops (degrees), read from the pie chart
    "Wheat": 72, "Rice": 72, "Others": 99, "Maize": 45, "Bajra": 18, "Jowar": 18, "Barley": 36,
}

DIR_SOLVE = "Solve the following question and mark the best possible option."
DIR_WRONG = "Find the wrong number in the series."
DIR_BAR = ("The bar graph gives the production of paper (in lakh tonnes) by three companies X, Y and Z "
           "over the last 5 years (2006-2010).")
DIR_PIE = "The pie chart gives the distribution of land (in acres) in a village under various food crops."

Q = [
 dict(n=1, dir=DIR_WRONG, stem="2880, 480, 92, 24, 8, 4, 4", opts=["92","24","480","8","4"], key="A",
      topic="Number Series", sub="Wrong term: successive division (÷6, ÷5, ÷4 ...)", diff="easy", time=40,
      trap="96 vs 92 is a near miss; spotting the ÷6, ÷5, ÷4 ... rule from the first two terms"),
 dict(n=2, dir=DIR_SOLVE, stem="How many times are the hands of a clock at right angle in a day?",
      opts=["24","44","22","48","54"], key="B",
      topic="Clock", sub="Right angles in 24 hours", diff="easy", time=25,
      trap="48 (2 per hour) ignores the 4 lost at 3 and 9 o'clock; 22 is for 12 hours"),
 dict(n=3, dir=DIR_SOLVE, stem="Find the compound interest on Rs.15625 for 9 months at 16% per annum compounded quarterly?",
      opts=["Rs. 1941","Rs. 1951","Rs. 1851","Rs. 1961","Rs. 1971"], key="B",
      topic="Compound Interest", sub="Quarterly compounding, fractional year", diff="medium", time=60,
      trap="Using 16% for 3 periods instead of 4%; SI (1875) is not offered, options are 10 apart"),
 dict(n=4, dir=DIR_SOLVE, stem=("A person divided Rs. 10800 among his three sons in the ratio 3 : 4 : 5. Second son kept "
      "Rs. 1000 for himself, gave Rs. 600 to his wife and divided the remaining money among his two daughters "
      "in the ratio 11 : 9. Then one of his daughters received?"),
      opts=["Rs 1050","Rs 1100","Rs 1000","Rs 1150","Rs.3000"], key="B",
      topic="Ratio & Proportion", sub="Successive division in a ratio", diff="easy", time=45,
      trap="Only one daughter's share (1100) is listed; 900 is not, so 'one of' means the larger share"),
 dict(n=5, dir=DIR_SOLVE, stem=("A, B and C enter into a partnership. A initially invests Rs. 25 lakhs and adds another "
      "Rs. 10 lakhs after one year. B initially invests Rs. 35 lakhs and withdraws Rs. 10 lakhs after 2 years and C "
      "invests Rs 30 lakhs. In what ratio should the profits be divided at the end of 3 years?"),
      opts=["20 : 20 : 19","20 : 19 : 18","10 : 10 : 9","19 : 19 : 18","2 : 3 : 7"], key="D",
      topic="Partnership", sub="Changing capital (capital × time)", diff="medium", time=60,
      trap="Ignoring the mid-way change gives 25:35:30; mixing up who adds and who withdraws"),
 dict(n=6, dir=None, stem=("If 10 years are subtracted from the present age of Mr. Roy and the remainder divided by 14, "
      "then you would get the present age of his grandson Sachin. If Sachin is 9 years younger to Saloni whose age "
      "is 14 years, then what is the present age of Mr. Roy?"),
      opts=["70 years","74 years","60 years","80 years","90 years"], key="D",
      topic="Ages", sub="Linear relation between ages", diff="easy", time=35,
      trap="Taking Sachin as 14 + 9 = 23; forgetting to add the 10 back (70)"),
 dict(n=7, dir=None, stem="The number which exceeds 16% of it by 42 is?",
      opts=["52","58","50","60","80"], key="C",
      topic="Percentage", sub="x − p% of x = k", diff="easy", time=25,
      trap="Reading as 16% of x = 42 or x + 16% = 42"),
 dict(n=8, dir=None, stem="Ten percent of twenty plus twenty percent of ten equals?",
      opts=["20 percent of 100","10 percent of 400","10 percent of 20","2 percent of 200","10 percent of 10"], key="D",
      topic="Percentage", sub="Percent of a number; option expressions", diff="easy", time=25,
      trap="Options are expressions, not numbers; each must be evaluated"),
 dict(n=9, dir=None, stem=("Sanket purchased 20 dozen notebooks at Rs 48 per dozen. He sold 8 dozen at 10 % profit and the "
      "remaining 12 dozen with 20% profit. What is his profit percentage in the transaction?"),
      opts=["15","16","7.68","19.2","24"], key="B",
      topic="Profit & Loss", sub="Weighted overall profit %", diff="easy", time=40,
      trap="Simple average 15% instead of weighted 16%; 153.6 rupee profit confused with %"),
 dict(n=10, dir=None, stem=("A company produces on an average 4000 items per month for the first 3 months. How many items "
      "it must produce on an average per month over the next 9 months, to average 4375 items per month over the whole?"),
      opts=["4600","4680","4500","4710","4000"], key="C",
      topic="Average", sub="Required average for remaining period", diff="easy", time=40,
      trap="Dividing the shortfall by 12 instead of 9"),
 dict(n=11, dir=DIR_SOLVE, stem="A card is drawn from a pack of 52 cards. The probability of getting a queen of club or a king of heart is?",
      opts=["<frac>2/13</frac>","<frac>1/26</frac>","<frac>1/13</frac>","<frac>1/52</frac>","<frac>1/25</frac>"], key="B",
      topic="Probability", sub="Single draw, specific cards", diff="easy", time=20,
      trap="2/13 treats it as 'any queen or king'"),
 dict(n=12, dir=DIR_SOLVE, stem=("Eight pipes are fitted to a water tank. Some of these are water pipes to fill the tank and the "
      "remaining are waste pipes used to empty the tank. Each water pipe can fill the tank in 12 hours and each "
      "waste pipe can empty it in 36 hours. On opening all the pipes an empty tank is filled in 3 hours. The number "
      "of waste pipe is?"),
      opts=["3","4","2","5","6"], key="A",
      topic="Pipe & Cistern", sub="Number of inlet/outlet pipes", diff="medium", time=60,
      trap="Answering 5 (the number of filling pipes) instead of waste pipes"),
 dict(n=13, dir=DIR_SOLVE, stem=("Of 132 examinees of a certain school, the ratio of successful to unsuccessful candidates is "
      "9:2. If 4 more students had passed, what would have been the ratio of successful to unsuccessful students?"),
      opts=["4 : 25","28 : 5","25 : 4","3 : 28","5 : 28"], key="B",
      topic="Ratio & Proportion", sub="Ratio change after a transfer", diff="easy", time=40,
      trap="Adding 4 to passed without removing 4 from failed (112:24 = 14:3, not offered)"),
 dict(n=14, dir=DIR_SOLVE, stem="The L.C.M. of 148 and 185 is?",
      opts=["740","2960","680","3700","37"], key="A",
      topic="Number System", sub="LCM of two numbers", diff="easy", time=25,
      trap="37 is the HCF; product/1 traps"),
 dict(n=15, dir=None, stem="By selling 45 lemons for Rs 40, a man loses 20%. How many should he sell for Rs 24 to gain 20% in the transaction?",
      opts=["18","20","16","22","24"], key="A",
      topic="Profit & Loss", sub="Articles bought/sold for a price", diff="medium", time=60,
      trap="Applying +20% to SP instead of CP"),
 dict(n=16, dir=DIR_SOLVE, stem=("A certain distance is covered by a cyclist at a certain speed. If a jogger covers half the "
      "distance in double the time, the ratio of the speed of the jogger to that of the cyclist is:"),
      opts=["2 : 1","1 : 4","1 : 2","4 : 1","3 : 7"], key="B",
      topic="Time Speed Distance", sub="Speed ratio from distance and time ratios", diff="easy", time=25,
      trap="Inverting the ratio (4 : 1)"),
 dict(n=17, dir=DIR_SOLVE, stem="8899 − 6644 − 3322 = ? − 1122",
      opts=["65","75","55","85","95"], key="C",
      topic="Simplification", sub="Addition/subtraction with unknown", diff="easy", time=25,
      trap="Sign slip on the negative intermediate (−1067)"),
 dict(n=18, dir=DIR_SOLVE, stem=("A can do a piece of work in 10 days working 8 hours per day. If B is two-thirds as efficient as A, "
      "then in how many days can B alone do the same piece of work, working 5 hours per day?"),
      opts=["18","20","15","24","28"], key="D",
      topic="Time & Work", sub="Efficiency and man-hours", diff="medium", time=45,
      trap="Multiplying by 2/3 instead of dividing (efficiency vs time)"),
 dict(n=19, dir=None, stem="What percentage of numbers from 1 to 50 have squares that end in the digit 1?",
      opts=["5","10","1","11","20"], key="E",
      topic="Number System", sub="Unit digit of squares", diff="easy", time=35,
      trap="Counting only numbers ending in 1 (5 numbers, 10%); missing those ending in 9"),
 dict(n=20, dir=DIR_WRONG, stem="40960, 10240, 2560, 640, 200, 40, 10",
      opts=["40","200","640","2560","10240"], key="B",
      topic="Number Series", sub="Wrong term: constant ratio (÷4)", diff="easy", time=25,
      trap="40 looks odd beside 200, but 160 is the missing term"),
 dict(n=21, dir=DIR_SOLVE, stem="325325 is a six-digit number. It is divisible by..... from the following options.",
      opts=["11 only","13 only","7 only","9 only","7,11 and 13"], key="E",
      topic="Number System", sub="abcabc = abc × 1001", diff="easy", time=20,
      trap="'only' options: each of 7, 11, 13 divides, so a single 'only' choice is wrong"),
 dict(n=22, dir=None, stem="A number is doubled and 9 is added. If the resultant is trebled, it becomes 75. What is that number?",
      opts=["6","8","3.5","9","7"], key="B",
      topic="Algebra", sub="Linear equation in one variable", diff="easy", time=25,
      trap="Doing operations in the wrong order (75/3 − 9 = 16, then forgetting to halve)"),
 dict(n=23, dir=DIR_SOLVE, stem=("A basket contains 4 red, 5 blue and 3 green marbles. If 2 marbles are drawn at random from the "
      "basket, what is the probability that both are red?"),
      opts=["<frac>1/2</frac>","<frac>1/11</frac>","<frac>3/7</frac>","<frac>1/6</frac>","<frac>3/5</frac>"], key="B",
      topic="Probability", sub="Two draws without replacement", diff="easy", time=35,
      trap="With replacement (1/9) or using 4/12 only"),
 dict(n=24, dir=DIR_SOLVE, stem=("In what ratio must a grocer mix two varieties of tea worth Rs. 60 a kg and Rs. 65 a kg so that by "
      "selling the mixture at Rs. 68.20 a kg he may gain 10%?"),
      opts=["3 : 4","3 : 5","3 : 2","4 : 5","3 : 7"], key="C",
      topic="Mixture & Alligation", sub="Alligation with profit on SP", diff="medium", time=50,
      trap="Using 68.20 as the mean price instead of CP 62; reversing the ratio (2 : 3)"),
 dict(n=25, dir=DIR_SOLVE, stem=("A tailor has 37.5 meters of cloth and he has to make 8 pieces out of a metre of cloth. How many "
      "pieces can he make out of this cloth?"),
      opts=["300","360","320","400","375"], key="A",
      topic="Simplification", sub="Unitary method", diff="easy", time=15,
      trap="Decimal slip (375)"),
 dict(n=26, dir=None, stem=("A man bought some oranges at Rs 10 per dozen and bought the same number of oranges at Rs 8 per dozen. "
      "He sold these oranges at Rs 11 per dozen and gained Rs 120. The total number of oranges bought by him was?"),
      opts=["40 dozens","50 dozens","30 dozens","60 dozens","70 dozens"], key="D",
      topic="Profit & Loss", sub="Two lots at different cost, one SP", diff="medium", time=50,
      trap="Answering 30 dozens (each lot) instead of the total"),
 dict(n=27, dir=DIR_SOLVE, stem="The number 534677 is divided by 777. The difference of divisor and remainder is?",
      opts=["676","687","577","789","777"], key="A",
      topic="Number System", sub="Division: remainder", diff="medium", time=50,
      trap="Reporting the remainder (101) or quotient-based numbers"),
 dict(n=28, dir=None, stem=("The average weight of a class of 24 students is 35 kg. If the weight of the teacher be included, the "
      "average rises by 400 g. The weight of the teacher is?"),
      opts=["50 kg","53 kg","45 kg","55 kg","24 kg"], key="C",
      topic="Average", sub="New member changes average", diff="easy", time=30,
      trap="Unit change g to kg; using 24 instead of 25 members (44.6)"),
 dict(n=29, dir=DIR_SOLVE, stem=("A train crosses a platform 100 m long in 60 seconds at a speed of 45 km/hr. The time taken by the "
      "train to cross an electric pole is:"),
      opts=["52 sec","1 minute","8 sec","20 sec","30 sec"], key="A",
      topic="Problem on Trains", sub="Platform to pole", diff="easy", time=40,
      trap="km/h to m/s slip; forgetting to subtract platform length"),
 dict(n=30, dir=DIR_SOLVE, stem=("In every 30 minutes the time of a watch increases by 3 minutes. After showing the correct time at 5 a.m; "
      "what time will the watch show after 6 hours?"),
      opts=["11 : 30 a.m.","11 : 36 a.m.","10 : 54 a.m.","11 : 42 a.m.","11 : 38 p.m."], key="B",
      topic="Clock", sub="Fast watch (gain per interval)", diff="easy", time=30,
      trap="Subtracting the gain (10:54) as if the watch were slow"),
 dict(n=31, dir=DIR_SOLVE, stem=("From a group of 7 men and 6 women, 5 persons are to be selected to form a committee so that at least 3 "
      "men are there on the committee. In how many ways can it be done?"),
      opts=["645","735","564","756","765"], key="D",
      topic="Permutation & Combination", sub="'At least' selection by cases", diff="medium", time=60,
      trap="Missing the 5-men case (735) or using 7C3 × 10C2 (double counting)"),
 dict(n=32, dir=None, stem=("The difference between the ages of two men is 10 years. 15 years ago, the elder one was twice as old as "
      "the younger one. The present age of the elder man is?"),
      opts=["35 years","45 years","25 years","52 years","55 years"], key="A",
      topic="Ages", sub="Difference and past ratio", diff="easy", time=35,
      trap="Answering the younger man's age (25)"),
 dict(n=33, dir=DIR_SOLVE, stem="The value of 112 × 5<super>4</super>",
      opts=["70000","76500","6700","77200","11154"], key="A",
      topic="Simplification", sub="Powers (5<super>4</super> = 10<super>4</super>/2<super>4</super>)", diff="easy", time=20,
      trap="Reading 5<super>4</super> as 54 gives 6048; 11154 is a digit-joining trap"),
 dict(n=34, dir=DIR_SOLVE, stem="Which one of the following number is divisible by 3?",
      opts=["2345678","2876423","4006020","9566003","3456785"], key="C",
      topic="Number System", sub="Divisibility by 3 (digit sum)", diff="easy", time=30,
      trap="Large-looking numbers; only the digit sum matters"),
 dict(n=35, dir=DIR_SOLVE, stem=("A boatman goes 2 km against the current of the stream in 1 hour and goes 1 km along the current in "
      "10 minutes. How long will it take to go 5 in stationary water?"),
      opts=["1 hour","1 hr 15 min","40 minutes","1 hr 30 min","50 minutes"], key="B",
      topic="Boat & Stream", sub="Still-water speed from up/down speeds", diff="easy", time=40,
      trap="Using downstream speed 6 km/h (50 min)"),
 dict(n=36, dir=DIR_SOLVE, stem="What is the present worth of Rs 132 due in 2 years at 5% simple interest per annum?",
      opts=["Rs 118.80","Rs 120","Rs 112","Rs 122","Rs 132"], key="B",
      topic="Simple Interest", sub="Present worth", diff="easy", time=30,
      trap="Subtracting 10% of 132 (118.80) instead of dividing by 1.10"),
 dict(n=37, dir=DIR_WRONG, stem="1, 3, 10, 21, 64, 129, 356, 777",
      opts=["21","64","10","129","356"], key="E",
      topic="Number Series", sub="Wrong term: alternating ×2+1, ×3+1", diff="medium", time=60,
      trap="Checking only the last step; 388 is the right term"),
 dict(n=38, dir=DIR_SOLVE, stem="Three numbers are in the ratio of 3:4:5 and their L.C.M. is 2400. Their H.C.F. is",
      opts=["80","120","40","200","20"], key="C",
      topic="Number System", sub="HCF from ratio and LCM", diff="medium", time=40,
      trap="Answering the smallest number 3k = 120 instead of k = 40; 2400/12 = 200 uses the wrong LCM"),
 dict(n=39, dir=DIR_SOLVE, stem=("A pineapple costs Rs. 7 each. A watermelon costs Rs 5 each. X spends Rs. 38 on these fruits. The "
      "number of pineapples purchased is?"),
      opts=["3","4","2","5","7"], key="B",
      topic="Algebra", sub="Integer solution of 7p + 5w = 38", diff="easy", time=35,
      trap="Answering the number of watermelons (2)"),
 dict(n=40, dir=DIR_SOLVE, stem=("Aman started a business investing Rs. 70000. Rakhi joined him after six months with an amount of "
      "Rs. 105000 and Sagar joined them with Rs. 1.4 lakhs after another six months. The amount of profit earned "
      "should be distributed in what ratio among Aman, Rakhi and Sagar respectively, 3 years after Aman started "
      "the business?"),
      opts=["12 : 15: 16","42 : 45: 56","7 : 6: 10","1 : 2: 3","5 : 6: 7"], key="A",
      topic="Partnership", sub="Late joiners", diff="medium", time=50,
      trap="Using 12-month year for 'after another six months' (Sagar 18 months)"),
 dict(n=41, dir=DIR_BAR, set="bar", stem=("What is the ratio of the average production of Company X during the period 2008-2010 to "
      "the average production of Company Y during the same period?"),
      opts=["15 : 17","23 : 25","1 : 1","27 : 29","1 : 7"], key="B",
      topic="DI", sub="Bar graph: ratio of averages", diff="easy", time=40,
      trap="Taking 2007-2010 or the whole period"),
 dict(n=42, dir=DIR_BAR, set="bar", stem="What is the percentage increase in the production of Company Y from 2006 to 2009?",
      opts=["45%","50%","30%","60%","75%"], key="D",
      topic="DI", sub="Bar graph: % change", diff="easy", time=30,
      trap="Dividing by the final value (37.5%)"),
 dict(n=43, dir=DIR_BAR, set="bar", stem="The average production for 5 years was maximum for which company?",
      opts=["Y","Z","X","X and Y both","X and Z both"], key="E",
      topic="DI", sub="Bar graph: totals comparison", diff="medium", time=45,
      trap="Tie: X and Z both total 190; picking only one"),
 dict(n=44, dir=DIR_BAR, set="bar", stem="What is the difference between the production of Company Z in 2008 and Company Y in 2006?",
      opts=["20 lakh tons","20 thousand tons","2 lakh tons","200 lakh tons","2 thousand tons"], key="A",
      topic="DI", sub="Bar graph: difference with unit options", diff="easy", time=20,
      trap="Unit options: lakh vs thousand"),
 dict(n=45, dir=DIR_BAR, set="bar", stem="For which of the following years, the percentage rise or fall in production from the previous year is the maximum for Company Y?",
      opts=["2008","2009","2007","2010","2007 and 2010"], key="C",
      topic="DI", sub="Bar graph: maximum % change", diff="medium", time=50,
      trap="Largest absolute change (2010, +10) is not largest % change (2007, +40%)"),
 dict(n=46, dir=DIR_PIE, set="pie", stem="If the total area under jowar was 1.5 million acres, then what was the area (in million acres) under rice?",
      opts=["7.5","9","6","4.5","1.5"], key="C",
      topic="DI", sub="Pie chart: angle proportion", diff="easy", time=25,
      trap="Using wheat + rice or 'Others'"),
 dict(n=47, dir=DIR_PIE, set="pie", stem=("If the yield per acre of rice was 50% more than that of barley, then the production of barley is "
      "what percent of that of rice?"),
      opts=["33<frac>1/3</frac>%","35%","30%","36%","50%"], key="A",
      topic="DI", sub="Pie chart: area × yield", diff="medium", time=50,
      trap="Ignoring yield (50%) or applying 50% the wrong way round"),
 dict(n=48, dir=DIR_PIE, set="pie", stem="Which combination of three crops contributes to 50% of the total area under the food crops?",
      opts=["Rice, Wheat and Jowar","Rice, Wheat and Barley","Wheat, Barley and Jowar","Bajra, Maize and Rice","Maize, Bajra, Jowar"], key="B",
      topic="DI", sub="Pie chart: sum to 180°", diff="easy", time=30,
      trap="Jowar (18°) vs Barley (36°) swap"),
 dict(n=49, dir=DIR_PIE, set="pie", stem=("If the total area goes up by 5%, and the area under wheat production goes up by 12%, then what will "
      "be the angle for wheat in the new pie-chart?"),
      opts=["76.8°","80.6°","62.4°","84.2°","10.4°"], key="A",
      topic="DI", sub="Pie chart: new angle after growth", diff="medium", time=50,
      trap="72 × 1.12 = 80.6° ignores the 5% rise in the total area"),
 dict(n=50, dir=DIR_PIE, set="pie", stem="If the production of wheat is 6 times that of barley, then what is the ratio between the yield per acre of wheat and barley?",
      opts=["3 : 1","12 : 1","3 : 2","2 : 3","6 : 1"], key="A",
      topic="DI", sub="Pie chart: yield = production / area", diff="medium", time=40,
      trap="Multiplying by the area ratio (12 : 1) instead of dividing"),
]

NOTES = [
    "All question text is image-only in the PDF; it was read visually from the rendered pages.",
    "Pages 2, 3 and 9 are advertisements and were ignored.",
    "The explanation pages (pp. 32-37) belong to a DIFFERENT paper: e.g. their Q1 is an AP sum (3075), their Q25 a clock "
    "angle, their Q41-45 a rent/tuition caselet. None of them match this paper. They were not used.",
    "Q35: the stem says 'to go 5 in stationary water'; the unit 'km' is missing (misprint). Read as 5 km.",
    "Q30: 'time of a watch increases by 3 minutes' means the watch gains 3 min per 30 min of real time.",
    "Q4: the question asks 'one of his daughters'; only the larger share (Rs 1100) is offered, the smaller (Rs 900) is not.",
]
