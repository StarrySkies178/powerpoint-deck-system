A: built (footer texts larger than the original's: gap 2)
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Case-local profile Quick-Presentation-Toolkit.profile.json (10 x 7.5 in, title Arial 20 pt bold black, bottom-anchored) through PROFILES; L.start({ref, deckFrame: true}).
- Frame: frame_object(QPT, 125, "qpt") at (0, 0, 10, 7.5), layer="back" (banner/background, title rule, footer texts).
- qpt-125c1 (vectorised MS Graph doughnut: 3 rings, values, legend, Graph 1-3 names, leaders) as is, colours and fonts "original", scale_text=False, its bbox mapped onto the source OLE frame (1950429, 1905003, 5575788, 4397375 EMU); rings match original.png to the pixel (scaling on gave 9.5 pt text).
- qpt-125 (hints box): drop([1..6]) removes its Graph 1-3 boxes and connectors (they repeat c1's own); at its own bbox.
- Nothing redrawn; no generator.

## Build B
Title "Revenue mix by region"; hints box -> Notes; one graph fewer: drop() on c1 removes the inner ring, its 4 values, the Graph 3 name and leader (2-ring doughnut); names FY2023/FY2024, legend North/South/East/West; 8 values refilled with fixed= as each ring's shares in % (slice angles stay true). A longer title ran into the Notes box: shortened.

## Tool gaps
1. set_chart_data(qpt-125c1): NeedsGenerator (drawn shapes only): B cannot show arbitrary values (shares used).
2. frame_object(QPT, 125): footer texts "125" and "Quick Presentation Toolkit" take the layout's near-empty lstStyle instead of the master's (sz 1000, algn r/ctr, bold): about 18 pt, left, not bold, visibly larger than the original. A and B.

## deck_lint
With the case profile: A 0 E / 7 W (4 "tight" on Label A-D, accent, empty, thin), B 0 E / 2 W. House default: + 4 E (size, title, #006699).
