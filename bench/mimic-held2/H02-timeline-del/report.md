A: built
B: built (in part: the meeting days could not be moved, see Tool gaps)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

# H02-timeline-del (Deloitte-timesaver slide 203, calendars)

## Build A
- del-203 (4 native tables, 2 "Text" slots, legend of 3 squares and 3 labels) as is at its own position (0.43, 1.23, 9.14 x 5.65 in), colours and fonts "original"; slots refilled with "Text", "Text".
- Frame: frame_object("Templates/Deloitte-timesaver.pptx", 203, "del") at (0, 0, 10, 7.5), layer="back" (footer text, page 203).
- Title in build.js (pptxgenjs, profile via P.useStyle) in the source slide's form: one title placeholder at the master's title box (0.405, 0.323 in), "Calendars" in 81BC00, line break, subtitle in 575757, both 20 pt. Not via L.start: its "04 Title only" layout drew the profile's footer and page number, doubling the frame's footer and printing page "1"; build.js defines one layout with only the title placeholder; L.save used.
- Render vs original.png: tables, highlights, legend, footer and title within 1 to 2 px. Nothing redrawn.

## Build B
- Same frame and del-203, colours and fonts "original".
- One item fewer: top-left month February 2027 (starts Monday, 28 days), its table loses its last week row: table_size(obj, rows=5, which=0).
- Month labels "February 2027", "December 2026" (day numbers right as they stand); legend relabelled with set_texts(fixed={...}): Audit committee, Risk committee, Board offsite; title "Meeting calendars / Board cycle 2026-27: committee dates in the months ahead".
- Day numbers unchanged on purpose (they follow each table's start weekday; other start days need other blank and grey cells, gap 1). Highlighted meeting days stay in the original cells (gap 1).
- No manual fixes ("Executive meeting" ran past the margin; shortened to "Board offsite").

## Tool gaps
1. Per-cell fill in a native table (part of B): recolour_elements(obj, [0], "accent3") on the table returns it unchanged (only spPr fills, not a:tcPr); recolour swaps a role everywhere. B needed the highlights on other days and other blank or grey cells.
2. extend on the legend: extend(del-203p3, 4) (and extend(del-203, 4, indices=[6, 8, 9])) adds a 4th square and re-spaces the squares (x 3.58 / 4.92 / 6.26 / 7.59 in) but the labels keep their x (3.75 / 5.58 / 7.75) and no 4th label is added; extend(del-203, 4 or 5) raises NeedsGenerator ("timeline: items are not ring segments"). B used one week row fewer instead.
3. frame_object output breaks deck_lint.py (lint only): its footer and page-number boxes have spPr with no geometry; python-pptx raises NotImplementedError ("Shape instance of unrecognized shape type") at deck_lint.py line 208.
4. set_texts(fixed=...) cannot reach empty cells (_fixed_bodies lists only cells with text): cells emptied by table_size(cols=...) or blank day cells cannot be filled.

## deck_lint (--profile Style/refs/Deloitte-timesaver.profile.json)
Crashes on both candidates (gap 3). On copies without the frame group: A 1 E / 3 W, B 1 E / 5 W. Error: "title: no title found" (the source title is 20 pt, under lint's 24 pt; kept to match). Warnings: margins (right tables and legend to 9.57 in, as in the original); B also "tight" on the two month-label slots (render on one line).
