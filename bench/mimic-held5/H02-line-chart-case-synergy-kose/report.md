A: built
B: built (drawn lines and bars relabelled on rescaled axes, not changed: see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Objects placed (A and B)
- Frame: frame_object(Templates/Case-2016-Synergy-KOSE-expansion.pptx, 16, "case-synergy-kose") at (0, 0, 10, 7.5), layer="back" (red rule, footer nav, source, logo, page); B refills its texts (fixed=).
- case-synergy-kose-016 (whole slide: both panels, table, traced lines, marker pictures, bar paths) at its bbox, colours and fonts "original". A as is.
- Title: L.start({ref, title, deckFrame: true}) with a profile measured by scripts/make_style_profile.py into the case's profile/ folder, edited (title band, rule, breadcrumb removed; title box at x 0.158, top 0.138; source placeholder x 0.14).
- Nothing redrawn. A matches closely; the "Revenue Forecast" band is shorter locally (auto-fit, no "Arial MT" here).

## Build B
One item fewer: the "Total" series dropped (explode, then drop parts 83, 84-89, 96; its six point labels and legend text blanked). New texts: company AURA, six brands, years 2016-2021E, panel heads, axis scales (0-30%, 0-15 CNY bn), bar totals, CAGR 47.6%, footer nav, source, page 14.

## Tool gaps
- set_chart_data not usable: lines are traced paths with picture markers, bars one path per brand across years, charts {}. No call changes a drawn line's or bar's values; B reads the same shapes on axes rescaled x1.5 and x2.
- set_texts(fixed={cell: ""}) made the row grow in LibreOffice (" " keeps the height).
- set_texts on the combined year-and-legend boxes drops the paragraph's marR, so two names overlapped; "\v" used.
- _keep_one_line shrank longer labels to the object's smallest size; avoided with shorter texts.
- Inherited from the original: an empty 4th legend row and inconsistent brand-colour mapping.

## deck_lint (case profile)
A and B: 7 E / 4 W (Arial MT, Calibri, deck reds, 10 pt body; marker images 145 ppi, 8 pt source, accent x5).
