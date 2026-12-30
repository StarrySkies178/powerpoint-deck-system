"""fix_ys9.py in.pptx out.pptx slide9_native.png crops/ : YESS (Vanke) slide 9 redrawn natively.
The rebuilt slide was a full page snapshot (the original is a screenshot with a browser arrow over its right edge) under
OCR text. Photos are crops of the original at its own resolution; where the original baked white text into a photo
(left panel, three strips) the text pixels are inpainted and the text is native on top."""
import sys, numpy as np, cv2
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[8]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
from pptx.dml.color import RGBColor
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
RED = "A8221F"; TXR = "C0272D"; INK = "1A1A1A"; PANEL = "F2F2F4"
def ncrop(box): return NAT.crop(tuple(int(round(v * SC)) for v in box))
def picture(img, box, nm):
    p = "%s/%s.png" % (crops, nm.replace(" ", "_")); img.save(p)
    pic = s.shapes.add_picture(p, C.E(box[0]), C.E(box[1]), C.E(box[2] - box[0]), C.E(box[3] - box[1])); pic.name = nm; return pic
def detext(box, keep=None, thr=560):
    """crop and inpaint the light text pixels (keep: slide-px box left untouched, e.g. a logo)"""
    im = np.array(ncrop(box)); hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
    m = ((im.astype(int).sum(2) > thr) & (hsv[:, :, 1] < 70)).astype(np.uint8) * 255
    if keep:
        k = [int(round((keep[i] - box[i % 2]) * SC)) for i in range(4)]; m[k[1]:k[3], k[0]:k[2]] = 0
    m = cv2.dilate(m, np.ones((5, 5), np.uint8), 2)
    return Image.fromarray(cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
def bullets(x, y, w, h, paras, size=13.5, color=INK, gap=0, nm="bullets", marl=19, ind=15):
    tb = C.text(x, y, w, h, paras, size, color, align="l", anchor="t", name=nm, spacing=0.98)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(marl)))); pPr.set("indent", str(-int(C.E(ind))))
        if gap: sb = etree.SubElement(pPr, T.A + "spcBef"); etree.SubElement(sb, T.A + "spcPts").set("val", str(int(gap * 100)))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
    return tb
def R(t): return (t, {"color": TXR})
# ---- title, rule, footer
C.text(46, 6, 1395, 96, [[("Vanke Suiyuan: ", {"color": "B5232B"}), ("To build a high-end CCRC providing continuum of care and a", {})],
       "better living state with multiple living possibilities"], 25.5, INK, align="l", name="title", spacing=0.95)
C.rect(0, 103, 1437, 3, fill="B5232B", name="title rule")
C.rect(0, 796, 1437, 1, fill="D9D9D9", name="footer rule")
italic(C.text(46, 803, 800, 20, "Source: Vanke, Brookdale Senior Living, Lit Research, yess Analysis", 10.5, "8C8C8C", align="l", name="source"))
C.text(1400, 803, 36, 20, "7", 9, "A6A6A6", align="r", name="page number")
# ---- left panel: photo with its baked text inpainted, the logo kept
LP = (36, 128, 253, 777)
picture(detext(LP, keep=(44, 166, 134, 260)), LP, "left panel photo with Suiyuan logo (crop of the original, text removed)")
italic(C.text(146, 182, 104, 62, "Vanke\nSuiyuan", 16, "FFFFFF", align="l", bold=True, name="logo wordmark", spacing=0.95))
def lhead(y, t): C.text(47, y, 200, 26, [[(t, {"u": True})]], 15.5, "FFFFFF", align="l", bold=True, name="panel heading " + t)
for y, h, items in ((280, "Positioning", ["CCRC"]), (372, "Bed Unit", ["500-600"]), (464, "Target Resident", ["Prime-care", "Vital Assisted", "Elite Experiencer"]),
                    (608, "Business Model", ["Usage rights transfer", "Lump-Sum lease payment"])):
    lhead(y, h); bullets(47, y + 27, 200, 26 * 4, items, 13.5, "FFFFFF", nm="panel bullets " + h, marl=21, ind=16)
