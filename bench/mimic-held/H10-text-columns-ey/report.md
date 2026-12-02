A: built
B: built (one column fewer; one more was not possible, see Tool gaps 2)

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

# H10 text-columns (EY-graphics slide 242)

## Stored objects placed
- ey-242 (the slide's only object: intro text, four cover pictures with grey outlines, four caption boxes).
  - A: as is, own size and position (scale 1), colours="original"; its text is the slide's text.
  - B: extend(obj, 3) (one column fewer), then set_texts (intro + [heading, subline] per column) through place(..., texts=..., colours="original").
- No other object used. The EY logo is not in the store (frame cleaned out), left out of both builds.

## Drawn instead, and why
- Frame (title, yellow rule, 4:3 page) from the framework (P.useStyle + HOUSE.newDeck + "04 Title only" layout + L.save) with A/ey-measured.profile.json (scripts/make_style_profile.py Templates/EY-graphics.pptx --slides 220-246) and A/ey242.profile.json edited by eye: title box 3.6 in wide at 0.15 in, 30 pt bold 646464, yellow FFD200 rule at 1.14 in, Calibri theme font; title run Arial with the original's tracking (1.85 pt).
- In build.js with pptxgenjs: the grey rule over the title, the light rule over the footer and the four footer texts ("Page 242", "Useful PowerPoint graphics", the slide's own overlapping "Page 22" / "Advisory: focus on performance"): master and layout furniture, not in the store; the profile holds one title rule and no such footer. Not drawn to get round a store tool.

## Result
- A matches closely (96 dpi side by side): same positions, covers, colours, rules, footer. Differences: caption sublines in Calibri, not Tahoma (gap 1), so narrower and not centred as in the original render; logo missing.
- B: title "Insight series", new intro, three columns ("Data as a strategic asset", "The resilient supply chain", "Tax in a digital world"), new footer texts; extend and refill ran without errors; no manual fixing. Not right: old spacing leaves the right quarter empty (gap 3); covers still show the old publications (gap 4); new text lost the letter spacing (gap 5).

## deck_lint (--profile A/ey242.profile.json)
- A: 1 E (Arial used: title is Arial in the deck, the profile holds one font), 2 W (topic title, thin 83 words).
- B: 1 E (same), 3 W (topic title, thin 75 words, empty: bottom band and right quarter).
- House style: 4 E each (4:3 size, Calibri, 30 pt title, grey title): expected for this reference.

## Tool gaps
1. **Fonts lost at extraction / no font tool.** place(ey-242): every run became the theme font (+mn-lt); the source has Calibri headings and intro and Tahoma sublines (latin typeface="Tahoma" on slide 242); no store tool sets a font on part of an object. Affects A and B, blocks neither.
2. **extend(ey-242, 5) breaks the row.** Shrank only the cover pictures, only in width (out of aspect); their grey outline frames (custom shapes) not resized; the row spread past both margins (x 0.33 to 9.78 in). Needed: five covers at their own aspect, evenly spaced inside the margins, each outline on its picture. Blocked "one more" in B, so B uses one fewer.
3. **extend(ey-242, 3) does not re-space.** Keeps the old pitch: three columns on the left three-quarters, right quarter empty. Needed: spread over the full width. B delivered with this gap.
4. **No tool to replace an object's picture.** No set-picture operation; B shows the old covers (printing the old titles) under the new captions.
5. **set_texts drops letter spacing (spc) on new text** (documented). B's intro and headings untracked; cosmetic.
