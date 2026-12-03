# H06-temple-rb, build B: deck frame + rb-400 with new content; the business-unit row cut from 6 to 5 with extend().
import sys, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as O
S = os.path.join(ROOT, "Objects/store"); EMU = 914400
base, out = os.path.join(HERE, "base.pptx"), os.path.join(HERE, "candidate.pptx")
shutil.copy(base, out)
SW, SH = 9907588 / EMU, 6858000 / EMU
fr = O.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 400, "rb")
fr = O.set_texts(fr, [], fixed={"400": "12"})                  # the page number of this (new) slide
O.place(out, 1, fr, (0, 0, SW, SH), S, layer="back", colours="original", fonts="original", out_path=out)
src = O.get(S, "rb-400")
obj = O.extend(src, 5, indices=[10, 13, 16, 19, 27, 24])     # the unit roofs: 6 business units -> 5
units = ["整车", "部件", "出行", "金融", "海外"]
fixed = {1: ["使命Mission", "让每一次出行更安心"],
         3: "成为亚洲领先的智能出行企业",
         4: ["三", "年", "规", "划"],
         5: "集团战略",
         6: ["市场洞察", "－行业趋势", "－客户需求"],
         7: ["目标客群", "－家庭用户", "－车队客户", "－华东区域"],
         8: ["竞争优势构建", "－智能平台", "－服务网络"],
         9: ["推进阶段", "－2025试点", "－2027推广"],
         10: ["财务目标", "－收入80亿", "－净利率12%", "－ROE 15%", "－现金流10亿"],
         16: "板块战略", 17: "数字化、人才培养、供应链……", 18: "支撑战略"}
fixed.update({11 + i: u for i, u in enumerate(units)})
obj = O.set_texts(obj, [""], fixed=fixed)                    # slot 0: the "..." under the first unit, emptied
x, y, w, h = [v / EMU for v in src["bbox"]]
O.place(out, 1, obj, (x, y, w, h), S, colours="original", fonts="original", out_path=out)
os.remove(base)
