# Build B, step 2 (run in B/): same design as slide 7, new content (Maple Bakery, a bakery chain), from the same
# stored objects: the deck's frame (as in A, piece by piece so the logo stays over the KPC panel) and the slide object
# case21-whyconsulting-007 refilled with set_texts and set_chart_data. Item count: the disposable-income chart
# gets one bar fewer (4 -> 3 years; 5 bars made LibreOffice wrap the year labels). See ../report.md for what could not be changed.
import sys, os
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators")); import objstore as o
STORE = os.path.join(HELD, "Objects/store"); EMU = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
REF = os.path.join(HELD, "Templates/Case-2021-WhyConsulting-Pagoda-rebuilt.pptx")

# text boxes of the object in set_texts' reading order (25 boxes; the deck was imported from PDF, one paragraph per
# line, so new text keeps the line count and about the old line length). A list = one entry per paragraph; an inner
# list = runs, each run taking the format of the old run group at that place (grey / red emphasis / bold).
T = [
    "Typical customers of Maple Bakery",                                   # 0  left header
    "Key demand shifts",                                                   # 1  middle header
    "Key buying factors",                                                  # 2  KPC header
    "Channel: App to Counter",                                             # 3  trend A heading
    [["Product ", "Freshness"]],                                             # 4  KPC 1 heading (one paragraph: plain + bold run)
    ["Since 2022, shoppers",                                               # 5  trend A reading
     ["order in ", "the app, ", "then collect"],
     ["in store", " for bread still"],
     ["warm from ", "the oven"]],
    ["Baked on site every morning", "Same-day sell-out, no leftovers"],   # 6  KPC 1 bullets
    "Trend",                                                               # 7  persona 1 label, line 1
    "Setter",                                                              # 8  persona 1 label, line 2
    ["Order ahead", "Skip the queue at", ["pick-up ", "peak hours"]],     # 9  dashed note in trend A
    "Speed",                                                               # 10 KPC 2 heading
    [["Demand ", "for Single-Serve Portions"]],                              # 11 trend B heading
    ["Ready in under 3 minutes", ["Mobile ", "pre-orders ", "at"], "every counter"],   # 12 KPC 2 bullets
    ["Busy", "Worker"],                                                    # 13 persona 2 label
    None,                                                                  # 14 chart 1 title: chart 1 kept (report: tool gaps)
    [["Solo ", "households ", "want"],                                     # 15 trend B reading
     "single-serve buns and",
     "mini loaves",
     ["that cut waste ", "for"],
     "one-person homes"],
    "Variety",                                                             # 16 KPC 3 heading
    [["Seasonal ", "flavours rotate"], "every month", ["Local ", "fillings added"]],   # 17 KPC 3 bullets
    [["Higher ", "Spending per Store Visit"]],                               # 18 trend C heading
    "Average spend per visit",                                             # 19 chart 2 title
    [["Shoppers tend to ", "add drinks"],                                  # 20 trend C reading
     ["and snacks ", "to every ", "order"],
     "as basket sizes grow",
     "with app coupons"],
    "(RMB)",                                                               # 21 chart 2 unit
    [["Value ", "for Money"]],                                               # 22 KPC 4 heading
    ["Fair price for daily bread", "Member points on", "every purchase"],  # 23 KPC 4 bullets
    ["Silver", "Saver"],                                                   # 24 persona 4 label
]

fr = o.frame_object(REF, 7, "case21-whyconsulting")
fr = o.set_texts(fr, [], fixed={"Consumer survey": "Member survey", "Expert interview": "Store interviews"})
logo = [e["i"] for e in o.elements(fr) if e["bbox"][0] > 10.9 * EMU and e["bbox"][1] > 7.2 * EMU]
back = [e["i"] for e in o.elements(fr) if e["i"] not in logo]
for i in reversed(back):
    p = o.element(fr, i); o.place(OUT, 1, p, tuple(v / EMU for v in p["bbox"]), STORE, layer="back")

obj = o.get(STORE, "case21-whyconsulting-007")
obj = o.set_chart_data(obj, ["2018", "2020", "2022"], [("Spend", [33, 38, 46])], chart="chart2")
obj = o.set_texts(obj, T)
print("slide object", o.place(OUT, 1, obj, tuple(v / EMU for v in obj["bbox"]), STORE, colours="original", fonts="original"))
for i in logo:
    p = o.element(fr, i); o.place(OUT, 1, p, tuple(v / EMU for v in p["bbox"]), STORE, layer="top")
