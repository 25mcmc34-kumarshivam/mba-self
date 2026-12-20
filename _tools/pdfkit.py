"""Shared A4 PDF helpers (reportlab) for the CET prep sets: fonts, styles, markup, footer, tables, charts."""
import re, io, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, KeepTogether, Image, CondPageBreak)

FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("DV", os.path.join(FONT_DIR, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DV-B", os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DV-I", os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DV-BI", os.path.join(FONT_DIR, "DejaVuSans-BoldOblique.ttf")))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I", boldItalic="DV-BI")

NAVY = colors.HexColor("#1f3a5f"); TEAL = colors.HexColor("#0f766e"); LIGHT = colors.HexColor("#eef3f8")
AMBER = colors.HexColor("#b45309"); GREY = colors.HexColor("#555555"); RED = colors.HexColor("#b91c1c")
DIFF_COL = {"easy": colors.HexColor("#15803d"), "medium": colors.HexColor("#1d4ed8"), "difficult": colors.HexColor("#b91c1c"),
            "hard": colors.HexColor("#b91c1c")}

def S(name, **kw):
    base = dict(fontName="DV", fontSize=9.5, leading=13.2, textColor=colors.black)
    base.update(kw); return ParagraphStyle(name, **base)

ST = {
    "title": S("title", fontName="DV-B", fontSize=22, leading=27, alignment=TA_CENTER, textColor=NAVY),
    "subtitle": S("subtitle", fontSize=12, leading=16, alignment=TA_CENTER, textColor=GREY),
    "h1": S("h1", fontName="DV-B", fontSize=14, leading=18, textColor=colors.white),
    "h2": S("h2", fontName="DV-B", fontSize=11.5, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=4),
    "h3": S("h3", fontName="DV-B", fontSize=10, leading=13, textColor=TEAL, spaceBefore=5, spaceAfter=2),
    "body": S("body"),
    "small": S("small", fontSize=8, leading=10.5),
    "tiny": S("tiny", fontSize=7.2, leading=9.2),
    "cell": S("cell", fontSize=7.8, leading=9.8),
    "cellb": S("cellb", fontName="DV-B", fontSize=7.8, leading=9.8),
    "q": S("q", fontSize=10, leading=14.5),
    "opt": S("opt", fontSize=10, leading=14),
    "dir": S("dir", fontName="DV-I", fontSize=9, leading=12.5, textColor=GREY),
    "note": S("note", fontSize=8.5, leading=11.5, textColor=GREY),
    "bullet": S("bullet", leftIndent=10, bulletIndent=0),
}

def mk(s):
    """Convert light markup to reportlab paragraph markup.
    <frac>a/b</frac> -> superscript a ⁄ subscript b ; ^{x} -> <super>x</super> ; sqrt{x} -> √(x) with overline-free form."""
    if s is None: return ""
    s = str(s)
    s = re.sub(r"&(?!#?\w+;)", "&amp;", s)
    s = re.sub(r"<(?!/?[A-Za-z])", "&lt;", s)          # a sign, not a tag
    s = re.sub(r"<frac>\s*([^/<]+?)\s*/\s*([^<]+?)\s*</frac>",
               lambda m: f"<super rise='3.2' size='75%'>{m[1]}</super>\u2044<sub rise='1.6' size='75%'>{m[2]}</sub>", s)
    s = re.sub(r"\^\{([^}]*)\}", r"<super>\1</super>", s)
    s = re.sub(r"_\{([^}]*)\}", r"<sub>\1</sub>", s)
    return s

def P(text, style="body"):
    return Paragraph(mk(text), ST[style] if isinstance(style, str) else style)

def band(text, color=NAVY):
    t = Table([[Paragraph(mk(text), ST["h1"])]], colWidths=[180*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), color), ("LEFTPADDING", (0,0), (-1,-1), 8),
                           ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 6)]))
    return t

def table(rows, widths, header=True, style="cell", zebra=True, extra=None, font_size=None):
    st = ST[style]
    if font_size: st = ParagraphStyle("x", parent=st, fontSize=font_size, leading=font_size*1.27)
    stb = ParagraphStyle("xb", parent=st, fontName="DV-B")
    data = []
    for i, r in enumerate(rows):
        data.append([c if not isinstance(c, (str, int, float)) else Paragraph(mk(c), stb if (header and i == 0) else st) for c in r])
    t = Table(data, colWidths=[w*mm for w in widths], repeatRows=1 if header else 0)
    cmds = [("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#9aa7b5")), ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 3), ("RIGHTPADDING", (0,0), (-1,-1), 3),
            ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]
    if header: cmds.append(("BACKGROUND", (0,0), (-1,0), colors.HexColor("#d9e3ef")))
    if zebra:
        for i in range(1 if header else 0, len(rows)):
            if i % 2 == 0: cmds.append(("BACKGROUND", (0,i), (-1,i), colors.HexColor("#f6f8fb")))
    if extra: cmds += extra
    t.setStyle(TableStyle(cmds)); return t

