"""fix_dc23.py in.pptx photo.png out.pptx : DoubleClick reference slide 23 (Customer Persona E - Socializer).
The rebuild kept the whole content as one picture (the persona paragraphs, the demand lists and the frames only in
its pixels) with OCR text laid over it at mixed sizes ('Socializer' at 9 pt, the title overrunning it, items in
bold where the original is regular, a traced '3'). Now native: title, red band, the photo (cropped from the
original page at its own resolution) in its frame, the dashed persona box with 'Socializer' and both paragraphs,
the Persona Characteristics rows (red rules, bullets, dashed separators), Demand Positioning with its two ranked
lists and dashed divider, and the source. Arial as in the original (title 25 pt, heads 15 pt bold, body 13.5 pt,
rank numerals 30 pt). Measured from the original page image (1834 px wide, x 0.8021). Logo and page mark kept."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt
from lxml import etree
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas, A
prs = Presentation(sys.argv[1]); PHOTO = sys.argv[2]; s = prs.slides[22]; W = prs.slide_width / 1471
for sh in list(s.shapes):
    x, y = sh.left / W, sh.top / W
    keep = sh.name in ("Rectangle 1", "Freeform 2", "Freeform 3", "Freeform 5", "Freeform 6") or (sh.name.startswith("Freeform") and x > 1330 and y < 80) \
        or (sh.has_text_frame and sh.text_frame.text.strip() == "DOUBLE-CLICK")
    if not keep: sh._element.getparent().remove(sh._element)
c = Canvas(prs, s)
RED, TXT, DG = "D7191F", "262626", "BFBFBF"
def dashed_line(x1, y1, x2, y2, col=DG, lw=1.0, name="dashed rule"):
    ln = c.line(x1, y1, x2, y2, col, lw, name=name); etree.SubElement(ln._element.spPr.find(A + "ln"), A + "prstDash").set("val", "dash"); return ln
def bullets(x, y, w, h, items, size=13.5, name=None, marl=32):
    tb = c.text(x, y, w, h, items, size, TXT, align="l", anchor="t", name=name)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(c.E(marl))); pPr.set("indent", str(-c.E(marl)))
        etree.SubElement(etree.SubElement(pPr, A + "buClr"), A + "srgbClr", val=TXT)
        etree.SubElement(pPr, A + "buFont").set("typeface", "Arial"); etree.SubElement(pPr, A + "buChar").set("char", "\u2022")
    return tb
c.text(26, 40, 1200, 52, "Appendix 2-5: Customer Persona E - Socializer", 25, "000000", align="l", name="title")
c.poly([(0, 116.3), (1428, 116.3), (1422, 129.9), (0, 129.9)], RED, "title band")
c.rect(67, 148, 238, 240, fill="ABABAB", name="photo frame")
p = s.shapes.add_picture(PHOTO, c.E(74), c.E(156), c.E(224), c.E(225)); p.name = "photo: persona"
c.rect(327.5, 154, 967.5, 230, line=DG, lw=1.0, dash="dash", name="persona box")
c.text(333, 157, 300, 24, "Socializer", 15, RED, align="l", bold=True, name="persona name")
LINES = ["Alexa is a 25-year-old interior designer based in Shanghai. Following a life philosophy of pursuing",
         "happiness, she wants her workout to be fun and exciting. As a young girl enjoys music and dancing, Alexa",
         "loves Zumba and Jazz. However, she decided to leave the traditional gym near her home since the quality",
         "of dancing classes was not good and the fellow dancers are not cool enough.",
         "Inspired by Red (Xiaohongshu), Alexa started to explore specialty fitness gyms and she was obsessed",
         "with it from her first class. She enjoys dancing with a group of energetic young people and interacting with",
         "them after class. She has already become friends with several classmates."]
tb = c.text(333, 192, 962, 190, LINES, 13.3, TXT, align="l", anchor="t", name="persona story (original line breaks)", spacing=0.98)
tb.text_frame.paragraphs[4].space_before = Pt(14)
for (x0, w, lab) in ((67, 312, "Persona Characteristics"), (712, 263, "Demand Positioning")):
    c.rect(x0, 408.3, w, 38.5, fill="E6E6E6", name="head box"); c.text(x0, 408.3, w, 38.5, lab, 15, "000000", bold=True, name="head: " + lab)
for (y0, y1, lab, items) in ((468.4, 527.8, "Context", ["Age: 20-35 years old", "Income: medium", "Population base: medium"]),
                             (564.7, 613.6, "Core\nDemand", ["Making new friends", "Following a fashionable lifestyle"]),
                             (651.3, 747.5, "Workout\nBehaviors", ["Willingness to pay: medium", "Workout frequency: medium", "Workout intensity: low to medium", "Atmosphere dependence: high"])):
    c.rect(189, y0, 3, y1 - y0, fill="A8253A", name="row rule")
    c.text(64, y0, 120, y1 - y0, lab, 13.5, TXT, name="row: " + lab.replace("\n", " "), spacing=0.98)
    bullets(211, y0 - 3, 420, y1 - y0 + 10, items, name="bullets: " + lab.replace("\n", " "))
for y in (547.5, 633): dashed_line(200, y, 615, y)
dashed_line(994.5, 455, 994.5, 768, name="dashed divider")
c.text(728, 456, 260, 24, "By workout choice:", 13.5, TXT, align="l", name="list head: workout choice")
c.text(1020, 456, 300, 24, "By group class category:", 13.5, TXT, align="l", name="list head: class category")
NUMC = ("000000", "808080", "ADADAD")
for (nx, tx, items, ys) in ((740, 768, ["Specialty fitness", "Multi-purpose gym", "Online fitness Apps"], (515, 620, 724)),
                            (1032, 1078, ["Zumba", "Body Jam", "Jazz"], (522, 624, 728))):
    for i, (it, y) in enumerate(zip(items, ys)):
        c.ctext(nx, y, str(i + 1), 30, NUMC[i], w=40, h=50, name="rank %d" % (i + 1))
        c.text(tx, y - 13, 230, 26, it, 13.5, TXT, align="l", name="item: " + it)
c.text(28, 802, 600, 20, "Source: Expert interview; Double-click analysis", 9.5, TXT, align="l", name="source")
prs.save(sys.argv[3])
