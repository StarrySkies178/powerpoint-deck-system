# Build A: deck frame (logo, rule, footer, notes/source, tentative legend) + stored object atk-014 at scale 1.
import sys, os
sys.path.insert(0, os.path.abspath("../../../../Generators"))
import objstore as S
ST = os.path.abspath("../../../../Objects/store"); OUT = "candidate.pptx"; EMU = 914400
fr = S.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 14, "atk")
S.place(OUT, 1, fr, (0, 0, 10, 7.5), ST, layer="back")
o = S.get(ST, "atk-014")
x, y, w, h = [v / EMU for v in o["bbox"]]
r = S.place(OUT, 1, o, (x, y, w, h), ST, colours="original", fonts="original")
print(r)