class Doc(BaseDocTemplate):
    def __init__(self, path, footer_left, title=""):
        super().__init__(path, pagesize=A4, leftMargin=15*mm, rightMargin=15*mm, topMargin=14*mm, bottomMargin=16*mm,
                         title=title, author="CET prep set")
        self.footer_left = footer_left
        fr = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        self.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=self._footer)])
    def _footer(self, c, doc):
        c.saveState(); c.setFont("DV", 7.5); c.setFillColor(GREY)
        c.line(15*mm, 11.5*mm, 195*mm, 11.5*mm)
        c.drawString(15*mm, 7.5*mm, self.footer_left)
        c.drawRightString(195*mm, 7.5*mm, f"Page {doc.page}")
        c.restoreState()

def img(path, width_mm):
    from reportlab.lib.utils import ImageReader
    iw, ih = ImageReader(path).getSize()
    return Image(path, width=width_mm*mm, height=width_mm*mm*ih/iw)

# ---------------- charts (matplotlib, every value labelled) ----------------
def _plt():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    return plt

def bar_chart(path, cats, series, title, ylabel, hatch=True):
    plt = _plt(); import numpy as np
    fig, ax = plt.subplots(figsize=(6.4, 3.3), dpi=200)
    n = len(series); w = 0.8 / n; x = np.arange(len(cats))
    fills = [("#cbd5e1", "////"), ("#ffffff", ""), ("#1f2937", ""), ("#94a3b8", "..")]
    for i, (name, vals) in enumerate(series.items()):
        fc, h = fills[i % 4]
        bars = ax.bar(x + (i - (n-1)/2)*w, vals, w, label=name, color=fc, edgecolor="black", hatch=h if hatch else "")
        for b, v in zip(bars, vals):
            ax.text(b.get_x()+b.get_width()/2, b.get_height()+0.6, f"{v:g}", ha="center", va="bottom", fontsize=7.5)
    ax.set_xticks(x); ax.set_xticklabels([str(c) for c in cats]); ax.set_ylabel(ylabel); ax.set_title(title, fontsize=9.5)
    ax.set_ylim(0, max(max(v) for v in series.values())*1.18); ax.grid(axis="y", ls="--", lw=0.5, alpha=0.6)
    ax.legend(ncol=n, loc="upper left", fontsize=8, frameon=False); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)

def pie_chart(path, parts, title, unit="°"):
    plt = _plt()
    fig, ax = plt.subplots(figsize=(4.6, 4.0), dpi=200)
    labels = [f"{k}\n{v:g}{unit}" for k, v in parts.items()]
    ax.pie(list(parts.values()), labels=labels, startangle=90, counterclock=False,
           colors=["#ffffff"]*len(parts), wedgeprops=dict(edgecolor="black", linewidth=0.8), textprops=dict(fontsize=8))
    ax.set_title(title, fontsize=9.5, pad=18); ax.axis("equal")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)

def line_chart(path, cats, series, title, ylabel, suffix=""):
    plt = _plt()
    fig, ax = plt.subplots(figsize=(6.4, 3.3), dpi=200)
    marks = ["o", "s", "^", "D"]; styles = ["-", "--", ":", "-."]
    for i, (name, vals) in enumerate(series.items()):
        ax.plot([str(c) for c in cats], vals, marker=marks[i % 4], ls=styles[i % 4], color="black", label=name, lw=1.2)
        for x, v in zip(range(len(cats)), vals):
            ax.annotate(f"{v:g}{suffix}".replace("-", "\u2212"), (x, v), textcoords="offset points", xytext=(-14 if i == 0 else 14, 6 if i == 0 else -12),
                        ha="center", fontsize=7.5, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.95), zorder=5)
    lo = min(min(v) for v in series.values()); hi = max(max(v) for v in series.values())
    ax.set_ylim(min(0, lo) - 5, hi + 8); ax.axhline(0, color="grey", lw=0.6)
    ax.set_ylabel(ylabel); ax.set_title(title, fontsize=9.5); ax.grid(axis="y", ls="--", lw=0.5, alpha=0.6)
    ax.legend(loc="upper left", fontsize=8, frameon=False); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)
