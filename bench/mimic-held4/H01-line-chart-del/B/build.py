# Build B: the same stored object (del-078) refilled: new chart titles, new source line, new data in both native
# charts (one more category: 8 years instead of 7 points), new series names; deck frame as in A.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
inch = lambda bb: tuple(v / EMU for v in bb)

frame = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 78, "del")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

years = [str(y) for y in range(2019, 2027)]                      # 8 categories (A: 7)
obj = o.get(STORE, "del-078")
obj = o.set_chart_data(obj, years, [("Online", [12, 18, 27, 36, 44, 58, 71, 84]),
                                    ("Retail", [48, 50, 46, 47, 45, 43, 41, 38]),
                                    ("Wholesale", [30, 28, 31, 25, 24, 22, 20, 19])], chart="chart1")
obj = o.set_chart_data(obj, years, [("Online", [20, 26, 35, 49, 62, 70, 78, 90]),
                                    ("Retail", [65, 63, 60, 52, 50, 47, 44, 40]),
                                    ("Wholesale", [15, 17, 16, 18, 21, 19, 22, 24])], chart="chart2")
# set_texts in reading order: the right chart's title, then the source line
obj = o.set_texts(obj, ["Customers, thousand", "Source: Company reports 2019-2026; team analysis"])
o.place(OUT, 1, obj, inch(obj["bbox"]), STORE, colours="original", fonts="original")

t = o.set_texts(o.drop(o.get(STORE, "del-078"), [0, 1, 3]), ["Revenue by channel, EUR m"])
x, y, w, h = t["bbox"]
o.place(OUT, 1, t, inch((396875, y, w, h)), STORE, colours="original", fonts="original")
