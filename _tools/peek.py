"""render chosen pages of a topic PDF: python peek.py <slug> <page> [page...]"""
import sys, os, glob, pymupdf
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "MBA CET 2024 Slot 1 Quantitative Aptitude (1)", sys.argv[1])
pdf = glob.glob(os.path.join(P, "*_60_Practice.pdf"))[0]; d = pymupdf.open(pdf)
for a in sys.argv[2:]:
    out = os.path.join(P, "_work", f"peek{a}.png"); d[int(a)-1].get_pixmap(dpi=70).save(out); print(out)
