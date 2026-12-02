A: built
B: built (new content; the one-item-more/fewer change is blocked, see Tool gaps)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

## Build A
- case24-cvcj-020 (whole body: 127 OCR text boxes, 6 rules, 2 dashed connectors) as is at its source position (scale 1), colours and fonts "original".
- Frame: frame_object("Templates/Case-2024-CVCJ-JORU-rebuilt.pptx", 20, "case24-cvcj") at (0, 0, 13.333, 7.5), layer="back": only the "Team: CVCJ-A" footer (no logo or page number on the slide).
- Title through the harness with a profile from scripts/make_style_profile.py (A/Case-2024-CVCJ-JORU-rebuilt.profile.json), edited by eye: title box x 0.148, y 0.309, h 0.442 in, 26 pt Arial regular black; title.rule and page null (the object carries the slide's rule; no page number).
- Nothing redrawn. Matches original.png in layout, text, sizes, colours; the rules' soft shadow is missing (effectRef idx=2 resolves against the build deck's theme).

## Build B
- Same objects; case24-cvcj-020 refilled with set_texts(obj, [], fixed={index: text}) over all 121 fixed_texts boxes: new provinces, row labels, "year 7", new numbers in every cell in the same written form.
- Title "Appendix 12: New openings" (a longer one ran into the "year 7" box).
- Count unchanged (14 province columns, 7 rows); footer still "Team: CVCJ-A" (gaps 1, 2). Run formats kept; no manual fixes.

## deck_lint
- A house style: 6 E (title format, off-palette #731B25 / #701921 from the deck's own footer), 8 W (7 margins: the source's right column runs to 13.23 in; 1 tight OCR box). With the profile: 2 E (footer colours), 2 W.
- B: the same counts.

## Tool gaps
1. extend(case24-cvcj-020, 13) (and 15, 6, 8): NeedsGenerator "table: only the labels repeat -> generator 'dataTable' ..."; table_size does not apply (free OCR boxes and rules, not a native table). Needed: one province column removed or added, texts re-spaced. Blocks B's count change.
2. set_texts(frame_object(...), [], fixed={0: "Team: CVCJ-B"}): _store re-measures the frame's bbox to its own shapes; placed at the full slide, the footer stretches (box 0, 2.82, 13.33, 1.86). Footer left unchanged in B (cosmetic).
3. (framework) colours="original" restores colours but effectRef still resolves against the build deck's theme: the rules' shadow is lost (A and B, cosmetic).
