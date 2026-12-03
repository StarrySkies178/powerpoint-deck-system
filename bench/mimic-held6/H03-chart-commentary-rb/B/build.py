# H03 build B: the slide object with its middle right panel and straight connector dropped, new box texts,
# placed behind the native charts, then the deck frame behind everything (run after build.js, cwd B/).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); REF = "/tmp/conv/Roland-Berger-modules.pptx"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = o.EMU; W, H = 10.835, 7.5
inch = lambda bb: tuple(v / E for v in bb)

obj = o.ungroup(o.get(S, "rb-420"))
# parts after ungroup: 0-2 right panels (top, middle, bottom), 3 left box, 4 its title, 5-7 connectors
# (5 to the top panel, 6 straight to the middle one, 7 to the bottom one): drop the middle panel and its connector
obj = o.drop(obj, [1, 6], respace=True)
obj = o.explode(obj)
ole = [e["i"] for e in o.elements(obj) if e["kind"] == "graphicFrame"]   # the empty chart frames of the panels
obj = o.drop(obj, ole)
obj = o.set_texts(obj, [["Europe", "Revenue and EBITDA"], ["Group", "Revenue and EBITDA"], ["Asia", "Revenue and EBITDA"]])
print("rb-420", o.place(OUT, 1, obj, inch(obj["bbox"]), S, colours="original", fonts="original", layer="back"))
fr = o.frame_object(REF, 420, "rb")
o.place(OUT, 1, fr, (0, 0, W, H), S, keep_aspect=False, colours="original", fonts="original", layer="back")
