A: built
B: built (refilled; the week-column count could not be changed, see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Both builds: build.js = L.start({ref: "Roland-Berger-modules", title, deckFrame: true}); build.py places:
- frame_object(Roland-Berger-modules.pptx, 252, "rb") at (0, 0, 10.835, 7.5), layer="back" (rule, RB logo picture, "Module und Variations_E", 252).
- rb-252 (diagonal header cell, arrow header, 15 week columns, issues box, hand icon as vector) at its own bbox (0.75, 1.063, 9.356, 5.925), scale 1, colours/fonts "original".
- A: set_texts puts the filler back ("..." month and 15 weeks, "…" issues bullet). Near pixel-identical at 96 and 144 dpi; title ~2 px lower at 1920 px (harness title placeholder).
- B: set_texts with year "2027", calendar weeks 2-16, two issue bullets (one more than the original); fixed={"Month": "Year", "Wk": "CW", "Issues": "Workstreams"}; new title. Redrawn: nothing.
- B: a first month text "January to April 2027" ran left over the "Period" header (a centred 0.24 in slot that _keep_one_line grows both ways; set_texts cannot change alignment); shortened to "2027".

## Tool gaps
- extend(rb-252, 14 or 16) raises NeedsGenerator "gantt: layout not a regular row/column", with or without columns=True (_repeated finds no repeat).
- extend(rb-252, n, indices=<15 week labels>, columns=True) respaces only the labels; the 14 column lines, the grid rect and the arrow header stay at 15 columns, so labels drift off centre (14) or land on lines (16).
- extend(..., indices=<14 column lines>) crashes with ZeroDivisionError (zero-width lines).
- extend(..., indices=labels+lines) raises NeedsGenerator.
- drop(rb-252, [34, 35]) with or without respace leaves a double-width unlabelled last column (grid rect, header arrow and row rule are single shapes with no resize tool).
- B needed 14 or 16 equal week columns with header and grid following; blocked on that count only (issues list carries the item change).

## deck_lint
- House style: A 5 E 3 W; B 5 E 2 W (slide size, title 21 pt / colour / left, off-slide).
- Measured profile: A 1 E 3 W; B 1 E 2 W. The off-slide error is the master frame's zero-width line at x 10.16 (frame_object), not visible.
