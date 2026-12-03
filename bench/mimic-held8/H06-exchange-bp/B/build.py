# H06 build B: the deck's frame, then bp-170 with one more step (extend) and new labels (set_texts fixed=...).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CONV = os.environ.get("CONV", "/tmp/conv")
cand = os.path.join(HERE, "candidate.pptx"); E = 914400
from pptx import Presentation
p = Presentation(cand); SW, SH = p.slide_width / E, p.slide_height / E
fr = O.frame_object(os.path.join(CONV, "BearingPoint-diagrams.pptx"), 170, "bp")
O.place(cand, 1, fr, (0, 0, SW, SH), STORE, out_path=cand, colours="original", fonts="original", layer="back")
o = O.get(STORE, "bp-170")
o = O.extend(o, 5, indices=[4, 5, 6, 7])     # 4 bars -> 5: raises NeedsGenerator (see report, Tool gaps)
o = O.set_texts(o, [], fixed={0: "总收入", 1: "授权收入", 2: ["授权费", "品牌合作收入"], 3: "服务收入",
                              4: ["维保服务", "咨询服务", "培训"], 5: "产品收入", 6: ["硬件", "软件"]})
O.place(cand, 1, o, [v / E for v in o["bbox"]], STORE, out_path=cand, colours="original", fonts="original")
