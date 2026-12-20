"""Order & Ranking: 30 question types, two of each. The solver reads the printed text and counts on a real row of places."""
import re
from itertools import permutations
from collections import Counter
from lrkit import Kit, clean, sup, nums, ordn
NAME = "Order & Ranking"; SHORT = "order"; KIT = K = Kit(1); add = K.add; R = K.rule
EASY_TEXT = "One formula or one scan of the row."
PATTERN = ("2024 Slot 1 LR: total in a row with boys between (1), rank from the other end (1), tests on a row of digits (2: a digit with conditions on both neighbours, a place counted from the middle). "
           "Exchanges, overlap cases, mixed letter-digit-symbol rows and comparison orders follow the syllabus.")
Ss = lambda n: sup(n)
# ---- easy
for n, r, s in ((45, 17, "In a queue of {} persons, Meera is {} from the front. What is her place from the back?"), (63, 28, "{} cyclists finish a race and Tarun comes in {}. How many places is he from the last, if the last cyclist is counted as first from the end?")):
    if n == 63: s = "{} cyclists finish a race and Tarun comes in {}. If we count from the last cyclist, at which place is he?"
    add("E", "place from the other end", s.format(n, Ss(r)), Ss(n-r+1), [(Ss(n-r), "subtracts without adding 1"), (Ss(n-r+2), "adds 1 twice"), (Ss(r), "repeats the given place"), (Ss(n-r-1), "subtracts 1 instead of adding it")], f"{n} − {r} + 1 = {n-r+1}.", "places")
@R(r"^In a queue of|^\d+ cyclists finish")
def _(m, o, d, data): n, r = nums(m.string); return ordn(list(range(n, 0, -1))[r-1])
for a, b, s in ((19, 24, "Counting lockers along a wall, Nisha finds that her own locker is number {} from one side and number {} from the other. What is the number of lockers?"), (31, 16, "A book on a shelf is {} from the top and {} from the bottom of a pile. How many books does the pile have?")):
    s = s.replace("A book on a shelf", "A book")
    add("E", "total from both places", s.format(*((a, b) if 'locker' in s else (Ss(a), Ss(b)))), a+b-1, [(a+b, "counts the same one twice"), (a+b+1, "adds 1 instead of subtracting it"), (a+b-2, "leaves the one itself out"), (abs(a-b), "subtracts the places")], f"{a} + {b} − 1 = {a+b-1}.")
@R(r"^Counting lockers|^A book is")
def _(m, o, d, data): a, b = nums(m.string); return len(list(range(a-1))+["x"]+list(range(b-1)))
def rowq(t): return [int(x) for x in re.search(r"((?:\d ){8,}\d)", clean(t)+" ")[1].split()]
for row, v, k, side in (("6 3 9 1 5 8 2 7 4 6 3 5", 7, 4, "left"), ("4 8 1 6 3 9 5 2 7 8 4 1", 9, 5, "right")):
    L = list(map(int, row.split())); i = L.index(v); j = i-k if side == "left" else i+k; f = lambda x: L[x] if 0 <= x < len(L) else None
    add("E", "place in a digit row", f"Look at the row of digits. Which digit is {Ss(k)} to the {side} of the digit {v}?<br/>{row}", L[j], [(x, y) for x, y in ((f(2*i-j), f"goes to the {'right' if side == 'left' else 'left'}"), (f(j+1), "one place short" if side == "left" else "one place too far"), (f(j-1), "one place too far" if side == "left" else "one place short"), (L[k-1], "counts from the left end of the row"), (L[-k], "counts from the right end of the row"), (f(i+1), "neighbour of the given digit"), (f(i-1), "neighbour of the given digit")) if x is not None and x != L[j]], f"{v} is at place {i+1}. {i+1} {'−' if side == 'left' else '+'} {k} = {j+1}: the digit is {L[j]}.", "digits")
@R(r"^Look at the row of digits\. Which digit is (\d)\w\w to the (left|right) of the digit (\d)")
def _(m, o, d, data): L = rowq(m.string); i = L.index(int(m[3])); return L[i-int(m[1])] if m[2] == "left" else L[i+int(m[1])]
for n, a, b, p, q, w in ((50, 13, 18, "Arif", "Bela", "children"), (72, 25, 29, "Om", "Pia", "passengers")):
    add("E", "persons between two", f"In a row of {n} {w}, {p} is {Ss(a)} from the left and {q} is {Ss(b)} from the right. How many {w} stand between them?", n-a-b, [(n-a-b+1, "counts one of the two persons"), (n-a-b+2, "counts both persons"), (n-a-b-1, "subtracts 1 without need"), (a+b, "adds the two places")], f"{n} − {a} − {b} = {n-a-b}.")
@R(r"^In a row of (\d+) \w+, \w+ is (\d+)\w\w from the left and \w+ is (\d+)\w\w from the right\. How many \w+ stand between")
def _(m, o, d, data): n, a, b = map(int, m.groups()); r = list(range(1, n+1)); return len(r[r.index(a)+1:r.index(n-b+1)])
def scan(d, row, f, concept, cond, alts, note, w=3):
    L = list(map(int, row.split())); n = f(L); st = f"How many {cond}<br/>{row}"
    add(d, concept, st, n, [(g(L), y) for g, y in alts]+[(n+1, "one place counted too many"), (n-1 if n else 4, "one place missed"), (n+2, "two places counted too many"), (n+3, "three places counted too many")], f"{note}: {n}.")
