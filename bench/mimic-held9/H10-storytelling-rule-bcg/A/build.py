# H10 A: place the deck frame and the slide's own stored object (bcg-022) as on the source slide.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
E = 914400
# deck frame (page number "22", master shapes) behind everything
fr = o.frame_object(os.path.join(CONV, "BCG-writing-clear-slides.pptx"), 22, "bcg")
o.place(OUT, 1, fr, (0, 0, fr["src_slide"][0] / E, fr["src_slide"][1] / E), STORE, layer="back")
# the slide's object; its own title box (part 3) is left to the frame's title placeholder
obj = o.get(STORE, "bcg-022")
obj = o.drop(obj, [3])
# the "Source" row label is not in the store (extraction's INSTRUCTION list drops an unfilled box reading "Source"):
# the slide's own "Drivers" label (part 5 after the drop) repeated 1.463 in lower, where the source slide has it
assert o._text(o._frag(obj)[5]) == "Drivers"
obj = o.clone_parts(obj, {5: (0, (5262480 - 3924360) / E)}, texts={5: "Source"})
obj = o.set_texts(obj, ["X", "X", "X"])          # the three multiplication signs (slots, hint "X")
x, y, w, h = [v / E for v in obj["bbox"]]
o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed", obj["id"])
