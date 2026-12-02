A: built
B: built (count change only as a merge of labels, see Tool gaps)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

## Objects placed
- map-009 (the slide's Tianjin map, 46 shapes: 18 district outlines and pieces, inset silhouette, 14 ovals, 13 label slots), both builds, objstore.place at its source position (2.41, 0.37, 6.79, 6.98 in, scale 1), colours="original", fonts="original", layer="back". A as is; B refilled with set_texts (13 slots), districts with 10+ stores recoloured with recolour_elements([9, 14, 12, 2, 11], "accent1") (the deck's 99CC00).
- Frame: frame_object("Templates/Maps-world-US-China.pptx", 9, "map") raises ValueError (no frame): the slide has no logo, rule, footer or page number, so none was needed.
- Title from the harness with a profile from scripts/make_style_profile.py (case folder; title box set by hand to x 1.07, top 0.35 in; B's copy 7 in wide).
- Redrawn by hand: nothing.

## Build A
Matches the original side by side: title box within 1 px, map within 2 px, 0.56% of pixels differ by more than 60 grey levels (1280 px).

## Build B
New title "2026年各片区门店数量（示例）", labels "name + store count"; one item fewer as 12 territories: the 汉沽 slot emptied, 塘沽 + 汉沽 shown as one "滨海 15", both highlighted; five regions in the deck's green. The 汉沽 oval stays as a dot in the green region.

## deck_lint
With the case profile: A 0 E / 3 W (topic title, empty, thin: the original's own); B 0 E / 8 W (5 "tight" on wrap-none one-line labels, accent, empty, thin). House style: 7 E each (4:3, YaHei, title format), expected for this deck.

## Tool gaps
- extend(map-009, 12) and extend(map-009, 14): NeedsGenerator "map: layout not a regular row/column -> build by hand (no generator for this tag)". No store tool adds or removes a territory with its label and oval. B's count change is a label merge; the map still draws 13 districts. Partly blocks B.
