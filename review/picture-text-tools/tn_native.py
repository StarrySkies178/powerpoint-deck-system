"""tn_native.py : drawing helpers for redrawing TrueNorth reference slides natively (used by fix_tn21_22.py).
Coordinates are in 1471-px slide units (the original page at 110.3 px per inch); font sizes in pt."""
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
FONT = "Calibri"
class Canvas:
    def __init__(self, prs, slide):
        self.s = slide; self.px = prs.slide_width / 1471; self.n = 0
    def E(self, v): return Emu(int(round(v * self.px)))
    def _name(self, sh, name):
        self.n += 1; sh.name = name or "native %d" % self.n
        st = sh._element.find(P + "style")
        if st is not None: st.getparent().remove(st)
        return sh
    def rect(self, x, y, w, h, fill=None, line=None, lw=1.0, dash=None, name=None, shape=MSO_SHAPE.RECTANGLE):
        sh = self.s.shapes.add_shape(shape, self.E(x), self.E(y), self.E(w), self.E(h)); self._name(sh, name)
        if fill: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
        else: sh.fill.background()
        if line:
            sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(lw)
            if dash:
                ln = sh._element.spPr.find(A + "ln"); d = etree.SubElement(ln, A + "prstDash"); d.set("val", dash)
        else: sh.line.fill.background()
        return sh
    def line(self, x1, y1, x2, y2, color, lw=1.0, name=None):
        c = self.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, self.E(x1), self.E(y1), self.E(x2), self.E(y2)); self._name(c, name)
        c.line.color.rgb = RGBColor.from_string(color); c.line.width = Pt(lw); return c
    def poly(self, pts, fill, name=None):
        fb = self.s.shapes.build_freeform(self.E(pts[0][0]), self.E(pts[0][1]), scale=1.0)
        fb.add_line_segments([(self.E(x), self.E(y)) for x, y in pts[1:]], close=True)
        sh = fb.convert_to_shape(); self._name(sh, name)
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill); sh.line.fill.background(); return sh
    def plus(self, x, y, w, h, t, fill, name="plus sign"):
        cx, cy = x + w / 2, y + h / 2; a, b = t / 2, None
        pts = [(cx - a, y), (cx + a, y), (cx + a, cy - a), (x + w, cy - a), (x + w, cy + a), (cx + a, cy + a), (cx + a, y + h),
               (cx - a, y + h), (cx - a, cy + a), (x, cy + a), (x, cy - a), (cx - a, cy - a)]
        return self.poly(pts, fill, name)
    def times(self, x, y, w, h, t, fill, name="times sign"):
        import math
        cx, cy = x + w / 2, y + h / 2; r = min(w, h) / 2 * 1.38; a = t / 2
        base = [(-a, -r), (a, -r), (a, -a), (r, -a), (r, a), (a, a), (a, r), (-a, r), (-a, a), (-r, a), (-r, -a), (-a, -a)]
        c, s_ = math.cos(math.pi / 4), math.sin(math.pi / 4)
        pts = [(cx + px_ * c - py * s_, cy + px_ * s_ + py * c) for px_, py in base]
        return self.poly(pts, fill, name)
    def text(self, x, y, w, h, runs, size, color="000000", align="c", anchor="m", bold=False, name=None, spacing=1.0, wrap=True):
        """runs: str, or list of paragraphs, each a str or list of (text, dict(b=, u=, color=, size=))."""
        tb = self.s.shapes.add_textbox(self.E(x), self.E(y), self.E(w), self.E(h)); self._name(tb, name)
        tf = tb.text_frame; tf.word_wrap = wrap
        for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
        tf.vertical_anchor = {"m": MSO_ANCHOR.MIDDLE, "t": MSO_ANCHOR.TOP, "b": MSO_ANCHOR.BOTTOM}[anchor]
        paras = runs if isinstance(runs, list) else runs.split("\n")
        for i, para in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"c": PP_ALIGN.CENTER, "l": PP_ALIGN.LEFT, "r": PP_ALIGN.RIGHT}[align]; p.line_spacing = spacing
            for t, o in ([(para, {})] if isinstance(para, str) else para):
                r = p.add_run(); r.text = t; f = r.font; f.name = FONT; f.size = Pt(o.get("size", size))
                f.bold = o.get("b", bold); f.underline = o.get("u", False); f.color.rgb = RGBColor.from_string(o.get("color", color))
        return tb
    def ctext(self, cx, cy, s, size, color="000000", w=160, h=None, **k):
        h = h or size * 1.6 / 0.6527 * (s.count("\n") + 1)
        return self.text(cx - w / 2, cy - h / 2, w, h, s, size, color, **k)