tri = lambda t: lambda L: sum(t(L[i-1], L[i], L[i+1]) for i in range(1, len(L)-1))
pair = lambda t: lambda L: sum(t(L[i], L[i+1]) for i in range(len(L)-1))
def places(row, t, k=3):
    L = list(map(int, row.split())); z = ["".join(map(str, L[i:i+k])) for i in range(len(L)-k+1) if t(*L[i:i+k])]; return "Right groups: "+(", ".join(z) if z else "none")
T1 = [("5 3 7 5 3 2 5 8 3 5 3 9 5 1 3 5 5 3 6 5", 5, 3), ("2 9 4 2 2 9 7 9 2 9 5 2 1 9 2 9 9 2 6 2 9", 2, 9)]
for row, a, b in T1:
    if a == 2: row = "2 9 4 2 2 9 7 9 2 9 5 2 1 9 2 9 9 2 6 2 9"
    scan("E", row, pair(lambda x, y, a=a, b=b: (x, y) == (a, b)), "digit followed by a digit", f"{a}s are there in the row which are followed at once by {b}?", [(lambda L, a=a, b=b: sum((x, y) == (b, a) for x, y in zip(L, L[1:])), f"counts {a} after {b}"), (lambda L, a=a: L.count(a), f"counts every {a}")], places(row, lambda x, y, a=a, b=b: (x, y) == (a, b), 2))
@R(r"How many (\d)s are there in the row which are followed at once by (\d)\?")
def _(m, o, d, data): s = "".join(map(str, rowq(m.string))); return len(re.findall(f"{m[1]}(?={m[2]})", s))
# ---- medium
for n, k, r, p, q in ((54, 9, 21, "Kavita", "Lokesh"), (68, 13, 30, "Farhan", "Geeta")):
    t = n-(r+k)+1; add("M", "places apart, other end", f"There are {n} students in a class. {p} is {k} ranks above {q}, and {q} is {Ss(r)} from the bottom. What is {p}'s rank from the top?", Ss(t), [(Ss(n-(r-k)+1), f"takes {p} {k} ranks below {q}"), (Ss(t-1), "forgets to add 1"), (Ss(r+k), "gives the rank from the bottom"), (Ss(n-r+1), f"gives {q}'s rank from the top"), (Ss(t+1), "adds 1 twice")], f"{p} from the bottom: {r} + {k} = {r+k}. From the top: {n} − {r+k} + 1 = {t}.", "places")
@R(r"^There are (\d+) students in a class\. \w+ is (\d+) ranks above \w+, and \w+ is (\d+)\w\w from the bottom")
def _(m, o, d, data): n, k, r = map(int, m.groups()); L = list(range(n)); return ordn(L[-r]-k+1)
for a, b, k, p, q, w in ((14, 22, 9, "a red flag", "a blue flag", "flags"), (27, 18, 11, "a fir tree", "a palm tree", "trees")):
    add("M", "total with some between", f"Along a straight road {p} is {Ss(a)} from the west end and {q} is {Ss(b)} from the east end. The first one is to the west of the second, and {k} other {w} stand between them. How many {w} are there along the road?", a+b+k, [(a+b+k-1, "subtracts 1 without need"), (a+b+k-2, "leaves the two named ones out"), (a+b-k, "takes the two as overlapping"), (a+b+k+1, "adds 1 without need")], f"{a} + {k} + {b} = {a+b+k}.")
@R(r"^Along a straight road .+? is (\d+)\w\w .+? is (\d+)\w\w .+?, and (\d+) other")
def _(m, o, d, data): a, b, k = map(int, m.groups()); return [n for n in range(1, 200) if (n-b+1)-a-1 == k]
for a, b, c, p, q in ((12, 19, 26, "Ajay", "Bunty"), (9, 21, 24, "Rupa", "Seema")):
    n = c+b-1; add("M", "exchange of places: total", f"A photographer asks {p}, {Ss(a)} from the left, and {q}, {Ss(b)} from the right, to exchange places. {p} is now {Ss(c)} from the left. Find the number of persons in the line.", n, [(a+b-1, f"uses {p}'s old place"), (n+1, "does not subtract 1"), (n-1, "subtracts 2"), (a+c, f"adds the two places of {p}"), (a+b+c, "adds all three numbers")], f"{p}'s new place is {q}'s old place: {c} from the left and {b} from the right. {c} + {b} − 1 = {n}.")
    z = c+b-1-a+1
