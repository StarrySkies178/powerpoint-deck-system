A: built (gaps 1 to 4: page number moved off the slide, frame text shrunk)
B: built (two arrows kept: gap 6)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects
- Frame: frame_object("/tmp/conv/Concept-graphics-mono.pptx", 62, "mono") at (0, 0, W, H), layer back, original colours and fonts (company, section, message, rules, TITLE, footnote, CONFIDENTIAL, page, date, rotated "Last Modified").
- mono-062 (opposing arrows) at its source box in frame coordinates, original colours and fonts; A slots "<label>", B "Scale up" / "Focus in".
- B: frame refilled with set_texts(frame, [], fixed={0, 1, 2, 3, 4, 5, 7, 8}); the footnote block grew from 2 to 3 lines (the "one item more"). Nothing redrawn, no generator.

## Tool gaps
1. bench_lib L.start(ref "Concept-graphics-mono", deckFrame): no mono profile, so HOUSE.newDeck makes 13.333 x 7.5 in; the original is 11.708 x 8.28 in and start() cannot ask for that size. Frame and object fit at scale 0.906, centred with white side bands; text scaled (sets off 2 to 4).
2. place -> _autofit at scale 0.906: page number "61" (12 pt, tight box) judged not to fit even at 8 pt (the fit check counts a trailing space); _move_labels_out moves it off the slide (y about 8.0 in on 7.5) and recolours it tx1. A's page number missing (deck_lint E off-slide); B's "12" survived.
3. place, v2.170 one-size-per-original-size: one shrunk box lowers every frame text of that source size: A's 12 pt texts (company, TITLE, page, "C") became 8 pt instead of about 10; in B the 3-line footnote shrank, so date and "ONFIDENTIAL" went 10 -> 8 pt.
4. place's 8 pt minimum raises the 6 pt "Last Modified" line, which wraps to two lines in A.
5. set_texts(fixed=) one-line widening of the rotated (rot 270) "Last Modified" box ignores rotation: in B the box moves about 1.2 in up the left edge.
6. extend(mono-062, 3 or 1), with or without indices [0, 1] / [0, 1, 2, 3]: NeedsGenerator "NOT REPEATABLE" / "layout not a regular row/column" -> beforeAfter; _gate_linear needs at least 3 items. Two arrows kept (an opposing pair is a two-item form).

## deck_lint (house style; no mono profile)
A: 4 E (off-slide "61"; Times New Roman x2, the deck's own font; no title), 7 W. B: 2 E (Times New Roman; no title), 7 W.

## Left out
A's page number (gap 2). The frame's WMF logo draws nothing in LibreOffice, in the original render too.
