"""fix_cc12.py in.pptx out.pptx n12.jpg crops/ : ChillChili slide 12 (supply-chain pain points) redrawn natively.
The rebuilt slide was OCR text over traced pieces and photos: the side labels shrunk to 6 pt, '&mantal', the
'~' of '~300' and '~95%' gone, the third pain-point heading run off its box, '3S' over a smeared arrow. Now: native
title (badge a crop), side value-chain axis, step boxes, the three section headers (icons are crops), circles with
their figures and arrows (the two red curved arrows are crops with their words inpainted), the three photo panels
(crops with the baked white text inpainted, text native), the dashed pain-point boxes, the 3S strategy arrow, footer."""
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
prs = Presentation(src); s = prs.slides[11]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, RD, GR, GN, CIR = "262626", "B20F12", "605B5F", "0E5F4E", "D6D6D6"
def ncrop(b): return NAT.crop(tuple(int(round(v * SC)) for v in b))
def pic(img, b, nm):
    p = "%s/%s.png" % (crops, nm.split(" (")[0].replace(" ", "_")); img.save(p)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm; return sh
def tight(b, thr=690):
    a = np.array(ncrop(b)).astype(int); m = a.sum(2) < thr; ys, xs = np.where(m)
    return (b[0] + (xs.min() - 1) / SC, b[1] + (ys.min() - 1) / SC, b[0] + (xs.max() + 2) / SC, b[1] + (ys.max() + 2) / SC)
def detext(b, mode="light"):
    im = np.array(ncrop(b)); a = im.astype(int); hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
    if mode == "light": m = (a.sum(2) > 560) & (hsv[:, :, 1] < 60)
    else: m = (a.sum(2) < 600) & (hsv[:, :, 1] < 80)        # dark words beside a red stroke
    m = cv2.dilate(m.astype(np.uint8) * 255, np.ones((5, 5), np.uint8), 2)
    return Image.fromarray(cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))
