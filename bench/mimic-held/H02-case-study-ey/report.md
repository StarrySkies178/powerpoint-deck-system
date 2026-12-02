A: built (title hidden under the header picture, see Tool gaps)
B: built (same title problem)

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

# H02-case-study-ey

## What was placed
- ey-235, the slide's only stored object (left photo, header band picture, question text box, one-column case table with 6 rows), placed in both builds with objstore.place(..., (0, 0, 10, 6.843), colours="original") at its own size (scale 1).
  - A: as is.
  - B: refilled with set_texts (question box and 6 table cells); "What we did" gets 5 paragraphs instead of 4 (4 steps instead of 3), the extra paragraph taking the last one's bullet format, as documented.
- Frame (title and subtitle, "Page 15", "Advisory: focus on performance") by the harness (useStyle + newDeck + frame), with a profile from scripts/make_style_profile.py Templates/EY-graphics.pptx (A/ey.profile.json, copy in B/), corrected by eye as the script's help allows: 10 x 7.5 in; title at 0.376 / 0.335 in, 24 pt, not bold, FFD200, second line 18 pt FFD200; text role 646464; font Tahoma; footer and source line at y 7.006 in, 18 pt grey.
- Nothing redrawn by hand; no generator used in place of the object.

## Build B
A new case (retail bank, card fraud): title, subtitle, question, all three sections, all numbers, page "Page 22", footer "Advisory: risk and controls"; "What we did" has 4 bullets instead of 3. Nothing broke; rows keep their stored heights as minimums, so shorter texts leave white space at the bottom of their rows. No manual fix.

## deck_lint
- With the EY profile: A 0 E / 0 W; B 0 E / 0 W.
- House default: A and B 5 E / 1 W each (10 x 7.5 size, Tahoma, FFD200, title colour and weight: the EY look; warning: table right edge at 9.70 in).

## Tool gaps
1. **objstore.place cannot set the z-order (blocks part of A and B).** place("candidate.pptx", 1, ey-235, (0, 0, 10, 6.843), STORE, colours="original") always adds the object on top; the harness writes the title first, so the opaque header band picture (aa06d41c30927414.png, 10 x 1 in) covers the title "Bringing patients into focus / Using analytics to create a 360-degree view". Needed: the title in front of the band. The title is in the file at the right place, size and colour, only behind the band; deck_lint does not flag it.
2. **Inherited formatting not stored (A and B, minor).** The question box's centred alignment comes from the source deck's defaultTextStyle (algn="ctr"); the object does not carry it and no tool sets paragraph alignment, so it renders left-aligned.
3. **One theme font stands in for two (A and B, minor).** Calibri (table headers, title) and Tahoma (body, question) both map to +mn-lt, so the headers come out in Tahoma. (In the builder's render Tahoma fell back to a wider font; the Mac render has Tahoma.)
4. **The deck's frame is not stored and no tool places it (A and B).** Left out: the Ernst & Young logo pictures (master Picture 10/14, the slide's small "EY" picture, object 2); grey rules at 0.22 in and 6.83 / 6.85 in (the slide's own rule, object 5, dropped as frame); master texts "Page 235" and "Useful PowerPoint graphics".
5. **Footer boxes too wide (A, minor).** The profile's footer and source boxes are 70% of the slide width, so "Page 15" and "Advisory: focus on performance" sit on one line instead of wrapping in the original's narrow placeholders (0.63 in and 2.3 in).
