# H06 build B (rebuilt by the coordinator at v2.214, as tuning: the builder's own build, build_builder.py, stopped at
# extend, a tool gap; set_bridge now covers it). The deck's frame, then bp-170 as a revenue bridge with one step
# more (4 steps instead of 3), new labels and bullet boxes.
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
# total bar 4, steps 5 6 7 (left to right), labels 11-14 (total first), step links 8 and 10, total-to-last link 9
o = O.set_bridge(o, 4, [5, 6, 7], [4, 3, 2, 1], labels=[11, 12, 13, 14], links=[8, 10], top_link=9)
ft = dict(O.fixed_texts(o, empty=True))
new = {"综合成本": "总收入", "成本": "产品收入", "投入成本": "服务收入", "机会成本": "授权收入"}
fixed = {k: new[t] for k, t in ft.items() if t in new}
# the new step's label is the one empty body the size of a label (the bars are empty too, and taller)
f = O._frag(o); slots = [tb for tb in f.iter(O.P + "txBody") if tb.getparent().find("p:nvSpPr/p:cNvPr", O.NS) is not None and tb.getparent().find("p:nvSpPr/p:cNvPr", O.NS).get("descr") == "slot"]
bodies = O._fixed_bodies(f, set(map(id, slots)), O._reading_pos, True)
for k, tb in enumerate(bodies):
    if ft.get(k) == "" and O._xfrm(tb.getparent())[3] < 0.3 * E: fixed[k] = "其他收入"
for k, t in ft.items():
    if t.startswith("费用"): fixed[k] = ["硬件", "软件"]
    elif t.startswith("管理人员"): fixed[k] = ["维保服务", "咨询服务", "培训"]
    elif t.startswith("机会成本\n"): fixed[k] = ["授权费", "品牌合作收入"]
o = O.set_texts(o, [], fixed=fixed)
O.place(cand, 1, o, [v / E for v in o["bbox"]], STORE, out_path=cand, colours="original", fonts="original")
print("placed", o["id"])
