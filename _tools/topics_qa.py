"""Quantitative Aptitude topic list for MAH MBA CET, following the syllabus (MAH_MBA_CET_Syllabus.pdf, Mathematics,
24 topics). 'Misc.' is split into the named topics the papers actually ask (Number Series, Clock, Calendar,
Probability, Permutation & Combination). Topics are never merged.
Each entry: name, folder slug, prep hours (estimate for a typical aspirant to reach exam level), strategy notes."""

T = [
 ("Simplification", 3, dict(
   concepts="BODMAS, powers and roots, fractions/decimals, approximation, unitary method.",
   formulas="a<super>2</super>−b<super>2</super>=(a−b)(a+b); (a±b)<super>2</super>; 5<super>n</super>=10<super>n</super>/2<super>n</super>; x% of y = y% of x.",
   shortcuts="Work from the units digit to eliminate options; round only when options are far apart.",
   plan="15 sums daily for 1 week with a 30 s limit each.",
   mistakes="Reading 5<super>4</super> as 54; sign errors with intermediate negatives; decimal slips.")),
 ("Ratio & Proportion", 3, dict(
   concepts="Dividing in a ratio, successive division, change of ratio after adding/removing, compounded ratios.",
   formulas="Share = part/sum × total; a:b and b:c → a:b:c by equating b.",
   shortcuts="Work in 'parts' (units) not rupees; check which share the question wants.",
   plan="20 questions over 2 sessions; mix pure ratio and word problems.",
   mistakes="Moving a quantity to one side but not removing it from the other; answering the wrong share.")),
 ("Ages", 2, dict(
   concepts="Present/past/future ages, age difference is constant, ratio of ages, family totals.",
   formulas="If ratio is a:b now and c:d after n years: (ak+n)/(bk+n)=c/d.",
   shortcuts="Plug options back; the difference of ages never changes.",
   plan="15 questions; time limit 35 s each.",
   mistakes="Answering the other person's age; adding years to only one person.")),
 ("Partnership", 2, dict(
   concepts="Profit ∝ capital × time; changing capital; late joiners; working partner salary.",
   formulas="Share ratio = Σ(capital × months) for each partner.",
   shortcuts="Divide all capitals by a common factor first (e.g. lakhs → units).",
   plan="15 questions incl. 5 with mid-way changes.",
   mistakes="Ignoring additions/withdrawals; counting months wrongly for late joiners.")),
 ("Percentage", 3, dict(
   concepts="Percent of a number, percent change, successive change, base of comparison, expenditure-consumption.",
   formulas="Successive a% and b% = a+b+ab/100; x is what % of y = 100x/y.",
   shortcuts="Fraction equivalents (12.5% = 1/8, 16.67% = 1/6); multiplying factor 1 ± p/100.",
   plan="25 questions; memorise fraction table first.",
   mistakes="Wrong base (dividing by the new value); adding percentages that apply to different bases.")),
 ("Profit & Loss", 4, dict(
   concepts="CP, SP, profit % on CP, articles bought/sold for a price, weighted profit, false weights.",
   formulas="SP = CP(1+p/100); overall % = total profit / total CP.",
   shortcuts="Use cost per article; for 'n articles for Rs x' compute unit CP first.",
   plan="25 questions incl. 8 two-lot/weighted problems.",
   mistakes="Profit % on SP instead of CP; simple average of two profit %s.")),
 ("Discount", 2, dict(
   concepts="Marked price, discount on MP, successive discounts, mark-up with discount.",
   formulas="SP = MP(1−d/100); successive d1, d2 = d1+d2−d1d2/100.",
   shortcuts="MP/CP = (100+p)/(100−d).",
   plan="15 questions; link with Profit & Loss.",
   mistakes="Taking discount on CP; adding successive discounts.")),
 ("Simple Interest", 2, dict(
   concepts="SI, amount, present worth, rate/time from SI, instalments.",
   formulas="SI = PRT/100; A = P(1+RT/100); PW = A/(1+RT/100).",
   shortcuts="SI for T years = T × one year's interest.",
   plan="12 questions.",
   mistakes="Present worth taken as A − SI on A (true discount slip).")),
 ("Compound Interest", 3, dict(
   concepts="Annual/half-yearly/quarterly compounding, CI−SI difference, population growth/depreciation.",
   formulas="A = P(1+r/n)<super>nt</super>; CI−SI (2 yrs) = P(r/100)<super>2</super>.",
   shortcuts="Use successive % (4% thrice = 12.4864%); principal like 15625 = 5<super>6</super> is chosen to cancel 1.04<super>3</super>.",
   plan="15 questions incl. quarterly and half-yearly.",
   mistakes="Not dividing the rate and multiplying the periods.")),
 ("Average", 2, dict(
   concepts="Mean, weighted average, change of average on adding/removing/replacing.",
   formulas="Total = average × count; new member = old avg + (count+1)×rise.",
   shortcuts="Deviation method around an assumed mean.",
   plan="15 questions.",
   mistakes="Using old count instead of new count; unit change (g to kg).")),
 ("Mixture & Alligation", 3, dict(
   concepts="Alligation rule, mean price, mixtures with profit, replacement.",
   formulas="(dearer − mean):(mean − cheaper) = cheap : dear; replacement: final = initial × (1−x/V)<super>n</super>.",
   shortcuts="If SP and profit are given, find mean CP first.",
   plan="15 questions incl. 5 with profit.",
   mistakes="Using SP as the mean price; reversing the ratio.")),
 ("Time & Work", 3, dict(
   concepts="Work rate, combined work, efficiency, man-days/man-hours, wages.",
   formulas="M1D1H1/W1 = M2D2H2/W2; time ∝ 1/efficiency.",
   shortcuts="LCM method (total work = LCM of days).",
   plan="20 questions.",
   mistakes="Multiplying time by efficiency ratio instead of dividing.")),
 ("Pipe & Cistern", 2, dict(
   concepts="Inlet/outlet pipes, leaks, number of pipes, alternate opening.",
   formulas="Net rate = Σ fill rates − Σ empty rates.",
   shortcuts="Tank capacity = LCM of times; rates become integers.",
   plan="12 questions.",
   mistakes="Answering the count of filling pipes when waste pipes are asked.")),
 ("Time Speed Distance", 3, dict(
   concepts="Speed, average speed, relative speed, ratio of speeds/times.",
   formulas="km/h × 5/18 = m/s; average speed (equal distances) = 2xy/(x+y).",
   shortcuts="Speed ratio = distance ratio ÷ time ratio.",
   plan="15 questions.",
   mistakes="Inverted ratios; arithmetic mean for average speed.")),
 ("Problem on Trains", 2, dict(
   concepts="Crossing a pole, platform, another train; same and opposite directions.",
   formulas="Time = (sum of lengths)/(relative speed).",
   shortcuts="Convert speed to m/s once at the start.",
   plan="12 questions.",
   mistakes="Forgetting train length or platform length; unit conversion.")),
 ("Boat & Stream", 2, dict(
   concepts="Upstream/downstream speed, still-water speed, stream speed, round trips.",
   formulas="b = (d+u)/2; s = (d−u)/2.",
   shortcuts="Convert minutes to hours before finding speeds.",
   plan="10 questions.",
   mistakes="Using downstream speed for still water.")),
 ("DI", 8, dict(
   concepts="Bar graph, pie chart, table, line graph, caselets: ratio, % change, averages, totals.",
   formulas="% change = (new−old)/old × 100; pie angle = share × 360°.",
   shortcuts="Read all values once into a small table; compare totals instead of averages.",
   plan="2 DI sets (5 Q each) every day; always time the set (6 min).",
   mistakes="% change on the wrong base; ties (both X and Z); unit options (lakh/thousand).")),
 ("DS", 3, dict(
   concepts="Data sufficiency with two statements; standard 5-option code.",
   formulas="No new formula; decide sufficiency, do not solve fully.",
   shortcuts="Test each statement alone first; watch for hidden constraints (integers, positive).",
   plan="15 questions.",
   mistakes="Solving completely and running out of time; assuming extra facts.")),
 ("Number System", 6, dict(
   concepts="Divisibility, HCF and LCM, remainders, unit digits, factors, abcabc type numbers.",
   formulas="HCF × LCM = product (two numbers); numbers in ratio a:b:c with HCF h → LCM = h × LCM(a,b,c).",
   shortcuts="Digit-sum for 3 and 9; alternating sum for 11; abcabc = abc × 7 × 11 × 13.",
   plan="30 questions over 3 sessions; one session per sub-concept.",
   mistakes="Giving the HCF when LCM is asked; 'only' options when several divisors work; remainder vs divisor − remainder.")),
 ("Algebra", 5, dict(
   concepts="Linear equations, integer solutions, quadratic equations, inequalities, identities.",
   formulas="ax + by = c integer solutions: step by lcm; roots sum −b/a, product c/a.",
   shortcuts="Back-substitute options.",
   plan="20 questions.",
   mistakes="Reversing operations in the wrong order; answering the other variable.")),
 ("Geometry", 6, dict(
   concepts="Triangles, circles, polygons, similarity, Pythagoras, angles.",
   formulas="Sum of interior angles (n−2)×180°; area of equilateral triangle √3a<super>2</super>/4.",
   shortcuts="Pythagorean triplets (3-4-5, 5-12-13, 8-15-17).",
   plan="20 questions.",
   mistakes="Mixing exterior and interior angles.")),
 ("Mensuration", 5, dict(
   concepts="Area and perimeter, volume and surface area of solids, melting/recasting.",
   formulas="Cylinder πr<super>2</super>h; cone ⅓πr<super>2</super>h; sphere ⁴⁄₃πr<super>3</super>.",
   shortcuts="Keep π symbolic till the last step.",
   plan="20 questions.",
   mistakes="Curved vs total surface area; diameter vs radius.")),
 ("Trigonometry", 3, dict(
   concepts="Ratios, standard angles, identities, heights and distances.",
   formulas="sin<super>2</super>θ+cos<super>2</super>θ=1; tan 45°=1, tan 60°=√3.",
   shortcuts="Use 30-60-90 and 45-45-90 side ratios.",
   plan="10 questions.",
   mistakes="Using sin for tan in height problems.")),
 ("Number Series", 3, dict(
   concepts="Wrong term / missing term: differences, ratios, alternating operations, squares/cubes.",
   formulas="None; test differences, ratios, ×n±k patterns.",
   shortcuts="Check the first three terms to guess the rule, then test every term.",
   plan="20 series; 30 s each.",
   mistakes="Stopping at the first odd-looking number; not verifying the full series.")),
 ("Clock", 2, dict(
   concepts="Angle between hands, coincidences/right angles, fast/slow clocks.",
   formulas="Angle = |30H − 5.5M|; right angles: 44 in a day, coincidences 22.",
   shortcuts="Hands meet every 720/11 min.",
   plan="10 questions.",
   mistakes="Adding gain for a slow clock; 48 right angles.")),
 ("Calendar", 2, dict(
   concepts="Odd days, day of the week for a date, leap years, repeating calendars.",
   formulas="Ordinary year 1 odd day, leap year 2; century leap if divisible by 400.",
   shortcuts="Count odd days from a known reference date.",
   plan="10 questions.",
   mistakes="1900 treated as leap; counting both end dates.")),
 ("Probability", 3, dict(
   concepts="Cards, dice, coins, balls drawn with/without replacement.",
   formulas="P = favourable/total; nCr for selections.",
   shortcuts="Complement for 'at least one'.",
   plan="15 questions.",
   mistakes="With vs without replacement; 'or' with overlapping events.")),
 ("Permutation & Combination", 4, dict(
   concepts="Selections with conditions, arrangements, 'at least/at most' cases.",
   formulas="nCr = n!/(r!(n−r)!); nPr = n!/(n−r)!.",
   shortcuts="Case-split for 'at least'; complement when cases are many.",
   plan="15 questions.",
   mistakes="Double counting by choosing 'some first then the rest from all'.")),
]

def slug(name):
    return (name.replace(" & ", "_and_").replace("&", "and").replace(" ", "_"))

TOPICS = [dict(no=i+1, name=n, slug=f"Topic{i+1:02d}_{slug(n)}", hours=h, **s) for i, (n, h, s) in enumerate(T)]
BY_NAME = {t["name"]: t for t in TOPICS}
