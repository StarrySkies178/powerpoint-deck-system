# H06 Build B, step 2: the slide's own stored map (map-008), refilled and shaded by tier.
# One item fewer: Nanhui is shown merged into Pudong (its label slot emptied, both shapes in Pudong's tier colour).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
obj = O.get(STORE, "map-008")
# shape indices (O.elements): 2 centre, 5 Songjiang, 7 Minhang, 9 Jiading, 10 Baoshan, 11 Pudong, 12 Nanhui
obj = O.recolour_elements(obj, [2, 7, 11, 12], "accent1")      # >= 40 stores
obj = O.recolour_elements(obj, [5, 9, 10], "accent2")          # 20-39 stores
# set_texts reading order: Chongming, Baoshan, Jiading, centre, Pudong, Qingpu, Minhang, Nanhui, Songjiang, Fengxian, Jinshan
texts = ["崇明 6", "宝山 31", "嘉定 24", "市区 58", "浦东 72", "青浦 15", "闵行 43", "",
         "松江 28", "奉贤 11", "金山 8"]
X, Y, W, H = obj["bbox"]
r = O.place(os.path.join(HERE, "candidate.pptx"), 1, obj, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, texts=texts, colours="original")
print("placed map-008", r)
