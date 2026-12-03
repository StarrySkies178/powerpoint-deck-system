# H09 build A: place the deck's frame, the slide's own object (labels, column headers, rules) and its three
# vectorised charts, all with their original colours and fonts, at the source slide's positions.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
CONV = os.environ.get("CONV", "/tmp/conv"); EMU = 914400
SW, SH = 8959850 / EMU, 6721475 / EMU

fr = o.frame_object(os.path.join(CONV, "McKinsey-frequently-used.pptx"), 274, "mck")
# the footnote's tabs (from the .ppt's conversion) land at the indent's tab stops in LibreOffice: "*" and "Footnote"
# 1 in apart; one tab each keeps "*Footnote" at the indent and "Source" next to "Source:", as the slide shows them
fr = o.set_texts(fr, [], fixed={"* Footnote\nSource: Source": ["\t*Footnote", "Source:\tSource"]})
print(o.place(OUT, 1, fr, (0, 0, SW, SH), S, layer="back"))

main = o.get(S, "mck-274")
main = o.set_texts(main, ["Text", "Text", "Text", "Label 1",
                          [["Label", " ", "2"]], [["Label", " ", "3"]], [["Label", " ", "4"]], [["Label", " ", "5"]]])
x, y, w, h = [v / EMU for v in main["bbox"]]
print(o.place(OUT, 1, main, (x, y, w, h), S, colours="original", fonts="original"))

# the three OLE chart frames of slide 274 (positions from the source deck)
for cid, fx in (("mck-274c1", 1.825), ("mck-274c2", 4.393), ("mck-274c3", 6.962)):
    ch = o.get(S, cid)
    # scale_text=False: the vectorised chart's group is stored at 1.31x its drawn size (ext vs chExt) while its
    # text is at the drawn size, so place() would shrink the 15.7 pt numbers to 12 pt
    print(o.place(OUT, 1, ch, (fx, 1.889, 2.387, 4.043), S, colours="original", fonts="original", scale_text=False))
