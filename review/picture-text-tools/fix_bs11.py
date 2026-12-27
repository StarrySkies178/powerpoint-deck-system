"""fix_bs11.py in.pptx out.pptx page.png : BSTORM reference slide 11 (held4 H03), redrawn natively on the original's
positions (1471-px page units). The rebuild had the wheel and the Venn as pictures (stored traced as 011v1/011v3 with
picture crops left in, 'Positive Feedback' cut, 'Competence' clipped, a pinkish circle), the 'To increase' grid as a
picture, OCR text split and overlapping ('empower' over 'authority', 'comments' over 'from the'), white blobs for the
icons, 'S ociety', badge numbers lost and a broken source line. Now: wheel = red circle + five ring segments (blockArc)
with the labels set along each segment (rotated text: the original's are curved); Venn = three circles in the
original's colours (Relatedness 88 % opaque so its overlap with Autonomy darkens as in the original); all texts native
with the original's line breaks; icons and footer logos cropped from the original page at its resolution."""
import sys, io, os
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
from PIL import Image
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"; P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
RED, DGREY, LGREY, LINE, INK = "B8212A", "767273", "E0E0E0", "959595", "1A1A1A"
prs = Presentation(sys.argv[1]); s = prs.slides[10]; px = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * px)))
page = Image.open(sys.argv[3]).convert("RGB"); K = page.size[0] / 1471
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
def nostyle(sh):
    st = sh._element.find(P + "style")
    if st is not None: sh._element.remove(st)
def shape(kind, x, y, w, h, fill=None, line=None, lw=0.75, dash=None, alpha=None):
    sh = s.shapes.add_shape(kind, E(x), E(y), E(w), E(h))
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    else: sh.fill.background()
    if alpha is not None:
        c = sh.fill._xPr.find(".//" + A + "srgbClr"); etree.SubElement(c, A + "alpha", val=str(int(alpha * 100000)))
    if line:
        sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(lw)
        if dash: sh.line.dash_style = dash
    else: sh.line.fill.background()
    nostyle(sh); return sh
def line(x0, y0, x1, y1, col=LINE, w=1.0, arrow=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x0), E(y0), E(x1), E(y1)); c.line.color.rgb = RGBColor.from_string(col); c.line.width = Pt(w); nostyle(c)
    if arrow: etree.SubElement(c.line._get_or_add_ln(), A + "tailEnd", type="triangle", w="med", len="med")
    return c
