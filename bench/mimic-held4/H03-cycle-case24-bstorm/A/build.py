# H03 build A (run after build.js, with A/ as working directory).
# Places the deck's own frame and the slide's stored object, both with the source deck's colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
from pptx import Presentation
from pptx.util import Inches, Pt

STORE = os.path.join(ROOT, "Objects", "store")
REF = os.path.join(ROOT, "Templates", "Case-2024-BSTORM-DAJIA-rebuilt.pptx")
OUT = "candidate.pptx"
EMU = 914400

# 1. the title placeholder at the source slide's title position and in its look: two lines, 26.5 pt Arial, not bold,
#    the section letter "B" in the deck's red and the rest in its near-black; the second line set in under the first word.
#    The house layout's empty subtitle / source placeholders and its page number go: the deck's own frame (step 2) carries them.
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.dml.color import RGBColor
prs = Presentation(OUT)
sl = prs.slides[0]
for ph in list(sl.placeholders):
    if ph.placeholder_format.type != PP_PLACEHOLDER.TITLE and not ph.text_frame.text.strip() or ph.placeholder_format.type == PP_PLACEHOLDER.SLIDE_NUMBER:
        ph._element.getparent().remove(ph._element)
t = next(s for s in sl.placeholders if s.placeholder_format.type == PP_PLACEHOLDER.TITLE)
t.left, t.top, t.width, t.height = Inches(0.074), Inches(0.085), Inches(13.2), Inches(0.86)
tf = t.text_frame
tf.clear(); tf.word_wrap = True
lines = [[("B ", "B2202B"), ("Operation: Creating a virtuous operating cycle by upgrading the community", "010002")],
         [("    service and HRM mechanism to increase profitability and social responsibility", "010002")]]
for i, runs in enumerate(lines):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.line_spacing = 0.92
    for text, hx in runs:
        r = p.add_run(); r.text = text
        r.font.size = Pt(26.5); r.font.bold = False; r.font.name = "Arial"; r.font.color.rgb = RGBColor.from_string(hx)
prs.save(OUT)

# 2. the deck's frame (footer texts, source line, page number), behind everything
fr = o.frame_object(REF, 11, "case24-bstorm")
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), STORE, layer="back")

# 3. the slide's object. Its pasted wheel (part 72) and Venn (part 74) pictures are swapped for their stored
#    vectorised versions; the facet icon (part 73) and the "To increase..." panel (part 75) stay the deck's own
#    pictures (no vectorised version is stored for them).
wheel = o.get(STORE, "case24-bstorm-011v1")
wheel = o.drop(wheel, [6, 42])                          # OCR debris of the tracing: a red square and the text "INCE:"
wheel = o.set_texts(wheel, [], fixed={"Value*": "Value\u2191"})   # OCR read the arrow as "*"
venn = o.get(STORE, "case24-bstorm-011v3")
venn = o.recolour(venn, {"accent1": "#A14751"})        # the traced Relatedness circle (part 26) is stored as accent1 = blue 4F81BD
obj = o.get(STORE, "case24-bstorm-011")
obj = o.swap(obj, 74, venn)
obj = o.swap(obj, 72, wheel)
X, Y, W, H = [v / EMU for v in obj["bbox"]]
r = o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed", obj["id"], r)
