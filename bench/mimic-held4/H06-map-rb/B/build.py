# Build B: same design, new content. Each territory carries its short name (jiancheng) and an invented store count,
# one territory fewer (Ningxia merged into its neighbour by objstore.extend) and two more provinces highlighted.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
ST = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400; SW, SH = 9907588 / E, 7.5
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 433, "rb")
print(o.place(OUT, 1, fr, (0, 0, SW, SH), ST, layer="back"))

m = o.get(ST, "rb-433")
kids = list(o._frag(m))
lab = sorted([i for i, e in enumerate(kids) if o._text(e) and not o._filled(e) and o._xfrm(e)],
             key=lambda i: (round(o._xfrm(kids[i])[1] / 200000), o._xfrm(kids[i])[0]))
nx = next(i for i in lab if o._text(kids[i]) == "宁夏")
m = o.extend(m, len(lab) - 1, indices=[i for i in lab if i != nx] + [nx])      # 30 -> 29 territories
NEW = {"黑龙江": "黑 4", "吉林": "吉 3", "新疆": "新 2", "辽宁": "辽 7", "甘肃": "甘 1", "内蒙古": "蒙 2",
       "河北": "冀 9", "北京": "京 25", "青海": "青 1", "山西": "晋 3", "山东": "鲁 11", "陕西": "陕 6",
       "河南": "豫 8", "江苏": "苏 14", "西藏": "藏 0", "四川": "川 12", "湖北": "鄂 10", "安徽": "皖 5",
       "上海": "沪 21", "浙江": "浙 16", "江西": "赣 4", "贵州": "黔 2", "湖南": "湘 6", "福建": "闽 8",
       "台湾": "台 3", "云南": "滇 3", "广西": "桂 4", "广东": "粤 18", "海南": "琼 2"}
m = o.set_texts(m, [], fixed=NEW)
kids = list(o._frag(o.ungroup(m)))
def terr_under(name):          # the territory whose box holds the label's centre (smallest such box)
    lb = next(o._xfrm(e) for e in kids if o._text(e) == name); c = (lb[0] + lb[2] / 2, lb[1] + lb[3] / 2)
    hits = [i for i, e in enumerate(kids) if o._filled(e) and o._geom(e) == "custom" and o._xfrm(e)
            and o._xfrm(e)[0] <= c[0] <= o._xfrm(e)[0] + o._xfrm(e)[2] and o._xfrm(e)[1] <= c[1] <= o._xfrm(e)[1] + o._xfrm(e)[3]]
    return min(hits, key=lambda i: o._xfrm(kids[i])[2] * o._xfrm(kids[i])[3])
hl = [terr_under("粤 18"), terr_under("川 12")]
print("highlight", hl)
m = o.recolour_elements(m, hl, "accent2")
print(o.place(OUT, 1, m, tuple(v / E for v in m["bbox"]), ST, colours="original", fonts="original"))
r = o.get(ST, "rb-433c1")
print(o.place(OUT, 1, r, (981000 / E, 1347840 / E, 1171800 / E, 744480 / E), ST, colours="original", fonts="original"))
