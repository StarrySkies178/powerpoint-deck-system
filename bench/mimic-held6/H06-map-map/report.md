A: built
B: built (one territory fewer: 东区 merged by extend)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
10 x 7.5 in slide, title 香港地图 (28 pt, black, not bold, YaHei); map-011 as is at its own box (1.21, 1.58, 8.39 x 5.79 in), original colours and fonts; all native shapes. 3,010 of 1.23 M pixels differ from original.png at 1280 px: about 8 small district labels with padded spaces (西 贡 区, 旺/区, 塘, part of 南区 and 离岛区) sit 1 to 6 px right of the original; cause not found (switching to spAutoFit made it worse); not called a tool fault.

## B
Title 香港门店分布（家）; each label shows district and an invented store count; one territory fewer: explode, then extend(obj, 24, indices=[... 东区 last]) (map-merged mode), then drop of 8 single-character Kowloon fragments, set_texts(fixed=) on 16 labels, place at the own box, original colours and fonts. All territories share one grey, so the merge shows only as a missing label and the white border stays. 湾仔区's label (hidden under other shapes on the source) left unchanged.

## Notes
frame_object(Maps-world-US-China.pptx, 11, "map") raised "slide 11 has no frame" (the original has none); deckFrame kept so no page number is drawn. No style profile for this deck: measured with scripts/make_style_profile.py, saved as Maps-world-US-China.profile.json in A/ and B/, title box hand-set to original.json (x 0.6, text_top 0.335); B's title box 8 in wide.

## Tool gaps
None blocked a build. extend on the map as stored raised NeedsGenerator ("a map cannot gain a territory") because the labels sit inside groups; after explode it works as documented.

## deck_lint (measured profile)
A 1 E 4 W; B 1 E 4 W. The error: 宋体 (3 characters), the hidden 湾仔区 label's own font.

## Left out
B: set_texts shrank three store-count labels to 9 pt (one line); 葵青区 15 slightly touches 深水埗 13 (labels touch in the original too).
