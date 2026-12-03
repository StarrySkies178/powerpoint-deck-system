A: built (gaps 1 to 3)
B: built (one more dash point; the lettered list could not change count: gaps 4, 5)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
10 x 7.5 in; close copy: layout, photos, brackets, X-cross, dashed lettered tables, grey panels, title band with the C1 box, logo, footer rule and page 18 match side by side, apart from gaps 1 to 3. No profile in Style/refs: each build.js runs scripts/make_style_profile.py --slides 18-18 into its folder and points PROFILES there (the whole-deck median adds a red title rule at 2.03 in across the content). Title and breadcrumb from L.start (deckFrame).

## B
Mid-tier make-up / drugstore and social-commerce slide ("C2 ..."): section labels Stores / Digital, panel heads "Action Plan", new captions, bullets, implications and lettered points, page 21. One item more: the offline box has 3 dash points instead of 2 (set_texts repeats the last paragraph's format).

## Stored objects
frame_object(deck, 18, "case-harvester-lg") at (0, 0, 10, 7.5), layer back (B: page 21 via set_texts fixed). case-harvester-lg-018 with drop(obj, [18]) (its title box), own bbox, original colours and fonts; B refilled with set_texts(fixed=). element(case-harvester-lg-013, 0): the "Harvester / Strategy Consultants" box (the title placeholder on slide 18, so the frame leaves it out).

## Tool gaps
1. P.crumbLine (via L.start crumb): "current" is the first colour not in its grey list; C0C0C0 is not in it, so "Expansion Strategy" is grey and the other two black, the reverse of the original. A and B.
2. frame_object misses the breadcrumb box: its frame key compares text with run spacing included and slide 18 splits the runs differently.
3. place: filled text boxes with spAutoFit inside the group shrink to their text in LibreOffice; the grey "Strategy Implication" panels lose about 0.3-0.5 in at the bottom (confirmed by a diagnostic copy with spAutoFit removed). A and B.
4. extend(obj, 4) on the lettered points (also indices [13, 14, 15], and on -018p2): copies the "Online" section label into the new 4th item, moves the original label up, shifts the right panel's header; extend(obj, 2) moves "Online" down to 6.42 in. Blocked B's count change.
5. drop(obj, [c], respace=True): items a and b do not close up; a blank band under the bracket. Blocked B's count change.
6. set_texts _keep_one_line estimates width from the largest run size in the box (a 21 pt hyphen from the PDF import): the "Make-up Corner -Try-before-you-buy" box widened to x 11.45 in, past the slide edge; renders correctly. B.
7. Note, not a fault: original_colours gives the colourless "Strategy Implication" label tx1 (black); LibreOffice drew it white in original.png.

## deck_lint (slide-18 profile)
A 1 E 0 W (overflow estimate on "Experience Zone", renders on one line); B 1 E 0 W (off-slide box, gap 6).

## Left out
No 4th or 2nd lettered online point (gaps 4, 5); photos unchanged in B (pictures in the deck).
