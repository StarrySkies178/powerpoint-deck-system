"""fix_ba10.py in.pptx out.pptx n10_native.png crops/ : BASIL slide 10 (diversified service and smart nursing care)
redrawn natively. The rebuilt slide was a page snapshot under OCR text (the breadcrumb smeared, right-column lines cut
off, '36Kr' in pixels). Photos and the three device icons are crops of the original; everything else is native."""
import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/ba/tools"); from ba_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[9]; P = Page(prs, s, native, crops); C = P.C
P.frame("Strategy Recommendation", ["Taikang nursing centers can differentiate themselves in the industry by tailoring services to meet", "personal needs, and leverage smart devices to relieve the workload."],
        "Source: iResearch, 36Kr, Basil Analysis", "9")
B = {"b": True}
for x0, x1, t in ((30, 877, "Diversified Service"), (900, 1441, "Smart Nursing Care")):
    C.text(x0 + 2, 130, 600, 36, t, 18.5, "000000", align="l", bold=True, name="section heading " + t); C.line(x0, 176, x1, 176, "D9D9D9", 1.0, name="section rule")
for cx, L, x, t in ((54, "A", 83, "Basic Cleaning and Caregiving"), (522, "B", 553, "Professional Nursing Care")):
    C.rect(cx - 21.5, 192, 43, 43, fill=RED, shape=MSO_SHAPE.OVAL, name="badge " + L); C.text(cx - 21.5, 192, 43, 43, L, 15, "FFFFFF", bold=True, name="badge letter " + L)
    C.text(x, 196, 360, 34, t, 16, "C0141C", align="l", bold=True, name="service heading " + L)
for y0, y1, lab, cy in ((258, 448, "Service", 353), (472, 578, "Pricing", 525)):
    C.rect(65, y0, 8, y1 - y0, fill="959595", name=lab + " bar")
    tb = C.text(42 - 60, cy - 14, 120, 28, lab, 16, "000000", bold=True, name=lab + " label", wrap=False); tb.rotation = 270
P.bullets(112, 250, 360, 205, ["Feeding Assistance", "Toileting and Incontinence Care", "Topical Medication Application", "Personal Hygiene Assistance", "In-home Haircutting", "......"],
          14.5, nm="basic services", marl=18, ind=18, spacing=1.2)
P.bullets(559, 250, 320, 205, ["Nasogastric Tube Feeding", "Vital Signs Monitoring", "Oxygen Therapy", "Enema Administration", "Intramuscular Injections", "......"],
          14.5, nm="professional services", marl=18, ind=18, spacing=1.2)
ln = C.line(76, 460, 877, 460, "D4D4D4", 1.0, name="service pricing divider"); etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", "dash")
C.ctext(280, 490, "¥ 65-80 per hour", 14.5, TXT, w=300, h=26, name="basic price")
C.ctext(688, 490, "¥ 90-120 per hour", 14.5, TXT, w=300, h=26, name="professional price")
C.rect(92, 520, 609, 55, fill="C8C8C8", name="insurance coverage bar"); C.text(92, 520, 609, 55, "Medical Insurance Coverage: 70-90%", 14.5, TXT, name="insurance coverage")
C.rect(705, 520, 171, 55, fill="E6E6E6", name="self pay bar"); C.text(705, 520, 171, 55, "Self: 10-30%", 14.5, TXT, name="self pay")
for i, b in enumerate(((32, 586, 446, 768), (452, 586, 876, 768))): P.picture(P.ncrop(b), b, "caregiver photo %d (crop of the original)" % (i + 1))
C.text(903, 195, 540, 30, "1. Utilize Health Self-monitoring Devices", 15.5, "000000", align="l", bold=True, name="device heading 1")
C.text(927, 237, 510, 66, "Monitor blood pressure, blood glucose, blood\noxygen, and ECG using smart devices", 14.5, TXT, align="l", anchor="t", name="device text 1", spacing=1.18)
C.text(903, 310, 540, 30, "2. Install Safety Monitoring Smart Devices", 15.5, "000000", align="l", bold=True, name="device heading 2")
C.text(927, 351, 510, 100, "Install devices such as bed exit alarms, sleep\nmonitoring systems, and emergency call buttons\nwithin the living spaces of elderly residents", 14.5, TXT, align="l", anchor="t", name="device text 2", spacing=1.18)
for i, b in enumerate(((943, 472, 1060, 562), (1122, 470, 1208, 568), (1293, 476, 1392, 567))): P.picture(P.ncrop(b), b, "smart device icon %d (crop of the original)" % (i + 1))
C.line(900, 601, 1441, 601, "CBCBCB", 1.0, name="devices divider"); C.poly([(1154, 588), (1186, 588), (1170, 612)], "B6B5BA", name="devices arrow")
P.bullets(917, 617, 520, 130, ["Reduce the workload of caregivers and improve their working efficiency", "Timely monitor the health and safety of elderly residents to cope with emergency"],
          14.5, nm="device benefits", marl=19, ind=19, spacing=1.18)
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_ba10.py). Photos and device icons are crops of the original page (a screenshot)."
prs.save(out)
