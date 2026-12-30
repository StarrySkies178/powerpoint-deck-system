"""fix_cc5.py in.pptx out.pptx n5.jpg crops/ : ChillChili slide 5 (consumer distribution and target profiles) redrawn
natively. The rebuilt slide had OCR text over a half-traced picture: the '~' of '26 ~ 55' lost, 'Smal Town Middle',
'food ma market', smeared cell labels, axis labels at mixed sizes. Now: native title, both header bars, the consumer
mekko (tier columns and segment edges measured from the original, colours sampled), its axis, top labels, priority
gradient and acceptance arrow, the four persona rows (person icons are crops of the original) and the footer."""
import sys, numpy as np
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[4]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, RD, TEAL, G1, G2, G3, LAV = "262626", "C0392B", "1F7A64", "CCDCD9", "86B6A6", "09886B", "EBE6EC"
def ncrop(b): return NAT.crop(tuple(int(round(v * SC)) for v in b))
def pic(b, nm, tight=False):
    if tight:
        a = np.array(ncrop(b)).astype(int); m = a.sum(2) < 690; ys, xs = np.where(m)
        b = (b[0] + (xs.min() - 1) / SC, b[1] + (ys.min() - 1) / SC, b[0] + (xs.max() + 2) / SC, b[1] + (ys.max() + 2) / SC)
    p = "%s/%s.png" % (crops, nm.replace(" ", "_")); ncrop(b).save(p)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm + " (crop of the original)"
def arrow(ln, end="tailEnd"):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + end, type="triangle", w="med", len="med"); return ln
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
C.text(44, 4, 1400, 96, ["Among all types of consumers, XF is recommended to seize the mid-to-high", "income consumers aged between 26 ~ 55 for further expansion"], 26, "1A1A1A", align="l", name="title", spacing=0.98)
C.rect(0, 100, 1432, 2, fill="D9534F", name="title rule")
C.rect(40, 125, 695, 30, fill="146053", name="mekko header"); C.text(40, 125, 695, 30, "China overall fruit market consumer distribution", 16, "FFFFFF", bold=True, name="mekko header text")
C.rect(767, 125, 665, 30, fill="5F5A5E", name="profiles header"); C.text(767, 125, 665, 30, "XF typical target customer profiles", 16, "FFFFFF", bold=True, name="profiles header text")
# ---- mekko
Y = lambda p: 722 - p * 4.5
cols = ((80, 152, ((272, 300, G1, "GenZ"), (300, 368, G2, "NWC\n&\nEM"), (368, 572, G2, "SWC\n&\nUMC"), (572, 722, G1, "Urban\nSilver\nHair")), 9),
        (153, 444, ((272, 315, G1, "GenZ"), (315, 408, G2, "New White Collar\n&Exquisite Mom"), (408, 587, G3, "Senior White Collar\n&Urban Middle Class"), (587, 722, G1, "Urban Silver Hair")), 10.5),
        (446, 697, ((272, 376, LAV, "Small Town Youth"), (376, 584, G1, "Small Town Middle"), (584, 722, LAV, "Small Town Old")), 10.5))
for x0, x1, segs, sz in cols:
    for y0, y1, col, t in segs:
        C.rect(x0, y0, x1 - x0, y1 - y0, fill=col, line="FFFFFF", lw=1.5, name="mekko cell " + t.replace("\n", " "))
        C.text(x0 + 2, y0, x1 - x0 - 4, y1 - y0, t, sz if x0 > 100 else 9.5, "FFFFFF" if col == G3 else "404040", name="mekko label " + t.replace("\n", " "), spacing=0.95)
for i, t in enumerate(("100%", "80%", "60%", "40%", "20%", "0%")):
    C.text(30, 271 + i * 90 - 9, 44, 18, t, 9, "404040", align="r", name="share tick " + t)
C.text(70, 188, 294, 32, "2021E Total: ~1,050Bn RMB", 14.5, INK, align="c", name="total label")
for cx, t in ((112, "~120Bn"), (300, "~500Bn"), (562, "~430Bn")): C.ctext(cx, 241, t, 14, INK, w=110, h=22, name="column size " + t)
C.text(553, 165, 182, 26, "XF’s target priority", 14, INK, align="r", name="priority label")
g = C.rect(553, 196, 182, 13, name="priority gradient")
spPr = g._element.spPr; [spPr.remove(e) for e in spPr.findall(T.A + "noFill")]
gf = etree.Element(T.A + "gradFill"); gl = etree.SubElement(gf, T.A + "gsLst")
for pos, col in ((0, "09886B"), (100000, "E9EFEE")):
    gs = etree.SubElement(gl, T.A + "gs"); gs.set("pos", str(pos)); etree.SubElement(gs, T.A + "srgbClr").set("val", col)
