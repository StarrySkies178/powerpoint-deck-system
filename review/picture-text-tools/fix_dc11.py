"""fix_dc11.py in.pptx icondir out.pptx : DoubleClick reference slide 11 (content development R&D pipeline),
redrawn natively. The rebuild laid OCR text over a page snapshot: the title's second line ran through the red band,
the 'Engaging multiple stakeholders' bar text sat half off its bar, step labels and bullets mixed 10-16 pt and
lost or gained bold, 'Swan Arm Shaper' and 'Pilates' shrank, the '×20 class' circle was covered, the Delivery line
ran off the slide. Now: B2 marker and title, red band, the R&D timeline (dots, step labels, pass / fail branch),
the three boxes (with the coach / fan / expert icons cropped from the original page), the red statement bar,
the four course columns (target, courses with their red bold names, ×25 / ×20 / ×15 class circles), the row labels,
the side bars and arrow (gradients as in the original) and the Delivery line. Measured from the original page
image (1835 px wide, x 0.8016). Arial as in the original. Logo and page mark are crops of the original page."""
import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas, A
prs = Presentation(sys.argv[1]); IC = sys.argv[2]; s = prs.slides[10]; W = prs.slide_width / 1471
for sh in list(s.shapes):
    keep = sh.has_text_frame and sh.text_frame.text.strip() in ("DOUBLE-CLICK",)
    if not keep and not (sh.width / W > 1300 and sh.height / W > 700): sh._element.getparent().remove(sh._element)
for sh in s.shapes:   # page plate: keep only its outer outline
    if sh.width / W > 1300 and sh.height / W > 700 and sh._element.find(".//" + A + "path") is not None:
        path = sh._element.find(".//" + A + "path"); seen = 0
        for el in list(path):
            if el.tag == A + "moveTo": seen += 1
            if seen > 1: path.remove(el)
c = Canvas(prs, s)
RED, TXT, GR = "D7191F", "1A1A1A", "7F7F7F"
RB = {"b": True, "color": RED}
def shadow(sh, alpha="30000"):
    ef = etree.SubElement(sh._element.spPr, A + "effectLst")
    o = etree.SubElement(ef, A + "outerShdw", blurRad="25400", dist="25400", dir="2700000", algn="tl", rotWithShape="0")
    etree.SubElement(etree.SubElement(o, A + "srgbClr", val="000000"), A + "alpha", val=alpha)
def grad(sh, c1, c2):
    sp = sh._element.spPr
    for e in list(sp):
        if e.tag in (A + "solidFill", A + "noFill", A + "gradFill"): sp.remove(e)
    g = etree.Element(A + "gradFill", rotWithShape="1"); gl = etree.SubElement(g, A + "gsLst")
    for pos, col in (("0", c1), ("100000", c2)): etree.SubElement(etree.SubElement(gl, A + "gs", pos=pos), A + "srgbClr", val=col)
    etree.SubElement(g, A + "lin", ang="5400000", scaled="0")
    geom = sp.find(A + "prstGeom"); geom.addnext(g)
def bullets(x, y, w, h, paras, size=13.5, name=None, marl=17, gap=0, anchor="t", spacing=1.0, bu=True):
    tb = c.text(x, y, w, h, [[(t, {k: v for k, v in o.items() if k != "i"}) for t, o in p] if isinstance(p, list) else p for p in paras], size, TXT, align="l", anchor=anchor, name=name, spacing=spacing)
    for i, (src, p) in enumerate(zip(paras, tb.text_frame.paragraphs)):
        if i and gap: p.space_before = Pt(gap)
        if isinstance(src, list):
            for (t, o), r in zip(src, p.runs):
                if o.get("i"): r.font.italic = True
        if bu:
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(c.E(marl))); pPr.set("indent", str(-c.E(marl)))
            etree.SubElement(etree.SubElement(pPr, A + "buClr"), A + "srgbClr", val=TXT)
            etree.SubElement(pPr, A + "buFont").set("typeface", "Arial"); etree.SubElement(pPr, A + "buChar").set("char", "\u2022")
    for p in tb.text_frame.paragraphs:          # '\n' inside a run = line break, as in the original
        for r in list(p.runs):
            if "\n" in r.text:
                parts = r.text.split("\n"); r.text = parts[0]; prev = r._r
                for part in parts[1:]:
                    br = etree.Element(A + "br"); rpr = r._r.find(A + "rPr")
                    if rpr is not None: br.append(copy.deepcopy(rpr))
                    prev.addnext(br); nr = copy.deepcopy(r._r); nr.find(A + "t").text = part; br.addnext(nr); prev = nr
    return tb
