A: built
B: built

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

## Build A (same content)
- Placed `map-008` as is (26 shapes: 11 district freeforms, outline, inset map, city marker, 11 district labels) at its source position and size (1.99, 0.42, 7.61 x 6.90 in), `place(..., colours="original")` (grey BFBFBF fills, white borders, black 16 pt labels), scale 1.
- Nothing redrawn. Title from the harness frame (`L.start`). No style profile exists for Maps-world-US-China, so build.js passes `P.useStyle()` an in-memory profile read from the picture and original.json (10 x 7.5 in, title 28 pt Microsoft YaHei, not bold, black, at 0.565 / 0.319 in). No framework file changed.
- Render vs original.png: mean absolute pixel difference 0.0006 (0-255 scale); side by side they look the same.

## Build B (changed content, same objects)
- Same object `map-008`, refilled with `set_texts` (store counts per district: "崇明 6", "浦东 72", ...) and recoloured by tier with `recolour_elements` (shapes 2, 7, 11, 12 to accent1 848484, 40+ stores; shapes 5, 9, 10 to accent2 9C9C9C, 20-39; others BFBFBF), placed with `colours="original"`.
- Title "上海门店分布"; a small 3-row legend on the left from the framework's `P.txt` and a rect (new content, not a stand-in for a failed tool).
- One item fewer: 南汇 shown merged into 浦东 (its label slot set to "", its shape given 浦东's tier colour): 10 labelled districts instead of 11.
- Fixed by hand while iterating, content only: a longer title overlapped the 崇明 island (shortened to 6 characters); "XX区 NN" labels crowded the 闵行 and 松江 borders (shortened to "XX NN"). Nothing in the stored object needed fixing.
- Known limits: the white border between 浦东 and 南汇 is still drawn (each shape keeps its outline); the emptied 南汇 label is an empty text box in the group; the 浦东 label stays at its stored position, in the north half of the merged area.

## deck_lint
Checked against the house style (the deck has no profile).
- A: 6 errors (slide size 10 x 7.5, Microsoft YaHei, title 28 pt / black / not bold / left 0.56 in: all match the reference on purpose), 2 warnings ("topic title", "thin").
- B: the same 6 errors and 9 warnings (7 "tight": label needs 0.53 in, box 0.27 in; "topic title", "thin"). The labels are single-line wrap-none boxes and render on one line with no clipping.

## Tool gaps
- None blocked A or B.
- `extend(map-008, 12)` raises NeedsGenerator "map: layout not a regular row/column -> build by hand (no generator for this tag)": a map cannot gain or lose a district or label through the store, and no call removes one element from an object. B's "one fewer" was done within the tools (`set_texts` with "" and `recolour_elements`); no XML edited, nothing redrawn.
