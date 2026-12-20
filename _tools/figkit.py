"""Vector figures for Abstract Reasoning sets. A figure = list of element dicts drawn on a 100 x 100 box (y up).
Element: id, k(kind), x, y, s(size), r(turn in 45 deg steps, clockwise), f(0 white, 1 black, 2 lined, 3 grey), fx, fy(flips), n(count), p(place) on path."""
import math
from reportlab.platypus import Flowable
from reportlab.lib.units import mm
from reportlab.lib import colors

PATHS = {"sq8": [(15, 85), (50, 85), (85, 85), (85, 50), (85, 15), (50, 15), (15, 15), (15, 50)], "sq4": [(15, 85), (85, 85), (85, 15), (15, 15)],
         "col3": [(50, 80), (50, 50), (50, 20)], "row3": [(20, 22), (50, 22), (80, 22)], "side3": [(22, 80), (22, 50), (22, 20)],
         "g9": [(50+27*(i % 3-1), 50-27*(i//3-1)) for i in range(9)]}
PERIOD = {"sq8": 8, "sq4": 4, "col3": 3, "g9": 9}


def poly_pts(n, s, start=90):
    return [(s*math.cos(math.radians(start-360*i/n)), s*math.sin(math.radians(start-360*i/n))) for i in range(n)]


SHAPES = {"tri": lambda s: poly_pts(3, s), "dia": lambda s: poly_pts(4, s), "sq": lambda s: [(-.8*s, .8*s), (.8*s, .8*s), (.8*s, -.8*s), (-.8*s, -.8*s)],
          "pent": lambda s: poly_pts(5, s), "hex": lambda s: poly_pts(6, s),
          "ell": lambda s: [(a*s, b*s) for a, b in ((-.65, 1), (-.05, 1), (-.05, -.4), (.7, -.4), (.7, -1), (-.65, -1))],
          "rtri": lambda s: [(-.55*s, -.95*s), (.65*s, -.95*s), (-.55*s, .95*s)],
          "star": lambda s: [q for i in range(5) for q in (poly_pts(5, s)[i], poly_pts(5, .42*s, 54)[i])]}


def _path(c, pts, close=True):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p


def _fill(c, p, f, s):
    if f == 2:
        c.saveState(); c.clipPath(p, stroke=0, fill=0); c.setLineWidth(1.6); k = -4*s
        while k < 2*s: c.line(k, -s*1.5, k+3*s, s*1.5); k += 7.5
        c.restoreState(); c.drawPath(p, stroke=1, fill=0)
    else:
        c.setFillColor(colors.black if f == 1 else colors.Color(.62, .62, .62) if f == 3 else colors.white); c.drawPath(p, stroke=1, fill=1)


def _wedge(c, R, i, m, f):
    a = 90-360*(i+1)/m; p = c.beginPath(); p.moveTo(0, 0); p.arcTo(-R, -R, R, R, a, 360/m); p.close(); _fill(c, p, f, R)


def draw(c, e):
    k, s, f, n = e["k"], e.get("s", 20), e.get("f", 0), e.get("n", 0)
    x, y = PATHS[e["path"]][e["p"]] if "path" in e else (e.get("x", 50), e.get("y", 50))
    c.saveState(); c.translate(x, y); c.setStrokeColor(colors.black); c.setFillColor(colors.black); c.setLineWidth(2.6); c.setLineJoin(0)
    if e.get("fx") or e.get("fy"): c.scale(-1 if e.get("fx") else 1, -1 if e.get("fy") else 1)
    if e.get("r"): c.rotate(-45*e["r"])
    if k in SHAPES: _fill(c, _path(c, SHAPES[k](s)), f, s)
    elif k == "cir": p = c.beginPath(); p.circle(0, 0, .9*s); _fill(c, p, f, s)
    elif k == "poly": _fill(c, _path(c, poly_pts(n, s)), f, s)
    elif k == "semi": p = c.beginPath(); p.moveTo(s, -s*.45); p.arcTo(-s, -s*1.45, s, s*.55, 0, 180); p.close(); _fill(c, p, f, s)
    elif k == "plus": c.setLineWidth(5); c.line(-s, 0, s, 0); c.line(0, -s, 0, s)
    elif k == "cross": c.setLineWidth(5); t = .75*s; c.line(-t, -t, t, t); c.line(-t, t, t, -t)
    elif k == "arrow":
        c.setLineWidth(3.4); c.line(0, -s, 0, .6*s); c.drawPath(_path(c, [(0, s), (.32*s+2, .42*s), (-.32*s-2, .42*s)]), stroke=0, fill=1)
        for i in range(n): yy = -.86*s+i*.25*s; c.line(0, yy, .62*s, yy-.14*s)
    elif k == "hand":
        c.setLineWidth(3.4); c.line(0, 0, 0, .7*s); c.drawPath(_path(c, [(0, s), (.22*s+2, .58*s), (-.22*s-2, .58*s)]), stroke=0, fill=1)
    elif k == "handc":
        c.setLineWidth(3.4); c.line(0, 0, 0, s-6); c.setFillColor(colors.white); c.circle(0, s-6, 6, stroke=1, fill=1)
    elif k == "pin": c.setLineWidth(3.4); c.line(0, -s, 0, .55*s); c.circle(0, .72*s, .27*s, stroke=1, fill=1)
    elif k == "flag": c.setLineWidth(3.4); c.line(0, -s, 0, s); _fill(c, _path(c, [(0, s), (.95*s, .55*s), (0, .1*s)]), f, s)
    elif k == "key":
        c.setLineWidth(3.4); c.line(0, -s, 0, .3*s); c.line(0, -.9*s, .5*s, -.9*s); c.line(0, -.5*s, .5*s, -.5*s)
        p = c.beginPath(); p.circle(0, .64*s, .36*s); _fill(c, p, f, s)
    elif k == "cup": c.setLineWidth(3.4); c.lines([(-.8*s, .8*s, -.8*s, -.8*s), (-.8*s, -.8*s, .8*s, -.8*s), (.8*s, -.8*s, .8*s, .8*s)])
    elif k == "rungs":   # rod with a black dot at the top and cross-bars of length 1-3 read from the dot
        c.setLineWidth(3.4); c.line(0, -s, 0, .85*s); c.circle(0, .85*s, .15*s, stroke=0, fill=1); m = len(e["ch"])
        for i, q in enumerate(e["ch"]): yy = .45*s-i*1.25*s/(m-1); w = (.16, .36, .6)[int(q)-1]*s; c.line(-w, yy, w, yy)
    elif k == "dumb":
        c.setLineWidth(3.4); c.line(0, -s, 0, s)
        for sg, kk in ((1, e["e1"]), (-1, e["e2"])): draw(c, dict(k=kk, x=0, y=sg*s, s=.36*s, f=1 if kk == "cir" else 0, r=0 if sg > 0 else 4))
    elif k == "letter": c.setFont("DV-B", 1.75*s); c.drawCentredString(0, -.63*s, e["ch"])
    elif k == "wheel":
        c.circle(0, 0, s, stroke=1, fill=0)
        for i in range(8): a = math.radians(45*i); c.setLineWidth(1.6); c.line(0, 0, s*math.cos(a), s*math.sin(a))
    elif k == "sector": _wedge(c, s, e["w"], 8, f)
    elif k == "petals":
        for i in range(8):
            c.saveState(); c.rotate(-45*i); p = c.beginPath(); p.ellipse(-.17*s, .38*s, .34*s, .62*s); _fill(c, p, 1 if i < n else 0, s); c.restoreState()
    elif k == "open":   # n sides of an octagon, clockwise from the top
        pts = poly_pts(8, s, 112.5); c.setLineWidth(3.4)
        for i in range(n): c.line(*pts[i], *pts[(i+1) % 8])
    elif k == "grid":
        c.setLineWidth(1.8)
        for i in range(4): t = -40.5+27*i; c.line(-40.5, t, 40.5, t); c.line(t, -40.5, t, 40.5)
    elif k == "ring": c.circle(0, 0, s, stroke=1, fill=0)
    elif k == "dots":   # n dots in rows of w2
        w, g, d = e.get("w2", 3), e.get("g", 20), e.get("d", 5.5); rows = e.get("rows", (n+w-1)//w)
        for i in range(n): c.circle((i % w-(w-1)/2)*g, ((rows-1)/2-i//w)*g, d, stroke=0, fill=1)
    elif k == "bars":
        g = e.get("g", 9); w = e.get("w2", 5); c.setLineWidth(3.4)
        for i in range(n): xx = (i-(w-1)/2)*g; c.line(xx, -s, xx, s)
    elif k == "lines":
        g = e.get("g", 14); w = e.get("w2", 5); c.setLineWidth(3.4)
        for i in range(n): yy = ((w-1)/2-i)*g; c.line(-s, yy, s, yy)
    elif k == "rowof":
        g = e.get("g", 18); w = e.get("w2", 5)
        for i in range(n): draw(c, dict(k=e["sub"], x=(i-(w-1)/2)*g, y=0, s=s, f=f))
    elif k == "prim":
        for q in e["d"]: _prim(c, q)
    elif k == "sub":   # a whole figure drawn small, its lower left corner at (x, y), s = its size
        z = s/100; p = c.beginPath(); p.rect(0, 0, s, s); c.clipPath(p, stroke=0, fill=0); c.scale(z, z)
        for q in e["fig"]: draw(c, q)
    else: raise ValueError(k)
    c.restoreState()


def _head(c, x, y, a, h=10):   # arrowhead with its tip at (x, y), pointing at angle a (degrees, 0 = right)
    c.saveState(); c.translate(x, y); c.rotate(a); c.drawPath(_path(c, [(0, 0), (-h, .42*h), (-h, -.42*h)]), stroke=0, fill=1); c.restoreState()


def _prim(c, q):
    """Free drawing: l line, p polygon, c circle, a arc with heads, ar straight arrow, hp hatched polygon, t text."""
    t = q[0]; c.setStrokeColor(colors.black); c.setFillColor(colors.black)
    if t == "l": c.setLineWidth(q[5] if len(q) > 5 else 2.6); c.line(*q[1:5])
    elif t == "p": c.setLineWidth(q[3] if len(q) > 3 else 2.4); _fill(c, _path(c, q[1]), q[2], 50)
    elif t == "c": c.setLineWidth(2.6); p = c.beginPath(); p.circle(q[1], q[2], q[3]); _fill(c, p, q[4], q[3])
    elif t == "a":
        x, y, R, a, x1, h1, h2 = q[1:]; c.setLineWidth(3); p = c.beginPath(); p.arc(x-R, y-R, x+R, y+R, a, x1); c.drawPath(p, stroke=1, fill=0)
        for h, b, sg in ((h1, a, -1), (h2, a+x1, 1)):
            if h: k = math.radians(b); _head(c, x+R*math.cos(k)-sg*4*math.sin(k), y+R*math.sin(k)+sg*4*math.cos(k), b+90*sg)
    elif t == "ar":
        x1, y1, x2, y2, h1, h2 = q[1:]; an = math.degrees(math.atan2(y2-y1, x2-x1)); c.setLineWidth(3.2); u = math.hypot(x2-x1, y2-y1); dx, dy = 5*(x2-x1)/u, 5*(y2-y1)/u
        c.line(x1+dx*h1, y1+dy*h1, x2-dx*h2, y2-dy*h2)
        if h1: _head(c, x1, y1, an+180)
        if h2: _head(c, x2, y2, an)
    elif t == "hp":
        p = _path(c, q[1]); c.saveState(); c.clipPath(p, stroke=0, fill=0); c.setLineWidth(1.5)
        for i in range(-60, 61, 6): c.line(*((i, -60, i, 60) if q[2] == "v" else (-60, i, 60, i)))
        c.restoreState(); c.setLineWidth(2.6); c.drawPath(_path(c, q[1]), stroke=1, fill=0)
    elif t == "t": c.setFont("DV-B", q[3]); c.drawCentredString(q[1], q[2]-.36*q[3], q[4])
    else: raise ValueError(t)


FRAME = True   # False: no box round the cells (counting questions, where the box could be counted)


def draw_figure(c, fig, x, y, size):
    c.saveState(); p = c.beginPath(); p.rect(x, y, size, size); c.clipPath(p, stroke=0, fill=0); c.translate(x, y); c.scale(size/100, size/100)
    for e in fig: draw(c, e)
    c.restoreState()
    if FRAME: c.saveState(); c.setStrokeColor(colors.black); c.setLineWidth(.8); c.rect(x, y, size, size); c.restoreState()


class Strip(Flowable):
    """Problem figures A.. and answer figures 1-5 in one row; panel positions are logged for the QA step."""
    def __init__(self, prob, opts, size=15.4*mm, gap=7*mm, log=None, qno=None):
        super().__init__(); self.prob, self.opts, self.z, self.gap, self.log, self.qno = prob, opts, size, gap, log, qno
        self.width = size*(len(prob)+len(opts))+gap; self.height = size+10

    def wrap(self, aw, ah): return self.width, self.height

    def draw(self):
        c = self.canv; x = 0; z = self.z
        for j, fig in enumerate(self.prob+self.opts):
            if j == len(self.prob): x += self.gap
            lab = "ABCDE"[j] if j < len(self.prob) else str(j-len(self.prob)+1)
            draw_figure(c, fig, x, 10, z); c.setFont("DV", 7.5); c.setFillColor(colors.black); c.drawCentredString(x+z/2, 1.5, lab)
            if self.log is not None:
                ax, ay = c.absolutePosition(x, 10); self.log.append(dict(q=self.qno, kind="P" if j < len(self.prob) else "O", lab=lab, page=c.getPageNumber(), x=ax, y=ay, z=z))
            x += z


class Cells(Flowable):
    """General row: stem cells, then options of one or more cells. stem = [(label, figure or None for '?')], opts = [[figures]]. Positions are logged for QA."""
    def __init__(self, stem, opts, size, gap=6*mm, log=None, qno=None, sub=("I", "II"), ogap=0, optlab=None):
        super().__init__(); self.optlab = optlab or [str(i) for i in range(1, 6)]; self.stem, self.opts, self.z, self.gap, self.log, self.qno, self.sub, self.ogap = stem, opts, size, gap, log, qno, sub, ogap
        self.two = any(len(o) > 1 for o in opts); self.low = 18 if self.two else 10
        self.width = size*(len(stem)+sum(len(o) for o in opts))+gap+ogap*(len(opts)-1); self.height = size+self.low

    def wrap(self, aw, ah): assert self.width <= aw+1, (self.width, aw); return self.width, self.height

    def _lab(self, x, y, t, b=False): self.canv.setFont("DV-B" if b else "DV", 7.5); self.canv.setFillColor(colors.black); self.canv.drawCentredString(x, y, t)

    def _cell(self, fig, x, kind, lab):
        c = self.canv
        if fig is None:
            c.setLineWidth(.8); c.rect(x, self.low, self.z, self.z); c.setFillColor(colors.black); c.setFont("DV-B", 16); c.drawCentredString(x+self.z/2, self.low+self.z/2-6, "?"); return
        draw_figure(c, fig, x, self.low, self.z)
        if self.log is not None:
            ax, ay = c.absolutePosition(x, self.low); self.log.append(dict(q=self.qno, kind=kind, lab=lab, page=c.getPageNumber(), x=ax, y=ay, z=self.z))

    def draw(self):
        x = 0; z = self.z; yl = self.low-8.5
        for j, (lab, fig) in enumerate(self.stem): self._cell(fig, x, "P", str(j)); self._lab(x+z/2, yl, lab); x += z
        x += self.gap if self.stem else 0
        for k, o in enumerate(self.opts, 1):
            for j, fig in enumerate(o):
                self._cell(fig, x+j*z, "O", f"{k}.{j}")
                if self.two: self._lab(x+(j+.5)*z, yl, self.sub[j])
            self._lab(x+len(o)*z/2, 1, self.optlab[k-1], self.two); x += len(o)*z+self.ogap


class Row(Flowable):
    """Stem cells (any size), a gap, then one-cell options of another size, all standing on one base line and labelled. Positions are logged: P0, P1 .. and O1, O2 .."""
    def __init__(self, stem, opts, size, osize, gap=9*mm, log=None, qno=None, labs=(), ogap=0):
        super().__init__(); self.a = (stem, opts, size, osize, gap, log, qno, labs, ogap); self.width = size*len(stem)+(gap if stem and opts else 0)+(osize+ogap)*len(opts); self.height = max(size if stem else 0, osize if opts else 0)+10

    def wrap(self, aw, ah): assert self.width <= aw+1, (self.width, aw); return self.width, self.height

    def draw(self):
        stem, opts, size, osize, gap, log, qno, labs, ogap = self.a; c = self.canv; x = 0; H = self.height-10
        for j, (lab, fig) in enumerate(stem): self.cell(fig, x, 10+(H-size)/2, size, lab, "P", str(j)); x += size
        if stem: x += gap
        for j, fig in enumerate(opts): self.cell(fig, x, 10+(H-osize)/2, osize, labs[j], "O", str(j+1)); x += osize+ogap

    def cell(self, fig, x, y, z, lab, kind, key):
        c = self.canv; log, qno = self.a[5:7]; draw_figure(c, fig, x, y, z); c.setFont("DV", 7.5); c.setFillColor(colors.black); c.drawCentredString(x+z/2, y-8.5, lab)
        if log is not None: ax, ay = c.absolutePosition(x, y); log.append(dict(q=qno, kind=kind, lab=key, page=c.getPageNumber(), x=ax, y=ay, z=z))
