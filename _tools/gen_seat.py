"""Seating Arrangement: twelve sets of five questions (2 easy, 8 medium, 2 difficult)."""
from lrkit import Kit
from seat import Table, add_set
from seatread import Plan
NAME = "Seating Arrangement"; SHORT = "seat"; KIT = K = Kit(9)
EASY_TEXT = "Draw the seats and place the fixed clue first."
PATTERN = ("2024 Slot 1 LR: one set of five questions on two rows of three (who is in one row, diagonally opposite, in between, after an exchange). "
           "Single rows, round and square tables and mixed facing follow the syllabus.")
SOLVER = "The solver gets only the text read back from the final PDF: it puts the persons on real coordinates, takes left and right from the direction each one faces, finds all arrangements by its own search and needs exactly one; then it tests every option"
def st(sid, d, intro, names, shape, face, lim, kinds, label, maxc=8):
    P = names.split(); T = Table(sid, intro.format("("+", ".join(P[:-1])+" and "+P[-1]+")"), P, shape, face); T.build(K.rng, lim, maxc); add_set(K, T, d, kinds, label)
ROWS = " The rows face each other: one row faces South, the other faces North, and everyone sits opposite someone of the other row."
st("S1", "E", "Five friends {} sit in a row, all facing North.", "Anu Bina Chetan Divya Esha", "row", "N", dict(LR=3, end=1, betw=1, adj=1), ["k 1", "middle", "ends", "count", "true"], "row of five", 4)
st("S2", "E", "Five children {} sit in a circle, all facing the centre.", "Farah Gopal Hari Isha Jatin", "ring", "in", dict(LR=3, adj=1, notadj=1), ["k 1", "k 2", "neighbours", "middle", "exchange"], "circle of five", 4)
st("S3", "M", "Six players {} sit in two rows of three."+ROWS, "Kabir Leela Mohan Nisha Om Pooja", "rows", "rows", dict(LR=2, opp=1, notopp=1, same=1, diff=1, face=1, notend=1, end=1, adj=1), ["row", "ends", "middle", "exchange", "opposite"], "two rows of three")
st("S4", "M", "Seven singers {} sit in a row, all facing North.", "Aman Bela Chirag Dev Eela Feroz Gita", "row", "N", dict(LR=2, betw=2, end=1, notadj=1, mid=1, adj=1, notend=1), ["k 2", "count", "place", "false", "neighbours"], "row of seven")
st("S5", "M", "Eight members {} sit at a round table, all facing the centre, at equal distances.", "Harsh Indu Jaya Kiran Lalit Meera Nitin Omkar", "ring", "in", dict(LR=3, opp=2, notadj=1, adj=1, mid=1, notopp=1), ["k 3", "opposite", "count", "alphabet", "true"], "round table of eight")
st("S6", "M", "Eight officers {} sit in two rows of four."+ROWS, "Arun Bhavna Charu Dinesh Ekta Firoz Girish Hema", "rows", "rows", dict(LR=3, opp=2, notopp=1, diff=1, same=1, face=1, end=1, notend=1, adj=1, notadj=1), ["opposite", "k 1", "row", "false", "ends"], "two rows of four", 9)
st("S7", "M", "Six dancers {} sit in a circle, all facing outside, at equal distances.", "Jeevan Kavita Lokesh Manju Naveen Olga", "ring", "out", dict(LR=3, opp=1, notopp=1, notadj=1, adj=1), ["k 2", "place", "exchange", "neighbours", "count"], "circle facing outside")
st("S8", "M", "Seven boys {} sit in a row, all facing South.", "Pankaj Qasim Rahul Sagar Tarun Uday Vivek", "row", "S", dict(LR=3, betw=2, notend=1, end=1, adj=1, notadj=1), ["k 1", "k 3", "middle", "count", "ends"], "row facing South")
st("S9", "M", "Eight guests {} sit at a square table, all facing the centre: four at the corners and four in the middle of the sides.", "Anita Bharat Chhavi Deepak Elina Farhan Gauri Himesh", "square", "in", dict(LR=3, corner=1, side=1, opp=1, notopp=1, notadj=1, adj=1, mid=1), ["k 2", "neighbours", "place", "true", "opposite"], "square table")
st("S10", "M", "Seven teachers {} sit at a round table, all facing the centre, at equal distances.", "Irfan Juhi Kunal Lata Mukesh Neha Parul", "ring", "in", dict(LR=3, notadj=2, adj=1, mid=1), ["k 3", "place", "alphabet", "exchange", "false"], "round table of seven")
st("S11", "D", "Six friends {} sit at a round table at equal distances. Some of them face the centre, the others face outside.", "Reena Sahil Tina Umesh Varun Waheeda", "ring", "mix", dict(LR=5, opp=1, samedir=1, oppdir=1, face=2, notadj=1, adj=1), ["k 2", "facing", "exchange", "true", "place"], "circle with mixed facing", 10)
st("S12", "D", "Six persons {} sit in a row. Some of them face North, the others face South.", "Abhay Binita Cyrus Dolly Eshan Falak", "row", "mix", dict(LR=5, betw=1, end=1, samedir=1, oppdir=1, face=2, notadj=1), ["facing", "k 1", "k 2", "place", "false"], "row with mixed facing", 10)
@K.rule(r".")
def _(m, o, d, data): return Plan(d).q(m.string, o)
def core(s): return s
