"""fix_sl9.py in.pptx out.pptx n9.jpg crops/ : Starlight slide 9 (four-level supply chain and control tower) redrawn
natively. The rebuilt slide had OCR text over picture pieces: the 'Replenishment' and 'Inventory' arrow texts smeared
or half erased, 'Manageme' cut, 'Import license  certs' split, the level headers' lines on top of each other, the page
number lost. Now native: title, section heads, both pull-flow arrows (gradient block arrows), the data-sync frame and
tabs, the four level headers and the 3-year-vision row, the five capability panels with icon crops, the control tower
(crop) with its data bar and arrows, notes, source, logo. The map illustrations are a crop of the original with their
labels removed and set as native text."""
import sys, numpy as np, cv2
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[8]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, DR, RED, RT = "1A1A1A", "A12025", "C00000", "AA1F2E"
def ncrop(b): return NAT.crop(tuple(int(round(v * SC)) for v in b))
def pic(img, b, nm):
    p = "%s/%s.png" % (crops, nm.split(" (")[0].replace(" ", "_")); img.save(p)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm; return sh
def tight(b, thr=600):
    a = np.array(ncrop(b)).astype(int); m = a.sum(2) < thr; ys, xs = np.where(m)
    return (b[0] + (xs.min() - 1) / SC, b[1] + (ys.min() - 1) / SC, b[0] + (xs.max() + 2) / SC, b[1] + (ys.max() + 2) / SC)
def grad(sh, stops, ang=0):
    spPr = sh._element.spPr; [spPr.remove(e) for e in spPr.findall(T.A + "noFill") + spPr.findall(T.A + "solidFill")]
    gf = etree.Element(T.A + "gradFill"); gl = etree.SubElement(gf, T.A + "gsLst")
    for pos, col in stops: gs = etree.SubElement(gl, T.A + "gs"); gs.set("pos", str(pos)); etree.SubElement(gs, T.A + "srgbClr").set("val", col)
    etree.SubElement(gf, T.A + "lin").set("ang", str(ang * 60000)); spPr.find(T.A + "prstGeom").addnext(gf); return sh
def arrowhead(ln, end="tailEnd"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + end, type="triangle", w="med", len="med"); return ln
C.text(42, 10, 1410, 88, ["Supply chain redesign: four-level supply chain empowers agile fulfillment using an", "automated pull system where data of all levels is synchronized at a control tower"],
       23, "000000", align="l", bold=True, name="title", spacing=0.95)
C.rect(0, 100, 1438, 4, fill=RED, name="title rule")
for x0, x1, n, t in ((37, 900, "1", "Four-level, digitalized supply chain enables fast expansion"), (920, 1440, "2", "Control tower enhances decision-making")):
    C.rect(x0, 126, 30, 32, fill="C8102E", name="section %s badge" % n); C.text(x0, 126, 30, 32, n, 17, "FFFFFF", bold=True, name="section %s number" % n)
    C.text(x0 + 40, 124, x1 - x0 - 40, 34, t, 16, INK, align="l", bold=True, name="section %s heading" % n)
    C.line(x0, 158, x1, 158, "7F7F7F", 1.5, name="section %s rule" % n)
