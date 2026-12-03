A: built (row 1's box supplied by a copy of row 2's: gap 1; text 18 pt where the source inherits 16 pt: gap 2)
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Frame: frame_object(EY-graphics, 94, "ey") at (0, 0, 10, 7.5), layer="back", original colours and fonts (A and B).
- A: ey-094 as is at its bbox, scale 1, colours and fonts "original", refilled ("Text" x5); row 1's grey bullet box: element(ey-094, 1) (row 2's identical box) placed at row 1's source position and refilled. Coordinator: a stored part placed twice to stand in for a missing one, noted as borderline (as held4 H01).
- B: drop(ey-094, [0, 3, 4]) leaves one row (label tag + text box); combine([row]*4, "column", gap=original gap) stacks four; placed in the original's span with keep_aspect=False and scale_text=False; refilled.
- prof/EY-graphics.profile.json made with scripts/make_style_profile.py (10 x 7.5 in slide), loaded through PROFILES.

## Build B
4 rows instead of 3: Sourcing / Diligence / Approval / Monitoring, 2 bullets each; rows 0.98 in tall instead of 1.38; text at the copy's size. No hand fix.

## Tool gaps
1. Row 1's grey bullet box is a body placeholder on the source slide (idx 1): extraction keeps neither it nor the frame (object has 5 parts, the slide needs 6).
2. Runs carry no sz: the text takes the new deck's default 18 pt; on the source it inherits 16 pt from EY's presentation defaultTextStyle. No call restores the inherited size; A's text about 12% larger.
3. extend(ey-094, 4): label tags scaled to 0.98 in but text boxes to 1.17 in and offset; extend(ey-094, 2) kept one box. B used drop + combine.
4. frame_object(94) returns each master/layout rule and the logo twice (10 parts, 5 unique); renders the same.

## deck_lint (house style)
A 7 E / 3 W, B 7 E / 2 W (slide size, #FFD200, 4 title errors on the empty title placeholder, an empty source placeholder from the profile layout off-slide; topic title, empty, thin).
