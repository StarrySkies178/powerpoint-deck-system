"""fix_vc12.py in.pptx out.pptx n12.jpg crops/ : Vaccine slide 12 (user community puzzle) redrawn natively.
The rebuilt slide was a page snapshot under OCR text ('KOLsto', 'Nurture star' at 9 pt, the right boxes clipped).
Now native: title with its number badge, the four action boxes with arrow bullets and photo crops, the connector
lines, and the four-piece puzzle as a crop of the original with every text pixel inpainted (flat fills), its
headings, texts, piece numbers and the centre label native on top. Times New Roman as in the rest of the deck."""
import sys, numpy as np, cv2
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Times New Roman"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[11]
for sh in list(s.shapes):
    if sh.name != "Freeform 1": sh._element.getparent().remove(sh._element)
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
RED, INK, AR = "C00000", "262626", "B22222"
def ncrop(box): return NAT.crop(tuple(int(round(v * SC)) for v in box))
def pic(img, box, nm):
    p = "%s/%s.png" % (crops, nm.split(" (")[0].replace(" ", "_")); img.save(p)
    sh = s.shapes.add_picture(p, C.E(box[0]), C.E(box[1]), C.E(box[2] - box[0]), C.E(box[3] - box[1])); sh.name = nm; return sh
def arrows(x, y, w, h, paras, size, nm, spacing=1.0):
    tb = C.text(x, y, w, h, paras, size, INK, align="l", anchor="t", name=nm, spacing=spacing)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(33)))); pPr.set("indent", str(-int(C.E(33))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Wingdings"); bu.set("pitchFamily", "2"); bu.set("charset", "2")
        etree.SubElement(pPr, T.A + "buChar").set("char", "Ø")
    return tb
B = {"b": True}
# ---- title
C.rect(28, 12, 60, 60, fill=RED, shape=MSO_SHAPE.OVAL, name="title badge"); C.text(28, 12, 60, 60, "2", 26, "FFFFFF", name="title badge number")
C.text(102, 0, 1360, 88, ["Activate highly-tightened user community, through building a customer-", "centric ecosystem"], 26.5, "1A1A1A", align="l", bold=True, name="title", spacing=0.9)
# ---- puzzle: crop with its text inpainted
PZ = (418, 122, 1032, 758)
im = np.array(ncrop(PZ)); mask = np.zeros(im.shape[:2], np.uint8)
def E2(b): return [int(round((b[i] - PZ[i % 2]) * SC)) for i in range(4)]
for b in ((452, 176, 586, 214), (452, 240, 652, 326), (845, 176, 1003, 214), (803, 240, 995, 376), (655, 394, 795, 456), (452, 530, 645, 644),
          (452, 678, 568, 718), (805, 530, 997, 644), (812, 678, 1000, 718), (430, 132, 452, 158), (998, 132, 1021, 158), (430, 722, 452, 748), (999, 722, 1022, 748)):
    x0, y0, x1, y1 = E2(b); reg = im[y0:y1, x0:x1].astype(int)
    bg = np.median(reg.reshape(-1, 3), 0); d = np.abs(reg - bg).sum(2) > 60
    m = np.zeros_like(mask); m[y0:y1, x0:x1] = d.astype(np.uint8) * 255; mask |= m
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), 2)
im2 = cv2.inpaint(im, mask, 6, cv2.INPAINT_TELEA)
pic(Image.fromarray(im2), PZ, "user community puzzle (crop of the original, text removed)")
C.text(457, 178, 135, 34, "Cohesion", 19.5, "1A1A1A", align="l", bold=True, name="puzzle heading cohesion")
C.text(457, 243, 195, 84, "Establish fanclub to\ncreate a sense of\nbelongings", 14.5, "404040", align="l", anchor="t", name="puzzle text cohesion", spacing=1.08)
C.text(850, 178, 155, 34, "Connection", 19.5, "1A1A1A", align="l", bold=True, name="puzzle heading connection")
C.text(808, 243, 190, 132, "Nurture star\ncoaches and heavy\nusers into KOLs to\nincrease brand\ninfluence", 14.5, "404040", align="l", anchor="t", name="puzzle text connection", spacing=1.08)
C.text(655, 397, 140, 56, "User\nCommunity", 15, "1A1A1A", bold=True, name="puzzle centre", spacing=0.98)
C.text(457, 533, 190, 110, "Produce wellbeing\nrelated content to\nimprove user\nengagement", 14.5, "E6E6E6", align="l", anchor="t", name="puzzle text content", spacing=1.08)
C.text(457, 680, 110, 36, "Content", 19.5, "FFFFFF", align="l", bold=True, name="puzzle heading content")
C.text(810, 533, 190, 110, "Cooperate with\nother wellbeing\nbrands to merge\ninto users’ lifestyle", 14.5, "FFD6CF", align="l", anchor="t", name="puzzle text collaboration", spacing=1.08)
C.text(815, 680, 185, 36, "Collaboration", 19.5, "FFFFFF", align="l", bold=True, name="puzzle heading collaboration")
for cx, cy, n, col in ((440, 145, "1", "404040"), (1010, 145, "2", "404040"), (440, 735, "3", "FFFFFF"), (1010, 735, "4", "FFFFFF")):
    C.ctext(cx, cy, n, 14, col, w=26, h=26, bold=True, name="puzzle number " + n)
