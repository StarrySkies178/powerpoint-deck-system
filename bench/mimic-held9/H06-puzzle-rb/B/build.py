import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
from pptx import Presentation
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
EMU = 914400
out = "candidate.pptx"
pr = Presentation(out); SW, SH = pr.slide_width / EMU, pr.slide_height / EMU
fr = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 399, "rb")
o.place(out, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, colours="original", fonts="original", layer="back")
obj = o.get(STORE, "rb-399")
# the object has no slots; its five labels are fixed texts (fixed_texts order: TL, TR, centre, BL, BR)
obj = o.set_texts(obj, [], fixed={0: "客户体验", 1: "数据平台", 2: ["数字化转型", "路线图"], 3: "组织能力", 4: "流程自动化"})
# one item fewer / more: extend(obj, 3|5) raises NeedsGenerator (puzzleGrid, another form); see the report
x, y, w, h = [v / EMU for v in obj["bbox"]]
k = SW / (obj["src_slide"][0] / EMU)
o.place(out, 1, obj, (x * k, y * k, w * k, h * k), STORE, colours="original", fonts="original")
