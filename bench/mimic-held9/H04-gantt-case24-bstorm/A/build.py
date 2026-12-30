"""H04 A: place the deck frame and the stored slide object case24-bstorm-015 at its own place, original look."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O

ST = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2024-BSTORM-DAJIA-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
SW, SH = 12191695 / EMU, 6857828 / EMU

fr = O.frame_object(DECK, 15, "case24-bstorm")
o = O.get(ST, "case24-bstorm-015")
X, Y, W, H = [v / EMU for v in o["bbox"]]
O.place(OUT, 1, o, (X, Y, W, H), ST, colours="original", fonts="original")
# the frame holds the chart's category labels TRCs / USCCs (frame_object took them as frame): placed at the back
# they sit under the panel's white fill, so the frame goes on top (its rules and footer cross no content)
O.place(OUT, 1, fr, (0, 0, SW, SH), ST, colours="original", fonts="original", layer="top")
