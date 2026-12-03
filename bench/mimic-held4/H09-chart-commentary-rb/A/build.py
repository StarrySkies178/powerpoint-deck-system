# H09 build A: copy of Roland Berger modules slide 414, all from the store (run after build.js, cwd = A/).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400
inch = lambda b: tuple(v / EMU for v in b)

# 1. the deck's own frame (logo, rules, footer, page number), behind everything
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 414, "rb")
o.place(OUT, 1, fr, (0, 0, 10.835, 7.5), STORE, layer="back")

# 2. the slide's text layer: titles, rules, "100% = xxxx" and the five labels per pie, at its own place (scale 1)
base = o.get(STORE, "rb-414")
TM = ["Title", "Measure"]                     # paragraph 2 keeps the slot's own bold
texts = [TM] * 3 + ["Label 4"] * 3 + ["Label 3"] * 3 + ["Label 5"] * 3 + ["Label 2"] * 3 + ["Label 1"] * 3
o.place(OUT, 1, base, inch(base["bbox"]), STORE, texts=texts, colours="original", fonts="original")

# 3. the three pies (vectorised from the embedded charts). Their own label slots (parts 10-13) stay empty in the
#    source slide's picture, the labels being rb-414's; they are taken out, and each pie is placed where the
#    original draws it (measured on original-1920.png).
PIES = [(1.202, 3.527, 1.552, 1.439), (4.599, 3.527, 1.552, 1.439), (8.059, 3.527, 1.552, 1.439)]
for k, box in zip(("rb-414c1", "rb-414c2", "rb-414c3"), PIES):
    pie = o.drop(o.get(STORE, k), [10, 11, 12, 13])
    # scale_text=False: the stored group is the chart's preview enlarged x2.18 with its type at true size (13.5 pt);
    # scaling the type with the stored box would shrink the numbers to the 8 pt floor.
    o.place(OUT, 1, pie, box, STORE, colours="original", fonts="original", scale_text=False)
print("ok", OUT)
