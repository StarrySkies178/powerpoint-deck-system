# H09 build B: the same stored object and deck frame, refilled: new texts, new bar lengths, one year fewer
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2017-LittleBoat-GREE-digital.pptx")
EMU = 914400
cand = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")

# deck frame: grey footer band, lower chart's category labels and the source line
fr = O.frame_object(DECK, 5, "case-littleboat-gree")
fr = O.set_texts(fr, [], fixed={0: ["Below 3000\t3000-5000\t5000-8000\tAbove 8000\tIgnore price", "",
                                    "Source: CHEAA survey, GfK Analysis, Little Boat Analysis"]})
SW, SH = fr["bbox"][2] / EMU, fr["bbox"][3] / EMU
O.place(cand, 1, fr, (0, 0, SW, SH), STORE, layer="back", colours="original", fonts="original")

obj = O.explode(O.get(STORE, "case-littleboat-gree-005"))   # bars sit in groups: one part each
obj = O.set_texts(obj, [], fixed={
    0: "Market Analysis: Customers",
    1: "Urban and rural households spend more on home appliances every year",
    2: ["Young buyers who want comfort at home are the main smart-home consumers.", "Year 2012\tYear 2018"],
    7: ["Urban family appliance spend Rural family appliance spend", "25"],
    13: "Under 35s: 12%  Young families: 14%",
    14: "Under 35s: 22%  Young families: 20%",
    25: "The share of each buyer group in appliance spending",
    26: "2010\t2012\t2014\t2016",
    27: "Under 35s\tYoung families\tRetirees",
    28: "Students",
    29: "3",
    30: "Buyers weigh energy saving above price when choosing an air conditioner",
    # 31 (the lower legend "2013 / 2017") is left as it is: set_texts joins two year paragraphs into one number (Tool gaps)
    33: [["smart-home buyers", ": households with two or more connected appliances who plan to buy higher-end models."],
         "According to industry surveys, they will drive most of the growth in appliance spending to 2020."],
})
# upper chart: urban (grey) and rural (red) bars per year, on the old scale (0-35 axis)
up_bars = [9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
up_old = [16, 4, 19, 5, 25, 7, 30, 9, 34, 11]
up_new = [13, 3, 18, 6, 25, 8, 29, 12, 0, 0]   # 2014 urban stays 25: its value label is paragraph 2 of the legend box, which set_bar_values cannot move (Tool gaps)
obj = O.set_bar_values(obj, up_bars, up_new, old_values=up_old, labels=up_new)
# lower chart: 2014 (grey) and 2018 (red) shares by price band, on the old scale (0-30% axis)
lo_bars = list(range(55, 65))
lo_old = [21, 11, 24, 17, 12, 20, 22, 26, 21, 27]
lo_new = [26, 13, 22, 18, 15, 21, 19, 25, 18, 23]
obj = O.set_bar_values(obj, lo_bars, lo_new, old_values=lo_old, labels=lo_new)
# one year fewer: the last group (bars 17, 18 and their value labels 20, 24) leaves the upper chart
obj = O.drop(obj, [17, 18, 20, 24], respace=True)
x, y, w, h = [v / EMU for v in obj["bbox"]]
O.place(cand, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed frame + case-littleboat-gree-005 (refilled)")
