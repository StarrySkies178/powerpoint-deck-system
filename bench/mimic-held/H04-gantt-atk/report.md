A: built
B: blocked

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

# H04-gantt-atk report

## Build A (same content)
Files: A/build.js (frame), A/build.py (stored objects), A/candidate.pptx; shared atk.profile.json in this case folder.
- Frame: bench_lib L.start after P.useStyle(atk.profile.json), a profile measured from the picture (no Style/refs profile for this deck): 10 x 7.5 in; Arial; title 24 pt black not bold at 0.27 / 0.84 in; thin dark-red rule at 0.35 in; 8 pt source at 7.11 in; grey footer "A.T. Kearney Format_Library_MS2010"; page number "15" as a text box.
- atk-015 (the slide's own Gantt, 104 shapes) placed as is at its own box (scale 1), colours="original"; its 15 slots refilled with set_texts ("Text", as on the slide). It carries the crumb, sub-heading, calendar header, gridlines, bars, holiday band, dashed bar, green arrow, milestones and dates, remark symbols.
- atk-096 element 4 (the deck's own full-width red banner, same place on its slide), taken with element, refilled with set_texts (two lines), placed at its own box with colours="original": the store had dropped this slide's banner as instruction text.
- Redrawn: nothing in the exhibit. Logo: no logo file in the store (Brand/logos empty), so a text label "A.T. Kearney" (Objects/images.md).
- Render vs original: layout, colours, sizes and positions match almost exactly; logo is text, the rule a little thicker, the remark ticks show as boxes (gap 1).

## Build B (changed content): blocked
No B candidate. Only the 15 "Text" slots could change; activity names, years, months, week numbers, milestone dates, "Meetings" and column headers are fixed text in the object, and no count could change. A B made this way would keep the old calendar and labels and would not show reuse.

## Tool gaps
1. **Stored object / extract: symbol font lost (A and B, minor).** atk-015 elements 98, 99, 103 hold Wingdings characters (U+F0FC tick, U+F0FB) saved with latin typeface="+mn-lt" (theme font, Arial), so they render as empty boxes. No store call sets a symbol font. A shipped with the boxes.
2. **set_texts(atk-015, texts): fixed labels unreachable (blocks B).** With 15 slots only those are filled; 35 items passed, "Activity 1", "2011", "Dec", "50"..."10", "20.12.11", "13.2.12", "24.12.11 - 8.1.12", "20.1.12", "Meetings", "Responsible", "Remark" unchanged.
3. **extend(atk-015, n): no count change (blocks B).** n = 14, 12, 4, 2: NeedsGenerator "gantt: layout not a regular row/column -> generator 'gantt'"; indices = the four row labels (92, 86, 76, 71), n = 5 or 4: the same; indices = the 13 week cells (14-26), n = 14: "succeeds" but only the header cells move, the new cell repeats "04", gridlines, month and year cells, bars, holiday band and milestones do not follow, and bar 62 moves with week 02. Needed: one row or week more or fewer. The gantt generator only because extend failed is a work-around.
4. **element + place: no piece-by-piece rebuild (blocks B route).** No tool removes elements from the whole object, and place cannot place a line element on its own: place(..., element(atk-015, 27), its bbox) gives ZeroDivisionError: float division by zero (bbox width 0).

## deck_lint
- A, house style: 6 errors (10 x 7.5 slide size, reference colours 9B1717 / FEDAB6 / 778242, black non-bold title: the reference look), 7 warnings (5 margins, 8 pt source, thin text 77 words).
- A with --profile atk.profile.json: 0 errors, 3 warnings.
- B: no candidate.
