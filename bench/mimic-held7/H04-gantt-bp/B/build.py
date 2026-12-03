# H04-gantt-bp, build B: same design, new labels, one step fewer in the second phase (3 -> 2 boxes).
# Deck frame + stored object bp-126: set_texts for the three labels, drop(respace=True) for the step.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = "candidate.pptx"
CONV = os.environ.get("CONV", "/tmp/conv") + "/BearingPoint-diagrams.pptx"
E = 914400
fr = o.frame_object(CONV, 126, "bp")
o.place(DECK, 1, fr, (0, 0, 9902825 / E, 6858000 / E), STORE, layer="back", colours="original", fonts="original")
obj = o.get(STORE, "bp-126")
obj = o.set_texts(obj, ["需 求 调 研", "试 点 上 线", "阶段成果："])
# elements(obj) 4 = last box of the second phase, 7 = the arrow into it; the remaining two close up
obj = o.drop(obj, [4, 7], respace=True)
X, Y, W, H = obj["bbox"]
o.place(DECK, 1, obj, (X / E, Y / E, W / E, H / E), STORE, colours="original", fonts="original")
print("placed frame +", obj["id"])
