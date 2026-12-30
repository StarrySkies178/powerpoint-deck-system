# Benchmark history

| When | Run | Pass | Standards OK | Mean layout | Mean visual |
|---|---|---|---|---|---|
| 2026-11-23 15:54 | round 1: framework as it is (20 cases) | 0/20 | 78/208 | 0.09 | 0.06 |
| 2026-11-23 15:59 | round 2: style profiles + treeDown (20 cases) | 0/20 | 153/208 | 0.16 | 0.12 |
| 2026-11-23 16:03 | round 3: title edge pinned, scorer wraps with real font metrics (20 cases) | 0/20 | 161/208 | 0.19 | 0.16 |
| 2026-11-23 16:07 | round 4: named-slide path (object store) for D/Z (10 cases) | 4/10 | 99/106 | 0.70 | 0.70 |
| 2026-11-23 16:08 | round 5: stored objects keep their original colours (named slide) (10 cases) | 9/10 | 106/106 | 0.74 | 0.83 |
| 2026-11-23 16:08 | round 5b: deck-style mode (C cases) (10 cases) | 0/10 | 79/106 | 0.12 | 0.12 |
| 2026-11-23 16:09 | round 6: deck-style mode, type scale + reference tints + title width (10 cases) | 0/10 | 82/106 | 0.12 | 0.15 |
| 2026-11-23 16:11 | round 7: title width from right edge; deck palette for deck references (10 cases) | 0/10 | 87/106 | 0.13 | 0.17 |
| 2026-11-23 16:13 | round 7b: full run (20 cases) | 9/20 | 193/212 | 0.43 | 0.46 |
| 2026-11-23 16:15 | round 7c: title position measured on the render (20 cases) | 9/20 | 195/212 | 0.43 | 0.46 |
| 2026-11-23 16:17 | round 7d: full run (render-measured title) (20 cases) | 9/20 | 196/212 | 0.43 | 0.46 |
| 2026-11-23 16:26 | final: run from the folder layout (generators v2.4, store with original colours) (20 cases) | 9/20 | 196/212 | 0.43 | 0.46 |
| 2026-11-23 08:29 | check on the user's machine (D06, C03) (2 cases) | 1/2 | 21/21 | 0.52 | 0.50 |
| 2026-11-23 20:38 | v2.6 try: sibling layouts + deck panel headers + table rules (C cases) (10 cases) | 0/10 | 89/106 | 0.17 | 0.21 |
| 2026-11-23 20:39 | v2.6: sibling layouts, deck panel headers, table rules (full run) (20 cases) | 9/20 | 195/212 | 0.45 | 0.48 |
| 2026-11-23 20:40 | v2.6: C04 cards at the deck's body size (1 cases) | 0/1 | 10/11 | 0.34 | 0.19 |
| 2026-11-23 20:42 | v2.6: native chart labels measured (scorer), full run (20 cases) | 9/20 | 195/212 | 0.45 | 0.49 |
| 2026-11-23 20:42 | v2.6: chart labels at the deck's body size when it has no native charts (full run) (20 cases) | 9/20 | 195/212 | 0.45 | 0.49 |
| 2026-11-23 20:43 | v2.6: single-series highlight charts follow the reference chart style (full run) (20 cases) | 9/20 | 195/212 | 0.45 | 0.49 |
| 2026-11-23 20:43 | v2.6: C04 CAGR table as in the prompt (1 cases) | 0/1 | 11/11 | 0.33 | 0.26 |
| 2026-11-23 20:44 | v2.6 final: sibling layouts, deck panel headers, table rules, deck chart text (full run) (20 cases) | 9/20 | 196/212 | 0.45 | 0.49 |
| 2026-11-23 12:45 | v2.6 check on the user's machine (C04, C09) (2 cases) | 0/2 | 19/21 | 0.30 | 0.33 |
| 2026-11-23 21:23 | v2.7: source line kept on the slide, venn label contrast (full run) (20 cases) | 9/20 | 196/212 | 0.45 | 0.49 |
| 2026-11-23 21:56 | v2.10: letteredSummary kpis column (full run) (20 cases) | 9/20 | 196/212 | 0.45 | 0.49 |
| 2026-11-24 00:23 | v2.16 reference density: readings, icons, breadcrumb, photo cover (20 cases) | 9/20 | 196/212 | 0.44 | 0.49 |
| 2026-11-24 00:40 | v2.18 form tags, repeat check, positioningMap bubble size (20 cases) | 9/20 | 196/212 | 0.44 | 0.49 |
| 2026-11-24 01:42 | check: fresh copy at v2.24, nothing changed (20 cases) | 9/20 | 196/212 | 0.44 | 0.49 |
| 2026-11-24 01:47 | v2.25 two suites (step 1.1), builds unchanged (20 cases) | 9/20 (regression 9/9, capability 0/11) | 196/212 | 0.44 | 0.49 |
| 2026-11-23 18:08 | official environment: Mac VM, stored builds, current generators (20 cases) | 7/20 (regression 7/9, capability 0/11) | 194/212 | 0.44 | 0.48 |
| 2026-11-23 18:16 | official environment (Mac VM): references re-rendered there, stored builds, current generators (20 cases) | 8/20 (regression 8/9, capability 0/11) | 194/212 | 0.44 | 0.48 |
| 2026-11-23 18:51 | v2.32 suites: Z01 moved to capability (20 cases) | 8/20 (regression 8/8, capability 0/12) | 194/212 | 0.44 | 0.48 |
| 2026-11-24 03:20 | v2.46 Run 0: originals and floors from the PowerPoint PDFs (new baseline) (20 cases) | 8/20 (regression 7/8, capability 1/12) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 03:21 | v2.46 Run 0: originals and floors from the PowerPoint PDFs; D02 moved to capability (new baseline) (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 03:47 | v2.47 Run 1 (body text size rule and lint check), stored builds (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 04:06 | v2.51 Run 2 (numbers from the prompt, now checked), stored builds (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 04:25 | v2.51 Run 2 not kept: restored v2.49 files, stored builds (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 04:42 | v2.53 Run 2b: C04 prompt corrected to the original slide (measuring tool), stored builds (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 04:54 | v2.57 Run 2a: table forms (after), stored builds (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |
| 2026-11-24 05:03 | v2.57 Run 2a: table forms (after, final code), stored builds (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 |

## Since v2.62 (Run 2c step 4): deck-as-reference cases without a pass mark

The old columns continue (Pass and Standards counted with the old bar for every case, mean layout and visual after the floor); the new columns are the regression and named-slide counts that now carry the pass mark, and the deck-as-reference cases' mean overlap before the floor with the number flagged.

| When | Run | Pass, old bar (all cases) | Standards OK | Mean layout | Mean visual | Regression | Named-slide capability | C cases: mean layout_raw (flagged) |
|---|---|---|---|---|---|---|---|---|
| 2026-11-24 06:45 | v2.62 Run 2c step 4: C cases reported by layout_raw, no pass mark (stored builds) (20 cases) | 8/20 (regression 7/7, capability 1/13) | 194/212 | 0.41 | 0.47 | 7/7 | 1/3 | 0.634 (0) |
| 2026-11-24 07:32 | before Run 5 (v2.67) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 07:32 | before Run 5 (v2.67) (13 cases) | 1/13 (regression 0/0, capability 1/13) | 121/139 | 0.23 | 0.26 | 0/0 | 1/3 | 0.634 (0) |
| 2026-11-24 07:34 | after Run 5 (no blank gaps, no blank cells) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 07:35 | after Run 5 (no blank gaps, no blank cells) (13 cases) | 1/13 (regression 0/0, capability 1/13) | 121/139 | 0.23 | 0.26 | 0/0 | 1/3 | 0.634 (0) |
| 2026-11-24 07:51 | Run 5 restored (tried, not kept: C05 moved back) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 08:12 | before Run 7 (v2.69) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 08:12 | before Run 7 (v2.69) (13 cases) | 1/13 (regression 0/0, capability 1/13) | 121/139 | 0.23 | 0.26 | 0/0 | 1/3 | 0.634 (0) |
| 2026-11-24 08:13 | after Run 7 (exhibits in the reference deck's own form) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 08:13 | after Run 7 (exhibits in the reference deck's own form) (13 cases) | 1/13 (regression 0/0, capability 1/13) | 121/139 | 0.23 | 0.26 | 0/0 | 1/3 | 0.634 (0) |
| 2026-11-24 08:36 | Run 7 restored (tried, not kept: C05 and C10 moved back) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 10:57 | Run 7 kept in part under rule 3 of v2.73 (S.shareColumn, S.lineEnds) (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 11:34 | Store fix 1 (set_texts keeps formats, reaches cells): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 11:41 | Store fix 1 revised (set_texts: run groups, spacers, marR, levels from other boxes): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 11:42 | Store fix 1 revised (set_texts: run groups, spacers, marR, levels from other boxes): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 11:45 | Store fix 1 final (set_texts revision 3): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 11:50 | Store fix 5 (place: no text shrink at scale 1): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 11:53 | Store fix 6 (element/place carry only used media): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 12:08 | Store fix 7 (table_size: even column indents, banded rows, clean id): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 13:33 | Store fix 2 (extract keeps lines; four C decks re-extracted): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 13:35 | Store fix 3 (each stored colour keeps its original; four C decks re-extracted): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 13:37 | Store fix 4 (tags from the reviewed slide map; extend() checks the form): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-11-24 13:50 | Store fix 8 (place keeps one-line labels on one line): regression after (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-12-02 08:24 | before fix A1 layer (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-12-02 08:24 | after fix A1 layer (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.74 | 0.80 | 7/7 | 0/0 | – |
| 2026-12-02 08:27 | after fix A2 connectors (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.83 | 7/7 | 0/0 | – |
| 2026-12-02 08:29 | after fix A5 fixed texts (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.83 | 7/7 | 0/0 | – |
| 2026-12-02 08:37 | after fix A7b extend units (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.83 | 7/7 | 0/0 | – |
| 2026-12-02 08:39 | after fix A7a extend spread (7 cases) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.83 | 7/7 | 0/0 | – |
| 2026-12-02 10:29 | after fix A3 kept text blocks (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 10:36 | after fix A4 fonts (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 10:39 | after fix F frame (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 10:42 | after fix A7c extend (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 11:41 | after fix F2 (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 11:43 | after fix A1b tables (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 11:45 | after fix B1 cell style (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 11:47 | after fix B2 one-line refill (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-02 11:49 | after fix B3 map extend (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 08:54 | bridge (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 09:55 | tabs (7 cases, NOT official environment: 26.8.3.1 aarch64) | 4/7 (regression 4/7, capability 0/0) | 70/73 | 0.48 | 0.58 | 4/7 | 0/0 | – |
| 2026-12-29 09:55 | base (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 09:55 | tabs (7 cases, NOT official environment: 26.8.3.1 aarch64) | 4/7 (regression 4/7, capability 0/0) | 70/73 | 0.48 | 0.58 | 4/7 | 0/0 | – |
| 2026-12-29 09:56 | tabs (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 09:57 | tabs (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 09:59 | clone (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 10:01 | stretch (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 11:21 | clone9 (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 14:21 | c10 (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 15:27 | q (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
| 2026-12-29 15:35 | c11 (7 cases, NOT official environment: 26.8.3.1 aarch64) | 7/7 (regression 7/7, capability 0/0) | 73/73 | 0.77 | 0.82 | 7/7 | 0/0 | – |