def dline(x1, y1, x2, y2, col="BFBFBF", lw=0.75, arrow=False, name="dashed rule"):
    ln = c.line(x1, y1, x2, y2, col, lw, name=name); l = ln._element.spPr.find(A + "ln"); etree.SubElement(l, A + "prstDash").set("val", "dash")
    if arrow: etree.SubElement(l, A + "tailEnd", type="triangle", w="sm", len="sm")
def pic(name, b):
    p = s.shapes.add_picture(os.path.join(IC, "dc11_" + name + ".png"), c.E(b[0]), c.E(b[1]), c.E(b[2] - b[0]), c.E(b[3] - b[1])); p.name = name + " (crop of the original page)"
# title
c.rect(24, 10, 48, 42, fill="C2241B", name="B2 marker", shape=9); c.ctext(48, 31, "B2", 15, "FFFFFF", w=48, h=42, bold=True, name="B2")
c.text(30, 6, 1240, 96, [[("\u2007" * 0 + "", {})]], 26, "000000", name="spacer") if False else None
t = c.text(82, 8, 1200, 46, "Content development: SM should create a customer-oriented R&D", 25, "000000", align="l", name="title line 1")
t = c.text(30, 52, 1250, 46, "pipeline, aiming at developing diversified and innovative contents", 25, "000000", align="l", name="title line 2")
c.poly([(0, 103), (1430, 103), (1424, 117.5), (0, 117.5)], RED, "title band")
pic("logo", (1340, 6, 1404, 70)); pic("pagemark", (1428, 790, 1453, 815))
# side bars and labels
b1 = c.rect(52, 130, 20, 270, fill="FFF0E7", name="R&D bar"); grad(b1, "FFF0E7", "FFD0CC")
b2 = c.rect(50, 510, 22, 185, fill="F6A5AC", name="course collection bar"); grad(b2, "F7B5B5", "E2423F")
a = c.rect(42, 728, 38, 42, fill="E3282A", name="promote arrow", shape=MSO_SHAPE.DOWN_ARROW)
for (cx, cy, lab) in ((60, 174, "R&D"), (65, 477, "Course\nCollection"), (60, 712, "Promote")):
    t = c.ctext(cx, cy, lab, 14, "000000", w=130, bold=True, name="stage " + lab.replace("\n", " "), spacing=1.25 if "\n" in lab else 1.0)
    for p in t.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
# timeline
ln = c.line(108, 224, 1405, 224, GR, 2.0, name="timeline"); etree.SubElement(ln._element.spPr.find(A + "ln"), A + "tailEnd", type="triangle", w="sm", len="sm")
for (x, col) in ((164, RED), (337, "777779"), (521, RED), (705, "777779"), (890, "777779"), (1075, RED), (1248, "777779")):
    c.rect(x - 12, 212, 24, 24, fill=col, name="step dot", shape=9)
for (cx, lab, red) in ((193, "Customer\ndemands mapping", 1), (360, "Idea pitching\n&screening", 0), (541, "Committee\nreview", 1), (726, "SUPER project\nteam up", 0),
                       (913, "Standardized\ncourse materials", 0), (1083, "New product\ntesting", 1), (1250, "New content\nonboard", 0)):
    if cx == 1250: c.ctext(cx, 193, lab, 13.5, TXT, w=140, h=48, name="step New content onboard", spacing=0.98); continue
    c.ctext(cx, 172, lab, 13.5, RED if red else TXT, w=200, h=48, bold=bool(red), name="step " + lab.replace("\n", " "), spacing=0.98)
dline(1080, 220, 1170, 158, GR, 1.0); dline(1170, 158, 1405, 158, GR, 1.0, arrow=True); dline(1316, 222, 1316, 170, GR, 1.0, arrow=True)
for (cx, cy, lab, w) in ((1185, 142, "Fail", 50), (1173, 208, "Pass", 50), (1376, 192, "Poor\nevaluation", 110)):
    t = c.ctext(cx, cy, lab, 13.5, "8C8C8C", w=w + 20, h=46 if "\n" in lab else 24, name="branch " + lab.replace("\n", " "), spacing=0.98)
    for p in t.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
c.ctext(1345, 143, "Eliminate course", 13.5, "8C8C8C", w=170, name="branch eliminate")
# three boxes
for (x0, x1) in ((110, 405), (451, 1005), (1052, 1410)):
    b = c.rect(x0, 256, x1 - x0, 129, fill="FFFFFF", line="262626", lw=1.25, name="step box"); shadow(b)
