"""picture_text_pass.py in_dir out_dir : apply detext to the clearest text-only picture patches (one deck each)."""
import sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import detext as D
from pptx import Presentation
B = "• "
FUSION_BG = "F3EEF4"
JOBS = {
 "Case-2020-DoubleClick": [(13, "Picture 150", [B + "[rb]Store expansion[/] is the fundamental strategy", "to drive revenue growth, for the value of", "[rb]service improvement[/] and [rb]CRM[/] hinges on it"], {})],
 "Case-2022-Fusion-GenkiForest": [(4, "Picture 72", [B + "Within customers under 40 years old, [r]≤Tier 3[/]", "[r]customers[/] can be a significant growth driver for", "Genki Forest"], {})],
 "Case-2021-Starlight-FruitCo": [(16, "Picture 251", [("[rb]Establish inspection & quality assured team[/]", 16), B + "Quarterly inspection on supply chain and stores", B + "Execute in-house reward and punishment system"], {})],
 "Case-2020-Baincraft": [(17, "Picture 38", [B + "Build a **sub-brand** that provide lower price course", B + "Have proper **promotion activities** at certain times", None], {})],
 "Case-2024-CVCJ-JORU": [(13, "Picture 88", ["Risk sharing mechanism;", "Revenue model design;", "Project lifecycle management;", "Transparent information", None, "disclosure"], dict(size=14.5))],
 "Case-2024-YESS-Vanke": [(4, "Picture 52", [B + "[r]Institution care[/] grows faster than the", "overall market and will eventually", "[r]surpass home care[/]"], dict(erase=[(1, 4, 22, 24)]))],
 "Case-2022-BeAnInnovator-GenkiForest": [(14, "Picture 512", ["With the high potential of sparkling milk market, strong consumer", "favor and mature carbonation process, Genki Forest should launch", "BUBMILK because of both attractiveness and feasibility", None, None, None, None], dict(font="Calibri"))],
}
src, dst = sys.argv[1:3]
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
for deck, jobs in JOBS.items():
    if only and deck not in only: continue
    f = glob.glob(os.path.join(src, deck + "*-rebuilt.pptx"))[0]; prs = Presentation(f)
    for sl, name, spec, kw in jobs:
        s = prs.slides[sl - 1]; pic = [x for x in s.shapes if x.name == name][0]
        print(deck, sl, name, D.apply(s, pic, spec, **kw))
    if deck == "Case-2022-Fusion-GenkiForest":   # the box's last line ran below the picture: the box goes on as a shape
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.dml.color import RGBColor
        from pptx.util import Emu
        s = prs.slides[3]; pic = [x for x in s.shapes if x.name == "Picture 72 (text removed)"][0]; W = prs.slide_width / 1471
        r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, pic.left, pic.top + pic.height - Emu(int(1 * W)), pic.width, Emu(int(9 * W)))
        r.fill.solid(); r.fill.fore_color.rgb = RGBColor.from_string(FUSION_BG); r.line.fill.background(); r.shadow.inherit = False
        st = r._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style"); r._element.remove(st)
        pic._element.addnext(r._element)
    if deck == "Case-2021-Starlight-FruitCo":   # the heading's second half was a separate native box; now one line
        for sh in list(prs.slides[15].shapes):
            if sh.has_text_frame and sh.text_frame.text.strip() == "quality assured team": sh._element.getparent().remove(sh._element)
    if deck == "Case-2024-YESS-Vanke":   # OCR slip in the native line above: 'doubie'
        for sh in prs.slides[3].shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if "doubie" in r.text: r.text = r.text.replace("doubie", "double")
        W = prs.slide_width / 1471   # the market-size chart printed its years under the OCR year row: chart labels hidden
        for sh in prs.slides[3].shapes:
            if getattr(sh, "has_chart", False) and sh.has_chart and sh.left / W < 500:
                for e in sh.chart._chartSpace.iter("{http://schemas.openxmlformats.org/drawingml/2006/chart}catAx"):
                    e.find("{http://schemas.openxmlformats.org/drawingml/2006/chart}tickLblPos").set("val", "none")
    prs.save(os.path.join(dst, os.path.basename(f)))
