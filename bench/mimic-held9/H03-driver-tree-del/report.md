A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Placed objects:
- del-043 (the slide's only stored object, 45 parts: tree, moons, headers, legend). A: as is at its own bbox (scale 1), colours/fonts "original"; set_texts puts "Text" in its 11 slots.
- frame_object(Deloitte-timesaver.pptx, 43, "del") at (0, 0, 10, 7.5), layer="back"; title from L.start (title "Driver trees", subtitle "Moons showing base trends", deckFrame: true).
- A matches almost pixel for pixel. Nothing redrawn; no generators.

B: EBITDA driver tree (root EBITDA; leaves Price, Volume, Mix, COGS, Opex), subtitle "EBITDA drivers by market". One more column: six markets (UK, DE, FR, US, CN, JP) with extend(tree, 6, indices=<5 column headers>, columns=True). Each of the 30 cells has its own rating, its moon put in with swap(tree, i, element(del-043, j)) using the source's five fills (checked on the render). Legend "high" / "low" (fixed=). The legend's four parts were lifted out with element() and drop() before extend and placed back at their own positions (see gap 1). Columns close to a 0.785 in pitch inside the same span (was 0.98 in).

## Tool gaps (none blocked a build)
1. extend(del-043, 6, indices=[headers], columns=True) drags the legend (parts 5-8) along with the columns it sits under ("strong" behind the "weak" circle, "weak" off to the right). Avoided with drop([5,6,7,8]) + element() and placing them back: store tools only, but a route round extend (builder asks for confirmation).
2. extend(del-043, n) without indices raises NeedsGenerator ("use issueTree"); with indices = the leaf boxes (rows, n=4 or 6) the tree breaks (root duplicated, wrong connectors, squashed moons).
3. drop(del-043, [box 40, connector 4, moons 11, 17, 23, 29, 35], respace=True) removes the row but closes nothing up: blank band, root no longer centred.
4. Title placement (harness/profile): the source title box is at x 0.405, y 0.323 in, zero insets; the profile gives 0.5 / 0.32 and the harness places a zero-inset box at (0.5, 0.37): ~0.095 in right and 0.05 in lower in both builds.

Reference: looked sound.

## deck_lint (Style/refs/Deloitte-timesaver.profile.json)
- A: 0 E, 5 W (margins "weak" as the original, 8 pt footer/page number, empty, thin).
- B: 0 E, 4 W.
