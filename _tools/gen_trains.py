from qengine import *
NAME, SHORT = "Problem on Trains", "trains"
PATTERN = ("PYQ Q29 (2 marks): from a platform crossing (platform length, time, speed in km/h) find the train's length and then its "
           "time to pass a pole. Medium questions use poles, platforms, bridges, men walking, two trains in the same or opposite "
           "direction and km/h ↔ m/s conversion.")
def bf(cond, lo=1, hi=10000):
    s = [x for x in range(lo, hi) if cond(x)]; assert len(s) == 1, s[:5]; return s[0]
def sec(x): return unit(x, "seconds")
def m(x): return unit(x, "m")
def kmh(x): return unit(x, "km/h")
def ms(v): return F(v * 5, 18)

def build(add):
    add = with_slips(add)
    for L, v in [(150, 54), (240, 72)]:
        t = F(L) / ms(v)
        add("E1", "Pass a pole", "seconds", f"A train {L} m long runs at {v} km/h. How long does it take to pass a signal post?", sec(t),
            [(sec(F(L, v)), "did not convert km/h"), (sec(F(L) / F(v * 18, 5)), "converted the wrong way"), (sec(t * 2), "doubled"), (sec(F(L, 10)), "divided by 10")],
            f"{v} km/h = {num(ms(v))} m/s; {L}/{num(ms(v))} = {num(t)} s.", dict(L=L, v=v))
    for v, t in [(36, 15), (90, 8)]:
        L = ms(v) * t
        add("E2", "Length from a pole", "m", f"A train running at {v} km/h passes a lamp post in {t} seconds. How long is the train?", m(L),
            [(m(v * t), "did not convert km/h"), (m(F(v * 18, 5) * t), "converted the wrong way"), (m(L * 2), "doubled"), (m(F(L, 2)), "halved")],
            f"{num(ms(v))} m/s × {t} s = {num(L)} m.", dict(v=v, t=t))
    for L, P, v in [(120, 180, 54), (200, 250, 81)]:
        t = F(L + P) / ms(v)
        add("E3", "Cross a platform", "seconds", f"A {L} m long train at {v} km/h crosses a {P} m long platform. How long does it take?", sec(t),
            [(sec(F(L) / ms(v)), "left out the platform"), (sec(F(P) / ms(v)), "left out the train"), (sec(F(L + P, v)), "did not convert km/h"), (sec(t * 2), "doubled")],
            f"Distance {L + P} m at {num(ms(v))} m/s = {num(t)} s.", dict(L=L, P=P, v=v))
    for L, t in [(180, 12), (275, 11)]:
        v = F(L, t) * F(18, 5)
        add("E4", "Speed from a pole", "km/h", f"A {L} m train passes a telegraph pole in {t} seconds. What is its speed?", kmh(v),
            [(kmh(F(L, t)), "gave m/s"), (kmh(F(L, t) * F(5, 18)), "converted the wrong way"), (kmh(v * 2), "doubled"), (kmh(F(L, t) * 3), "multiplied by 3")],
            f"{L}/{t} = {num(F(L, t))} m/s = {num(v)} km/h.", dict(L=L, t=t))
    for v1, v2 in [(50, 40), (65, 55)]:
        add("E5", "Relative speed, same direction", "km/h", f"Two trains on parallel tracks run in the same direction at {v1} km/h and {v2} km/h. What is the speed of one relative to the other?", kmh(v1 - v2),
            [(kmh(v1 + v2), "added the speeds"), (kmh(F(v1 + v2, 2)), "averaged"), (kmh(v1), "used one speed"), (kmh(v1 * v2 // 100), "multiplied")],
            f"Same direction: {v1} − {v2} = {v1 - v2} km/h.", dict(v1=v1, v2=v2))
    # ---------------- medium ----------------
    for P, tp, v in [(150, 24, 45), (225, 30, 54)]:
        L = ms(v) * tp - P; t_pole = L / ms(v)
        add("M1", "Platform to pole", "seconds", f"Running at {v} km/h, a train clears a {P} m platform in {tp} seconds. How long would it take to pass a pole?", sec(t_pole),
            [(sec(tp), "kept the platform time"), (sec(F(P) / ms(v)), "timed the platform only"), (sec(F(tp, 2)), "halved"), (sec(t_pole + P // 10), "added the platform instead")],
            f"Train + platform = {num(ms(v))} × {tp} = {num(ms(v) * tp)} m → train {num(L)} m; pole: {num(L)}/{num(ms(v))} = {num(t_pole)} s.", dict(P=P, tp=tp, v=v))
    for t_pole, P, t_pf in [(15, 100, 25), (12, 180, 24)]:
        v = F(P, t_pf - t_pole); L = v * t_pole
        add("M2", "Length from pole and platform", "m", f"A train passes a pole in {t_pole} seconds and a {P} m platform in {t_pf} seconds. How long is the train?", m(L),
            [(m(P), "gave the platform"), (m(v * t_pf), "gave train + platform"), (m(F(P * t_pole, t_pf)), "scaled the platform"), (m(L * 2), "doubled")],
            f"Platform takes the extra {t_pf - t_pole} s → speed {num(v)} m/s; train = {num(v)} × {t_pole} = {num(L)} m.", dict(t_pole=t_pole, P=P, t_pf=t_pf))
    for L1, L2, v1, v2 in [(120, 180, 50, 40), (150, 100, 60, 30)]:
        t = F(L1 + L2) / ms(v1 + v2)
        add("M3", "Opposite directions", "seconds", f"Two trains {L1} m and {L2} m long run on parallel tracks in opposite directions at {v1} km/h and {v2} km/h. How long do they take to cross each other?", sec(t),
            [(sec(F(L1 + L2) / ms(v1 - v2)), "subtracted the speeds"), (sec(F(L1) / ms(v1 + v2)), "used one train's length"), (sec(F(L1 + L2, v1 + v2)), "did not convert"), (sec(t * 2), "doubled")],
            f"({L1} + {L2}) m at ({v1} + {v2}) km/h = {num(ms(v1 + v2))} m/s → {num(t)} s.", dict(L1=L1, L2=L2, v1=v1, v2=v2))
    for L1, L2, v1, v2 in [(100, 150, 70, 52), (200, 160, 90, 72)]:
        t = F(L1 + L2) / ms(v1 - v2)
        add("M4", "Overtaking train", "seconds", f"A {L1} m train at {v1} km/h overtakes a {L2} m train going the same way at {v2} km/h. How long does the overtaking take?", sec(t),
            [(sec(F(L1 + L2) / ms(v1 + v2)), "added the speeds"), (sec(F(L1) / ms(v1 - v2)), "used one train's length"), (sec(F(L1 + L2, v1 - v2)), "did not convert"), (sec(F(t, 2)), "halved")],
            f"Relative speed {v1 - v2} km/h = {num(ms(v1 - v2))} m/s; {L1 + L2}/{num(ms(v1 - v2))} = {num(t)} s.", dict(L1=L1, L2=L2, v1=v1, v2=v2))
    for L, v, w in [(110, 60, 6), (225, 50, 4)]:
        t = F(L) / ms(v + w)
        add("M5", "Passing a man walking towards it", "seconds", f"A {L} m train at {v} km/h passes a man walking at {w} km/h towards the train. How long does it take?", sec(t),
            [(sec(F(L) / ms(v - w)), "subtracted the speeds"), (sec(F(L) / ms(v)), "ignored the man"), (sec(F(L, v + w)), "did not convert"), (sec(t * 2), "doubled")],
            f"Relative speed {v + w} km/h = {num(ms(v + w))} m/s; {L}/{num(ms(v + w))} = {num(t)} s.", dict(L=L, v=v, w=w))
    for L, v, w in [(125, 50, 5), (240, 51, 3)]:
        t = F(L) / ms(v - w)
        add("M6", "Passing a man walking the same way", "seconds", f"A {L} m train at {v} km/h passes a cyclist riding at {w} km/h in the same direction. How long does it take?", sec(t),
            [(sec(F(L) / ms(v + w)), "added the speeds"), (sec(F(L) / ms(v)), "ignored the cyclist"), (sec(F(L, v - w)), "did not convert"), (sec(F(t, 2)), "halved")],
            f"Relative speed {v - w} km/h = {num(ms(v - w))} m/s; {L}/{num(ms(v - w))} = {num(t)} s.", dict(L=L, v=v, w=w))
    for L, B, t in [(160, 340, 40), (250, 350, 30)]:
        v = F(L + B, t) * F(18, 5)
        add("M7", "Speed from a bridge", "km/h", f"A {L} m train crosses a {B} m bridge in {t} seconds. What is its speed in km/h?", kmh(v),
            [(kmh(F(L + B, t)), "gave m/s"), (kmh(F(B, t) * F(18, 5)), "left out the train"), (kmh(F(L, t) * F(18, 5)), "left out the bridge"), (kmh(v * 2), "doubled")],
            f"{L + B}/{t} = {num(F(L + B, t))} m/s = {num(v)} km/h.", dict(L=L, B=B, t=t))
    for v, t, L in [(72, 25, 300), (54, 36, 240)]:
        B = ms(v) * t - L
        add("M8", "Bridge length", "m", f"A {L} m train running at {v} km/h crosses a bridge in {t} seconds. How long is the bridge?", m(B),
            [(m(ms(v) * t), "gave train + bridge"), (m(v * t - L), "did not convert"), (m(L), "gave the train"), (m(B + L), "added the train again")],
            f"Total = {num(ms(v))} × {t} = {num(ms(v) * t)} m; bridge = {num(ms(v) * t)} − {L} = {num(B)} m.", dict(v=v, t=t, L=L))
    for L1, L2, t_opp, t_same in [(150, 150, 10, 30), (125, 125, 10, 50)]:
        # speeds of two trains from crossing times
        sum_s = F(L1 + L2, t_opp); dif_s = F(L1 + L2, t_same); v1 = (sum_s + dif_s) / 2
        add("M9", "Speeds from two crossing times", "km/h", f"Two trains {L1} m and {L2} m long cross each other in {t_opp} seconds when moving in opposite directions and in {t_same} seconds when moving in the same direction. What is the speed of the faster train?", kmh(v1 * F(18, 5)),
            [(kmh(v1), "gave m/s"), (kmh((sum_s - dif_s) / 2 * F(18, 5)), "gave the slower train"), (kmh(sum_s * F(18, 5)), "gave the sum of speeds"), (kmh(dif_s * F(18, 5)), "gave the difference of speeds")],
            f"Sum = {L1 + L2}/{t_opp} = {num(sum_s)} m/s; difference = {L1 + L2}/{t_same} = {num(dif_s)} m/s; faster = {num(v1)} m/s = {num(v1 * F(18, 5))} km/h.", dict(L1=L1, L2=L2, t_opp=t_opp, t_same=t_same))
    for L, tm, v_man in [(200, 10, 0), (300, 15, 0)]:
        v = F(L, tm) * F(18, 5)
        add("M10", "Speed from passing a standing man", "km/h", f"A {L} m long train passes a man standing on the platform in {tm} seconds. What is the speed of the train?", kmh(v),
            [(kmh(F(L, tm)), "gave m/s"), (kmh(F(L, tm) * F(5, 18)), "converted the wrong way"), (kmh(v * 2), "doubled"), (kmh(F(L, tm) * 10), "multiplied by 10")],
            f"{L}/{tm} = {num(F(L, tm))} m/s = {num(v)} km/h.", dict(L=L, tm=tm))
    for v1, v2, t, L1 in [(54, 36, 12, 100), (60, 48, 9, 120)]:
        L2 = ms(v1 + v2) * t - L1
        add("M11", "Length of the other train", "m", f"Two trains running in opposite directions at {v1} km/h and {v2} km/h cross each other in {t} seconds. One train is {L1} m long. How long is the other?", m(L2),
            [(m(ms(v1 + v2) * t), "gave the total length"), (m(ms(v1 - v2) * t - L1), "subtracted the speeds"), (m(L1), "assumed equal lengths"), (m(L2 + L1), "added the first train again")],
            f"Total length = {num(ms(v1 + v2))} × {t} = {num(ms(v1 + v2) * t)} m; other = {num(L2)} m.", dict(v1=v1, v2=v2, t=t, L1=L1))
    for v_tr, L, t, dirn in [(63, 280, 18, "opp"), (45, 300, 30, "same")]:
        rel = F(L, t); w = (rel - ms(v_tr)) if dirn == "opp" else (ms(v_tr) - rel)
        add("M12", "Speed of the man", "km/h", f"A {L} m train running at {v_tr} km/h passes a man walking {'towards it' if dirn == 'opp' else 'in the same direction'} in {t} seconds. What is the man's speed?", kmh(w * F(18, 5)),
            [(kmh(w), "gave m/s"), (kmh(rel * F(18, 5)), "gave the relative speed"), (kmh(abs(rel * F(18, 5) - v_tr) + 2), "slipped"), (kmh(v_tr - (w * F(18, 5))), "subtracted from the train")],
            f"Relative speed = {L}/{t} = {num(rel)} m/s = {num(rel * F(18, 5))} km/h; man = {num(w * F(18, 5))} km/h.", dict(v_tr=v_tr, L=L, t=t, dirn=dirn))
    for L, v, t in [(150, 60, 9), (180, 45, 16)]:
        # Two trains equal length L cross a pole in t1,t2 ... use: train passes another standing train of length L in t; find length of moving train given speed v
        own = ms(v) * t - L
        add("M13", "Passing a standing train", "m", f"A train at {v} km/h passes a {L} m long goods train standing on the next track in {t} seconds. How long is the moving train?", m(own),
            [(m(ms(v) * t), "gave the total"), (m(L), "assumed equal lengths"), (m(v * t - L), "did not convert"), (m(own + 50), "slipped by 50")],
            f"{num(ms(v))} × {t} = {num(ms(v) * t)} m; moving train = {num(own)} m.", dict(L=L, v=v, t=t))
    for v1, v2, t_meet, d in [(40, 50, None, 360), (45, 60, None, 420)]:
        t = F(d, v1 + v2)
        add("M14", "Trains from two stations", "hours", f"Two trains leave stations {d} km apart at the same time towards each other at {v1} km/h and {v2} km/h. After how many hours do they meet?", unit(t, "hours"),
            [(unit(F(d, v2 - v1), "hours"), "subtracted the speeds"), (unit(F(d, v1), "hours"), "used one speed"), (unit(t * 2, "hours"), "doubled"), (unit(F(d, 2 * v2), "hours"), "halved the distance")],
            f"{d}/({v1} + {v2}) = {num(t)} hours.", dict(v1=v1, v2=v2, d=d))
    for L, t1, t2 in [(None, 10, 15), (None, 12, 20)]:
        # equal-length trains cross a pole in t1 and t2; time to cross each other in opposite directions? lengths equal Lx; answer independent: 2/(1/t1+1/t2)
        t = F(2 * t1 * t2, t1 + t2)
        add("M15", "Equal trains, crossing time", "seconds", f"Two trains of equal length pass a pole in {t1} seconds and {t2} seconds. How long will they take to cross each other running in opposite directions?", sec(t),
            [(sec(F(t1 + t2, 2)), "averaged the times"), (sec(t1 + t2), "added the times"), (sec(F(t1 * t2, t1 + t2)), "forgot the 2"), (sec(t2 - t1), "subtracted the times")],
            f"Speeds L/{t1} and L/{t2}; time = 2L/(L/{t1} + L/{t2}) = {num(t)} s.", dict(t1=t1, t2=t2))
    for v_kmh in [(90,), (108,)]:
        v = v_kmh[0]; L = 250 if v == 90 else 270
        t = F(2 * L) / ms(v)
        add("M16", "Tunnel as long as the train", "seconds", f"A {L} m train enters a tunnel that is also {L} m long at {v} km/h. How long after the engine enters does the last coach leave the tunnel?", sec(t),
            [(sec(F(L) / ms(v)), "used only the tunnel"), (sec(F(2 * L, v)), "did not convert"), (sec(t * 2), "doubled"), (sec(F(3 * L) / ms(v)), "added a third length")],
            f"Distance = {L} + {L} = {2 * L} m at {num(ms(v))} m/s = {num(t)} s.", dict(v=v, L=L))
    for v, frac in [(72, (1, 2)), (60, (1, 3))]:
        # train crosses platform equal to its length in t sec; with platform half its length?
        L = 240 if v == 72 else 200; t = F(L + L * F(*frac)) / ms(v)
        add("M17", "Platform a fraction of the train", "seconds", f"A {L} m train at {v} km/h crosses a platform whose length is {frac[0]}/{frac[1]} of the train's. How long does it take?", sec(t),
            [(sec(F(L) / ms(v)), "left out the platform"), (sec(F(L * F(*frac)) / ms(v)), "used only the platform"), (sec(F(2 * L) / ms(v)), "took the platform as equal"), (sec(t * 2), "doubled")],
            f"Distance = {L} + {num(L * F(*frac))} = {num(L + L * F(*frac))} m at {num(ms(v))} m/s → {num(t)} s.", dict(v=v, frac=list(frac), L=L))
    for v, late_min, d in [(60, 12, 60), (72, 10, 36)]:
        # train runs slower: delayed. Use: at v reaches on time; due to repair must slow to v' for d km; find delay -> choose v'
        v2 = v * 3 // 4; delay = (F(d, v2) - F(d, v)) * 60
        add("M18", "Slowdown on a stretch", "minutes", f"A train usually runs at {v} km/h. On a {d} km stretch under repair it must run at {v2} km/h. How many minutes late does it arrive, if it runs normally elsewhere?", unit(delay, "minutes"),
            [(unit(F(d, v2) * 60, "minutes"), "gave the time on the stretch"), (unit(F(d, v) * 60, "minutes"), "gave the usual time"), (unit((v - v2) * 2, "minutes"), "used the speed gap"), (unit(delay * 2, "minutes"), "doubled")],
            f"{d}/{v2} − {d}/{v} = {num(F(d, v2) - F(d, v))} h = {num(delay)} min.", dict(v=v, d=d))
    for L1, v1, L2, v2 in [(200, 36, 150, 54), (250, 45, 240, 72)]:
        a, b = F(L1) / ms(v1), F(L2) / ms(v2)
        add("M19", "Which passes a pole faster", "seconds", f"Train P ({L1} m) runs at {v1} km/h and train Q ({L2} m) at {v2} km/h. By how many seconds does P take longer than Q to pass a pole?", sec(a - b),
            [(sec(a), "gave P's time"), (sec(b), "gave Q's time"), (sec(a + b), "added the times"), (sec(F(L1 - L2, v2 - v1)), "divided the gaps")],
            f"P: {L1}/{num(ms(v1))} = {num(a)} s; Q: {L2}/{num(ms(v2))} = {num(b)} s; gap = {num(a - b)} s.", dict(L1=L1, v1=v1, L2=L2, v2=v2))
    for L, v, t in [(180, None, 9), (330, None, 22)]:
        # train crosses a man running at same direction? keep: train passes a car of negligible length moving same way at 36 km/h
        car = 36; rel = F(L, t); vt = (rel + ms(car)) * F(18, 5)
        add("M20", "Train passes a car", "km/h", f"A {L} m train passes a car moving the same way at {car} km/h in {t} seconds (treat the car as a point). What is the train's speed?", kmh(vt),
            [(kmh(rel * F(18, 5)), "gave the relative speed"), (kmh(rel * F(18, 5) - car), "subtracted the car's speed"), (kmh(rel + car), "mixed units"), (kmh(vt * 2), "doubled")],
            f"Relative = {L}/{t} = {num(rel)} m/s = {num(rel * F(18, 5))} km/h; train = {num(rel * F(18, 5))} + {car} = {num(vt)} km/h.", dict(L=L, t=t, car=car))
    # ---------------- difficult ----------------
    for tm1, tm2, gap_s in [(None, None, None), (None, None, None)]:
        pass
    for L, t_man, P, t_pf in [(None, 8, 240, 20), (None, 15, 300, 30)]:
        v = F(P, t_pf - t_man); Lt = v * t_man
        add("D1", "Speed and length together", "text", f"A train passes a man standing on a platform in {t_man} seconds and passes the whole platform, {P} m long, in {t_pf} seconds. What are its speed and length?",
            f"{num(v * F(18, 5))} km/h, {num(Lt)} m",
            [(f"{num(v)} km/h, {num(Lt)} m", "gave the speed in m/s"), (f"{num(v * F(18, 5))} km/h, {num(P)} m", "took the platform length"), (f"{num(F(P, t_pf) * F(18, 5))} km/h, {num(F(P, t_pf) * t_man)} m", "divided the platform by the total time"),
             (f"{num(v * F(18, 5))} km/h, {num(v * t_pf)} m", "gave train + platform"), (f"{num(v * F(18, 5) + 6)} km/h, {num(Lt + 20)} m", "slipped")],
            f"Platform takes the extra {t_pf - t_man} s → {num(v)} m/s = {num(v * F(18, 5))} km/h; train = {num(v)} × {t_man} = {num(Lt)} m.", dict(t_man=t_man, P=P, t_pf=t_pf))
    for v1, v2, start_gap in [(60, 75, 30), (48, 64, 20)]:
        # second train starts later from same station; when catches? start gap in minutes
        t = F(v1 * start_gap, 60 * (v2 - v1)); d = v2 * t
        add("D2", "Catch-up distance", "km", f"A train leaves a station at {v1} km/h. {start_gap} minutes later a second train leaves the same station on a parallel line at {v2} km/h. How far from the station does the second train catch the first?", unit(d, "km"),
            [(unit(v1 * F(start_gap, 60), "km"), "gave the lead"), (unit(v1 * t, "km"), "used the first train's speed for the chase time"), (unit(d * 2, "km"), "doubled"), (unit(v2 * F(start_gap, 60), "km"), "used the second speed for the lead")],
            f"Lead {num(v1 * F(start_gap, 60))} km closes at {v2 - v1} km/h in {num(t)} h; distance = {v2} × {num(t)} = {num(d)} km.", dict(v1=v1, v2=v2, start_gap=start_gap))
    for L1, L2, v1, t in [(150, 210, 54, 12), (100, 140, 36, 8)]:
        v2 = F(L1 + L2, t) * F(18, 5) - v1
        add("D3", "Other train's speed", "km/h", f"A {L1} m train at {v1} km/h and a {L2} m train moving the opposite way cross each other in {t} seconds. What is the speed of the second train?", kmh(v2),
            [(kmh(F(L1 + L2, t) * F(18, 5)), "gave the combined speed"), (kmh(F(L1 + L2, t) * F(18, 5) + v1), "added instead"), (kmh(F(L1 + L2, t) - ms(v1)), "gave m/s"), (kmh(F(L2, t) * F(18, 5)), "used one length")],
            f"Combined = {L1 + L2}/{t} = {num(F(L1 + L2, t))} m/s = {num(F(L1 + L2, t) * F(18, 5))} km/h; other = {num(v2)} km/h.", dict(L1=L1, L2=L2, v1=v1, t=t))
    for t_a, t_b, wa, wb in [(9, 10, 3, 6), (9, 10, 2, 4)]:
        # (v - wa)·t_a = (v - wb)·t_b in m/s
        v = bf(lambda v: (ms(v) - ms(wa)) * t_a == (ms(v) - ms(wb)) * t_b, 1, 500); Ln = (ms(v) - ms(wa)) * t_a
        add("D4", "Two walkers give the length", "m", f"A train overtakes two men walking beside the track in its direction at {wa} km/h and {wb} km/h, taking {t_a} seconds and {t_b} seconds to pass them. How long is the train?", m(Ln),
            [(m(ms(v) * t_a), "ignored the walkers"), (m((ms(v) - ms(wb)) * t_a), "matched the wrong time"), (m(v * t_a), "did not convert"), (m(Ln * 2), "doubled")],
            f"(v − {wa})·{t_a} = (v − {wb})·{t_b} in m/s → v = {v} km/h; length = {num(Ln)} m.", dict(t_a=t_a, t_b=t_b, wa=wa, wb=wb))
    for t in [12, 15]:
        add("D5", "Platform as long as the train (trap)", "seconds", f"A train passes a pole in {t} seconds. At the same speed, how long will it take to pass a platform exactly as long as the train?", sec(2 * t),
            [(sec(t), "took the platform as having no effect"), (sec(F(3 * t, 2)), "added half"), (sec(4 * t), "doubled twice"), (sec(t + 2), "added a little")],
            f"Pole: the train covers its own length L in {t} s. Platform: it covers L + L = 2L, so {2 * t} s.", dict(t=t))

SOLVE = {
    "E1": lambda p: sec(next(F(t, 10) for t in range(1, 10000) if F(t, 10) * p["v"] * 1000 / 3600 == p["L"])),
    "E2": lambda p: m(F(p["v"] * 1000, 3600) * p["t"]),
    "E3": lambda p: sec(F(p["L"] + p["P"]) / F(p["v"] * 1000, 3600)),
    "E4": lambda p: kmh(F(p["L"], p["t"]) * 3600 / 1000),
    "E5": lambda p: kmh(abs(p["v1"] - p["v2"])),
    "M1": lambda p: sec((F(p["v"] * 1000, 3600) * p["tp"] - p["P"]) / F(p["v"] * 1000, 3600)),
    "M2": lambda p: m(next(L for L in range(1, 5000) if F(L, p["t_pole"]) * p["t_pf"] == L + p["P"])),
    "M3": lambda p: sec(F(p["L1"] + p["L2"]) / F((p["v1"] + p["v2"]) * 1000, 3600)),
    "M4": lambda p: sec(F(p["L1"] + p["L2"]) / F((p["v1"] - p["v2"]) * 1000, 3600)),
    "M5": lambda p: sec(F(p["L"]) / F((p["v"] + p["w"]) * 1000, 3600)),
    "M6": lambda p: sec(F(p["L"]) / F((p["v"] - p["w"]) * 1000, 3600)),
    "M7": lambda p: kmh(F(p["L"] + p["B"], p["t"]) * 3600 / 1000),
    "M8": lambda p: m(F(p["v"] * 1000, 3600) * p["t"] - p["L"]),
    "M9": lambda p: kmh(next(F(a, 10) for a in range(1, 2000) for b in range(1, a) if F(a + b, 10) * p["t_opp"] == p["L1"] + p["L2"] and F(a - b, 10) * p["t_same"] == p["L1"] + p["L2"]) * 3600 / 1000),
    "M10": lambda p: kmh(F(p["L"], p["tm"]) * 3600 / 1000),
    "M11": lambda p: m(F((p["v1"] + p["v2"]) * 1000, 3600) * p["t"] - p["L1"]),
    "M12": lambda p: kmh((F(p["L"], p["t"]) * 3600 / 1000 - p["v_tr"]) if p["dirn"] == "opp" else (p["v_tr"] - F(p["L"], p["t"]) * 3600 / 1000)),
    "M13": lambda p: m(F(p["v"] * 1000, 3600) * p["t"] - p["L"]),
    "M14": lambda p: unit(F(p["d"], p["v1"] + p["v2"]), "hours"),
    "M15": lambda p: sec(F(2) / (F(1, p["t1"]) + F(1, p["t2"]))),
    "M16": lambda p: sec(F(2 * p["L"]) / F(p["v"] * 1000, 3600)),
    "M17": lambda p: sec((p["L"] + p["L"] * F(*p["frac"])) / F(p["v"] * 1000, 3600)),
    "M18": lambda p: unit((F(p["d"], p["v"] * 3 // 4) - F(p["d"], p["v"])) * 60, "minutes"),
    "M19": lambda p: sec(F(p["L1"]) / F(p["v1"] * 1000, 3600) - F(p["L2"]) / F(p["v2"] * 1000, 3600)),
    "M20": lambda p: kmh(F(p["L"], p["t"]) * 3600 / 1000 + p["car"]),
    "D1": lambda p: (lambda v: f"{num(v * F(3600, 1000))} km/h, {num(v * p['t_man'])} m")(F(p["P"], p["t_pf"] - p["t_man"])),
    "D2": lambda p: unit(p["v2"] * F(p["v1"] * p["start_gap"], 60 * (p["v2"] - p["v1"])), "km"),
    "D3": lambda p: kmh(F(p["L1"] + p["L2"], p["t"]) * 3600 / 1000 - p["v1"]),
    "D4": lambda p: m((lambda v: (F(v * 1000, 3600) - F(p["wa"] * 1000, 3600)) * p["t_a"])(bf(lambda v: (v - p["wa"]) * p["t_a"] == (v - p["wb"]) * p["t_b"], 1, 500))),
    "D5": lambda p: sec(next(T for T in range(1, 200) if F(100, p["t"]) * T == 200)),
}
