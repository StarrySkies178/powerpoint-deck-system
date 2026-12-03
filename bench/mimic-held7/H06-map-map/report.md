A: built
B: built (one territory fewer)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(ref "Maps-world-US-China", slide 37, title "新疆省地图", deckFrame): title measured from the source slide (28 pt, 微软雅黑, black, not bold). map-037 as is at its own bbox, scale 1, original colours and fonts (19 freeform territories with the inset, 14 labels, two rotated). Against original.png at 1280 px: mean grey difference 2.0/255, 1.7% of pixels over 40 (antialiasing). frame_object(..., 37, "map") raised "no frame": correct, the original has none.

## B
extend(m, 13, indices=[..., 克拉玛依市 last]) removed the Karamay label and merged its strip into the neighbour (14 -> 13); set_texts refilled the 13 labels with invented visitor numbers; title "新疆游客量地图".

## Gaps (no tool faults)
- extend on a map takes only the neighbour's fill; all territories are the same grey, so the merge is not visible and the strip keeps its white outline.
- Stored labels are left-aligned in boxes sized to the old text: shorter labels sit off-centre and no store tool changes alignment; B labels were chosen close to the original lengths (a first try with "博州 760" drifted left).
- The measured title box is 3.48 in wide: a longer title wrapped; shortened.

## deck_lint
House style 7 E 2 W each (the deck's own look). With the measured profile: A 0 E 3 W, B 0 E 3 W.
