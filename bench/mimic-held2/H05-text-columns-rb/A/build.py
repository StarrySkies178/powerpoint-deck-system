"""H05 build A, step 2 (run after build.js, with A/ as working directory).
Places the deck's own frame (logo, rule, footer, page number) and the slide's stored object rb-241
(4 header bars + 4 text boxes) at its own position and size, with its original colours and fonts."""
import os, sys
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators"))
import objstore as o

STORE = os.path.join(HELD, "Objects/store")
DECK = "/tmp/conv/Roland-Berger-modules.pptx"
OUT = "candidate.pptx"
EMU = 914400
SW, SH = 9907588 / EMU, 6858000 / EMU

frame = o.frame_object(DECK, 241, "rb")
# Tool gap (report.md): frame_object returns the footer text and the page number (elements 4, 5) with no position
# and no format, so placing the whole frame (0, 0, SW, SH) draws them as a zero-width box at the slide's top left
# corner. No store tool drops elements while keeping the rest in place, and place() cannot take the frame's
# zero-height rule or zero-width separator alone (ZeroDivisionError), so only the logo (element 0) is placed;
# rule, separator, footer text and page number are left out.
# v2.115 (fix F2): frame_object positions the footer and page number from the master, so the whole frame goes in
o.place(OUT, 1, frame, (0, 0, SW, SH), STORE, layer="back", colours="original", fonts="original")

obj = o.get(STORE, "rb-241")
X, Y, W, H = [v / EMU for v in obj["bbox"]]
texts = ["...", "...", "...", "...", "…", "…", "…", "…"]   # the slide's own text, slot by slot
o.place(OUT, 1, obj, (X, Y, W, H), STORE, texts=texts, colours="original", fonts="original")
print("placed frame + rb-241 at", (round(X, 3), round(Y, 3), round(W, 3), round(H, 3)))
