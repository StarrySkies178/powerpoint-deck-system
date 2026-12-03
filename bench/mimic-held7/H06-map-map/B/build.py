# H06-map-map, build B: map-037 with one territory fewer (extend: Karamay's strip merged into its neighbour,
# its label removed) and every label refilled with new content (set_texts), original colours and fonts.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Maps-world-US-China.pptx")
OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400

try:                                             # slide 37 has no logo, rules or footer: frame_object says so
    fr = o.frame_object(DECK, 37, "map")
    print("frame", o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back", colours="original", fonts="original"))
except ValueError as e:
    print("no frame placed:", e)

m = o.get(STORE, "map-037")
labels = [i for i, e in enumerate(o.elements(m)) if e["text"]]
KARAMAY = next(i for i in labels if o.elements(m)[i]["text"] == "克拉玛依市")
m = o.extend(m, len(labels) - 1, [i for i in labels if i != KARAMAY] + [KARAMAY])   # 14 -> 13 items

new = {"阿勒泰地区": "阿勒泰 412万", "塔城地区": "塔城 138万", "博尔塔拉蒙古自治州": "博尔塔拉州 76万",
       "伊犁哈萨克自治州": "伊犁哈萨克州 695万", "昌吉回族自治州": "昌吉回族州 324万", "乌鲁木齐市": "乌鲁木齐 587万",
       "哈密地区": "哈密 115万", "吐鲁番地区": "吐鲁番 243万", "阿克苏地区": "阿克苏 201万",
       "克孜勒苏柯尔克孜自治州": "克孜勒苏州 54万", "巴音郭楞蒙古自治州": "巴音郭楞州 278万", "喀什地区": "喀什 436万",
       "和田地区": "和田 162万"}            # invented visitor numbers (10,000 visits), one territory fewer
old = [t for _, t in o.fixed_texts(m)]
print("labels in order:", old)
m = o.set_texts(m, [new[t] for t in old])
box = tuple(v / EMU for v in m["bbox"])
print("map", o.place(OUT, 1, m, box, STORE, colours="original", fonts="original"))
