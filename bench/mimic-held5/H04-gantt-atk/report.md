A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Set-up
profiles/AT-Kearney-charts.profile.json from original.json and the picture (10 x 7.5 in, Arial, black 24 pt title not bold, text_top 0.833), loaded through PROFILES; L.start({ref, title, deckFrame: true}). Frame: frame_object("/tmp/conv/AT-Kearney-charts.pptx", 14, "atk") at (0, 0, 10, 7.5), layer="back" (logo, rule, footer, page, notes/source, "Tentative" legend squares).

## Stored objects placed
- A: atk-014 as is at its bbox, scale 1, colours and fonts "original" (native table, 10 bar lines, dashed tentative line, running head, "12-months", "Tentative"). Nothing redrawn. Mean abs grey difference 4.2/255.
- B: an ERP rollout plan FY2027/28 (April to March): atk-014 refilled with set_texts (running head, sub-head, legend label, column head, year, 12 months, both item cells with levels kept); frame notes and source refilled; the 11 bar lines taken out with drop; each bar the object's own (element(o, 1) solid, element(o, 13) dashed) placed at its new start, length and line (positions from a measuring render, B/lines.json).

## Build B
9 task lines instead of 10 (one fewer): Finance core 5 tasks, Supply chain 4, plus a tentative tail. A third item row via extend(o, 4) worked but the taller table had to shrink (body 10-11 pt, months 8-10 pt; lint "never shrink type"), so one fewer was used.

## Tool gaps
- table_size(atk-014, cols=14) (tried, not used): adds the column and re-divides widths, but the merged "Year" header keeps gridSpan=12; the new header cell stays out of the merge and renders as a separate blue cell (accent2 729FCF). Needed: the merge to grow.
- Gantt bars are not tied to the table: placed from a measured render (as held4 H02).

## deck_lint
House style: A 5 E / 5 W, B 5 E / 4 W. With the case profile: 1 E ("Arial " with a trailing space in the deck's footer run) / 3 W (8 pt footer and notes, thin).
