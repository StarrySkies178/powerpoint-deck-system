# Seventh held-out set (v2.193 rule, seed 20261207): results and my own look

Ten slides by the written rule with seed 20261207, the sixty earlier held-out slides (and the bench's own) left out, at least three from decks with no style profile (`--min-noprofile 3`; all ten turned out to be from such decks), fixed before any build, built by ten fresh builders on v2.192 tools (C10 to C14 and the held6 B fixes in). Judge v3 answers (instructions md5 12e11167a1da) saved first in bench/judge-compare/predictions-mimic-held7*.csv, then my look. Pictures: Mac LibreOffice, real fonts.

Each case: judge v3 A / B, my look A (B: judge, with the builders' reports; I did not look at the B pictures one by one this time).

- **H01 temple (Fusion 7).** Judge NOT OK / NOT OK. Me NOT OK: title plain (title runs from L.start write an a:pPr before every run, so the bold words were left out), Calibri for Arial (no ds:f font records in case22-fusion-007), breadcrumb unstyled (no crumb in the measured profile). B leaves the waterfall out (its per-point labels are increments, not values).
- **H02 persona cards (Jaguar AmorePacific 6).** OK / NOT OK. Me OK. B: a blank band where the brand row was; table_size(cols=) flattens indents.
- **H03 exec-summary tree (BeAnInnovator 3).** NOT OK / NOT OK. Me NOT OK: the measured title placeholder wraps the source's wrap="none" two-line title onto three lines, into the Goal band.
- **H04 Gantt (BearingPoint 126).** OK / OK. Me OK.
- **H05 text columns (RB 215).** OK / OK. Me OK (B: four columns with extend(columns=True)).
- **H06 map (Xinjiang, Maps 37).** OK / OK. Me OK.
- **H07 Gantt (Bainology 27).** OK / OK. Me OK ("Plan" on one line where the original wraps; B keeps the section names: set_texts loses spacer paragraphs).
- **H08 bubble portfolio (Synergy KOSE 8).** NOT OK / NOT OK. Me OK: the overlaps the judge names ("category" over the B circle, the MG row) are in the original too. Frame placed on top (the object's footer group hid it at the back).
- **H09 chart commentary (AT Kearney 231).** OK / NOT OK. Me OK. B: drop(respace) left row 1's gap (taken for a grid cell).
- **H10 pie and column (AT Kearney 80).** NOT OK / NOT OK. Me NOT OK: traced charts (jagged pie, "46" glyphs doubled, legend unusable and left out, label sizes off); B cannot change the chart numbers.

Totals. A: judge OK 6/10, me OK 7/10. B: judge OK 4/10. (held6: A 6/10 by my look, B 4/10.) All ten from decks with no profile: the page size and title now come from the source (C10), and A failed only where the title or a traced chart could not be copied.

Copy faults found (next, one per run): C15 L.start/P.frame title runs write an a:pPr before each run (invalid; bold words lost) (H01); C16 a source title box with wrap="none" keeps that in the measured title (H03); C17 objects extracted without ds:f font records take the theme's minor font for runs the deck set in Arial (H01, store: re-extract); C18 the measured profile records the breadcrumb's style even when the source slide holds only the current step (H01). B gaps: waterfall labels (increments) in set_chart_data (H01); table_size(cols=) keeps each row's own indents (H02); set_texts keeps spacer paragraphs (H07); _keep_one_line ignores sub/superscript scaling (H08); respace on a row of a grid when the dropped item's row is the only one changing (H09); extend adds arrows and moves old ones with their boxes (H04); swap fits the trace's own content box (H10). Reference store (reference chat): atk-080v1/v2 traces (colours, legend glyphs, cut-out numbers); case22-fusion-007 font records; AT Kearney "Arial " master font.