@R(r"^A photographer asks \w+, (\d+)\w\w from the left, and \w+, (\d+)\w\w from the right, to exchange places\. \w+ is now (\d+)")
def _(m, o, d, data): a, b, c = map(int, m.groups()); return [n for n in range(max(a, b), 200) if n-b+1 == c]
for a, b, c, p, q in ((8, 17, 23, "Dev", "Esha"), (15, 11, 34, "Hari", "Indu")):
    n = c+b-1; z = n-a+1; add("M", "exchange of places: new place of the other", f"In a line {p} stands {Ss(a)} from the front and {q} {Ss(b)} from the back. They change places, and now {p} is {Ss(c)} from the front. At which place from the back is {q} now?", Ss(z), [(Ss(b+c-a), "forgets to add 1") if z != b+c-a else (Ss(z+1), "adds 1 twice"), (Ss(z-1), "forgets to add 1"), (Ss(a), f"gives {q}'s place from the front"), (Ss(b), f"gives {q}'s old place"), (Ss(n), "gives the total"), (Ss(z+1), "adds 1 twice")], f"Total = {c} + {b} − 1 = {n}. {q} now stands {Ss(a)} from the front: {n} − {a} + 1 = {z} from the back.", "places")
@R(r"^In a line \w+ stands (\d+)\w\w from the front and \w+ (\d+)\w\w from the back\. They change places, and now \w+ is (\d+)")
def _(m, o, d, data): a, b, c = map(int, m.groups()); return [ordn(n-a+1) for n in range(a, 200) if n-b+1 == c]
for a, b, k, p, q in ((20, 17, 6, "Sana", "Tina"), (25, 22, 10, "Uday", "Vijay")):
    n = a+b-k-2; add("M", "overlap: total", f"Facing a row of dancers, a teacher counts {p} as number {a} from the left. Another teacher counts {q} as number {b} from the right. {q} is on the left side of {p}, and {k} dancers are between the two. Find the total number of dancers.", n, [(a+b+k, "takes the places as not overlapping"), (a+b-k, "does not take the two persons themselves away"), (n+1, "subtracts 1 instead of 2"), (n-1, "subtracts 3 instead of 2")], f"The {k} persons between and the two themselves are counted twice: {a} + {b} − {k} − 2 = {n}.")
@R(r"^Facing a row of dancers.+? number (\d+) from the left.+? number (\d+) from the right\. \w+ is on the left side of \w+, and (\d+)")
def _(m, o, d, data): a, b, k = map(int, m.groups()); return [n for n in range(max(a, b), 200) if a-(n-b+1)-1 == k]
for n, f, r, g, p, x, y in ((60, 2, 17, 9, "Pawan", "girls", "boys"), (72, 3, 23, 15, "Qasim", "girls", "boys")):
    B = n//(f+1); bef = r-1-g; z = B-bef-1; w = {2: "twice", 3: "three times"}[f]
    add("M", "boys and girls in one list", f"In a class of {n} students the number of girls is {w} the number of boys. {p}, a boy, is {Ss(r)} from the top, and {g} girls are ahead of him. How many boys are behind him in rank?", z, [(z+1, f"counts {p} as well"), (B-r+g, "takes the rank itself as the number ahead") if B-r+g != z and B-r+g > 0 else (bef, "gives the boys ahead of him"), (bef, "gives the boys ahead of him"), (n-r, "counts all the students behind him"), (n-B-g, "counts the girls behind him")], f"Boys: {n} ÷ {f+1} = {B}. Ahead of him: {r-1} students, {g} girls and {bef} boys. Behind: {B} − {bef} − 1 = {z}.")
@R(r"^In a class of (\d+) students the number of girls is (twice|three times) the number of boys\. \w+, a boy, is (\d+)\w\w from the top, and (\d+) girls")
def _(m, o, d, data): n, r, g = int(m[1]), int(m[3]), int(m[4]); f = 2 if m[2] == "twice" else 3; B = [b for b in range(n) if b+f*b == n][0]; return B-len("b"*(r-1-g)+"P")
for a, b, f, p in ((16, 29, 7, "Ritu"), (21, 35, 12, "Salim")):
    P_ = a+b-1; add("M", "passed and failed", f"{p} is {Ss(a)} from the top and {Ss(b)} from the bottom among those who passed an examination. {f} candidates did not pass. How many candidates took the examination?", P_+f, [(P_, "leaves out those who did not pass"), (a+b+f, "does not subtract 1"), (P_+f+1, "adds 1 instead of subtracting it"), (P_-f, "subtracts those who did not pass"), (P_+f-1, "subtracts 1 twice")], f"Passed: {a} + {b} − 1 = {P_}. All: {P_} + {f} = {P_+f}.")
@R(r"from the top and (\d+)\w\w from the bottom among those who passed")
def _(m, o, d, data): a, b, f = nums(m.string); return len(["p"]*(a-1)+["x"]+["p"]*(b-1)+["f"]*f)
for k, a, n, p, dr in ((5, 14, 43, "Yash", "left"), (7, 12, 44, "Zoya", "left")):
    pass
    add("M", "shifted in a row", f"In a row of {n} players {p} is moved {k} places to the left and is now {Ss(a)} from the left end. What was the earlier place from the right end?", Ss(n-(a+k)+1), [(Ss(n-a+1), "gives the new place from the right"), (Ss(a+k), "gives the earlier place from the left"), (Ss(n-(a-k)+1), "shifts the wrong way"), (Ss(n-a-k), "forgets to add 1")], f"Earlier from the left: {a} + {k} = {a+k}. From the right: {n} − {a+k} + 1 = {n-a-k+1}.", "places")
