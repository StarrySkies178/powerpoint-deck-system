# H06-temple-rb, build A: deck frame + the slide's stored object rb-400 at its own place, original colours and fonts.
import sys, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as O
S = os.path.join(ROOT, "Objects/store"); EMU = 914400
base, out = os.path.join(HERE, "base.pptx"), os.path.join(HERE, "candidate.pptx")
shutil.copy(base, out)
SW, SH = 9907588 / EMU, 6858000 / EMU
fr = O.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 400, "rb")
O.place(out, 1, fr, (0, 0, SW, SH), S, layer="back", colours="original", fonts="original", out_path=out)
obj = O.get(S, "rb-400")
obj = O.set_texts(obj, ["..."])                               # its one slot: the "..." on the first unit
x, y, w, h = [v / EMU for v in obj["bbox"]]
O.place(out, 1, obj, (x, y, w, h), S, colours="original", fonts="original", out_path=out)
os.remove(base)