# ---- banner and the three-strip panel
C.rect(277, 129, 1160, 43, fill=RED, name="banner")
italic(C.text(277, 129, 1160, 43, "To enable a BETTER living state with all humanism", 19.5, "FFFFFF", bold=True, name="banner text"))
C.rect(277, 183, 1160, 133, fill=PANEL, name="campus panel")
C.text(306, 195, 900, 28, [[("Suiyuan: Continuum of care after retirement on one single campus", {"u": True})]], 13, TXR, align="l", bold=True, name="campus heading")
for i, (x0, x1, txt) in enumerate(((305, 662, "Continuum of Care from\nRetirement To the End"), (680, 1037, "Easy Transitions without\nFinding a New Community"),
                                   (1055, 1413, "Multiple Living Possibilities\nTo be Explored and Enjoyed"))):
    picture(detext((x0, 236, x1, 300)), (x0, 236, x1, 300), "strip photo %d (crop of the original, text removed)" % (i + 1))
    C.text(x0, 236, x1 - x0, 64, txt, 14, "FFFFFF", name="strip text %d" % (i + 1), spacing=0.95)
# ---- numbered sections
def section(n, x0, y0, x1, y1, head):
    C.rect(x0, y0, x1 - x0, y1 - y0, fill=PANEL, name="section %s panel" % n)
    C.rect(x0, y1 - 2, x1 - x0, 2, fill="C0272D", name="section %s rule" % n)
    C.rect(x0, y0 + 4, 40, 38, fill="C0272D", name="section %s badge" % n); C.text(x0, y0 + 4, 40, 38, n, 16, "FFFFFF", bold=True, name="section %s number" % n)
    C.text(x0 + 50, y0 + 4, x1 - x0 - 60, 38, head, 15.5, INK, align="l", bold=True, name="section %s heading" % n)
section("1", 277, 336, 827, 456, "Service Upgrade")
bullets(290, 393, 530, 60, [[("All strategic adjustment and upgrade to Yiyuan ", {}), R("will also be applied to Suiyuan")]], 14, nm="section 1 bullet")
section("2", 277, 474, 827, 776, "Home Culture Building")
picture(ncrop((290, 539, 512, 688)), (290, 539, 512, 688), "home culture photo (crop of the original)")
bullets(533, 539, 290, 160, [[("Build up ", {}), R("Suiyuan Home culture")],
        [("Strengthen connection and relationship between our ", {}), R("staff and residents"), (" as well as ", {}), R("residents themselves")]], 14, nm="section 2 bullets")
C.poly([(291, 714), (291, 737), (311, 725.5)], "C0272D", name="section 2 arrow")
C.text(328, 711, 490, 54, [[("More than a place to stay, but a loving place you can call it home", {"u": True})]], 13.5, TXR, align="l", anchor="t", name="section 2 takeaway")
section("3", 853, 336, 1437, 778, "“Suiyuan+” Sojourn Project")
bullets(866, 393, 565, 60, [[("A conditional ", {}), ("extra service", {"color": TXR, "u": True}), (" offered to Suiyuan residents leveraging Vanke existing hotels and residences", {})]], 14, nm="section 3 bullet")
picture(ncrop((867, 467, 1000, 555)), (867, 467, 1000, 555), "Vanke hotel photo (crop of the original)")
italic(C.text(860, 558, 147, 50, "Vanke\nHotel", 13.5, INK, bold=True, name="hotel label", spacing=0.92))
bullets(1027, 464, 405, 130, ["1-9 weeks", [("Vanke self-owned ", {}), R("hotels"), (" located in ", {}), R("tourist and livable cities")],
        "Immersive experience of  a new place with its customs and life-style"], 14, nm="hotel bullets")
picture(ncrop((867, 632, 1000, 720)), (867, 632, 1000, 720), "second residence photo (crop of the original)")
C.text(860, 721, 147, 50, "Second\nResidence", 13.5, INK, bold=True, name="residence label", spacing=0.92)
bullets(1027, 632, 405, 140, ["More than 2 months per year", [("Encourage Suiyuan residents to buy ", {}), R("Vanke residence"), (" nationwide", {})],
        [("Vanke promises to provide ", {}), R("free basic services"), (" to ensure their quality of life", {})]], 14, nm="residence bullets")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_ys9.py). The original page is a screenshot with a browser arrow over its right edge; that arrow is not copied."
prs.save(out)
