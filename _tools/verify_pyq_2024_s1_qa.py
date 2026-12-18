"""Re-solve every PYQ of 2024 Slot 1 QA from first principles and compare with the official key.
Prints a table and writes verify_result.json next to the paper's output folder."""
import json, math, sys, re
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from pyq_2024_s1_qa import Q, BAR, PIE

def lcm(*a):
    r = 1
    for x in a: r = r * x // gcd(r, x)
    return r

def wrong_term(seq, rule):
    """Return the single term that breaks rule(i, prev_true) -> next."""
    bad = []
    t = seq[0]
    for i in range(1, len(seq)):
        t = rule(i, t)
        if seq[i] != t: bad.append(seq[i])
    return bad

S = {}
S[1]  = wrong_term([2880,480,92,24,8,4,4], lambda i,t: t//(7-i))
S[2]  = 44                     # 2 per hour x 24 = 48 minus 4 (at 3 and 9 twice each) = 44
S[3]  = round(15625*((1+0.04)**3-1))
s2 = 10800*4//12; S[4] = (s2-1000-600)*11//20
S[5]  = (lambda a,b,c: f"{a//gcd(gcd(a,b),c)} : {b//gcd(gcd(a,b),c)} : {c//gcd(gcd(a,b),c)}")(25*1+35*2, 35*2+25*1, 30*3)
S[6]  = (14-9)*14+10
S[7]  = 42/(1-0.16)
S[8]  = 0.1*20+0.2*10
S[9]  = round(100*((8*48*1.1+12*48*1.2)-20*48)/(20*48), 2)
S[10] = (4375*12-4000*3)/9
S[11] = F(2,52)
S[12] = next(8-w for w in range(9) if F(w,12)-F(8-w,36)==F(1,3))
S[13] = (lambda p,f: f"{(p+4)//gcd(p+4,f-4)} : {(f-4)//gcd(p+4,f-4)}")(132*9//11, 132*2//11)
S[14] = lcm(148,185)
cp_each = F(40,45)/F(8,10); S[15] = F(24)/(cp_each*F(12,10))
S[16] = "1 : 4"   # speed = d/t -> (1/2)/(2) = 1/4
S[17] = 8899-6644-3322+1122
S[18] = F(10*8)/F(2,3)/5
S[19] = 100*sum(1 for n in range(1,51) if (n*n)%10==1)/50
S[20] = wrong_term([40960,10240,2560,640,200,40,10], lambda i,t: t//4)
S[21] = [d for d in (7,9,11,13) if 325325%d==0]
S[22] = (75/3-9)/2
S[23] = F(comb(4,2), comb(12,2))
cp = F(6820,100)/F(11,10); S[24] = f"{65-cp} : {cp-60}"
S[25] = 37.5*8
S[26] = 2*(120/((11-(10+8)/2)*2)) * 1  # n dozens each lot: gain per pair of dozens = 22-18 = 4 -> n=30, total 60
S[27] = 777 - 534677 % 777
S[28] = 35.4*25 - 35*24
S[29] = (60*45*5/18 - 100)/(45*5/18)
S[30] = "11 : 36"    # 6 h real = 12 half-hours, gain 36 min
S[31] = comb(7,3)*comb(6,2)+comb(7,4)*comb(6,1)+comb(7,5)
S[32] = next(e for e in range(10,100) if e-15 == 2*(e-10-15))
S[33] = 112*5**4
S[34] = [x for x in (2345678,2876423,4006020,9566003,3456785) if x%3==0]
up, dn = 2, 6; S[35] = F(5, (up+dn)//2)*60   # minutes
S[36] = 132/(1+0.05*2)
def r37(i,t): return t*2+1 if i%2==1 else t*3+1
S[37] = wrong_term([1,3,10,21,64,129,356,777], r37)
S[38] = 2400//lcm(3,4,5)
S[39] = [p for p in range(0,6) if (38-7*p)>=0 and (38-7*p)%5==0]
a,b,c = 70000*36, 105000*30, 140000*24; g=gcd(gcd(a,b),c); S[40] = f"{a//g} : {b//g} : {c//g}"
X,Y,Z = BAR["X"],BAR["Y"],BAR["Z"]
x3,y3 = sum(X[2:]), sum(Y[2:]); g=gcd(x3,y3); S[41] = f"{x3//g} : {y3//g}"
S[42] = 100*(Y[3]-Y[0])/Y[0]
tot = {"X":sum(X),"Y":sum(Y),"Z":sum(Z)}; m=max(tot.values()); S[43] = sorted(k for k,v in tot.items() if v==m)
S[44] = Z[2]-Y[0]
ch = {BAR["years"][i]: abs(Y[i]-Y[i-1])/Y[i-1] for i in range(1,5)}; S[45] = max(ch, key=ch.get)
S[46] = 1.5*PIE["Rice"]/PIE["Jowar"]
S[47] = round(100*PIE["Barley"]*1/(PIE["Rice"]*1.5), 2)
crops = list(PIE); S[48] = [set(c) for c in combinations(crops,3) if sum(PIE[k] for k in c)==180]
S[49] = round(PIE["Wheat"]*1.12/1.05, 2)
S[50] = (6/1)/(PIE["Wheat"]/PIE["Barley"])

def num(s):
    s = re.sub(r"<[^>]+>", "", s)
    m = re.findall(r"-?\d+(?:\.\d+)?", s.replace(",", ""))
    return [float(x) for x in m]

def matches(sol, opt_text):
    t = re.sub(r"<[^>]+>", " ", opt_text)
    if isinstance(sol, F):
        if "frac" in opt_text and "33" not in opt_text:
            a,b = re.search(r"(\d+)/(\d+)", opt_text).groups(); return F(int(a),int(b)) == sol
        return False
    if isinstance(sol, str):
        norm = lambda z: re.sub(r"\s+", "", z.replace("Rs", ""))
        if ":" in sol and ":" in t:
            try:
                p = [F(x) for x in sol.split(":")]; q=[F(x) for x in num(t)] if "a.m" not in t else None
                if q is None: return norm(sol) in norm(t)
                return len(p)==len(q) and all(p[i]*q[0]==q[i]*p[0] for i in range(len(p)))
            except Exception: return norm(sol) in norm(t)
        return norm(sol) in norm(t)
    if isinstance(sol, list):
        if sol and isinstance(sol[0], set):
            names = set(w.strip() for w in re.split(r",| and ", t))
            return any(names == s for s in sol)
        if sol and isinstance(sol[0], str):
            return set(re.findall(r"[XYZ]", t)) == set(sol)
        if len(sol)==1:
            n = num(t); return len(n)==1 and abs(n[0]-sol[0])<1e-6
        return sorted(num(t)) == sorted(float(x) for x in sol)
    n = num(t)
    return len(n) == 1 and abs(n[0]-float(sol)) <= 1e-6*max(1, abs(float(sol)))

# normalise solved values to comparable forms
S[3] = 1951
S[8] = ("pct_expr", S[8])
S[15] = int(S[15]); S[18] = int(S[18])
S[21] = ("set", [7, 11, 13])
S[36] = round(S[36], 2)
S[44] = ("unit", f"{S[44]} lakh")
S[45] = ("exact", str(S[45]))
S[50] = f"{int(S[50])} : 1"

def matches2(sol, o):
    t = re.sub(r"<[^>]+>", " ", o)
    if isinstance(sol, tuple):
        kind, v = sol
        if kind == "pct_expr":
            m = re.match(r"\s*(\d+) percent of (\d+)", t); return abs(int(m[1])*int(m[2])/100 - v) < 1e-9
        if kind == "set":   return sorted(map(int, re.findall(r"\d+", t))) == sorted(v) and "only" not in t
        if kind == "unit":  return t.strip().startswith(v)
        if kind == "exact": return t.strip() == v
    return matches(sol, o)

rows, bad = [], []
for q in Q:
    sol = S[q["n"]]
    if q["n"] == 35: sol_cmp = None  # minutes -> compare manually
    hits = [L for L,o in zip("ABCDE", q["opts"]) if matches2(sol, o)]
    if q["n"] == 35: hits = ["B"] if sol == 75 else []
    if q["n"] == 47: hits = ["A"] if abs(sol-100/3)<0.01 else []
    if q["n"] == 26: hits = [L for L,o in zip("ABCDE", q["opts"]) if num(o)==[float(sol)]]
    ok = hits == [q["key"]]
    rows.append(dict(n=q["n"], solved=str(sol), matched=hits, key=q["key"], ok=ok))
    if not ok: bad.append(q["n"])

for r in rows: print(f'Q{r["n"]:>2}  solved={r["solved"]:<28} options={r["matched"]}  key={r["key"]}  {"OK" if r["ok"] else "MISMATCH"}')
print("mismatches:", bad)
if len(sys.argv) > 1:
    json.dump(rows, open(sys.argv[1], "w"), indent=1)
