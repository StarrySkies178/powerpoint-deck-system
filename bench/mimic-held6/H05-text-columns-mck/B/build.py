# H05 build B, step 2 (run in B/): deck frame and stored object mck-173 refilled with new content.
# A third column was wanted, but objstore.extend(mck-173, 3) raises NeedsGenerator (see the run's report), so the
# build keeps two columns and changes the number of bullets per column instead (set_texts, one paragraph per bullet).
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = "candidate.pptx"; SW, SH = 9.799, 7.351
fr = o.frame_object("/tmp/conv/McKinsey-frequently-used.pptx", 173, "mck")
fr = o.set_texts(fr, [], fixed={
    "* Footnote\nSource: Source": ["\t*\tRevenue in year 5 of operation, base case", "Source:\t\tCompany filings; Nordic Retail Index 2026; team analysis"],
    "173": "24"})
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="back")
obj = o.get(STORE, "mck-173")
x, y, w, h = [v / 914400 for v in obj["bbox"]]
o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original", texts=[
    "Organic build-out",
    "Acquisition of a local chain",
    ["Open 12 stores in Stockholm and Oslo by 2029",
     "Capex of EUR 85 million, break-even in year 4",
     "Revenue of EUR 140 million*",
     "Full control of brand and format"],
    ["Three targets screened, one shortlisted",
     "Purchase price of EUR 210 million, 9.5x EBITDA",
     "Revenue of EUR 260 million* with 38 stores"]])
