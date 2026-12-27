# handover_check sweep of the rebuilt references, 2026-12-02

Run: bench/scripts/handover_check.py checks (a) overlap/outside, (b) one-line label wrapped, (c) chart baseline, on every slide of the 23 rebuilt decks in Templates/.

Totals: 293 real flags before, 128 after. A further 130 (b) flags are checker false flags: words drawn inside native charts (data labels, axis labels) get attributed to a text box with the same word. They are listed per deck as 'chart-word' and not counted.

EY deck slides 235 and 242: the footer overlap is in the original file as PowerPoint draws it (the slides' own 'Page N' and 'Advisory...' placeholders sit on top of the master's non-placeholder 'Page <n>' and 'Useful PowerPoint graphics' boxes, and the slides show master shapes), so it is not ours and was left alone.

BeAnInnovator slide 17 (held-out slide in bench/mimic-held/selection.json, fixed on request from the v2.105 proposal): left panel, legend, '2B2O' badge and CAGR callout rebuilt; handover_check leaves one (b) flag on the title, which is a chart-word false flag (chart label '25.3'). The BeAnInnovator 'before' count below is taken after this slide-17 fix.

What was fixed (clear faults only): white invisible leftover text recoloured to the page's ink colour where the original page shows text there, otherwise removed; white template guide labels removed; doubled text and fragments written over a longer box removed (each checked by render diff); Carbonated brief slide 1 paragraph rebuilt with the original line breaks; Fusion breadcrumb rebuilt as one line on 13 slides and slide 14 title word restored.

| Deck | Before | After | Chart-word | Slides changed |
|---|---|---|---|---|
| Case-2016-OldDriver-LG-HH-SUM37-rebuilt | 12 | 12 | 0 | - |
| Case-2016-Sparkle-Shiseido-China-rebuilt | 134 | 7 | 0 | 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 16 |
| Case-2020-Baincraft-rebuilt | 7 | 7 | 0 | - |
| Case-2020-DoubleClick-rebuilt | 19 | 19 | 0 | 3 |
| Case-2020-Gym-case-brief-rebuilt | 0 | 0 | 0 | - |
| Case-2020-TNT-rebuilt | 2 | 2 | 0 | - |
| Case-2020-Vaccine-rebuilt | 9 | 9 | 0 | 15 |
| Case-2021-ChillChili-Xianfeng-rebuilt | 2 | 2 | 1 | 2, 4, 9, 12, 13 |
| Case-2021-FruitCo-case-brief-rebuilt | 0 | 0 | 0 | - |
| Case-2021-Starlight-FruitCo-rebuilt | 2 | 2 | 7 | 8 |
| Case-2021-TrueNorth-Xianfeng-rebuilt | 2 | 2 | 14 | 8, 11, 26 |
| Case-2021-WhyConsulting-Pagoda-rebuilt | 4 | 4 | 1 | 2, 4, 6, 9, 10, 11, 13, 14, 16, 21 |
| Case-2022-BeAnInnovator-GenkiForest-rebuilt | 3 | 3 | 18 | 10, 17 |
| Case-2022-Carbonated-case-brief-rebuilt | 21 | 1 | 0 | 1 |
| Case-2022-Fusion-GenkiForest-rebuilt | 29 | 11 | 7 | 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16 |
| Case-2022-IIVA-GenkiForest-rebuilt | 12 | 12 | 24 | 14, 18 |
| Case-2022-Shibaco-GenkiForest-rebuilt | 4 | 4 | 9 | - |
| Case-2022-WXYZ-NongfuSpring-rebuilt | 2 | 2 | 15 | 4, 8, 10 |
| Case-2024-BASIL-Taikang-rebuilt | 4 | 4 | 16 | 5, 6, 7, 14 |
| Case-2024-BSTORM-DAJIA-rebuilt | 12 | 12 | 7 | 4, 6, 7, 8, 9, 10, 12, 15 |
| Case-2024-CVCJ-JORU-rebuilt | 6 | 6 | 6 | 10, 13, 14, 15, 16, 21 |
| Case-2024-SeniorLiving-case-brief-rebuilt | 0 | 0 | 0 | - |
| Case-2024-YESS-Vanke-rebuilt | 7 | 7 | 5 | 2, 4, 6, 11, 13, 16, 19, 22 |

Scripts: review/handover-sweep-tools/ (sweep.py, invis.py, junk.py, dup.py, clean.sh, fix_cb1.py, fix_fucrumb.py, cmp.py, fix_bean17.py).

## Flags still open after this pass

Mostly OCR-split words sitting on neighbours, text over traced shapes, and tight table cells; each needs a slide-by-slide look against the page image rather than a rule.

