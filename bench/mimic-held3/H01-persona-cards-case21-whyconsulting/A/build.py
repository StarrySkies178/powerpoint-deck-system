# Build A, step 2 (run in A/): the deck's own frame, then the slide's stored object, at its own place and size,
# with its original colours and fonts.
# The frame is one object, but on slide 7 its parts sit at two depths: the footer rule and source line run under the
# grey KPC panel, the traced logo (bottom right) lies on top of it. So the frame is placed piece by piece with
# objstore.element(): the logo pieces on top, everything else at the back, each at its own position and size.
import sys, os
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators")); import objstore as o
STORE = os.path.join(HELD, "Objects/store"); EMU = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
REF = os.path.join(HELD, "Templates/Case-2021-WhyConsulting-Pagoda-rebuilt.pptx")

fr = o.frame_object(REF, 7, "case21-whyconsulting")
logo = [e["i"] for e in o.elements(fr) if e["bbox"][0] > 10.9 * EMU and e["bbox"][1] > 7.2 * EMU]
back = [e["i"] for e in o.elements(fr) if e["i"] not in logo]
for i in reversed(back):          # layer="back" each time: placing in reverse keeps the frame's own order
    p = o.element(fr, i); o.place(OUT, 1, p, tuple(v / EMU for v in p["bbox"]), STORE, layer="back")
obj = o.get(STORE, "case21-whyconsulting-007")
print("slide object", o.place(OUT, 1, obj, tuple(v / EMU for v in obj["bbox"]), STORE, colours="original", fonts="original"))
for i in logo:
    p = o.element(fr, i); o.place(OUT, 1, p, tuple(v / EMU for v in p["bbox"]), STORE, layer="top")
print("frame pieces:", len(back), "back,", len(logo), "logo on top")
