"""fix_gk6.py in.pptx out.pptx n6_native.png crops/ : BeAnInnovator slide 6 (Genki Forest competition) redrawn natively.
The original slide is one picture (2246 x 1270); the rebuilt slide kept most of it as a picture under OCR text
('Channel Performance?', broken headings, a mouse pointer). Now native: breadcrumb, title, section headers, the share
mekko as rectangles (segment edges measured from the original) with the brand logos as crops of the original picture,
the channel heat map as 18 cells (colours from the original), legend gradient, tier arrow, labels, takeaways, note,
source and logo crop. The mouse pointer over the heat map is not copied."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Calibri"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[5]
for sh in list(s.shapes):
    if not (sh.name == "Rectangle 1"): sh._element.getparent().remove(sh._element)
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
RED, DR, INK, GR = "C00000", "A0141E", "000000", "7F7F7F"
def pic(box, nm):
    p = "%s/%s.png" % (crops, nm.replace(" ", "_")); NAT.crop(tuple(int(round(v * SC)) for v in box)).save(p)
    sh = s.shapes.add_picture(p, C.E(box[0]), C.E(box[1]), C.E(box[2] - box[0]), C.E(box[3] - box[1])); sh.name = nm + " (crop of the original)"; return sh
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
def bullets(x, y, w, h, paras, size, nm):
    tb = C.text(x, y, w, h, paras, size, INK, align="l", anchor="t", name=nm, spacing=1.0)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(34)))); pPr.set("indent", str(-int(C.E(34))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
    return tb
B = {"b": True}
crumb = [("Market Analysis", DR, True), (" – ", GR, False), ("Market Overview", GR, False), (" – ", GR, False), ("Competitive Landscape", DR, True), (" – ", GR, False),
         ("Consumer Analysis", GR, False), (" >> ", GR, False), ("Strategy Design", GR, False), (" >> ", GR, False), ("Implementation", GR, False)]
C.text(42, 7, 1000, 22, [[(t, {"color": c, "b": b}) for t, c, b in crumb]], 12, align="l", name="breadcrumb")
C.text(42, 30, 1420, 90, ["As one of the leaders in less-sugar carbonates market, Genki Forest is faced with a", "fiercer competition in product categories and weakness in channel distribution"],
       26, INK, align="l", bold=True, name="title", spacing=0.95)
for x0, x1, n, t in ((42, 680, "1", "Categories expand rapidly in less-sugar carbonates market"), (726, 1436, "2", "Genki Forest is relatively weak in lower-tier cities & 2B channels")):
    C.rect(x0, 135, 32, 32, fill=RED, name="section %s badge" % n); C.text(x0, 135, 32, 32, n, 16, "FFFFFF", bold=True, name="section %s number" % n)
    C.text(x0 + 38, 133, x1 - x0 - 36, 36, t, 16, INK, align="l", bold=True, name="section %s heading" % n)
    C.line(x0, 168, x1, 168, "7F7F7F", 0.75, name="section %s rule" % n)
ln = C.line(703, 172, 703, 770, "7F7F7F", 1.0, name="section divider"); etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", "dash")
italic(C.text(100, 180, 520, 28, "Less-sugar Carbonates Brands’ Share in Category", 14.5, INK, name="mekko title"))
italic(C.text(780, 180, 620, 28, "Genki Forest’s Channel Performance² Compared with Coca Cola", 14.5, INK, name="heat map title"))
# ---- mekko
LG, MG, GN, RD = "C8C6C8", "A1A0A0", "294F48", "C92F1D"
cols = ((67, 315, (246, 262, 293, 328, 441, 571), ("FFFFFF", LG, MG, GN, RD)), (316, 455, (246, 256, 277, 344, 457, 571), ("FFFFFF", LG, MG, GN, RD)),
        (457, 563, (246, 262, 287, 354, 450, 571), ("FFFFFF", LG, MG, GN, RD)), (565, 615, (246, 259, 327, 571), ("FFFFFF", GN, RD)), (617, 670, (246, 257, 305, 571), ("FFFFFF", GN, RD)))
for i, (x0, x1, ys, cs) in enumerate(cols):
    for j, c in enumerate(cs):
        C.rect(x0, ys[j], x1 - x0, ys[j + 1] - ys[j], fill=c, line="D9D9D9" if c == "FFFFFF" else "FFFFFF", lw=0.75, name="mekko column %d segment %d" % (i + 1, j + 1))
for nm, box in (("Schweppes logo", (167, 252, 217, 292)), ("Huiyuan logo small", (163, 295, 220, 326)), ("Genki Forest logo", (162, 355, 221, 413)), ("Mingren logo", (147, 484, 237, 529)),
                ("Fanta logo", (357, 252, 410, 285)), ("Minute Maid logo", (356, 294, 412, 328)), ("Huiyuan logo", (348, 378, 420, 427)), ("Nongfu Spring logo juice", (348, 484, 420, 554)),
                ("Heqizheng logo", (483, 266, 540, 286)), ("Nayuki tea logo", (482, 298, 540, 344)), ("Vita logo", (485, 380, 537, 422)), ("Nongfu Spring logo tea", (475, 477, 548, 547)),
                ("New Hope dairy logo", (571, 276, 612, 314)), ("Yili logo", (571, 436, 612, 465)), ("KFC logo", (621, 268, 667, 290)), ("Nestle logo", (621, 415, 665, 449))):
    pic(box, nm)
ar = C.line(49, 571, 49, 247, "595959", 2.0, name="share axis"); etree.SubElement(ar._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="med", len="med")
italic(C.text(42, 224, 200, 22, [[("Market Share = 100%", B)]], 12, INK, align="l", name="share axis label"))
C.text(650, 222, 20, 20, "1", 11, INK, name="note mark 1")
for cx, t, b in ((178, "Carbonated\nWater", False), (330, "Carbonated\nJuice", False), (438, "Carbonated\nTea", False), (535, "Carbonated\nMilk", True), (620, "Carbonated\nCoffee", True)):
    C.ctext(cx, 597, t, 11, INK, w=90, h=40, bold=b, name="mekko label " + t.replace("\n", " "), spacing=0.95)
# ---- heat map
grid = (("E0DEE0", "E0DEE0", "E0DEE0", "F6C6C2", "ED6954", "E0DEE0"), ("E0DEE0", "E0DEE0", "ED6954", "ED6954", "C92F1D", "E0DEE0"), ("F6C6C2", "F6C6C2", "ED6954", "C92F1D", "C92F1D", "ED6954"))
xs = [726 + i * 106.17 for i in range(7)]; ys = (298, 389, 480, 571)
for r in range(3):
    for c in range(6):
        C.rect(xs[c], ys[r], xs[c + 1] - xs[c], ys[r + 1] - ys[r], fill=grid[r][c], line="FFFFFF", lw=0.75, name="heat map cell r%dc%d" % (r + 1, c + 1))
for c, (t, b) in enumerate((("Grocery\nStore", False), ("CVS", False), ("M&P\nStore", True), ("Retail\nTerminal", True), ("Restaurant", True), ("Club\n/KTV", False))):
    C.ctext((xs[c] + xs[c + 1]) / 2, 593, t, 12, INK, w=104, h=40, bold=b, name="channel " + t.replace("\n", " "), spacing=0.95)
g = C.rect(858, 228, 372, 22, name="performance gradient")
spPr = g._element.spPr; [spPr.remove(e) for e in spPr.findall(T.A + "noFill")]
gf = etree.Element(T.A + "gradFill"); gl = etree.SubElement(gf, T.A + "gsLst")
for pos, col in ((0, "E0DEE0"), (50000, "D58378"), (100000, "C62F1D")):
    gs = etree.SubElement(gl, T.A + "gs"); gs.set("pos", str(pos)); etree.SubElement(gs, T.A + "srgbClr").set("val", col)
etree.SubElement(gf, T.A + "lin").set("ang", "0"); spPr.find(T.A + "prstGeom").addnext(gf)
C.text(730, 222, 122, 36, "Performing as\nwell as Coca Cola", 10, INK, align="r", name="gradient low label", spacing=0.95)
C.text(1246, 222, 130, 36, "Having space for\nimprovement", 10, INK, align="l", name="gradient high label", spacing=0.95)
for x0, x1, t in ((735, 1145, "2C (typical scenes)"), (1158, 1356, "2B (typical scenes)")):
    for a_, b_ in ((x0, (x0 + x1) / 2 - 75), ((x0 + x1) / 2 + 75, x1)):
        l = C.line(a_, 286, b_, 286, "404040", 1.0, name="scene bracket"); etree.SubElement(l._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", "dash")
    for xx in (x0, x1):
        l = C.line(xx, 286, xx, 294, "404040", 1.0, name="scene bracket end"); etree.SubElement(l._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", "dash")
    C.ctext((x0 + x1) / 2, 285, t, 11.5, INK, w=150, h=22, name="scene label " + t)
italic(C.text(1352, 268, 100, 24, [[("Higher Tier", B)]], 11.5, INK, name="higher tier"))
italic(C.text(1352, 575, 100, 24, [[("Lower Tier", B)]], 11.5, INK, name="lower tier"))
ar = C.line(1396, 296, 1396, 568, "595959", 2.0, name="tier axis"); etree.SubElement(ar._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="med", len="med")
# ---- key trends and conclusion
for x0, x1, bx0, bx1, t in ((42, 680, 242, 483, "Key Trends in 5 Years"), (727, 1441, 1016, 1152, "Conclusion")):
    for a_, b_ in ((x0, bx0), (bx1, x1)):
        l = C.line(a_, 648, b_, 648, "C00000", 1.0, name="takeaway rule"); etree.SubElement(l._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", "dash")
    C.rect(bx0, 627, bx1 - bx0, 41, fill="FFFFFF", line="C00000", lw=1.25, name=t + " box"); C.text(bx0, 627, bx1 - bx0, 41, t, 16, "C00000", bold=True, name=t)
bullets(42, 672, 640, 100, [[("There are ", {}), ("more and more less-sugar carbonates categories", B)],
        [("Competition will be fiercer", B), (" in less-sugar ", {}), ("carbonated water/juice/tea", B), (", while new categories like ", {}), ("carbonated milk/coffee", B),
         (", remain relatively ", {}), ("blank for further exploration", B)]], 14, "trend bullets")
bullets(727, 672, 690, 100, [[("Compared with Coca Cola, a long-history top brand in carbonates market with strong channel network, Genki Forest still lags behind in channel distribution, especially in ", {}),
        ("lower-tier cities and 2B segments", B)]], 14.5, "conclusion bullet")
C.line(0, 784, 1300, 784, "BFBFBF", 0.75, name="note rule")
C.text(42, 783, 1250, 18, "Note: 1. White area means other unlisted brands’ share; 2. Performance = %Genki Forest Channel Coverage = #channels with Genki Forest/total #channels", 10, INK, align="l", name="note")
C.text(42, 803, 1250, 18, "Source: Brand Official Website, Store Visit, BeAnINnovator Analysis", 10, INK, align="l", name="source")
pic((1306, 781, 1433, 826), "BeAnINnovator consulting team logo")
C.text(1440, 808, 20, 14, "6", 7, GR, name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_gk6.py). Mekko segment edges and heat-map colours measured from the original picture; logos are crops of it. The original's mouse pointer is not copied."
prs.save(out)
