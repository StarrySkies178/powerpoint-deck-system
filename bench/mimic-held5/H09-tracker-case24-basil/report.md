A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed (A)
- case24-basil-003 as is, scale 1, colours and fonts "original": the photo (a picture in the deck), AGENDA, the 4 bullet boxes, BAIN / COMPANY, the round mark.
- Frame: frame_object(Templates/Case-2024-BASIL-Taikang-rebuilt.pptx, 3, "case24-basil") at (0, 0, 13.333, 7.5) with layer="top" (with "back" the photo hid the "Taikang Community" caption, which sits over the photo on the source), plus "&" mark, page "2".
- L.start with title "" and deckFrame: true (AGENDA comes from the object; "AGENDA" as title drew a second navy one).
- Nothing redrawn; mean pixel difference 2.3/255. The "&" and round mark lose the soft shadow of the original render (empty effectLst; see v2.161).

## Build B
Five items instead of four: extend(obj, 5, indices=[4, 5, 6, 7], strict=False) (the four boxes keep their places, the fifth at the same pitch below); texts via set_texts(fixed={0..5}): CONTENTS, Situation Overview ... Roadmap and Financials; page 2 -> 4. No hand fix.

## Tool gaps
1. extend(..., indices=[4..7]) with strict=True: NeedsGenerator "layout not a regular row/column -> trackerBar" (evenly spaced boxes of different widths, wrap="none" boxes sized to their text). strict=False did it right; its docstring does not describe it.
2. drop(obj, [7]) for one fewer: the stored photo (5fb0f06f935a6978.png) has the four red bullet dots and faint old text baked in; a stray dot stays at row 4, and respace would misalign the remaining bullets with the baked dots. No call crops or masks part of a picture. One more used instead.

## deck_lint (house style)
A and B: 5 E (#7E242E, #8A1D24, title 29 pt / #8A1D24 / left 8.22 in: the deck's look), 3 W (low-res photo 1072 px, topic title, thin).
