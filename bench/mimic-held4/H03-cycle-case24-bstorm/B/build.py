# H03 build B (run after build.js, with B/ as working directory).
# The same design as build A from the same stored objects, with new content (a fitness club instead of a senior
# community) and one item fewer: the facet list has 4 entries instead of 5.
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
lines = [[("B ", "B2202B"), ("Operation: Building a virtuous member cycle by upgrading club coaching", "010002")],
         [("    and HR mechanism to grow revenue and the club's community health impact", "010002")]]
for i, runs in enumerate(lines):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.line_spacing = 0.92
    for text, hx in runs:
        r = p.add_run(); r.text = text
        r.font.size = Pt(26.5); r.font.bold = False; r.font.name = "Arial"; r.font.color.rgb = RGBColor.from_string(hx)
prs.save(OUT)

# 2. the deck's frame (footer texts, source line, page number), behind everything
fr = o.frame_object(REF, 11, "case24-bstorm")
fr = o.set_texts(fr, [], fixed={"(2000), BSTORM Analysis": "(2000), Member Survey 2025", "12": "15"})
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
obj = o.drop(obj, [4, 111])                             # one facet fewer: the last facet's icon and its label "Entertainment"
# every text box in reading order (set_texts order; None keeps a box). The wheel's curved labels and the Venn's
# "Competence" are picture crops / traced letter outlines in the stored vectorised objects, so they stay as they are.
texts = [
    "Two most important compositions in the club",                 # 0
    "Club Member", "Club Coach", "Community",                       # 1-3
    "4 Key Needs",                                                  # 4
    "Coach mechanism to sustain long-term training motivation",     # 5
    "Lift Community Health Impact",                                 # 6
    "Home",                                                         # 7  facet 1
    ["Let coaches", "design their"],                                # 8
    "Workouts",                                                     # 9
    ["Offer plans for all ages to", "build lasting fitness habits", "and better daily health"],   # 10
    "Collect",                                                      # 11
    "own",                                                          # 12
    ["positive", "notes from"],                                     # 13
    "Autonomy",                                                     # 14 Venn
    "programmes",                                                   # 15
    ["Injury", "Care"],                                             # 16 facet 2
    "feedback",                                                     # 17
    ["*Build a", "friendly", "learning", "culture, and", "share", "team goals"],   # 18
    "Invite members to",                                            # 19
    "Growth",                                                       # 20 hub, lower line
    "Revenue",                                                      # 21 hub, upper line
    ["members", "to praise", "coaches"],                      # 22
    ["run free weekend classes", "and coach local", "school teams"],   # 23
    "Relatedness",                                                  # 24 Venn
    "Nutrition",                                                    # 25 facet 3
    "Member",                                                       # 26 wheel
    "Loyalty\u2191",                                                # 27 wheel
    [["Set ", "a ", "city-wide"], ["fitness ", "standard ", "to"]],   # 28
    "Group",                                                        # 29 facet 4
    "To lift...",                                                   # 30
    "Classes",                                                      # 31
    "draw in new members",                                          # 32
    "Purpose", "Ownership", "Skills",                               # 33-35
    [["Create ", "coaching jobs ", "for"]],                         # 36
    "Results", "Retention", "Drive",                                # 37-39
    "local graduates",                                              # 40
]
obj = o.set_texts(obj, texts)
X, Y, W, H = [v / EMU for v in obj["bbox"]]
r = o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed", obj["id"], r)
