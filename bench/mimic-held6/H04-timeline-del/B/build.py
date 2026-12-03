# H04-timeline-del, build B: deck frame (back) + del-199 with its 7th milestone dropped (dot, triangle, icon, label,
# number) via objstore.drop(respace=True), then refilled with set_texts. Original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

frame = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 199, "del")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "del-199")
# parts of milestone 07: Oval 28, Isosceles Triangle 34, Picture 5, Rectangle 47 (label), TextBox 53 (number)
obj = o.drop(obj, [9, 15, 19, 28, 34], respace=True)
obj = o.set_texts(obj, [
    "Six steps from first close to platform",
    "11", "First close",
    "13", "Fund I final",
    "15", "Asia office",
    "18", "Fund II final",
    "21", "Co-invest arm",
    "24", "Platform",
    "Seed years",
    "Next: Fund IV",
])
box = tuple(v / EMU for v in obj["bbox"])
o.place(OUT, 1, obj, box, STORE, colours="original", fonts="original")
print("placed", obj["id"], "at", [round(v, 3) for v in box])