bullets(118, 262, 285, 120, [[("Track", RB), (" real ", {}), ("data and trends", RB), (" with CRM", {})], [("Predict the next popular class with user preference", {})]], name="box: track", gap=4, anchor="m")
bullets(1058, 262, 350, 120, [[("Internal rehearsal class", {})], [("Feedback review and revise", {})], [("Open class with ", {}), ("3-month probation", RB)]], name="box: testing", gap=4, anchor="m")
for (cx, lab) in ((508, "Committee\nMembers"), (628, "3 coaching\nleaders"), (771, "3 fan\ncustomers"), (911, "1 sport\nscience expert")):
    t = c.ctext(cx, 322 if cx == 508 else 342, lab, 13.5, TXT, w=150, h=48, name="committee " + lab.replace("\n", " "), spacing=0.98)
    for p in t.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
for cx in (707, 852): c.ctext(cx, 320, "+", 22, TXT, w=30, h=34, bold=True, name="plus")
pic("coaches", (576, 276, 686, 308)); pic("fans", (722, 272, 831, 309)); pic("expert", (888, 272, 929, 318))
# statement bar
b = c.rect(107, 404, 1303, 36, fill=RED, name="statement bar"); shadow(b)
c.text(107, 404, 1303, 36, "Engaging multiple stakeholders in R&D to design professional, localized and trendy group classes for diversified customers", 13, "FFFFFF", bold=True, name="statement")
# columns
COLS = ((240, 530, "SUPER Online", RED), (556, 831, "SUPER Burning", "000000"), (856, 1117, "SUPER In-shape", "000000"), (1143, 1403, "SUPER Blooming", "000000"))
for (x0, x1, lab, col) in COLS:
    b = c.rect(x0, 453, x1 - x0, 42, fill="FFFFFF", line="A6A6A6", lw=1.0, name="course head", shape=MSO_SHAPE.ROUNDED_RECTANGLE); b.adjustments[0] = 0.12; shadow(b)
    c.text(x0, 453, x1 - x0, 42, lab, 14, col, bold=True, name="course " + lab)
for (y0, y1, fill, lab) in ((510, 570, "F2F2F2", "Target"), (578, 698, "E3E3E3", "Courses"), (711, 770, "C8C8C8", "Delivery")):
    b = c.rect(117, y0, 103, y1 - y0, fill=fill, name="row box " + lab); shadow(b)
    t = c.text(117, y0, 103, y1 - y0, lab, 13.5, "000000", bold=True, name="row " + lab)
    if lab != "Target": t.text_frame.paragraphs[0].runs[0].font.italic = True
for y in (569, 698): dline(230, y, 1405, y)
for (x0, w, txt) in ((245, 300, "Course without physical\nlimitations during COVID-19"), (560, 290, "Fat burning and stress\nrelief"),
                     (873, 270, "Body sculpting and\nfitness look"), (1150, 255, "Restorative and\ncalming")):
    bullets(x0, 511, w, 60, [[(txt, {})]], name="target", anchor="t")
I_ = {"i": True}
bullets(245, 583, 300, 112, [[("Omni-channel\n", {}), ("livestreaming course", RB)], [("Co-branding", RB), (" with Switch:\n", {}), ("\u201cSM in my living room\u201d", I_)]], name="courses online", gap=6)
bullets(560, 577, 295, 118, [[("Fighting Combo", {})], [("TikTok Buzz Dance", RB)], [("Corporate bonding event:\n", RB), ("\u201cSM in our Conference Room\u201d", I_)]], name="courses burning", gap=3)
bullets(873, 585, 280, 100, [[("Butt Shaper", {})], [("Firm-abs Training", RB)], [("Swan Arm Shaper", RB)]], name="courses in-shape", gap=3)
bullets(1150, 585, 260, 100, [[("Pilates", {})], [("Office Lady Stretch", RB)], [("Mom Recovery Training", RB)]], name="courses blooming", gap=3)
for (cx, n) in ((799, "25"), (1092, "20"), (1385, "15")):
    b = c.rect(cx - 36, 568, 72, 72, fill="E02020", name="class circle", shape=9); shadow(b)
    c.ctext(cx, 604, "\u00d7%s\nclass" % n, 15, "FFFFFF", w=72, h=60, name="class count", spacing=0.92)
bullets(245, 725, 1180, 30, [[("Swipe to match:", RB), (" Supermonkey CRM can curate training plans base on evolving user data and suggest new courses for trial", {})]], size=13.5, name="delivery", marl=30)
c.text(31, 791, 600, 20, "Source: Supermonkey official newletters; Double-click analysis", 9.5, TXT, align="l", name="source")
c.text(1395, 791, 30, 20, "9", 9.5, TXT, align="r", name="page number")
prs.save(sys.argv[3])
