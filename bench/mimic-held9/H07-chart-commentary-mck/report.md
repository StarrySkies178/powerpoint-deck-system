A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Placed objects (A):
- Frame: frame_object(conv pptx, 282, "mck") at its own size, layer="back", colours/fonts "original" ("Unit of measure", footnote, "282"); title from L.start({deckFrame: true}) with the measured profile (9.80 x 7.35 in, 19 pt bold black Arial).
- mck-282: explode, drop its 4 empty OLE graphicFrames, set_texts (4x "Text" + 16 labels), placed at scale 1, colours/fonts "original".
- mck-282c1..c4 (vectorised charts) as is into their OLE frames' boxes, place(..., colours/fonts "original", scale_text=False).
- A matches almost exactly (~2.2% pixels differ). Nothing redrawn. The footnote renders "*  [tab]  Footnote" instead of "*Footnote" (tab stops and text identical to the source XML; the original's .ppt import handles tabs differently).

B (one item fewer: 3 panels): title "CLOUD SPENDING BY REGION, 2021-24", unit "Public cloud spend*, USD billions", panels North America / Europe / Asia-Pacific, years 2021-2024, new values, footnote and source. Frame refilled with set_texts; mck-282 exploded, OLE frames and the 4th panel's parts dropped, filled; 3 panels centred on the old span (dx 1.16 in). Charts c1-c3 re-valued with set_bar_values(bars, vals, old_values=[30,40,50,60], labels=...), keeping the 0-60 scale.
- set_bar_values ungroups and re-measures the chart's box; placed into the frame box, shorter charts were stretched and re-centred and baselines no longer lined up. Fixed by computing the placement box in build.py (arithmetic on the place box only, no XML edits).
- B's value labels lose the spread-digit look (ungrouped): plain 12 pt Arial.

## Tool gaps (none blocked a build)
1. swap(obj, i, get("mck-282c1")) into the exploded graphicFrame fits the chart but scales its type by 0.58 (12 pt labels to 7 pt). Used drop + place(scale_text=False) instead.
2. mck-282cN bboxes are in the vectoriser's 16:9 preview page, not slide coordinates; after set_bar_values (ungroup, re-measure) no tool maps the result back to the slide. An option to keep the stored box after re-valuing would remove the arithmetic in B.

## deck_lint
- A: 4 E (house style: 9.80 x 7.35, title 19 pt, black, left 0.13 in: the source's own), 8 W.
- B: 4 E, 2 W.