@R(r"^In a row of (\d+) players \w+ is moved (\d+) places to the left and is now (\d+)")
def _(m, o, d, data): n, k, a = map(int, m.groups()); row = list(range(n)); return [ordn(n-i) for i in row if i-k == a-1]
for n, a, b, p, q, r in ((48, 10, 15, "Anu", "Binu", "Chinu"), (57, 14, 20, "Ram", "Shyam", "Mohan")):
    y = n-b+1; mid = (a+y)//2; assert (a+y) % 2 == 0, (a, y)
    add("M", "exactly between two persons", f"{n} men stand in a row. {p} is {Ss(a)} from the left and {q} is {Ss(b)} from the right. {r} stands exactly midway between them. What is {r}'s place from the left?", Ss(mid), [(Ss((y-a)//2), "does not add the first place"), (Ss(n//2 if n % 2 == 0 else (n+1)//2), "takes the middle of the whole row"), (Ss(mid-1), "one place short"), (Ss(n-mid+1), "gives the place from the right"), (Ss(mid+1), "one place too far")], f"{q} from the left: {n} − {b} + 1 = {y}. Midway: ({a} + {y}) ÷ 2 = {mid}.", "places")
@R(r"^(\d+) men stand in a row\. \w+ is (\d+)\w\w from the left and \w+ is (\d+)\w\w from the right\. \w+ stands exactly midway")
def _(m, o, d, data): n, a, b = map(int, m.groups()); return [ordn(i) for i in range(1, n+1) if i-a == (n-b+1)-i]
P2 = lambda x: x in (2, 3, 5, 7)
for row, t, c, al in (("3 8 5 2 6 7 4 8 1 6 8 9 2 8 3 5 8 4 8 7 6 8 1", lambda a, b, c: b == 8 and a % 2 == 0 and c % 2 == 1, "8s in the row have an even digit just before and an odd digit just after them?", (lambda a, b, c: b == 8 and a % 2 == 1 and c % 2 == 0, "has odd before and even after")),
                      ("5 7 6 4 7 2 9 7 3 8 7 6 1 7 5 2 7 8 3 7 4 7 9 6 7 2", lambda a, b, c: b == 7 and a % 2 == 0 and c % 2 == 0, "7s in the row stand between two even digits?", (lambda a, b, c: b == 7 and a % 2 == 1 and c % 2 == 1, "counts 7s between two odd digits"))):
    scan("M", row, tri(t), "digit with conditions on both sides", c, [(tri(al[0]), al[1]), (lambda L, b=int(c[0]): L.count(b), "counts every such digit")], places(row, t))
@R(r"How many (\d)s in the row (have an even digit just before and an odd digit just after|stand between two even)")
def _(m, o, d, data): s = "".join(map(str, rowq(m.string))); e, z = "[02468]", "[13579]"; return len(re.findall(f"(?<={e}){m[1]}(?={z if 'odd' in m[2] else e})", s))
for row, k, w in (("4 6 1 9 7 3 8 5 5 2 8 6 4 7 3 3 1 9 2 5", 10, "sum"), ("9 6 2 5 8 4 1 4 7 3 6 9 5 2 7 4 8 5 1 3", 3, "difference")):
    t = (lambda a, b, k=k: a+b == k) if w == "sum" else (lambda a, b, k=k: abs(a-b) == k)
    if w == "difference": row = "9 6 2 5 8 4 1 2 7 3 6 1 5 2 7 4 8 7 1 3"
    scan("M", row, pair(t), "neighbours with a fixed sum or difference", f"pairs of neighbouring digits in the row have the {w} {k}?", [(pair(lambda a, b, k=k: (a-b == k) if w == "difference" else a+b == k+1), "counts only pairs that go down" if w == "difference" else f"counts the sum {k+1}")], places(row, t, 2))
@R(r"How many pairs of neighbouring digits in the row have the (sum|difference) (\d+)\?")
def _(m, o, d, data): L = rowq(m.string); k = int(m[2]); return sum(1 for i, x in enumerate(L[1:], 1) if (x+L[i-1] if m[1] == "sum" else max(x, L[i-1])-min(x, L[i-1])) == k)
for row, k, side in (("7 2 9 4 1 8 5 3 6 9 2 7", 4, "right"), ("3 6 1 9 4 7 2 8 5 1 6 3 9 4", 5, "left")):
    L = list(map(int, row.split())); h = len(L)//2; N2 = L[h:]+L[:h]; r = N2[-k] if side == "right" else N2[k-1]
    al = [((L[-k] if side == "right" else L[k-1]), "uses the old row"), ((N2[k-1] if side == "right" else N2[-k]), "counts from the wrong end"), (N2[-k-1] if side == "right" else N2[k], "one place too far"), (N2[-k+1] if side == "right" else N2[k-2], "one place short"), (N2[0], "takes the first digit of the new row"), (N2[-1], "takes the last digit of the new row"), (N2[k+1], "two places too far")]
    add("M", "halves of a row exchanged", f"The first half and the second half of the row below change places, the order inside each half staying the same. Which digit is then {Ss(k)} from the {side} end?<br/>{row}", r, [x for x in al if x[0] != r], f"New row: {' '.join(map(str, N2))}.", "digits")
@R(r"^The first half and the second half .+ (\d)\w\w from the (left|right) end")
def _(m, o, d, data): L = rowq(m.string); n = len(L); k = int(m[1]); i = k-1 if m[2] == "left" else n-k; return L[(i+n//2) % n]
for row, k, side in (("2 7 4 9 1 6 3 8 5 2 9 7 4 1 6", 3, "right"), ("8 3 6 1 5 9 2 7 4 8 3 5 1 6 2 9 4", 5, "left")):
    L = list(map(int, row.split())); V = L[::-1]; c = len(L)//2; i = c+k if side == "right" else c-k; r = V[i]
    add("M", "reversed row, from the middle", f"The row of digits is written in the reverse order. Which digit is then {Ss(k)} to the {side} of the middle digit?<br/>{row}", r, [x for x in ((L[i], "does not reverse the row"), (V[i+1], "one place too far to the right"), (V[i-1], "one place too far to the left"), (V[c], "takes the middle digit"), (V[c+1], "takes a neighbour of the middle"), (V[c-1], "takes a neighbour of the middle")) if x[0] != r], f"The middle stays {V[c]}. Moving {side} in the new row is moving {'left' if side == 'right' else 'right'} in the old one: {r}.", "digits")
@R(r"^The row of digits is written in the reverse order\. Which digit is then (\d)\w\w to the (left|right) of the middle")
def _(m, o, d, data): L = rowq(m.string); L.reverse(); c = (len(L)+1)//2; return L[c-1+int(m[1])*(1 if m[2] == "right" else -1)]
for x, up in (("6837425", "ascending"), ("9472631", "descending")):
    s = "".join(sorted(x, reverse=up == "descending")); n = sum(a == b for a, b in zip(x, s))
    add("M", "digits that keep their place", f"The digits of the number {x} are put in {up} order, from left to right. How many digits stay in the same place?", ["None", "One", "Two", "Three", "Four"][n], [(w, "places compared wrongly") for i, w in enumerate(["None", "One", "Two", "Three", "Four"]) if i != n], f"{x} becomes {s}. " + (f"Same place: {', '.join(a for a, b in zip(x, s) if a == b)}." if n else "No digit keeps its place."), "counts")
    for i, w in enumerate(K.Q[-1]["wrong"]):
        v = ["None", "One", "Two", "Three", "Four"].index(w[0]); t = sum(a == b for a, b in zip(x, s[::-1])); K.Q[-1]["wrong"][i] = (w[0], f"uses {'descending' if up == 'ascending' else 'ascending'} order" if v == t else f"counts {abs(v-n)} place{'s' if abs(v-n) > 1 else ''} too {'many' if v > n else 'few'}; compare {x} with {s}")
@R(r"^The digits of the number (\d+) are put in (ascending|descending) order")
def _(m, o, d, data): L = list(m[1]); G = sorted(L); G = G if m[2] == "ascending" else G[::-1]; return ["None", "One", "Two", "Three", "Four"][len([i for i in range(len(L)) if L[i] == G[i]])]
def cmpo(d, concept, names, clues, ask, stem, adj, rel_txt):
    """clues as (x, y): x has more than y"""
    ok = [p for p in permutations(names) if all(p.index(a) < p.index(b) for a, b in clues)]; w = {p[ask] for p in ok}; assert len(w) == 1, w; r = w.pop()
    p = ok[0]; add(d, concept, stem, r, [(x, f"is number {p.index(x)+1} from the top, {'above' if p.index(x) < ask else 'below'} {r}" if len(ok) == 1 else f"can be placed {'above' if all(q.index(x) < ask for q in ok) else 'below'} {r}, but not at the asked place") for x in names if x != r], "Order: "+" > ".join(p)+"." if len(ok) == 1 else rel_txt, "names", data=dict(ask=ask))
cmpo("M", "order of five by comparison", "Asha Bina Charu Diya Esha".split(), [("Bina", "Asha"), ("Asha", "Diya"), ("Esha", "Bina"), ("Diya", "Charu")], 2, "Among five friends, Asha is taller than Diya but shorter than Bina. Esha is taller than Bina, and Diya is taller than Charu. Who is in the middle when they stand in order of height?", "tall", "")
cmpo("M", "order of five by comparison", "Nikhil Omkar Prem Qadir Rohan".split(), [("Prem", "Nikhil"), ("Nikhil", "Rohan"), ("Rohan", "Omkar"), ("Qadir", "Prem")], 3, "Among five brothers, Nikhil is older than Rohan but younger than Prem. Rohan is older than Omkar, and Prem is younger than Qadir. Who is the second youngest?", "old", "")
def orders(t):
    t = clean(t); cl = []
    for a, b1, c1, b2 in re.findall(r"(\w+) is (\w+er) than (\w+) but \w+er than (\w+)", t): w1 = re.search(rf"{a} is (\w+) than {c1} but (\w+) than {b2}", t); cl += [(w1[1], a, c1), (w1[2], a, b2)]
    t2 = re.sub(r"\w+ is \w+er than \w+ but \w+er than \w+", "", t); cl += [(w, a, b) for a, w, b in re.findall(r"([A-Z]\w*) is (\w+er) than ([A-Z]\w*)", t2)]
    cl = [(a, b) if w in ("taller", "older", "heavier", "faster", "costlier") else (b, a) for w, a, b in cl]; N = sorted({x for c in cl for x in c}); return N, [p for p in permutations(N) if all(p.index(a) < p.index(b) for a, b in cl)]
@R(r"^Among five (friends|brothers)")
def _(m, o, d, data): N, ok = orders(m.string); assert len(N) == 5; return {p[2] if "middle" in m.string else p[-2] for p in ok}
for s, k in (("3528471563", 7), ("6914285136", 4)):
    z = [s[i:i+2] for i in range(len(s)-1)]; f = [x for x in z if int(x) % k == 0]
    add("M", "two-digit numbers in a digit string", f"Any two neighbouring digits of {s}, read from left to right, make a two-digit number. How many of these numbers are divisible by {k}?", len(f), [(len(f)+sum(int(x[::-1]) % k == 0 for x in z), "also reads the pairs from right to left"), (len(f)-1, "misses one number"), (len(f)+1, "counts one number too many"), (sum(int(x) % k == 0 for x in z[::2]), "uses only separate pairs (first-second, third-fourth …)"), (len(f)+2, "counts two numbers too many"), (len(f)+3, "counts three numbers too many")], f"Divisible by {k}: {', '.join(f)}.")
@R(r"^Any two neighbouring digits of (\d+), .+ divisible by (\d+)\?")
def _(m, o, d, data): x = int(m[1]); c = 0; k = int(m[2]); return sum((x//10**i) % 100 % k == 0 for i in range(len(m[1])-1))
AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for a, k, s1, s2 in ((17, 8, "left", "right"), (9, 6, "right", "left")):
    i = 26-a if s2 == "right" else a-1; j = i-k if s1 == "left" else i+k
    add("M", "place in the alphabet from two sides", f"In the English alphabet, which letter is {Ss(k)} to the {s1} of the {Ss(a)} letter from the {s2} end?", AB[j], [(AB[2*i-j] if 0 <= 2*i-j < 26 else AB[j+3], f"goes to the {s2} instead"), (AB[(25-i)-k if s1 == "left" and 25-i-k >= 0 else (25-i)+k if 25-i+k < 26 else j+2], "counts the first place from the wrong end"), (AB[j+1], "counts one place wrong"), (AB[j-1], "counts one place wrong"), (AB[i], "gives the letter the count starts from")], f"The {Ss(a)} letter from the {s2} is {AB[i]}. {k} places to the {s1}: {AB[j]}.", "letters")
@R(r"^In the English alphabet, which letter is (\d+)\w\w to the (left|right) of the (\d+)\w\w letter from the (left|right) end")
def _(m, o, d, data): L = AB if m[4] == "left" else AB[::-1]; c = L[int(m[3])-1]; s = AB if m[2] == "right" else AB[::-1]; return s[s.index(c)+int(m[1])]
for row, t, nm in (("B 4 @ K 7 $ 2 P # 9 D & 6 M 8 * R 3 % T 5 $ 1", ("L", "N", "S"), "digits in the row have a letter just before and a symbol just after them?"), ("7 A # 3 F * 8 & G % 5 H @ 2 L $ 4 9 N & 6 Q + 1", ("L", "S", "N"), "symbols in the row have a letter just before and a digit just after them?")):
    ty = lambda c: "L" if c.isalpha() else "N" if c.isdigit() else "S"; L = row.split(); g = [L[i-1:i+2] for i in range(1, len(L)-1) if tuple(map(ty, L[i-1:i+2])) == t]; rv = sum(tuple(map(ty, L[i-1:i+2]))[::-1] == t for i in range(1, len(L)-1)); n = len(g); h = sum(tuple(map(ty, L[i:i+2])) == t[:2] for i in range(len(L)-1))
    add("M", "row of letters, digits and symbols", f"How many {nm}<br/>{row}", n, [(rv, "looks at the two sides the wrong way round"), (h, "checks only the side before"), (n+1, "one place too many"), (n-1, "misses one place"), (n+2, "two places too many"), (n+3, "three places too many")], "Right groups: "+", ".join(" ".join(x) for x in g)+f": {n}.")
@R(r"How many (digits|symbols) in the row have a letter just before and a (symbol|digit) just after them\? (.+)$")
def _(m, o, d, data): s = m[3].replace(" ", "").replace("&amp;", "&"); N, Y, L = r"\d", r"[^\w]", "[A-Z]"; return len(re.findall(f"(?<={L}){N if m[1] == 'digits' else Y}(?={Y if m[2] == 'symbol' else N})", s))
for n, r, j, l, p in ((40, 14, 6, 3, "Veena"), (52, 22, 8, 5, "Waman")):
    nr = r+j-l; N_ = n+j-l; z = N_-nr+1; assert z == n-r+1
    add("M", "list changes above a person", f"{p} is {Ss(r)} from the top in a list of {n} players. {j} new names are added above {p}'s name and {l} of the old names above it are removed. What is {p}'s place from the bottom now?", Ss(z), [(Ss(nr), "gives the new place from the top"), (Ss(n-nr+1), "uses the new place with the old total"), (Ss(N_-r+1), "uses the old place with the new total"), (Ss(z-1), "forgets to add 1"), (Ss(z+1), "adds 1 twice")], f"Changes above do not touch the names below: {n} − {r} + 1 = {z}.", "places")
@R(r"^\w+ is (\d+)\w\w from the top in a list of (\d+) players\. (\d+) new names .+? and (\d+) of the old")
def _(m, o, d, data): r, n, j, l = map(int, m.groups()); L = ["u"]*(r-1)+["X"]+["v"]*(n-r); L = ["n"]*j+L[l:]; return ordn(L[::-1].index("X")+1)
for a, x, y, b, p, q, r in ((8, 6, 4, 11, "Jaya", "Kiran", "Leela"), (13, 5, 9, 16, "Manu", "Naina", "Om")):
    n = a+x+1+y+b; add("M", "three persons in a row", f"{p} is {Ss(a)} from the left end of a row. {x} persons stand between {p} and {q}, who is to the right of {p}. {r} is to the right of {q}, and {y} persons stand between them. {r} is {Ss(b)} from the right end. How many persons are in the row?", n, [(n-1, f"forgets {q}"), (a+x+y+b-2, "leaves the three named persons out"), (n+1, "adds 1 without need"), (a+x+b, f"stops at {q}'s gap"), (n+2, f"counts {q} and {r} twice")], f"{a} + {x} + 1 ({q}) + {y} + {b} = {n}.")
@R(r"^\w+ is (\d+)\w\w from the left end of a row\. (\d+) persons stand between .+?, and (\d+) persons stand between them\. \w+ is (\d+)")
def _(m, o, d, data): a, x, y, b = map(int, m.groups()); q = a+x+1; r = q+y+1; return [n for n in range(r, 200) if n-r+1 == b]
# ---- difficult
for a, b, k, p, q in ((24, 19, 5, "Amit", "Bhanu"), (30, 26, 8, "Chetan", "Disha")):
    hi, lo = a+b+k, a+b-k-2; assert lo >= max(a, b)
    add("D", "least number: two cases", f"In a row {p} is {Ss(a)} from the left end and {q} is {Ss(b)} from the right end, with exactly {k} persons between the two. What is the least possible number of persons in the row?", lo, [(hi, f"takes {p} to the left of {q}: this gives the greatest number"), (a+b-k, "does not take the two persons themselves away"), (lo+1, "subtracts 1 instead of 2"), (a+b-1, "ignores the persons between")], f"If {q} is to the left of {p}, {k} + 2 persons are counted twice: {a} + {b} − {k+2} = {lo}. The other case gives {hi}.")
@R(r"^In a row \w+ is (\d+)\w\w from the left end and \w+ is (\d+)\w\w from the right end, with exactly (\d+) persons between the two\. What is the least")
def _(m, o, d, data): a, b, k = map(int, m.groups()); return min(n for n in range(max(a, b), 300) if abs((n-b+1)-a)-1 == k)
for S_, f, txt, ask in (("582 739 416 927 348", lambda x: x[::-1], "the digits of each number are written in the reverse order", 1), ("694 357 826 473 518", lambda x: x[1]+x[0]+x[2], "the first and second digits of each number are exchanged", 3)):
    S0 = S_.split(); w = {f(x): x for x in S0}; o = sorted(w, reverse=True); r = w[o[ask]]; nm = {1: "second largest", 3: "second smallest"}[ask]; old = sorted(S0, reverse=True)[ask]
    add("D", "numbers changed, then ranked", f"{', '.join(S0[:-1])} and {S0[-1]}: {txt}. Which of the original numbers then gives the {nm} number?", r, [(x, f"becomes {f(x)}, number {o.index(f(x))+1} from the top"+(f"; it is the {nm} before the change" if x == old else "")) for x in S0 if x != r], "New numbers: "+", ".join(f"{x} → {f(x)}" for x in S0)+".", "numbers")
@R(r"^((?:\d{3}(?:, | and )?){5}): (.+?)\. Which of the original numbers then gives the (second largest|second smallest)")
def _(m, o, d, data):
    X = nums(m[1]); g = (lambda n: n % 10*100+n//10 % 10*10+n//100) if "reverse" in m[2] else (lambda n: n//10 % 10*100+n//100*10+n % 10); X.sort(key=g); return X[-2] if "largest" in m[3] else X[1]
def six(stem, names, clues, ask, concept):
    ok = [p for p in permutations(names) if all(c(p) for c in clues)]; w = {p[ask] for p in ok}; assert len(w) == 1, (len(ok), w); r = w.pop(); p = ok[0]; return stem, r, ok
def wq(intro, names, text, clues, ask, asktxt):
    ok = [p for p in permutations(names) if all(c(p.index) for c in clues)]; assert len(ok) == 1, (len(ok), ok[:4]); p = ok[0]
    add("D", "order of six with a counting clue", f"{intro} {text} {asktxt}", p[ask], [(x, f"is number {p.index(x)+1} from the top") for x in names if x != p[ask]], "Order: "+" > ".join(p)+".", "names")
wq("Six bags P, Q, R, S, T and U have different weights.", "PQRSTU", "Exactly two bags are heavier than R. S is heavier than P but lighter than T. Q is lighter than R but heavier than U. S is heavier than R, and P is the lightest.", [lambda i: i("R") == 2, lambda i: i("T") < i("S") < i("P"), lambda i: i("R") < i("Q") < i("U"), lambda i: i("S") < i("R"), lambda i: i("P") == 5], 3, "Which bag is fourth in order of weight, starting with the heaviest?")
wq("Six pens G, H, J, K, L and M have different prices.", "GHJKLM", "Exactly three pens are cheaper than K. H is costlier than K but cheaper than M. L is cheaper than K but costlier than G. J is cheaper than G.", [lambda i: i("K") == 2, lambda i: i("M") < i("H") < i("K"), lambda i: i("K") < i("L") < i("G"), lambda i: i("G") < i("J")], 4, "Which pen is fifth in order of price, starting with the costliest?")
@R(r"^Six (bags|pens) .+ (fourth|fifth) in order")
def _(m, o, d, data):
    t = clean(m.string); N = re.findall(r"\b[A-Z]\b", t.split(" have")[0]); cl = []
    for a, w1, b, w2, c in re.findall(r"\b([A-Z]) is (\w+er) than ([A-Z]) but (\w+er) than ([A-Z])", t): cl += [(w1, a, b), (w2, a, c)]
    for a, w1, b in re.findall(r"\b([A-Z]) is (\w+er) than ([A-Z])\b(?! but)", t): cl.append((w1, a, b))
    big = ("heavier", "costlier"); f = []
    for w, a, b in cl: f.append((a, b) if w in big else (b, a))
    x = re.search(r"Exactly (two|three) \w+ are (\w+) than ([A-Z])", t); k = {"two": 2, "three": 3}[x[1]]; last = re.search(r"([A-Z]) is the lightest", t)
    ok = [p for p in permutations(N) if all(p.index(a) < p.index(b) for a, b in f) and (p.index(x[3]) == k if x[2] in big else 5-p.index(x[3]) == k) and (not last or p[-1] == last[1])]; return {p[3 if m[2] == "fourth" else 4] for p in ok}
for g, b, r, gr, p in ((26, 18, 19, 12, "Sneha"), (33, 27, 25, 16, "Tanvi")):
    n = g+b; bb = b-(r-1-(gr-1)); bf = r-1-(gr-1); z = b-bf
    add("D", "rank among girls and in the whole class", f"A class has {g} girls and {b} boys. {p}, a girl, is {Ss(r)} in the whole class and {Ss(gr)} among the girls. How many boys have a lower rank than {p}?", z, [(bf, "gives the boys with a higher rank"), (z-1, f"takes {p}'s rank as the number above her"), (z+1, "counts one boy too many"), (g-gr, "gives the girls with a lower rank"), (n-r, "gives all students with a lower rank")], f"Above her: {r-1} students, {gr-1} of them girls, so {bf} boys. Below: {b} − {bf} = {z}.")
@R(r"^A class has (\d+) girls and (\d+) boys\. \w+, a girl, is (\d+)\w\w in the whole class and (\d+)")
def _(m, o, d, data): g, b, r, gr = map(int, m.groups()); return [b-x for x in range(b+1) if x+(gr-1)+1 == r]
for a, b, l, rr, p, q in ((11, 15, 4, 24, "Irfan", "Jatin"), (16, 13, 6, 31, "Komal", "Latika")):
    n = (rr+l)+b-1; z = n-(a+0)+1
    add("D", "exchange, then a shift", f"{p} is {Ss(a)} from the left and {q} is {Ss(b)} from the right in a row. They exchange places. Then {p} moves {l} places to the left and is {Ss(rr)} from the left. How many persons stand between {q}'s new place and {p}'s last place?", rr-a-1, [(rr+l-a-1, "forgets the shift to the left"), (rr-a, "counts one of the two persons"), (rr-l-a-1, "subtracts the shift instead of undoing it") , (n-a-1, "counts up to the end of the row"), (rr-a+1, "counts both persons")], f"After the exchange {q} is {Ss(a)} from the left. {p} ends {Ss(rr)} from the left. Between them: {rr} − {a} − 1 = {rr-a-1}. The other numbers are not needed.")
@R(r"^\w+ is (\d+)\w\w from the left and \w+ is (\d+)\w\w from the right in a row\. They exchange places\. Then \w+ moves (\d+) places to the left and is (\d+)")
def _(m, o, d, data):
    a, b, l, z = map(int, m.groups()); n = z+l+b-1; row = [None]*(n+1); row[a] = "q"; row[z+l] = "p"; row[z+l] = None; row[z] = "p"; assert n-(z+l)+1 == b; return abs(row.index("p")-row.index("q"))-1
def core(s): return re.sub(r"(\d )+\d", "", s)
FRAME = ""
if __name__ == "__main__":
    print(Counter(q["diff"] for q in K.Q)); print([x for x in Counter(q["concept"] for q in K.Q).items() if x[1] != 2])