# ---- pull arrows
a1 = C.rect(20, 172, 877, 52, shape=MSO_SHAPE.LEFT_ARROW, name="replenishment flow arrow"); a1.adjustments[0] = 0.62; a1.adjustments[1] = 0.55
grad(a1, ((0, "A12025"), (35000, "E16064"), (100000, "FDE5E4")), 0)
C.text(150, 184, 700, 30, [[("Pull System", {}), ("*", {}), (" Replenishment Information Flow", {})]], 15, "FFFFFF", bold=True, name="replenishment flow text")
a2 = C.rect(18, 498, 879, 54, shape=MSO_SHAPE.RIGHT_ARROW, name="inventory flow arrow"); a2.adjustments[0] = 0.62; a2.adjustments[1] = 0.55
grad(a2, ((0, "FDE5E4"), (60000, "EC7F84"), (100000, "B0252B")), 0)
C.text(120, 511, 700, 30, "Pull System Inventory Flow", 15, "FFFFFF", bold=True, name="inventory flow text")
# ---- data-sync frame and the maps
C.rect(25, 245, 872, 222, line="BFBFBF", lw=1.5, name="data sync frame")
arrowhead(C.line(25, 270, 25, 467, "BFBFBF", 1.25, name="frame arrow down")); arrowhead(C.line(897, 467, 897, 255, "BFBFBF", 1.25, name="frame arrow up"))
MB = (30, 268, 893, 460)
im = np.array(ncrop(MB)); mask = np.zeros(im.shape[:2], np.uint8)
def E2(b): return [int(round((b[i] - MB[i % 2]) * SC)) for i in range(4)]
for b in ((253, 345, 305, 432), (423, 390, 495, 432), (592, 347, 690, 370), (720, 428, 830, 450)):
    x0, y0, x1, y1 = E2(b); reg = im[y0:y1, x0:x1].astype(int); d = (reg.sum(2) < 520).astype(np.uint8) * 255
    mask[y0:y1, x0:x1] |= d
mask = cv2.dilate(mask, np.ones((3, 3), np.uint8), 2)
pic(Image.fromarray(cv2.inpaint(im, mask, 5, cv2.INPAINT_TELEA)), MB, "supply network maps (crop of the original, labels removed)")
C.text(256, 346, 60, 84, "North\nSouth\nWest\nEast", 12.5, INK, align="l", anchor="t", name="region legend", spacing=1.03)
C.text(426, 390, 70, 42, "Xiamen\nPDC", 12, INK, align="l", bold=True, name="Xiamen PDC", spacing=0.95)
C.text(594, 346, 96, 24, "Putian CW", 12, INK, align="l", bold=True, name="Putian CW", wrap=False)
C.ctext(774, 439, "Local Store", 13, INK, w=120, h=22, bold=True, name="local store")
for x0, x1, y0 in ((498, 807, 232), (166, 474, 462)):
    C.rect(x0, y0, x1 - x0, 34, fill="C3BEC2", name="data sync tab"); C.text(x0, y0, x1 - x0, 34, "DATA SYNCHRONIZATION", 14, "FFFFFF", name="data sync tab text")
# ---- level row
heads = ((54, 262, "National Level\nDistribution\nCenter (NDC)"), (262, 468, "Provincial\nDistribution\nCenter (PDC)"), (468, 676, "City Warehouse\n(CW)"), (676, 893, "Local Store /\nFront Distribution\nCenter (FDC)"))
for i, (x0, x1, t) in enumerate(heads):
    sh = C.rect(x0, 562, x1 - x0 + 14, 88, fill="E0E0E0", shape=MSO_SHAPE.PENTAGON, name="level header " + t.split("\n")[0]); sh.adjustments[0] = 0.18
    C.text(x0 + 6, 562, x1 - x0 - 8, 88, t, 14, INK, bold=True, name="level header text " + t.split("\n")[0], spacing=0.98)
for i, (x0, x1, _) in enumerate(heads[:-1]):
    C.poly([(x1 - 2, 562), (x1 + 4, 562), (x1 + 18, 606), (x1 + 4, 650), (x1 - 2, 650), (x1 + 12, 606)], "FFFFFF", name="level header gap")
C.rect(50, 650, 843, 105, fill="B03643", name="vision row")
C.rect(22, 650, 28, 105, fill="DEDEDE", name="vision label bar")
tb = C.text(36 - 52, 702 - 12, 104, 24, "3-Year Vision", 11, INK, bold=True, name="vision label", wrap=False); tb.rotation = 270
for (x0, x1, t) in ((54, 254, "Beijing, Shanghai,\nGuangzhou,\nChengdu"), (262, 460, "34 provincial\ncapitals"), (468, 670, [[("119 T1,2,3 + 90", {})], [("T4 Cities (4", {}), ("th", {}), (" yr);", {})], [("close to highway", {})]]),
                    (676, 893, "Local community;\nEach serves 100K\npeople with 2hr radius")):
    tb = C.text(x0 + 2, 652, x1 - x0 - 4, 101, t, 14, "FFFFFF", name="vision cell", spacing=1.0)
    pass
