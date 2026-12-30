A: built
B: built (one tool gap shaped its title, see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Placed (A), colours/fonts "original", each at its own box, scale 1:
- frame_object(Case-2016-...pptx, 16, "case-harvester-lg"), layer="back": LG logo picture, red band with chip square, footer rule, source line, page number.
- case-harvester-lg-016 as is, title included (its part 0: 26 pt text with a 36 pt "A"); L.start(title: "", deckFrame: true) (the harness title came out 36 pt and wrapped to 3 lines).
- element(case-harvester-lg-013, 0): the "Harvester / Strategy Consultants" word mark (a title placeholder on slide 16, in neither the frame nor 016; gap 1).
- Breadcrumb from the harness crumb (slide 16's crumb text is in no stored object).
- Nothing redrawn. A matches almost pixel for pixel. Not fixed: crumb arrows black, not grey (crumbLine colours the separator in the current colour); "Recommended strategy" bullet wraps without the hanging indent and the "LG merely..." box draws ~0.13 in shorter (same XML as the source; the candidate deck's defaultTextStyle/otherStyle, defTabSz 914400, 18 pt default, which the source lacks).

B (LG H&H household goods, one option fewer, 5 instead of 6): same frame and word mark; source refilled; all 016 texts via set_texts(fixed={old: new}), rich runs kept. Option f (part 18) dropped; the ring (part 13) lifted with element and drop([1,2,3]) removed the arrow from f (part 3 holds two arrows in one fill shape; the top-left one survives on parts 4, 5); option e lifted with element(o,6) and drop, placed centred under the ring (x = 3.66 - w/2). Texts in tables a and b shortened (rows do not grow); title wrapped as [[runs]].

## Tool gaps
1. frame_object(deck, 16) leaves out the word mark (type="title" placeholder; FRAME_PH covers only ftr, sldNum, dt). Filled with element(case-harvester-lg-013, 0) (builder asks whether that counts).
2. set_texts -> _keep_one_line treats the 2-line title box (0.906 in) as a one-line label, measuring with the 36 pt "A" run: a two-line B title ran off the slide; a 55-character title widened the box to 12.6 in. B uses a short title "B Lead with mid-tier hair and oral care".
3. extend(case-harvester-lg-016, 5/7) -> NeedsGenerator ("converge"). B worked round it with drop, element and place.
4. make_style_profile measures the title at 36 pt (the "A" run), so a harness title is too big (same root as gap 2).

## deck_lint (house style)
- A: 10 E 9 W; B: 8 E 8 W (no off-slide after the short title).
