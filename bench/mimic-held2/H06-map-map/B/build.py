# Build B: the same stored map (map-009), labels refilled with invented store counts, 12 territories instead of 13
# (Tanggu and Hangu shown as one territory, "滨海"), territories with 10+ stores recoloured to the deck's main colour.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
m = o.get(STORE, "map-009")
# slot order (o.slots): 蓟县 宝坻区 武清区 宁河县 北辰区 汉沽区 天津市 西青区 东丽区 塘沽区 津南区 静海县 大港区
# v2.135 (fix B3): one territory fewer through the store: 汉沽 is merged into 塘沽 (one "滨海" area), its label and
# city dot removed; the old way (an emptied label slot) is gone
kids = list(o._frag(m)); labs = [i for i, e in enumerate(kids) if o._text(e)]
m = o.extend(m, len(labs) - 1, indices=[i for i in labs if o._text(kids[i]) != "汉沽区"] + [i for i in labs if o._text(kids[i]) == "汉沽区"])
labels = ["蓟州 4", "宝坻 6", "武清 11", "宁河 3", "北辰 9", "市区 24", "西青 12", "东丽 8",
          "滨海 15", "津南 7", "静海 5", "大港 6"]
m = o.set_texts(m, labels)
# region shapes (top-level index): 9 武清, 14 西青, 12 市区, 2 塘沽, 11 汉沽 -> 10 stores or more
m = o.recolour_elements(m, [9, 14, 12, 2, 11], "accent1")
x, y, w, h = [v / EMU for v in m["bbox"]]
out = os.path.join(HERE, "candidate.pptx")
print(o.place(out, 1, m, (x, y, w, h), STORE, colours="original", fonts="original", layer="back"))