def text(x, y, w, h, paras, size=14, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE, sp=None, shape_=None, rot=0, font="Arial"):
    tb = shape_ or s.shapes.add_textbox(E(x), E(y), E(w), E(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    paras = paras if isinstance(paras[0], list) else [paras]
    for i, pr in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        if sp: p.line_spacing = round(sp * 72 / 110.3 / (size * 1.2), 3)   # a multiple, so the spacing scales with the text when the store places the object
        for t, b, col in pr:
            r = p.add_run(); r.text = t; f = r.font; f.size = Pt(size); f.name = font; f.bold = b; f.color.rgb = RGBColor.from_string(col)
    if rot: tb.rotation = rot
    return tb
def crop(x0, y0, x1, y1, name):
    b = io.BytesIO(); page.crop((int(round(x0 * K)), int(round(y0 * K)), int(round(x1 * K)), int(round(y1 * K)))).save(b, "PNG"); b.seek(0)
    p = s.shapes.add_picture(b, E(x0), E(y0), E(x1 - x0), E(y1 - y0)); p.name = name; return p
T = lambda t, b=False, c=INK: (t, b, c)
# title
b = shape(MSO_SHAPE.RECTANGLE, 9, 16, 31, 31, RED); text(0, 0, 0, 0, [T("B", True, "FFFFFF")], 20, PP_ALIGN.CENTER, shape_=b)
text(52, 6, 1400, 96, [[T("Operation:", True, "000000"), T(" Creating a virtuous operating cycle by upgrading the community", False, "000000")],
                       [T("service and HRM mechanism to increase profitability and social responsibility", False, "000000")]], 25.5, sp=47)
line(0, 106, 1426, 106, "C0283C", 1.5)
# bracket over the band
text(225, 151, 555, 24, [T("Two most important compositions in the community", True, RED)], 14, PP_ALIGN.CENTER)
line(150, 163, 222, 163, "808080", 1); line(150, 163, 150, 190, "808080", 1, True)
line(782, 163, 866, 163, "808080", 1); line(866, 163, 866, 190, "808080", 1, True)
# chevron band
for kind, x0, x1, col, t, tc in ((MSO_SHAPE.PENTAGON, 40, 330, LGREY, "Service Receiver", "000000"), (MSO_SHAPE.CHEVRON, 318, 1082, DGREY, "Service Provider", "FFFFFF"),
                                 (MSO_SHAPE.CHEVRON, 1065, 1426, RED, "Society", "FFFFFF")):
    c = shape(kind, x0, 192, x1 - x0, 54, col, "FFFFFF" if kind == MSO_SHAPE.CHEVRON else None, 1.5); c.adjustments[0] = 24 / 54
for cx, t, tc in ((180, "Service Receiver", "000000"), (697, "Service Provider", "FFFFFF"), (1245, "Society", "FFFFFF")):
    text(cx - 150, 207, 300, 26, [T(t, True, tc)], 14.5, PP_ALIGN.CENTER)
# panel frames
for seg in ((40, 263, 40, 752), (40, 263, 245, 263), (40, 752, 245, 752), (245, 263, 289, 437), (245, 752, 289, 575),
            (385, 263, 1052, 263), (385, 752, 1052, 752), (1052, 263, 1052, 752), (385, 263, 340, 437), (385, 752, 340, 575)):
    line(*seg, LINE, 1)
shape(MSO_SHAPE.RECTANGLE, 1071, 258, 355, 498, None, LINE, 1)
for x, w, t in ((55, 188, "5 Key Facets"), (397, 640, "HRM mechanism to enable sustainable working motivation"), (1087, 328, "Uplift Social Responsibility")):
    shape(MSO_SHAPE.RECTANGLE, x, 276, w, 46, "FFFFFF", "BFBFBF", 1)
    text(x, 276, w, 46, [T(t, True, "000000")], 14.5, PP_ALIGN.CENTER)
# five key facets
for (cy, lines) in ((364, ["Comfortable", "Living"]), (459, ["Medical", "Care"]), (546, ["Diet"]), (633, ["Social", "Engagement"]), (712, ["Entertainment"])):
    crop(55, cy - 23, 103, cy + 27, "icon")
    text(111, cy - 11 * len(lines) - 2, 150, 22 * len(lines) + 4, [[T(l)] for l in lines], 14.5, sp=22)
for y in (418, 500, 587, 674): line(57, y, 215 if y < 600 else 252, y, "BFBFBF", 0.75)
# wheel
CX, CY = 313.3, 496.0
for k, (a0, a1) in enumerate(((90, 18), (18, -54), (-54, -126), (-126, -198), (-198, -270))):
    arc = shape(MSO_SHAPE.BLOCK_ARC, CX - 115, CY - 115, 230, 230, LGREY)
    st, en = (-a0 + 1.6) % 360, (-a1 - 1.6) % 360
    arc.adjustments[0] = st * 0.6; arc.adjustments[1] = en * 0.6; arc.adjustments[2] = 54 / 230   # angles: python-pptx scales by 100000, the XML wants 60000ths of a degree
shape(MSO_SHAPE.OVAL, CX - 54, CY - 54, 108, 108, RED)
text(CX - 54, CY - 30, 108, 60, [[T("Profit", True, "FFFFFF")], [T("Increase", True, "FFFFFF")]], 15, PP_ALIGN.CENTER, sp=23)
import math
for th, lines in ((126, ["Reten-", "tion↑"]), (54, ["Positive", "Feedback↑"]), (-18, ["Service↑"]), (-90, ["Perceived", "Value↑"]), (198, ["Satisfac-", "tion↑"])):
    r = 88; x = CX + r * math.cos(math.radians(th)); y = CY - r * math.sin(math.radians(th))
    rot = (90 - th) % 360 if 0 <= th <= 180 else (270 - th) % 360
    h = 18 * len(lines) + 4
    text(x - 50, y - h / 2, 100, h, [[T(l, True, "1A1A1A")] for l in lines], 12.5, PP_ALIGN.CENTER, sp=17, rot=rot)
# venn
for cx, cy, col, al in ((716.4, 410.4, "979797", None), (660, 513.5, "BEBEBE", None), (783, 513.5, "942E39", 0.88)):
    shape(MSO_SHAPE.OVAL, cx - 74, cy - 74, 148, 148, col, alpha=al)
for cx, cy, t in ((716.4, 400, "Autonomy"), (650, 517, "Competence"), (796, 517, "Relatedness")):
    text(cx - 75, cy - 13, 150, 26, [T(t, True, "FFFFFF")], 13.5, PP_ALIGN.CENTER)
def bullets(xb, xt, y0, lines):
    text(xb, y0 - 11, 12, 22, [T("•")], 14.5)
    text(xt, y0 - 11, 190, 22 * len(lines) + 2, [[T(l)] for l in lines], 14.5, anchor=MSO_ANCHOR.TOP, sp=22)
bullets(459, 471, 400, ["Gather", "favorable", "comments", "from the", "senior to", "commend", "the staff"])
bullets(876, 886, 352, ["Delegate more", "authority and", "empower", "autonomy"])
bullets(876, 886, 469.6, ["Create a", "supportive &", "trusting", "climate, and", "strengthen", "team identify"])
# 'To increase' grid
band = shape(MSO_SHAPE.RECTANGLE, 438, 602, 578, 36, "F2F2F2")
text(438, 602, 578, 36, [T("To increase...", True, "000000")], 14.5, PP_ALIGN.CENTER)
from pptx.enum.dml import MSO_LINE_DASH_STYLE as D
for y0, words in ((646, ("Meaningfulness", "Responsibility", "Knowledge")), (697, ("Performance", "Satisfaction", "Motivation"))):
    shape(MSO_SHAPE.RECTANGLE, 435.5, y0, 580, 44, None, "5A4E52", 1, D.DASH)
    for (x0, x1), w in zip(((449, 602), (643, 806), (842, 1005)), words):
        shape(MSO_SHAPE.RECTANGLE, x0, y0 + 6, x1 - x0, 32, "F2EEEF")
        text(x0, y0 + 6, x1 - x0, 32, [T(w)], 13.5, PP_ALIGN.CENTER)
    for xc in (627.6, 826.7): text(xc - 10, y0 + 11, 20, 22, [T("⊕", False, "9D9D9D")], 13, PP_ALIGN.CENTER)
# social responsibility list
for n, cy, paras in ((1, 370, [[T("Offer services for seniors to")], [T("enhance their life quality", True, RED)], [T("and overall well-being")]]),
                     (2, 472, [[T("Encourage seniors to")], [T("engage in voluntary work", True, RED)], [T("and make contributions to")], [T("society")]]),
                     (3, 598, [[T("Create an "), T("industry", True, RED)], [T("benchmarking effect", True, RED), T(" to")], [T("attract more participants")]]),
                     (4, 696, [[T("Provide employment", True, RED), T(" for")], [T("caregivers")]])):
    c = shape(MSO_SHAPE.OVAL, 1097, cy - 13, 26, 26, RED); text(0, 0, 0, 0, [T(str(n), True, "FFFFFF")], 12, PP_ALIGN.CENTER, shape_=c)
    top = {1: 355, 2: 458, 3: 583, 4: 685}[n]
    text(1145, top, 275, 23 * len(paras), paras, 13.5, anchor=MSO_ANCHOR.TOP, sp=23)
# footer
line(33, 797, 1440, 797, "D9D9D9", 0.75)
text(44, 805, 600, 16, [T("Source: Ryan, R. M., & Deci, E. L. (2000), BSTORM Analysis", False, "505050")], 9)
crop(1143, 802, 1405, 824, "footer logos")
text(1414, 805, 26, 16, [T("12", False, "505050")], 9, PP_ALIGN.CENTER)
prs.save(sys.argv[2])
