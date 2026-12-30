# Second copy route on held9: clone the whole slide (tuning, not a held-out number)

Route: `Generators/slideclone.py` (v2.231). `clone_slide` keeps the source slide with its layout, master, theme, charts and embedded workbooks, OLE objects and their previews, media, fonts, tab settings and page size; nothing is extracted or re-placed. A = the clone. B = a fresh clone with content changed in place by ten builders (brief: clone9/brief-B.md; text by run, native chart data, native table cells, remove or repeat native shapes; no redrawing). .ppt decks (BCG 22, McKinsey 282, RB 216/399) are cloned from their converted .pptx. Pictures: Mac LibreOffice, real fonts (review-clone9, review-clone9-b). Judge v3 first (predictions-clone9.csv / -b.csv, written 2026-12-29T11:19:56Z), then my look under the same rule as held9 (a faithful copy of a flawed reference is NOT ok).

**Clean open.** check_clean on all 20 files: [] (every relationship target present, no orphan parts, every part typed, no duplicate shape ids on a slide). Builders that removed an OLE object dropped its relationship so no orphan is left (McKinsey 282).

**Mixed page sizes.** Not possible as clones: a .pptx holds one slide size for all slides (presentation.xml sldSz). A slide cloned from a 4:3 or A4 deck into a 16:9 house deck has to be scaled (every offset, size and font), and then it is no longer a clone. Clones go into decks of their own size, or a mixed deck is kept as separate files.

| Case | store A me | clone A judge / me | clone A faithful? | store B me | clone B judge / me |
|---|---|---|---|---|---|
| H01 CVCJ 4 (rebuilt) | NOT OK | OK / NOT OK | yes (reference flawed) | NOT OK | NOT OK / NOT OK |
| H02 Bainology 5 | NOT OK | NOT OK / NOT OK | yes (LibreOffice faults) | NOT OK | NOT OK / NOT OK |
| H03 Deloitte 43 | OK | OK / OK | yes | OK | NOT OK / NOT OK |
| H04 BSTORM 15 (rebuilt) | NOT OK | NOT OK / NOT OK | yes (reference flawed) | NOT OK | NOT OK / NOT OK |
| H05 RB 216 (.ppt) | OK | NOT OK / NOT OK | no: "... weeks" wraps | NOT OK | NOT OK / NOT OK |
| H06 RB 399 (.ppt) | OK | OK / OK | yes | OK | NOT OK / NOT OK |
| H07 McKinsey 282 (.ppt) | OK | NOT OK / NOT OK | no: OLE charts junk | OK | NOT OK / NOT OK |
| H08 Harvester-LG 16 | NOT OK | NOT OK / NOT OK | yes (reference flawed) | NOT OK | OK / OK |
| H09 LittleBoat 5 | NOT OK | NOT OK / NOT OK | yes (reference flawed) | NOT OK | OK / OK |
| H10 BCG 22 (.ppt) | NOT OK | NOT OK / NOT OK | no: OLE glyphs lost | NOT OK | OK / NOT OK |

**Score.** Store route (held9): A judge 4/10, me 4/10; B judge 4/10, me 3/10. Clone route: A judge 3/10, me 2/10, faithful 7/10; B judge 3/10, me 2/10.

**A.** Every native .pptx clone is pixel-faithful to its reference (7 of 7, incl. CVCJ 4 and BSTORM 15, which are themselves rebuilds). It fails only where the reference is flawed in this renderer (H01, H02, H04, H08, H09), which the rule counts as NOT OK. All three copy faults come from the .ppt conversion: McKinsey 282 (oleObj without p:pic preview or progId; parts mismatched: an Ole10Native package, a CorelBUDI stream, two Excel books with a 1990-1997 line chart, so black blobs and line charts for the bar charts), BCG 22 ("$" glyphs and bottle caps are OLE objects with no preview: empty Revenue box, capless bottles; "Geography" wraps), RB 216 (the duration boxes' "... weeks" wraps where the .ppt render does not). The store route got H05 and H07 right because it reads the original .ppt render.

**B.** Changing content in place keeps the look (fonts, colours, runs) on every slide; it fails where content is not native, as expected, plus four of its own:
- Pictures: CVCJ 4 (about half its words, legends, axis labels and logos baked into one screenshot; ghost old text under new text; "NOVA" over the JORU logo), BSTORM 15 (risk names, 6/18/9/3 labels), logos (Bainology, Harvester).
- Freeforms: multi-bar shapes and the SSSG line (Bainology 5, bars rescaled by one factor with relabelled axes), donut arcs (LittleBoat 5), puzzle pieces (RB 399: one piece removed leaves a hole: NOT OK), hexagon arrows (Harvester 16: box count fixed, so a bullet was added instead).
- OLE: McKinsey 282 (values and bar count fixed), BCG 22 (as A).
- Own faults: Deloitte 43 header boxes narrowed to the text width wrap "UK" letter by letter on the Mac; RB 216 "10 weeks" wraps (conversion) and the stretched columns leave large blank space; BSTORM 15 shortened mitigation box leaves a gap; Bainology 5 keeps the LibreOffice-only faults (SSSG labels on bars, "Brands" over the box border).
- Clean: Harvester-LG 16 and LittleBoat 5 (both PDF-derived decks with one word per run; builders refilled paragraphs from copies of existing runs) and they fixed reference faults rather than copying them (title box, "2" numbered twice).

**Helpers the builders had to write themselves (candidates for slideclone):** fill a paragraph from copies of its own runs (PDF-derived decks), set a span (x, width) for gantt or freeform bars, re-route connectors after boxes move, keep a box's width when replacing text (no shrink to text).

**Expectation check.** "A near lossless for every native deck": yes, 7/7 faithful. "B fails only where content is pictures or freeforms": mostly; it also fails on OLE without previews and on four builder choices (narrowed boxes, a removed puzzle piece, stretched columns, a shortened box). Rebuilt decks are only as good as their rebuild (CVCJ 4, BSTORM 15). The object store stays the route for reusing one exhibit on a new slide.

## STEP 1: is the reference really broken?

- **Bainology 5: renderer.** bench/rating-1.7/ppt-pdf/ref-bainology.pdf (exported by PowerPoint on the Mac) draws page 5 clean: no overlaps, no wrapped year axis, nothing past the footer. Cause found by the H02 builder: LibreOffice measures these tab stops from the indent, PowerPoint from the box edge, so tabbed axis rows and the SSS/SSSG legend wrap only in LibreOffice.
- **Harvester-LG 16, LittleBoat 5: not known.** No PowerPoint PDF or picture of either deck is in the folder. Both decks look PDF-derived (one word per run, negative-spacing break runs), so a fault may also come from that conversion. PowerPoint renders of the two slides are needed.
