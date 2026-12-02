# Build A: place the slide's own stored object and the deck's own frame, as drawn on the source slide.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
ST = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2024-BASIL-Taikang-rebuilt.pptx")
OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
fr = o.frame_object(DECK, 7, "case24-basil")
print(o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), ST, layer="back", colours="original", fonts="original"))
ob = o.get(ST, "case24-basil-007")
b = [v / E for v in ob["bbox"]]
print(o.place(OUT, 1, ob, b, ST, colours="original", fonts="original"))
