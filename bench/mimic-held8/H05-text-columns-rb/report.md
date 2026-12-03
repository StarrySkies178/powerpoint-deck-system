A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Placed objects:
- Frame: objstore.frame_object(Roland-Berger-modules.pptx, 242, "rb") at (0, 0, 10.835, 7.5), layer="back"; L.start({ref, title, deckFrame: true}). No RB profile, so the harness measured slide 242 (10.835 x 7.5 in, title Arial 21 pt bold black at 0.8 / 1.1 in).
- rb-242 (5 header bars with orange shadow, 5 framed text boxes) at its source bbox, colours="original", fonts="original".
  - A: set_texts(obj, ["..."]*5 + ["…"]*5) puts back the slide's filler.
  - B: extend(obj, 6, columns=True), then set_texts.
- Redrawn by hand: nothing (no generator, no XML edits).

A: near pixel match. The title sits ~3 px lower at 1280 px (measured title box, inset or line height).

B: new title "Turnaround programme: six workstreams"; 6 columns instead of 5 (Procurement, Production, Sales, IT, People, Finance); 3 bullets each with invented targets. Plain extend(obj, 6) made 6 header bars but kept 5 text boxes; columns=True moves each text box with its header. The 1.46 in columns wrap the 13 pt bullets to 4-6 lines, which still fit.

## Tool gaps
None blocking. Note: extend(n) without columns=True re-counts only the header row of this object and leaves the text-box row at the old count, with no error.

## deck_lint (measured RB profile)
- A: 1 E (the frame's own master line at x 10.16, off-slide, invisible), 3 W (topic title, empty, thin: the original is a blank template).
- B: 1 E (same line), 1 W (thin, 86 words).
- House style: 4 E each (slide size, title size/colour/left), expected for an RB copy.
