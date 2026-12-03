# H09 build B: the same design with new content and one panel fewer (2 pies instead of 3), from the same objects.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400

# 1. the deck's own frame
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 414, "rb")
o.place(OUT, 1, fr, (0, 0, 10.835, 7.5), STORE, layer="back")

# 2. rb-414 with its third panel taken out (parts 14-20 and its rule 23; extend(obj, 2) refuses: NeedsGenerator)
base = o.drop(o.get(STORE, "rb-414"), [14, 15, 16, 17, 18, 19, 20, 23])
# centre the pair where the three panels were centred (scale 1)
full = o.get(STORE, "rb-414")["bbox"]
cx = (full[0] + full[2] / 2) / EMU
X, Y, W, H = [v / EMU for v in base["bbox"]]
x0 = cx - W / 2; dx = x0 - X
texts = [["Revenue 2025", "by country, %"], ["Headcount 2025", "by function, %"],   # title / bold measure
         "Other", "Other",                 # top wedge (10)
         "Benelux", "Support",               # upper-left wedge (10)
         "Germany", "Production",          # right wedge (45)
         "Austria", "Service",               # lower-left wedge (15)
         "France", "Sales"]                # bottom wedge (20)
base = o.set_texts(base, texts, fixed={0: "100% = EUR 2,350 m", 1: "100% = 1,180 FTE"})
o.place(OUT, 1, base, (x0, Y, W, H), STORE, colours="original", fonts="original")

# 3. the two pies (vectorised): shares cannot change (no store tool redraws the wedges), so the new data keeps
#    the 45/20/15/10/10 split; their empty label slots go, as in A.
for k, (px, py) in zip(("rb-414c1", "rb-414c2"), ((1.202, 3.527), (4.599, 3.527))):
    pie = o.drop(o.get(STORE, k), [10, 11, 12, 13])
    o.place(OUT, 1, pie, (px + dx, py, 1.552, 1.439), STORE, colours="original", fonts="original", scale_text=False)
print("ok", OUT)