### Case-2016-OldDriver-LG-HH-SUM37-rebuilt
- s2 (a) text overlaps: 'customersâ' and 'â'
- s2 (a) text overlaps: 'customersâ' and 'â'
- s5 (a) text overlaps: '2' and 'â¢'
- s5 (a) text overlaps: '2' and 'â¢'
- s5 (a) text overlaps: '2' and 'â¢'
- s5 (a) text overlaps: '2' and 'â¢'
- s12 (a) text overlaps: '3' and 'Channel'
- s12 (a) text overlaps: '3' and 'â¢'
- s12 (a) text overlaps: '3' and 'â¢'
- s12 (a) text overlaps: '3' and 'â¢'
- s15 (a) text overlaps: 'Chinese' and 'European'
- s18 (a) text overlaps: 'brand-new' and '18'

### Case-2016-Sparkle-Shiseido-China-rebuilt
- s12 (a) text overlaps: 'Online' and 'Online'
- s12 (a) text overlaps: '30%' and '30%'
- s12 (c) 5 columns at x 0.57 in: heights not in proportion to their labels (32.0, 41.0, 49.0, 53.0, 61.0)
- s13 (a) text overlaps: '/ppl' and '(RMB)'
- s13 (a) text overlaps: '(RMB)' and '(RMB)'
- s13 (a) text overlaps: 'bn)' and 'Pricing'
- s13 (a) text overlaps: 'Pricing' and 'Pricing'

### Case-2020-Baincraft-rebuilt
- s8 (a) text overlaps: 'Make' and 'hit'
- s15 (a) text overlaps: 'COVID-19' and 'å'
- s15 (c) 3 columns at x 5.73-10.37 in do not share a baseline (bottoms 3.85 to 4.20 in)
- s20 (a) text overlaps: 'Addressable' and 'total'
- s20 (a) text overlaps: 'population' and 'total'
- s20 (a) text overlaps: 'population' and 'population'
- s20 (a) text overlaps: '(million)' and 'population'

### Case-2020-DoubleClick-rebuilt
- s3 (a) text overlaps: 'ã' and 'âyp'
- s3 (a) text overlaps: 'h' and 'After-purchase'
- s3 (a) text overlaps: 'After-purchase' and 'A'
- s3 (a) text overlaps: 'wer' and 'professional,'
- s3 (a) text overlaps: 'tw:' and 'CRN?'
- s3 (a) text overlaps: 'Notes:' and 'Source:'
- s3 (a) text overlaps: ''KPC' and 'Double-click'
- s3 (a) text overlaps: 'to' and 'analysis'
- s8 (a) text overlaps: 'IntensityÂ¹' and 'Competitive'
- s8 (a) text overlaps: 'æ¡' and 'Xian'
- s10 (a) text overlaps: 'hire' and 'coaches'
- s12 (a) text overlaps: 'purchase' and 'Feedback'
- s12 (a) text overlaps: 'Satisfaction' and 'Repurchase'
- s13 (a) text overlaps: 'year),' and 'RMB'
- s19 (a) text overlaps: 'training.' and 'do'
- s19 (a) text overlaps: 'training.' and '4'
- s19 (a) text overlaps: 'training.' and 'times'
- s20 (a) text overlaps: 'she' and 'outcomes'
- s34 (c) 3 columns at x 3.62-11.27 in do not share a baseline (bottoms 3.22 to 3.54 in)

### Case-2020-TNT-rebuilt
- s6 (a) text overlaps: 'LeFit' and 'a'
- s12 (a) text overlaps: 'Upgrade' and 'B3'

### Case-2020-Vaccine-rebuilt
- s1 (a) text overlaps: '5' and 'mon'
- s1 (a) text overlaps: 'KEY' and 'mon'
- s3 (a) text overlaps: 'gyms' and 'gyms'
- s4 (a) text overlaps: 'multi-facet' and '...and'
- s4 (a) text overlaps: 'multi-facet' and 'are'
- s4 (a) text overlaps: 'multi-facet' and 'expected'
- s6 (a) text overlaps: 'We' and 'interventions'
- s10 (a) text overlaps: 'Distribute' and 'ä¸ä¸ä¸'
- s10 (a) text overlaps: 'lor' and 'Workout'

### Case-2021-ChillChili-Xianfeng-rebuilt
- s2 (a) text overlaps: 'interact' and 'interaction'
- s12 (a) text overlaps: 'Idle' and 'chain'

### Case-2021-Starlight-FruitCo-rebuilt
- s9 (a) text overlaps: 'National' and 'Distribution'
- s12 (a) text overlaps: 'purchase' and 'trends'

### Case-2021-TrueNorth-Xianfeng-rebuilt
- s6 (a) text overlaps: 'Super-' and 'markets'
- s6 (a) text overlaps: 'expansion' and 'site'

### Case-2021-WhyConsulting-Pagoda-rebuilt
- s2 (a) text overlaps: '2021' and 'yet'
- s4 (a) text overlaps: 'â¢' and '1,537'
- s6 (a) text overlaps: 'â¢' and 'Greenery'
- s12 (a) text overlaps: 'Average' and 'âASP'

