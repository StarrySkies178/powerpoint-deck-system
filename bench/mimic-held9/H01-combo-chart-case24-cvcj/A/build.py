# Build A, step 2 (run in A/ after build.js).
# 1. The deck's own frame (footer texts, page number, right-edge mark) from objstore.frame_object.
# 2. The title rule: slide 4 has it only inside its screenshot picture; the same deck's slide 10 stores it as a
#    shape (case24-cvcj-010, part 22), placed as is at its own position.
# 3. Slide 4's stored object case24-cvcj-004, original colours and fonts, without its part 1 (a screenshot of the
#    whole slide: a picture of the slide is not allowed) and without the OCR text pieces and dashed lines that only
#    made sense on top of that picture (the right-hand table, the mode-types text). Kept: the two native charts
#    (004c1 / 004c2 are the same charts, here placed inside their slide object), their captions, the panel
#    headings, the dashed call-out box and its texts, the centre divider.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2024-CVCJ-JORU-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5
own = lambda o: tuple(v / EMU for v in o["bbox"])

O.place(OUT, 1, O.frame_object(DECK, 4, "case24-cvcj"), (0, 0, SW, SH), STORE, layer="back")
rule = O.element(O.get(STORE, "case24-cvcj-010"), 22)
O.place(OUT, 1, rule, own(rule), STORE, colours="original", fonts="original")

obj = O.get(STORE, "case24-cvcj-004")
PICTURE = [1]
TABLE_PIECES = [4, 5, 6, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 22, 23, 24, 27, 28, 29, 30, 31, 32, 41, 45, 46]
MODE_TEXT_PIECES = [25, 26]          # "Community care", "Institutional care": fragments of a line kept in the picture
obj = O.drop(obj, PICTURE + TABLE_PIECES + MODE_TEXT_PIECES)
# The call-out's dash bullets and its word "Large" were in the picture. Refilling "market" as "- Large market"
# (set_texts fixed=) grows that box rightwards from where "market" stood, across the call-out's dashed edge and the
# centre divider; no store tool moves one text box inside an object, so the call-out's texts stay as stored.
O.place(OUT, 1, obj, own(obj), STORE, colours="original", fonts="original")
print("placed", obj["id"])
