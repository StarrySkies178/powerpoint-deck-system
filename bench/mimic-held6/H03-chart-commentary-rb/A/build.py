# H03 build A: place the deck frame and the slide's stored objects (run after build.js, cwd A/).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); REF = "/tmp/conv/Roland-Berger-modules.pptx"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = o.EMU; W, H = 10.835, 7.5
inch = lambda bb: tuple(v / E for v in bb)

# 1. the deck's own frame (logo, rule, footer, page number)
fr = o.frame_object(REF, 420, "rb")
o.place(OUT, 1, fr, (0, 0, W, H), S, keep_aspect=False, colours="original", fonts="original", layer="back")

# 2. the slide object: four framed boxes with "Title / Measure" and the three connectors. Its three right boxes
#    hold empty chart frames (parts 2, 5, 8 after explode): their boxes are kept, the frames dropped, and the
#    vectorised charts placed into them (swap() would shrink the charts' type to 3.4 pt, see report)
obj = o.explode(o.get(S, "rb-420"))
els = o.elements(obj)
frames = [inch(els[i]["bbox"]) for i in (2, 5, 8)]
obj = o.set_texts(obj, [["Title", "Measure"]] * 4)
obj = o.drop(obj, [2, 5, 8])
print("rb-420", o.place(OUT, 1, obj, inch(obj["bbox"]), S, colours="original", fonts="original"))

# 3. the charts, at the size their stored type is meant for (scale_text=False)
for cid, box in zip(("rb-420c1", "rb-420c2", "rb-420c3"), frames):
    print(cid, o.place(OUT, 1, o.get(S, cid), box, S, scale_text=False, colours="original", fonts="original"))
# the left chart has no chart frame in the stored object: its box is measured from the original picture
# (axis 1.225-4.63 in across, 3.256-4.77 in down)
print("rb-420c4", o.place(OUT, 1, o.get(S, "rb-420c4"), (0.674, 2.981, 4.307, 2.279), S, scale_text=False, colours="original", fonts="original"))