etree.SubElement(gf, T.A + "lin").set("ang", "0"); spPr.find(T.A + "prstGeom").addnext(gf)
C.text(556, 196, 40, 13, "High", 8, "FFFFFF", align="l", name="priority high")
C.text(645, 232, 108, 36, "Omni-channel\nAcceptance", 10.5, INK, name="acceptance label", spacing=0.95)
arrow(C.line(711, 312, 711, 274, "595959", 1.0, name="acceptance arrow up")); C.ctext(716, 326, "High", 11, INK, w=50, h=20, name="acceptance high")
C.line(711, 339, 711, 654, "595959", 1.0, name="acceptance axis"); C.ctext(716, 667, "Low", 11, INK, w=50, h=20, name="acceptance low")
arrow(C.line(711, 680, 711, 720, "595959", 1.0, name="acceptance arrow down"))
for cx, t in ((115, "Tier 1"), (298, "Tier 1.5&2"), (571, "≤Tier 3")): C.ctext(cx, 737, t, 11, INK, w=100, h=20, name="tier " + t)
arrow(C.line(142, 758, 76, 758, "404040", 1.0, name="wtp arrow left")); C.ctext(192, 760, "High", 11, INK, w=60, h=20, name="wtp high")
C.line(228, 760, 330, 760, "404040", 1.0, name="wtp line left"); C.ctext(398, 760, "Willingness to pay", 11, INK, w=140, h=20, name="wtp label")
C.line(470, 760, 578, 760, "404040", 1.0, name="wtp line right"); C.ctext(620, 762, "Low", 11, INK, w=60, h=20, name="wtp low")
arrow(C.line(665, 758, 712, 758, "404040", 1.0, name="wtp arrow right"))
italic(C.text(52, 772, 500, 20, "Notes: 1: WTP refers to willingness to pay", 10.5, INK, align="l", name="notes"))
# ---- profiles
for cx, t in ((918, [[("Basic", {})], [("Info", {})]]), (1011, [[("WTP¹", {})], [("(RMB)", {"size": 11})]]),
              (1118, [[("Frequency", {})], [("(fruit purchase)", {"size": 11})]]), (1287, [[("Occasions", {})]])):
    tb = C.text(cx - 80, 158, 160, 52, t, 14.5, TEAL, bold=True, name="profile column head", spacing=0.95, anchor="t")
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            if r.text == "1": r.font._rPr.set("baseline", "30000")
rows = ((218, 330, None, "09886B", (795, 219, 855, 293), [[("Urban", {})], [("Middle Class", {})]], True, ("Tracy, 40", "Hangzhou", "30K RMB/M"), "60", "2~3 times\nper week",
         [[("Purchase fruits ", {}), ("needed", "I")], [("by the whole family", "I"), (" on", {})], [("the way off work", {})], [("(3-4 servings per time)", "I")]]),
        (369, 485, "EBE9EC", "8EB2A8", (795, 375, 855, 447), [[("New", {})], [("White Collar", {})]], True, ("Daisy, 27", "Shanghai", "20K RMB/M"), "40", "2~3 times\nper week",
         [[("Buy favorite fruits at a", {})], [("store near the company", "I")], [("or online", "I")], [("(1-2 servings per time)", "I")]]),
        (520, 630, None, "CDDCD7", (795, 520, 855, 592), [[("Small Town", {})], [("Middle", {})]], False, ("Jack, 45", "Lishui", "15K RMB/M"), "25", "2~3 times\nper week",
         [[("Buy fruits ", {}), ("along the way", "I")], [("to grocery shopping", "I")], [("(3-4 servings per time)", "I")]]),
        (665, 778, "EBE9EC", "CEDDDA", (795, 668, 855, 737), [[("Urban", {})], [("Silver Hair", {})]], False, ("Rose, 62", "Chengdu", "5K RMB/M"), "25", "3~4 times\nper week",
         [[("Purchase ", {}), ("promotional", "I")], [("fruits near home or", {})], [("food market", {})], [("(1-2 servings per time)", "I")]]))
for y0, y1, bg, bar, ib, who, target, info, wtp, freq, occ in rows:
    if bg: C.rect(769, y0, 663, y1 - y0, fill=bg, name="profile row")
    C.rect(769, y0, 5, y1 - y0, fill=bar, name="profile row marker")
    pic(ib, "persona icon " + info[0].split(",")[0], tight=True)
    C.text(772, y0 + 78, 94, 36, who, 10, RD if target else "404040", bold=target, name="persona type " + info[0], spacing=0.95, anchor="t")
    small_rmb = False
    C.text(868, y0 + 10, 110, 96, list(info), 13, INK, name="persona info " + info[0], spacing=1.33, anchor="t")
    C.ctext(1011, (y0 + y1) / 2 - 6, wtp, 14.5, INK, w=60, h=26, name="persona WTP " + info[0])
    C.text(1055, y0 + 14, 120, 70, freq, 14.5, INK, name="persona frequency " + info[0], spacing=1.12)
    tb = C.text(1190, y0 + 4, 238, y1 - y0 - 8, [[(t, {"color": RD} if o == "I" else {}) for t, o in p] for p in occ], 14, INK, align="l", name="persona occasion " + info[0], spacing=1.12)
    for pi, p in enumerate(occ):
        for (t, o), r in zip(p, tb.text_frame.paragraphs[pi].runs):
            if o == "I": r.font.italic = True
C.line(0, 795, 1432, 795, "E8A0A0", 1.0, name="footer rule")
C.text(45, 802, 600, 22, "Source: ChillChili analysis, Expert interview", 11, "7F7F7F", align="l", name="source")
pic((1310, 800, 1412, 822), "ChillChili logo", tight=True)
C.text(1420, 803, 20, 16, "3", 7.5, "7F7F7F", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_cc5.py). 'Urban Silver Hair' is the original's own label (sic, for Silver)."
prs.save(out)