# ---- action boxes
for (x0, y0, x1, y1) in ((70, 122, 408, 415), (70, 443, 408, 738), (1070, 122, 1408, 410), (1070, 450, 1408, 738)):
    C.rect(x0, y0, x1 - x0, y1 - y0, line="D0D0D0", lw=0.75, dash="sysDot", name="action box")
    C.text(x0 + 8, y0 + 2, 120, 26, "Action", 14.5, AR, align="l", name="action label")
arrows(78, 152, 328, 120, [[("Exclusive ", {}), ("pilot courses", B)], [("Regular special ", {}), ("offline events", B)], [("Feedback", B), (" collection and timely response", {})]], 14.5, "action 1 bullets")
pic(ncrop((115, 277, 352, 401)), (115, 277, 352, 401), "pilot course group photo (crop of the original)")
arrows(78, 472, 328, 135, [[("Weekly free ", {}), ("livestreaming", B), ("/livestreaming on special dates", {})], [("Health-related ", {}), ("knowledge sharing", B), (" via social media", {})]], 14.5, "action 3 bullets")
pic(ncrop((125, 617, 352, 726)), (125, 617, 352, 726), "5.18 livestream poster (crop of the original)")
arrows(1078, 152, 325, 80, [[("Identify and train KOLs,", B), (" promoting by livestreaming or on Tik Tok/Red", {})]], 14.5, "action 2 bullets")
C.text(1110, 272, 125, 112, [[("250K+", {"color": AR})], [("followers", {})], [("900+", {"color": AR})], [("interactions", {})]], 15.5, INK, align="l", anchor="t", name="KOL results", spacing=1.05)
pic(ncrop((1232, 238, 1362, 406)), (1232, 238, 1362, 406), "KOL livestream photos (crop of the original)")
arrows(1078, 479, 325, 100, [[("Co-design fitness ", {}), ("game", B)], [("Co-brand ", {}), ("food/smart bracelet", B)], [("Co-launch online ", {}), ("campaigns", B)]], 14.5, "action 4 bullets")
pic(ncrop((1134, 585, 1356, 726)), (1134, 585, 1356, 726), "co-branded product photo (crop of the original)")
for (xa, xb, y, dot) in ((408, 452, 366, 452), (408, 452, 626, 452), (1012, 1070, 366, 1012), (1012, 1070, 626, 1012)):
    C.line(xa, y, xb, y, RED, 1.5, name="connector"); C.rect(dot - 4, y - 4, 8, 8, fill=RED, shape=MSO_SHAPE.OVAL, name="connector dot")
C.line(0, 760, 1471, 760, "D9D9D9", 1.0, name="footer rule")
C.text(48, 781, 600, 20, "Source: press search, team analysis", 10.5, "404040", align="l", name="source")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_vc12.py). The puzzle pieces and icons stay a crop of the original with the text removed; photos are crops. The original's left screen edge is not copied."
prs.save(out)
