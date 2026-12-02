A: built (the two "<Title>" column headers missing: gap 1)
B: built (one row fewer; boxes taller than the chevrons: gap 2)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Objects placed
- build.js: one blank slide at the source size (10706100 x 7570788 EMU), L.save (no mono profile).
- Frame: frame_object("/tmp/conv/Concept-graphics-mono.pptx", 27, "mono") at the full slide, layer="back", colours and fonts "original": company name, Section Ghost, message, two rules, <TITLE>, footnote and source, CONFIDENTIAL, page "26", date, rotated "Last Modified" line, logo picture. B: refilled with set_texts(frame, [], fixed={...}) and placed at its own new bbox (re-measured: x -0.84 in from the rotated box).
- mono-027 (5 chevron rows with a description box each) at its source bbox, scale 1, colours and fonts "original", layer="top"; A slots refilled "<label>"; B extend(ob, 4) then 4 criteria (Track record, Team stability, Strategy fit, Terms) with one-line descriptions (set_texts puts each row's description box before its chevron label: the box's top is higher).
- Nothing redrawn, no generator.
A matches the original side by side except the two missing column headers.

## Tool gaps
1. Extraction drops the column headers (part of A and B): neither mono-027 nor frame_object holds the two "<Title>" headers (unfilled bold Arial boxes at 2374920, 2755800 and 5346720, 2755800): _clean_text treats them as instruction boxes because INSTRUCTION contains "<title>"; not frame (not repeated on 40%). Needed: the headers as fillable slots.
2. extend(mono-027, 4) treats the right-hand box as the repeat and the chevron as its label: with fewer rows over the same span each box grows 457200 -> 628650 EMU while the chevron keeps 458640 and is re-centred (original: same height, shared top edge); extend(ob, 6) shrinks the boxes below the chevrons. Needed: the whole row as the repeat, keeping height and pitch (4 rows would allow it).

## deck_lint (house style)
A 8 E / 3 W, B 7 E / 3 W (slide size, 6 pt Last Modified, Times New Roman, the Section Ghost read as a 19 pt grey title: the source's frame and size; warnings topic title, empty block right of the rows, thin).
