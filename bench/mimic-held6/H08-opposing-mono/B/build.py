# Build B: same design as A (deck frame of mono slide 62 + stored object mono-062, source colours and fonts),
# new content: the frame's texts refilled through set_texts(fixed=...), the two arrow labels through the slots,
# and the footnote block one line longer (two footnotes + source instead of one footnote + source).
# The arrows stay two: an opposing pair, and extend() cannot change a two-item object (see the report).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
from pptx import Presentation

STORE = os.path.join(ROOT, "Objects/store")
SRC = "/tmp/conv/Concept-graphics-mono.pptx"
CAND = os.path.join(HERE, "candidate.pptx")
EMU = 914400

p = Presentation(CAND); SW, SH = p.slide_width / EMU, p.slide_height / EMU
frame = O.frame_object(SRC, 62, "mono")
print(O.fixed_texts(frame))
frame = O.set_texts(frame, [], fixed={
    0: "Northwind Partners",
    1: "Portfolio strategy 2027",
    2: "Scale and focus pull the fund portfolio in opposite directions",
    3: "TWO FORCES ON THE 2027 FUND PLAN",
    4: "Last Modified: 2026-12-03  16:40",
    5: ["\t*\tBased on 38 portfolio companies held at 30 Sep 2026",
        "\t**\tExcludes the 6 exits completed in 2025 and 2026",
        "\tSource:\tLP survey 2026; fund reports; team analysis"],
    7: "12",
    8: "2026-12-03",
})
r = O.place(CAND, 1, frame, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="back")
fx, fy, fw, fh = r["box"]; k = fw / (frame["bbox"][2] / EMU)
print("frame", r)

obj = O.get(STORE, "mono-062")
x, y, w, h = [v / EMU for v in obj["bbox"]]
box = (fx + x * k, fy + y * k, w * k, h * k)
r = O.place(CAND, 1, obj, box, STORE, texts=["Scale up", "Focus in"], colours="original", fonts="original", layer="top")
print("mono-062", r)
