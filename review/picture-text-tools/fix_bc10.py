"""fix_bc10.py in.pptx out.pptx native10.jpg crops/ : Baincraft slide 10 (digitized CRM loop) redrawn natively.
The rebuilt slide was a page snapshot under OCR text: the breadcrumb smeared, the journey table's bullets lost and
its cells at mixed sizes, 'WeRun & AliHealth' split, labels crossing their boxes. Now native: breadcrumb, title,
section heads, the customer-journey table (stage column with down arrows, two red header cells, bulleted cells,
A/B/C markers), the CRM loop (five grouped box sets, red/black items, the transacted-clients box), its curved arrows
and the app-icon row as crops of the original, source and logo."""
import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/bc/tools"); from bc_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[9]; clear(s); C = T.Canvas(prs, s); SC = 1910 / 1471
INK = "1A1A1A"; PINK = "F9E1E4"; LINE = "F2C4C9"; R = "D0312D"
def pic(b, nm):
    p = crop(native, b, "%s/%s.png" % (crops, nm.replace(" ", "_")), SC)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm + " (crop of the original)"
def bl(x, y, w, h, items, size=15, color=INK, nm="bullets", char="•", marl=24, ind=18, anchor="m"):
    tb = C.text(x, y, w, h, items, size, color, align="l", anchor=anchor, name=nm, spacing=0.98)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(marl)))); pPr.set("indent", str(-int(C.E(ind))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", char)
    return tb
C.text(46, 15, 1100, 26, [[("Market Overview >> ", {"color": "A6A6A6"}), ("Strategy Design - Omni-channel Customer experience", {"color": "D0312D"}), (" >> Implementation", {"color": "A6A6A6"})]],
       14, INK, align="l", name="breadcrumb")
C.text(46, 64, 1300, 48, "A digitized CRM model is built to fulfill customer loyalty loop", 26.5, INK, align="l", name="title")
C.rect(6, 137, 1431, 5, fill=RULE, name="title rule")
for x0, n, t in ((46, "1", "COVID-19 changes customer experience\nthrough every step of customer journey"), (673, "2", "SPM should leverage digitalized customer management to\nprovide better customer experience")):
    C.rect(x0, 160, 32, 30, fill="C1221A", name="section %s badge" % n); C.text(x0, 160, 32, 30, n, 16, "FFFFFF", bold=True, name="section %s number" % n)
    C.text(x0 + 44, 158, 720, 62, t, 16.5, INK, align="l", anchor="t", bold=True, name="section %s heading" % n, spacing=1.05)
# ---- journey table
for x0, x1, t in ((149, 370, "COVID-19’s influence"), (381, 640, "Directions for SPM")):
    C.rect(x0, 231, x1 - x0, 37, fill="E0241B", name="journey header " + t); C.text(x0, 231, x1 - x0, 37, t, 14, "FFFFFF", name="journey header text " + t)
rows = ((277, 335, "Aware", ["More exposure from online"], [["Influencer marketing"], None]),
        (343, 450, "Consider", ["More concerns on safety", "More needs to improve health"], [["Online products", "Product type adjustment"], None]),
        (457, 520, "Buy", ["Less income"], [["Discounts", "Display past comments"], None]),
        (528, 620, "Enjoy", ["Hygiene concerns", "Want to entertain", "Want to social"], [None, (("A", "Immersive safe feeling"), ("B", "Store layout redesign"))]),
        (628, 695, "Bond", ["Need fast progress", "Need visible effects"], [["Omni-channel coaching", "Community operation"], None]),
        (705, 778, "Advocate", ["More online communication"], [None, (("C", "Community operation"),)]))
for y0, y1, stage, inf, (dirs, letters) in rows:
    C.rect(44, y0, 94, y1 - y0, fill=PINK, name="stage " + stage); C.text(44, y0, 94, y1 - y0, stage, 14, INK, name="stage label " + stage)
    C.rect(149, y0, 221, y1 - y0, fill="FFFFFF", line=LINE, lw=1.0, name="influence cell " + stage)
    bl(153, y0 + 2, 215, y1 - y0 - 4, inf, 13.5, nm="influence " + stage)
    C.rect(381, y0, 259, y1 - y0, fill="FFFFFF", line=LINE, lw=1.0, name="direction cell " + stage)
    if dirs: bl(385, y0 + 2, 253, y1 - y0 - 4, dirs, 13.5, nm="direction " + stage)
    else:
        n = len(letters); h = (y1 - y0) / n
        for i, (L, t) in enumerate(letters):
            C.text(383, y0 + i * h, 20, h, L, 13.5, "D0312D", bold=False, name="direction marker " + L)
            C.text(409, y0 + i * h, 230, h, t, 13.5, INK, align="l", name="direction " + t)
for y in (337, 452, 524, 624, 699):
    C.rect(84, y - 6, 14, 12, line="D0312D", lw=0.75, shape=MSO_SHAPE.DOWN_ARROW, name="stage arrow")
C.text(46, 785, 600, 22, "Source: Expert call, Baincraft analysis", 12.5, "8C8C8C", align="l", name="source")
# ---- CRM loop
def group(x0, y0, x1, y1, label, lx1, items, nm):
    C.rect(x0, y0, x1 - x0, y1 - y0, fill="FFFFFF", line="7C7C7C", lw=1.25, name=nm + " group")
    C.text(x0 + 2, y0, lx1 - x0 - 2, y1 - y0, label, 13.5, INK, name=nm + " label", spacing=0.98)
    for (bx0, by0, bx1, by1, runs) in items:
        C.rect(bx0, by0, bx1 - bx0, by1 - by0, fill="FFFFFF", line="7C7C7C", lw=1.0, name=nm + " item box")
        C.text(bx0 + 3, by0, bx1 - bx0 - 6, by1 - by0, runs, 13.5, INK, name=nm + " item", spacing=0.98)
red = lambda t: [[(t, {"color": R})]]
group(673, 230, 1065, 411, "Draw\ncustomer\nprofiles", 769, ((771, 236, 1058, 271, "Customer inquiries"), (771, 281, 1058, 316, "Cyber surveys"),
      (771, 325, 1058, 360, "Preference from sales data"), (771, 370, 1058, 404, red("Pain points under pandemic"))), "profiles")
group(1110, 230, 1435, 411, "Exploit\noppor-\ntunities", 1197, ((1200, 236, 1424, 271, "Activity tracking"), (1200, 281, 1424, 316, "Feasibility studies")), "opportunities")
C.rect(1200, 325, 224, 79, fill="FFFFFF", line="7C7C7C", lw=1.0, name="membership box")
C.text(1204, 327, 218, 26, red("Membership system"), 13.5, INK, name="membership")
bl(1206, 350, 214, 52, ["Multi-level", "Co-brand privilege"], 13.5, nm="membership items", marl=12, ind=10)
C.rect(673, 460, 148, 93, fill="F9D0D3", line="D98A90", lw=1.0, name="transacted clients box"); C.text(673, 460, 148, 93, "Transacted\nclients", 14.5, INK, name="transacted clients")
group(861, 460, 1423, 553, "Sales\nmanage\nment", 948, ((953, 466, 1190, 503, red("O2O communication")), (953, 510, 1190, 547, "Efficient operation team")), "sales management")
C.rect(1200, 466, 218, 81, fill="FFFFFF", line="7C7C7C", lw=1.0, name="fitness box")
C.text(1204, 467, 212, 26, red("Fitness data record"), 13.5, INK, name="fitness")
bl(1206, 490, 210, 54, ["Also access from WeRun & AliHealth"], 13.5, nm="fitness items", marl=12, ind=10)
group(673, 597, 1065, 777, "Customer\nmanage-\nment", 769, ((773, 603, 1058, 638, red("Customized recommendation")), (773, 647, 1058, 682, red("Customer care"))), "customer management")
C.rect(773, 690, 285, 81, fill="FFFFFF", line="7C7C7C", lw=1.0, name="community box"); C.text(777, 692, 277, 28, red("Community operation"), 13.5, INK, name="community operation")
pic((779, 722, 1052, 768), "community app icons")
group(1110, 597, 1435, 777, "After-\nsale\nservice", 1197, ((1200, 603, 1424, 638, "AI response"), (1200, 647, 1424, 682, "Complaints handling"),
      (1200, 690, 1424, 725, red("Follow-up coaching")), (1200, 735, 1424, 770, red("Social communities"))), "after-sale")
C.text(760, 424, 100, 26, "Update", 14.5, INK, align="l", name="update label")
for b, nm in (((1062, 306, 1112, 330), "loop arrow 1"), ((733, 412, 756, 462), "loop arrow 2"), ((820, 495, 862, 517), "loop arrow 3"), ((1265, 413, 1290, 459), "loop arrow 4"),
              ((733, 553, 758, 598), "loop arrow 5"), ((1265, 553, 1290, 598), "loop arrow 6"), ((1064, 677, 1114, 701), "loop arrow 7")):
    pic(b, nm)
lb = logo_box(native, SC, (1240, 778, 1412, 812)); p = crop(native, lb, crops + "/logo.png", SC)
pic_ = s.shapes.add_picture(p, C.E(lb[0]), C.E(lb[1]), C.E(lb[2] - lb[0]), C.E(lb[3] - lb[1])); pic_.name = "Baincraft logo (crop of the original)"
C.text(lb[2] + 4, lb[1] - 2, 1440 - lb[2], lb[3] - lb[1] + 4, "10", 16, "8C8C8C", align="r", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + "Native redraw (fix_bc10.py)."
prs.save(out)
