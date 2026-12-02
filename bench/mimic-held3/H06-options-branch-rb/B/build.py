# H06 build B: same design, new content, one box fewer (the left column keeps one option box instead of two).
# Frame: the deck's own (slide 116). Object: rb-116, count changed with extend, refilled with set_texts.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
SW, SH = 9907588 / E, 6858000 / E
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 116, "rb")
print(o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back"))
ob = o.get(STORE, "rb-116")
# left column = elements 10 (upper box) and 9 (lower box); keep one. strict=True refuses (boxes differ in height
# by 0.08 in, "not a regular row/column"); strict=False is the tool's own option for this, result checked on the render.
ob = o.extend(ob, 1, indices=[10, 9], strict=False)
ob = o.set_texts(ob, [
    # a header paragraph is given as runs: the stored header is "    " (plain) + title (underlined), run k keeps run k's format
    [["    ", "投资阶段"], " 成长期项目", " Pre-IPO 轮次"],      # top left
    [["    ", "退出路径"], " 科创板上市", " 产业并购"],           # top right
    "核心策略",                                                # label on the up arrow
    ["重点行业", " 先进制造与新能源"],                         # left box (the only one left; its header is one run)
    [["    ", "合作伙伴"], " 地方政府引导基金"],                # right upper box
    None, None, None,                                          # empty helper boxes under the arrow: left as drawn
    [["    ", "资金来源"], " 险资与银行理财"],              # right lower box
    "建议: 聚焦成长期, 分三年部署",                         # red conclusion box
])
x, y, w, h = [v / E for v in ob["bbox"]]
print(o.place(OUT, 1, ob, (x, y, w, h), STORE, colours="original", fonts="original"))