def bullets(x, y, w, h, paras, size, color=INK, nm="bullets", spacing=1.0, marl=20, ind=16):
    tb = C.text(x, y, w, h, paras, size, color, align="l", anchor="t", name=nm, spacing=spacing)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(marl)))); pPr.set("indent", str(-int(C.E(ind))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
    return tb
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
def dash(ln, k="dash"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", k); return ln
# ---- title
b = tight((2, 10, 42, 50)); pic(ncrop(b), b, "C1 badge (crop of the original)")
C.text(46, 4, 1400, 96, ["Meanwhile, XF is also faced with 3 major pain points along its supply chain,", "which hinder its future expansion"], 26, "1A1A1A", align="l", name="title", spacing=0.98)
C.rect(0, 101, 1432, 2, fill="D9534F", name="title rule")
# ---- side axis
for y0, y1 in ((133, 152), (228, 240), (275, 352), (488, 568), (598, 622), (712, 745)): C.line(72, y0, 72, y1, "404040", 1.25, name="side axis")
for y in (133, 240, 275, 568, 598): C.rect(69, y - 3, 6, 6, fill="404040", shape=MSO_SHAPE.OVAL, name="side axis dot")
etree.SubElement(C.line(72, 712, 72, 746, "404040", 1.25, name="side axis end")._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="oval", w="sm", len="sm")
for cy, t in ((190, "Value\nChain"), (420, "Current\ncapability"), (665, "Pain\npoints")):
    tb = C.text(72 - 70, cy - 24, 140, 48, t, 15.5, "404040", bold=True, name="side label " + t.replace("\n", " "), spacing=0.95); tb.rotation = 270
# ---- steps
for x0, x1, t in ((130, 258, "Planting"), (281, 409, "Direct\nsourcing"), (432, 560, "Quality\ntesting"), (584, 701, "Packing"), (720, 900, "Transporting"), (917, 1080, "Storage"), (1096, 1432, "Delivery")):
    C.rect(x0, 128, x1 - x0, 45, fill="D8E4E0", name="step box " + t.replace("\n", " "))
    C.text(x0, 128, x1 - x0, 45, t, 13, INK, name="step " + t.replace("\n", " "), spacing=0.92)
# ---- section headers and capability panels
for x0, x1, col, t, ib in ((128, 702, RD, "Production base", (280, 192, 322, 234)), (720, 1080, GR, "Logistic warehouse", (765, 192, 810, 236)), (1096, 1432, GN, "Distribution center", (1140, 196, 1190, 236))):
    C.rect(x0, 188, x1 - x0, 50, fill=col, name=t + " header")
    b = (ib[0], ib[1], ib[2], ib[3]); pic(ncrop(b), b, t + " icon (crop of the original)")
    italic(C.text(ib[2] + 12, 188, x1 - ib[2] - 16, 50, t, 15.5, "FFFFFF", align="l" if x0 > 700 else "c", bold=True, name=t + " header text"))
    C.rect(x0, 238, x1 - x0, 147, fill="FFFFFF", line="BFBFBF", lw=1.0, name=t + " panel")
for sh in s.shapes:
    if sh.name == "Production base header text": sh.left = C.E(330); sh.width = C.E(232)
def circle(cx, cy, r, t, fig, fx, fy, outline=False):
    if outline: C.rect(cx - r, cy - r, 2 * r, 2 * r, fill="FFFFFF", line="C0392B", lw=1.25, shape=MSO_SHAPE.OVAL, name="circle " + t.replace("\n", " "))
    else: C.rect(cx - r, cy - r, 2 * r, 2 * r, fill=CIR, shape=MSO_SHAPE.OVAL, name="circle " + t.replace("\n", " "))
    C.text(cx - r, cy - r, 2 * r, 2 * r, t, 11.5, INK, bold=True, name="circle text " + t.replace("\n", " "), spacing=0.95)
    italic(C.ctext(fx, fy, fig, 17.5, "C0392B", w=110, h=28, bold=True, name="figure " + fig))
def garrow(x0, x1, y):
    C.rect(x0, y - 12, x1 - x0, 24, fill="C4C0C4", shape=MSO_SHAPE.RIGHT_ARROW, name="flow arrow")
circle(210, 312, 52, "Planting\nbase", "~300", 254, 280); garrow(270, 320, 318)
circle(385, 312, 52, "Direct\nsourcing\nrate", "~95%", 445, 276); garrow(450, 500, 318)
circle(575, 312, 52, "Manual\ninspector", "~200", 614, 282); garrow(638, 688, 318)
circle(797, 312, 52, "Cold-chain\nwarehouse", "23", 845, 279); circle(953, 312, 52, "Fruit\nstore", "~6000", 1015, 279, outline=True); garrow(1018, 1066, 318)
circle(1193, 312, 52, "Distribution\ncenter", "~40", 1240, 279); circle(1327, 312, 52, "Loss\nrate", "5%", 1378, 279, outline=True)
for b, nm, tx, t in (((812, 338, 912, 375), "serve arrow", (848, 342), "serve"), ((1210, 334, 1292, 368), "reach arrow", (1232, 340), "reach")):
    pic(detext(b, "dark"), b, nm + " (crop of the original, word removed)")
    italic(C.text(tx[0], tx[1], 60, 22, t, 13, "7F7F7F", align="l", name=nm + " word"))
for cx, col in ((425, "C0392B"), (898, GR), (1258, GN)):
    C.rect(cx - 9, 383, 18, 36, fill=col, shape=MSO_SHAPE.CHEVRON, name="down chevron").rotation = 90
# ---- photo panels
panels = ((128, 702, "Weak management & manual work", ["No unified management with planting  bases", "Inspectors have to check fruits quality manually every year"]),
          (720, 1080, "Idle resources", ["XF has invested a lot in supply chain", "Utilization rate ~33%"]),
          (1096, 1432, "Insufficient intelligence", ["Distribution center can’t make accurate prediction on sales"]))
for x0, x1, head, items in panels:
    b = (x0, 418, x1, 570); pic(detext(b), b, head + " photo (crop of the original, text removed)")
    C.text(x0 + 18, 424, x1 - x0 - 24, 36, head, 17, "FFFFFF", align="l", bold=True, name=head + " heading")
    bullets(x0 + 18, 462, x1 - x0 - 26, 104, items, 14.5, "FFFFFF", nm=head + " bullets", spacing=1.08)
# ---- pain points
for x0, x1, col, n, head, body in ((128, 702, "C0392B", "1", "Non-standardization", None), (720, 1080, "7F7F7F", "2", "Non full utilization", ["Idle in its self-built supply chain"]),
                                   (1096, 1432, GN, "3", "Non-smart digitalization", ["Lack cloud service platform to upgrade the whole supply chain"])):
    C.rect(x0, 588, x1 - x0, 141, line=col, lw=1.75, dash="dash", name="pain point box " + n)
    bx = 150 if n == "1" else x0 + 18 if n == "2" else x0 + 9
    C.rect(bx, 596, 30, 28, fill=col, name="pain point badge " + n); C.text(bx, 596, 30, 28, n, 15, "FFFFFF", bold=True, name="pain point number " + n)
    C.text(bx + 38, 594, x1 - bx - 40, 32, head, 16, col if n != "2" else "595959", align="l", bold=True, name="pain point heading " + n)
    if body: bullets(x0 + 18, 636, x1 - x0 - 26, 86, body, 15, nm="pain point text " + n, spacing=1.05)
C.text(195, 630, 450, 26, "Represented in below aspects", 15, INK, align="l", name="pain point 1 intro")
bullets(195, 662, 170, 60, ["Product", "Management"], 15, nm="pain point 1 aspects left", spacing=1.05)
bullets(368, 662, 170, 60, ["Process", "Technology"], 15, nm="pain point 1 aspects right", spacing=1.05)
# ---- 3S strategy arrow
g = C.rect(128, 757, 1286, 16, name="strategy arrow body")
spPr = g._element.spPr; [spPr.remove(e) for e in spPr.findall(T.A + "noFill")]
gf = etree.Element(T.A + "gradFill"); gl = etree.SubElement(gf, T.A + "gsLst")
for pos, col in ((0, "F4F4F5"), (100000, "8E8A90")):
    gs = etree.SubElement(gl, T.A + "gs"); gs.set("pos", str(pos)); etree.SubElement(gs, T.A + "srgbClr").set("val", col)
etree.SubElement(gf, T.A + "lin").set("ang", "0"); spPr.find(T.A + "prstGeom").addnext(gf)
C.poly([(1414, 750), (1432, 765), (1414, 780)], "8E8A90", name="strategy arrow head")
C.rect(600, 742, 296, 44, fill="FFFFFF", name="strategy label backing")
C.ctext(748, 763, "“3S” Strategy", 29, "B20F12", w=300, h=44, bold=True, name="strategy label")
C.line(0, 795, 1432, 795, "E8A0A0", 1.0, name="footer rule")
C.text(45, 802, 600, 22, "Source: Lit research, ChillChili analysis", 11, "7F7F7F", align="l", name="source")
b = tight((1310, 799, 1412, 823)); pic(ncrop(b), b, "ChillChili logo (crop of the original)")
C.text(1416, 803, 26, 16, "10", 7.5, "7F7F7F", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_cc12.py). The original's 'predication' corrected to 'prediction'."
prs.save(out)
