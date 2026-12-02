A: built
B: built (one row fewer; the rows keep their old pitch, see Tool gaps)

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

# H08-gantt-mck

## Stored objects placed
- mck-266 (the whole Gantt grid: frame, column rules, header rule, week rules, two dashed day-line groups, day letters, "Responsibility", 6 slots), the slide's only object.
- A: as is at source size and position (same 9.80 x 7.35 in slide, scale 1), colours="original", slots refilled via place(texts=[...]) (all "Text", as on the slide).
- B: extend(obj, 2, indices=[2, 4, 5]) (the three bullet slots; without indices it raises NeedsGenerator "only the labels repeat"), then placed with "Week 14", "Week 15", "Workstream", "Customer interviews", "Pricing model".

## Drawn instead (not a store-tool failure)
- Frame: no McKinsey profile, so a profile measured from original.json and the picture (9.799 x 7.351 in, title Arial 16 pt black, not bold, at 0.134 / 0.581 in) passed to P.useStyle; P.frame draws the title.
- Footnote, source and page number ("*", "Footnote", "Source:", "Source", "266") as plain text boxes (Arial 12 pt); "266" static text.

## Comparison
A matches within 1 to 3 px at 1920 px on every element; LibreOffice draws the dashed day lines slightly lighter at 96 dpi.

## B
- Changed title, week headers, task-column header, task rows, footnote, source, page number; 3 task rows became 2.
- extend(..., 2) keeps the original row pitch: the two rows sit where rows 1 and 2 were, the bottom third of the grid is empty.
- extend attached the week-1 "M" label to a row unit and moved it 180 EMU (invisible).
- Day letters and "Responsibility" are not slots, so B keeps them.
- Long bullets ran into the Responsibility column (place sets wrap="none"); text shortened, nothing else changed. No manual fixes to the object or its XML.

## deck_lint
- House style: A 2 E / 2 W, B 2 E / 2 W (slide size; "no title found" as the 16 pt title is under the house minimum).
- Measured profile: A 0 E / 4 W (topic title, empty, thin, 12 pt footer), B 0 E / 3 W: the original is a blank workplan template.

## Tool gaps
1. **extend, one more row** (blocks "one more" in B; B delivered with one fewer instead): extend(mck-266, 4, indices=[2, 4, 5]) ran but _units paired the unlabelled bullet slots with the nearest free labels: "Responsibility" moved down to y 1965978 and a copy of "M" landed in the body at y 3948984; each row shrank to 35% height (gap kept, span fixed). Needed: four evenly spaced task rows, header untouched.
2. **extend, one fewer row** (B, partial): extend(mck-266, 2, indices=[2, 4, 5]) keeps the old gap and packs rows from the top instead of spreading them over the span.
3. **extend without indices** (B): NeedsGenerator "gantt: only the labels repeat -> generator 'gantt'"; cannot change weeks (2 -> 3) or days (5 -> 6), as the week block is not a repeated unit to it and indices needs 3 or more items. The gantt generator for that would be a work-around.
4. **set_texts on non-slot text** (B): with slots, only slots are filled; day letters and "Responsibility" cannot be relabelled, the Responsibility cells have no slots, and no store call edits one element's text in place.
