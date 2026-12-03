# H06-map-map, build B (changed content): the same stored map (map-011), exploded into its parts, one territory
# fewer (extend merges 东区 into its neighbour and removes its label), the scattered one-character labels of the
# Kowloon districts dropped, and every remaining label refilled with a district name and an invented store count.
# Run after build.js, with B/ as working directory.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); E = 914400
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
m0 = o.get(S, "map-011")

def labels(obj):
    f = o._frag(obj); kids = list(f)
    return [(i, o._text(e), tuple(round(v / E, 2) for v in o._xfrm(e))) for i, e in enumerate(kids)
            if o._text(e) and not o._filled(e) and o._xfrm(e)]
def find(obj, text, x=None):
    hits = [i for i, t, b in labels(obj) if " ".join(t.split()) == text and (x is None or abs(b[0] - x) < 0.03)]
    assert len(hits) == 1, (text, x, hits)
    return hits[0]

m = o.explode(m0)                                  # one shape per territory / label
# one item fewer: 东区 is merged into its neighbour (its label is the one dropped)
order = [i for i, t, b in sorted(labels(m), key=lambda l: (l[2][1], l[2][0])) if t != "东区"] + [find(m, "东区")]
m = o.extend(m, len(order) - 1, indices=order)
# the Kowloon labels are scattered single characters; keep one small box per district, drop the rest
drop = [find(m, "龙"), find(m, "油"), find(m, "九"), find(m, "塘", 5.19), find(m, "区", 5.22),
        find(m, "旺"), find(m, "区", 4.63), find(m, "区", 4.86)]
m = o.drop(m, drop)
new = {"北 区": "北区 14", "大埔 区": "大埔区 9", "元 朗 区": "元朗区 21", "屯 门 区": "屯门区 17",
       "荃 湾 区": "荃湾区 12", "沙田区": "沙田区 26", "葵青区": "葵青区 15", "黄大仙区": "黄大仙 11",
       "深水步区": "深水埗 13", "西 贡 区": "西贡区 10", "香港": "中西区 19", "离 岛 区": "离岛区 6",
       "南 区": "南区 8", "尖": ["油尖旺", "24"], "塘": ["", "九龙城 9"], "观": ["", "观塘 16"]}
# ("湾仔区" is a label the source slide hides under other shapes; it is left as it is)
m = o.set_texts(m, [], fixed=new)
box = tuple(v / E for v in m["bbox"])               # its own box after drop: scale 1, text as stored
o.place(out, 1, m, box, S, colours="original", fonts="original")