# ---- capability panels
panels = ((184, 287, "Management", (962, 222, 1026, 278), ["Multi-supplier managing", "Supply chain planning", [("3", {}), ("rd", {}), (" party carrier managing", {})]]),
          (302, 406, "Warehouse", (965, 340, 1020, 397), ["Fruit assortment", "Inventory optimization", "Reverse logistics"]),
          (421, 525, "Transportation", (962, 466, 1030, 506), ["Multi-model transport", "Smart route planning", "Real time tracking"]),
          (541, 644, "Local store", (966, 583, 1020, 633), ["Auto order placement", "Local mutual support", "KPI reporting"]),
          (659, 763, "Import", (966, 700, 1022, 752), ["Custom clearance", "Import license & certs", "In-bound transfer"]))
for y0, y1, lab, ib, items in panels:
    C.rect(936, y0, 404, y1 - y0, fill="FFFFFF", line="A6A6A6", lw=1.0, name=lab + " panel")
    w = {"Management": 126, "Warehouse": 112, "Transportation": 136, "Local store": 112, "Import": 82}[lab]
    C.rect(937, y0 + 1, w, 22, fill="F2B7BE", name=lab + " tag"); C.text(940, y0 + 1, w - 2, 22, lab, 11.5, INK, align="l", bold=True, name=lab + " tag text", wrap=False)
    b = tight(ib); pic(ncrop(b), b, lab + " icon (crop of the original)")
    tb = C.text(1048, y0 + 18, 290, y1 - y0 - 22, items, 14, RT, align="l", anchor="m", name=lab + " capabilities", spacing=1.02)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(34)))); pPr.set("indent", str(-int(C.E(34))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
        pass
b = tight((1375, 190, 1450, 285)); pic(ncrop(b), b, "control tower icon (crop of the original)")
C.ctext(1412, 305, "Control\nTower", 13.5, INK, w=90, h=40, bold=True, name="control tower label", spacing=0.95)
for ln_ in (C.line(1349, 237, 1384, 237, RT, 1.25, name="tower link"),):
    arrowhead(ln_); arrowhead(ln_, "headEnd")
C.rect(1399, 377, 36, 337, fill="AA1F2E", name="data bar")
tb = C.text(1417 - 168, 545 - 16, 336, 32, "Data for real-time & future decisions", 13.5, "FFFFFF", name="data bar text", wrap=False); tb.rotation = 90
arrowhead(C.line(1417, 377, 1417, 335, RT, 1.25, name="data bar to tower"))
for y in (365, 482, 593, 713): arrowhead(C.line(1399, y, 1349, y, RT, 1.25, name="data bar to panel"))
C.text(48, 766, 860, 20, "Notes: *Pull system refers to a Just-in-Time strategy of not producing goods until an order is received from downstream", 10, "404040", align="l", name="notes")
C.line(0, 791, 1471, 791, "E3E3E3", 1.0, name="footer rule")
C.text(46, 796, 500, 20, "Source: Starlight Consulting Analysis", 11, "595959", align="l", name="source")
b = tight((1284, 794, 1385, 818), 690); pic(ncrop(b), b, "Starlight logo (crop of the original)")
C.text(1410, 795, 24, 20, "6", 12, "8C8C8C", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_sl9.py). 'Multi-model transport' is the original's wording."
for sh in s.shapes:   # superscripts: '*', '4th', '3rd' as in the original
    if sh.has_text_frame and sh.name in ("replenishment flow text", "vision cell", "Management capabilities"):
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.text in ("*", "th", "rd"): r.font._rPr.set("baseline", "30000")
prs.save(out)
