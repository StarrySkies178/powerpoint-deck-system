# H06-map-map, build A: the slide's stored map (map-011) placed as is, at its own size and position, in its
# original colours and fonts. Run after build.js, with A/ as working directory.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); E = 914400
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
m = o.get(S, "map-011")
box = tuple(v / E for v in m["bbox"])
o.place(out, 1, m, box, S, colours="original", fonts="original")
