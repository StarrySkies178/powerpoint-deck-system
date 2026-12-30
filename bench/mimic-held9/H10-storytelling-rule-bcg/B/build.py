# H10 B: the deck frame and the slide's own stored object (bcg-022), refilled with new content;
# the Outlook panel's bottle row extended from 5 to 6 bottles (one item more).
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
E = 914400
fr = o.frame_object(os.path.join(CONV, "BCG-writing-clear-slides.pptx"), 22, "bcg")
fr = o.set_texts(fr, [], fixed={"22": "7"})          # page number of the new slide
o.place(OUT, 1, fr, (0, 0, fr["src_slide"][0] / E, fr["src_slide"][1] / E), STORE, layer="back")

obj = o.get(STORE, "bcg-022")
obj = o.drop(obj, [3])                                # title goes into the frame's title placeholder (build.js)
assert o._text(o._frag(obj)[5]) == "Drivers"
obj = o.clone_parts(obj, {5: (0, (5262480 - 3924360) / E)}, texts={5: "Evidence"})   # the 4th row label (see A)
# Growth panel: bottles (groups) with their yellow fills, 5 -> 6
f = o._frag(obj)
grow = [i for i, el in enumerate(f) if el.tag.endswith("grpSp") and o._xfrm(el)[0] > 7.5 * E]
assert len(grow) == 5, grow
obj = o.extend(obj, 6, indices=grow, columns=True)
obj = o.set_texts(obj, ["X", "X", "X"], fixed={
    "China market potential": "India market potential",
    "Parameters": "Inputs",
    "Volume": "Units", "Revenue": "Value", "Growth": "Outlook",
    "# of babies": "# of births", "% on BF": "% on IF", "Average consumption": "Daily intake",
    "Average price by product type": "Average price by pack size", "Weighted volume": "Mixed volume",
    "Future trend of parameters": "Forecast of each input",
    "Birth rate\nPopulation\nGeography": ["Fertility rate", "Urban share", "Region"],
    "Income\nAge of baby\nUsage behavior": ["Household income", "Infant age", "Feeding habits"],
    "Product by stage\nManufacturer ownership\nPackage type": ["Pack size", "Brand owner", "Retail channel"],
    "Share": "Price tier",
    "Birth growth rate\nBF usage trend\nPrice trend": ["Birth trend", "IF adoption trend", "Price inflation", "Income growth"],
    "Statistics Bureau\nConsumer research\nDesk research\nERC report\nCompetitive interviews":
        ["Census of India", "Mother survey", "Desk research", "Trade press"],
    "Store checks\nTrade interviews": ["Retail audits", "Pharmacy interviews"],
    "Consumer research\nCross-country comparison\nStatistics Bureau\nCompetitive analysis":
        ["Mother survey", "Peer-market benchmarks", "Census of India"],
})
x, y, w, h = [v / E for v in obj["bbox"]]
o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed", obj["id"], [round(v, 2) for v in (x, y, w, h)])
