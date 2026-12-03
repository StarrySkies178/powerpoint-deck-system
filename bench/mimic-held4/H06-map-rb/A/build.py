# Build A: place the RB frame, the stored China map rb-433 and the vectorised rocket rb-433c1, as on slide 433.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
ST = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400; SW, SH = 9907588 / E, 7.5
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 433, "rb")
print(o.place(OUT, 1, fr, (0, 0, SW, SH), ST, layer="back"))
m = o.get(ST, "rb-433")
print(o.place(OUT, 1, m, tuple(v / E for v in m["bbox"]), ST, colours="original", fonts="original"))
r = o.get(ST, "rb-433c1")   # the rocket (OLE frame at 981000, 1347840, 1171800 x 744480 EMU on slide 433)
print(o.place(OUT, 1, r, (981000 / E, 1347840 / E, 1171800 / E, 744480 / E), ST, colours="original", fonts="original"))