### Case-2022-BeAnInnovator-GenkiForest-rebuilt
- s6 (a) text overlaps: 'cities' and '2B'
- s15 (a) text overlaps: 'health' and 'awesome'
- s15 (a) text overlaps: 'Variety' and 'Sponsorship'

### Case-2022-Carbonated-case-brief-rebuilt
- s2 (a) text overlaps: 'evolving' and 'trends'

### Case-2022-Fusion-GenkiForest-rebuilt
- s4 (a) text overlaps: 'â¢' and 'Description'
- s13 (a) text overlaps: 'long' and '48'
- s13 (a) text overlaps: 'term:' and 'billion'
- s13 (a) text overlaps: 'meal' and 'and'
- s13 (a) text overlaps: 'replacement' and 'at'
- s13 (a) text overlaps: 'has' and 'in'
- s13 (a) text overlaps: 'a' and '2017-20'
- s13 (a) text overlaps: 'size' and '2017-20'
- s14 (a) text overlaps: 'â¢' and 'Revenue'
- s16 (a) text overlaps: 'of' and 'to'
- s16 (a) text overlaps: 'direct' and 'become'

### Case-2022-IIVA-GenkiForest-rebuilt
- s7 (a) text overlaps: '2' and '8'
- s10 (a) text overlaps: 'distribution' and 'mode'
- s10 (a) text overlaps: 'mode' and 'tore'
- s10 (a) text overlaps: 'Adopt' and 'mode'
- s10 (a) text overlaps: 'Improve' and 'Improve'
- s10 (a) text overlaps: 'SPPS' and 'Improve'
- s14 (a) text overlaps: 'High' and 'require'
- s14 (a) text overlaps: 'display' and 'Ge'
- s14 (a) text overlaps: 'Ge' and 'Genkâs'
- s15 (a) text overlaps: 'Size,2021(Â¥bn)' and '700'
- s15 (a) text overlaps: 'Size,2021(Â¥bn)' and '800'
- s15 (a) text overlaps: 'Size,2021(Â¥bn)' and '900'

### Case-2022-Shibaco-GenkiForest-rebuilt
- s2 (a) text overlaps: '2021A' and '2021A'
- s2 (a) text overlaps: '2024E' and '2024E'
- s2 (a) text overlaps: '2026E' and '2026E'
- s9 (a) text overlaps: 'â¢' and '2024'

### Case-2022-WXYZ-NongfuSpring-rebuilt
- s4 (a) text overlaps: 'With-sugar' and 'premium'
- s10 (a) text overlaps: 'NF' and 'e'

### Case-2024-BASIL-Taikang-rebuilt
- s14 (a) text overlaps: 'Nursing' and '4000'
- s14 (a) text overlaps: '4000' and 'Taikang'
- s14 (a) text overlaps: '3000' and 'Bull'
- s14 (a) text overlaps: '3000' and 'Case'

### Case-2024-BSTORM-DAJIA-rebuilt
- s2 (a) text overlaps: 'Situational' and 'Analysis'
- s6 (a) text overlaps: 'Low' and 'Low'
- s6 (a) text overlaps: 'Low' and '-end'
- s7 (a) text overlaps: 'company' and 'for'
- s8 (a) text overlaps: 'means' and '3.'
- s10 (a) text overlaps: 'and' and 'children'
- s10 (a) text overlaps: 'pairing' and 'for'
- s11 (a) text overlaps: 'comments' and 'from'
- s11 (a) text overlaps: 'comments' and 'the'
- s11 (a) text overlaps: 'authority' and 'empower'
- s11 (a) text overlaps: 'benchmarking' and 'attract'
- s11 (a) text overlaps: 'benchmarking' and 'more'

### Case-2024-CVCJ-JORU-rebuilt
- s4 (a) text overlaps: '1%' and '3%'
- s4 (a) text overlaps: '3%' and '7%'
- s7 (a) text overlaps: 'â¢Elderly' and 'technol-'
- s9 (a) text overlaps: 'performance' and 'indicater'
- s20 (a) text overlaps: 'Total' and '(month)'
- s20 (a) text overlaps: 'revenue' and '(month)'

### Case-2024-YESS-Vanke-rebuilt
- s6 (a) text overlaps: '7â°' and '7â°'
- s6 (a) text overlaps: '6â°' and '6â°'
- s14 (a) text overlaps: '500' and '500'
- s14 (a) text overlaps: '463' and '463'
- s17 (a) text overlaps: 'China' and 'Greenland'
- s17 (a) text overlaps: 'Overseas' and 'Holdings'
- s17 (c) 5 columns at x 9.07-12.31 in do not share a baseline (bottoms 3.09 to 3.45 in)
