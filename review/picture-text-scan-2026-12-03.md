# Text and chart values held only in pictures, PDF-rebuilt references (2026-12-03, updated v2.160+)

Scan: every picture on every slide of the 23 PDF-rebuilt decks in Templates/ was read with tesseract (words at confidence 75+). A picture is listed when at least 3 of its words, or 2 of its numbers, appear in no native text box, table or chart that overlaps it. Tool: review/picture-text-tools/picscan.py.

Listed pictures: 140 at the start, 83 now.

Converted (text erased from the picture's own pixels, native text on the same lines; detext.py):
- v2.150-2.159: DoubleClick 13, Fusion 4, Starlight 16, Baincraft 17, CVCJ 13, YESS 4, BeAnInnovator 14; BASIL 7, TrueNorth 33, WhyConsulting 7 redrawn natively.
- v2.160+: DoubleClick 18 and 21 (persona paragraphs; the lines the rebuild had blurred, 'Cory will go to PT studio...' and the title 'Stress Reliever', written from the original page), Baincraft 6 (KPC card); BSTORM 11 redrawn natively (its new footer-logo crop is listed below as a picture with text: a logo, kept as a picture on purpose).
- v2.216: TrueNorth 21 and 22 redrawn natively (label columns were pictures, OCR text split over them; fix_tn21_22.py).
- v2.217: Shibaco 2 (executive summary) rebuilt natively; the four photo panels kept as pictures with their text removed and native text on top (fix_sb2.py, sb2_photos.py).
- v2.218: DoubleClick 13 scenario chart (Bear / Base / Bull 2019-2024E) made one native chart, values read from the original page (dc13_chart.py).
- v2.219: IIVA 18 right panel (drawn stacked columns with axis breaks, three columns were pictures) redrawn natively, with its percentages, headings and the lost 2021 'Sales Expense' fill (fix_iiva18.py).
- v2.220: YESS 17 both Vanke charts made native combo charts (columns + YoY line on a secondary axis; the line's points read from the drawn line, which has no labels) (yess17_charts.py).
- v2.221: TrueNorth 26 P&L table (pieces, OCR boxes and two pictures) made one native table; title '(bj:' corrected to '(b):' (tn26_table.py).
- v2.222: Vaccine 3 (Post-90s share columns, expected-salary bars, frames and legend were one picture) and Vaccine 4 (US / China segment columns were pictures) made native charts (vac3_charts.py, vac4_charts.py).
- v2.226-2.229: TrueNorth 12 (held8 H07), DoubleClick 13 (waterfall and text), DoubleClick 7, 11 and 23 (page snapshots) redrawn natively.
- v2.230: CVCJ 14 (page snapshot under OCR text) redrawn natively (fix_cvcj14.py).
- v2.232: Baincraft 20 (native table, line chart, formula tree) and 26 (site selection cards, Xi'an map crop) redrawn natively (fix_bc20.py, fix_bc26.py).
- v2.233: YESS 9 (Vanke Suiyuan CCRC, screenshot page) redrawn natively; photo text inpainted (fix_ys9.py).
- v2.234: TrueNorth 6 (customer types) redrawn natively, with a native radar chart (fix_tn6.py).
- v2.235: BSTORM 2 (executive summary) and 5 (consumer analysis, native matrix and bar chart) redrawn natively; photo text inpainted (fix_bs2.py, fix_bs5.py).
- v2.236: BASIL 5 (four native charts, map crop) and 10 (services, pricing, smart devices) redrawn natively (fix_ba5.py, fix_ba10.py). Correction to the v2.235 line count: the list stood at 102 after it, not 101.
- v2.237: BeAnInnovator 6 (Genki Forest mekko and channel heat map) redrawn natively, logos as crops (fix_gk6.py).
- v2.238: Vaccine 12 (user community puzzle) redrawn natively; puzzle kept as a crop with its text inpainted (fix_vc12.py).
- v2.242: BSTORM 8 (city map, criteria panels) and 15 (gantt, cost chart, profit formula, risk field) redrawn natively (fix_bs8.py, fix_bs15.py).
- v2.244: CVCJ 4 (combo chart, broken-axis pattern bars, consumption table) and 12 (mechanism table, native waterfall and EBIT/YOY combo) redrawn natively (fix_cvcj4.py, fix_cvcj12.py).
- v2.245: ChillChili 5 (consumer mekko, persona rows) and 12 (supply-chain pain points) redrawn natively (fix_cc5.py, fix_cc12.py).
- v2.246: YESS 14 (financial forecast: native revenue columns, native EBIT-margin lines, gantt, risk matrix) redrawn natively (fix_ys14.py).
- v2.247: Baincraft 10 (journey table and CRM loop) redrawn natively (fix_bc10.py).
- v2.248: TNT 5 (segment x purpose heat grid, KPC panels) redrawn natively (fix_tnt5.py).
- v2.249: WhyConsulting 6 (share mekko, tier bars, income chart, white spaces) redrawn natively (fix_wc6.py).
- v2.250: Starlight 9 (pull-flow arrows, level row, control-tower panels) redrawn natively; maps kept as a crop with labels native (fix_sl9.py).
- v2.251: Shibaco 11 (why / where / how vending machines: reasons, VM columns to scale, city scatter, format panels) redrawn natively (fix_sb11.py).
- v2.252: IIVA 7 (price x sales scatter, entry timeline, native share bars) redrawn natively (fix_iiva7.py).

Open, by kind: 'page snapshot under native content' = whole-slide pictures behind rebuilt text (need a slide rebuild); 'chart values' = numbers only in pixels (need native charts read from the original); 'text block' = patches like the converted ones; 'logo or footer' = keep.

## Case-2016-OldDriver-LG-HH-SUM37: 6 at start, 6 now
- s4  at [349, 210, 133, 52]: text block; 3 uncovered words (0 numbers): The history of
- s4  at [349, 513, 133, 39]: text block; 5 uncovered words (0 numbers): THE FACE SHOP NATURAL STORY
- s11  at [540, 218, 153, 67]: text block; 3 uncovered words (0 numbers): The saga of
- s21  at [676, 459, 145, 56]: text block; 3 uncovered words (0 numbers): The history of
- s21  at [670, 418, 145, 43]: text block; 3 uncovered words (0 numbers): THE NATURAL STORY
- s21  at [771, 595, 706, 162]: text block; 25 uncovered words (1 numbers): The History of Whoo ISA KNOX BEYOND Sooryehan Dermalift VDL SU:M37 ChungYoonJin belif Cathycat

## Case-2016-Sparkle-Shiseido-China: 0 at start, 0 now

## Case-2020-Baincraft: 12 at start, 6 now
- s1 Picture 1 at [36, 24, 1400, 788]: page snapshot under native content; 6 uncovered words (0 numbers): if BAINCRAFT Growth Strategy for Super
- s5 Picture 470 at [750, 266, 257, 524]: text block; 6 uncovered words (1 numbers): Product offering Member ~0.4+ akes hoo
- s9 Picture 205 at [84, 201, 623, 221]: chart values; 3 uncovered words (3 numbers): 100 150 200
- s13 Picture 232 at [855, 275, 144, 36]: chart values; 2 uncovered words (2 numbers): 50 135
- s19 Picture 214 at [464, 505, 976, 106]: text block; 3 uncovered words (0 numbers): bar —Social space
- s25 Picture 5 at [162, 198, 1249, 621]: page snapshot under native content; 19 uncovered words (12 numbers): 13 114 17 13 40 10 218 10 216 116 106 Economy Biz area

## Case-2020-DoubleClick: 9 at start, 2 now
- s24 Picture 73 at [509, 213, 89, 113]: chart values; 2 uncovered words (2 numbers): 3.85% 2.88%
- s26 Picture 108 at [915, 290, 524, 184]: text block; 3 uncovered words (0 numbers): SunPig Shape LikingFit

## Case-2020-Gym-case-brief: 0 at start, 0 now

## Case-2020-TNT: 6 at start, 5 now
- s1 Picture 3 at [0, 3, 1454, 821]: page snapshot under native content; 6 uncovered words (0 numbers): Super Monkey Growth Strategy Mainland China
- s3 Picture 1 at [0, 3, 1440, 822]: page snapshot under native content; 3 uncovered words (0 numbers): Customer Competitive Landscape
- s4 Picture 217 at [184, 399, 290, 112]: chart values; 5 uncovered words (4 numbers): 444 26.0 79.0 in 494
- s7 Picture 1 at [0, 2, 1441, 823]: page snapshot under native content; 5 uncovered words (0 numbers): Overview Online New Store CRM
- s17 Picture 130 at [750, 154, 686, 298]: text block; 9 uncovered words (2 numbers): Baseline Revenue Growth Breakdown (RMB Mn) 357 235 CRM

## Case-2020-Vaccine: 4 at start, 1 now
- s17 Picture 42 at [291, 96, 371, 144]: text block; 7 uncovered words (0 numbers): Invest heavily on coach incubation and course

## Case-2021-ChillChili-Xianfeng: 7 at start, 4 now
- s7 Picture 258 at [617, 430, 394, 344]: text block; 14 uncovered words (0 numbers): and solve Urgent pain points Set up integrate omni-channel to increase and remain traffics
- s7 Picture 259 at [1034, 436, 373, 197]: text block; 6 uncovered words (0 numbers): Implement strategy to raise utilization rate
- s9 Picture 403 at [518, 407, 381, 224]: chart values; 3 uncovered words (3 numbers): 60% 80% 10%
- s14 Picture 87 at [35, 120, 690, 426]: text block; 17 uncovered words (0 numbers): Subbrand mix new operating model RPS improvement Flexible stock management New VIP system Delivery

## Case-2021-FruitCo-case-brief: 1 at start, 1 now
- s1 Picture 25 at [1050, 24, 344, 63]: text block; 5 uncovered words (0 numbers): Athi Peking University Consulting Associatio

## Case-2021-Starlight-FruitCo: 5 at start, 3 now
- s1 Picture 1 at [0, 1, 1471, 825]: page snapshot under native content; 10 uncovered words (1 numbers): Growth Strategy Develop as Lifestyle 2021 Bain Cup Case Competition
- s7 Picture 218 at [1057, 413, 358, 345]: text block; 7 uncovered words (0 numbers): Data-driven personalized Smart customer journey Increase repurchase
- s10 Picture 5 at [19, 170, 1405, 658]: page snapshot under native content; 28 uncovered words (0 numbers): Pre opening marketing suggestions Quality Guaranteed Reason-free measurement delivery refund policy Automatic 

## Case-2021-TrueNorth-Xianfeng: 10 at start, 3 now
- s4 Picture 101 at [47, 342, 190, 231]: chart values; 3 uncovered words (3 numbers): ~750 72% 2%
- s11 Picture 190 at [281, 148, 377, 639]: text block; 43 uncovered words (4 numbers): 20m? Customer: the only O20 Chain Operation: direct-ownership Positioning: high-end Variety: ~100 SKUs process
- s23 Picture 45 at [1290, 123, 45, 117]: chart values; 2 uncovered words (2 numbers): 998 702

## Case-2021-WhyConsulting-Pagoda: 12 at start, 9 now
- s2 photo (original pixels) at [854, 593, 274, 174]: text block; 10 uncovered words (0 numbers): Launch fruit plate product in to fulfill demand white space
- s2 Picture 163 at [1058, 318, 314, 52]: text block; 6 uncovered words (0 numbers): Consumer analysis: The KPCs are customers
- s2 Picture 167 at [867, 641, 234, 126]: text block; 10 uncovered words (1 numbers): Launch fruit product in t1-2 to fulfill demand white space
- s4 Picture 104 at [808, 291, 574, 321]: chart values; 4 uncovered words (4 numbers): -0.4% 280 4.6% 4.0%
- s9 Picture 1 at [31, 151, 1393, 674]: page snapshot under native content; 46 uncovered words (1 numbers): Vision Open ~4,200 stores nationwide seize fast-mover advantage and create brand that is closer
- s11 Picture 14 at [169, 191, 1254, 635]: page snapshot under native content; 34 uncovered words (2 numbers): Shopping center Affordable cost-effective fresh Stylish designed classy your proximity middle class life Elder
- s12 Picture 67 at [720, 156, 721, 407]: text block; 4 uncovered words (0 numbers): e.g. Package: Pricing: Cherry
- s13 Picture 183 at [468, 157, 478, 228]: text block; 20 uncovered words (0 numbers): Highest resource needed Best quality of expansion through thorough control of store operation Slowest
- s14 Picture 179 at [1217, 757, 223, 71]: text block; 3 uncovered words (1 numbers): an WhyConsutting 15

## Case-2022-BeAnInnovator-GenkiForest: 7 at start, 5 now
- s1 Picture 6 at [0, 5, 1426, 817]: page snapshot under native content; 11 uncovered words (1 numbers): Growth Strategy Proposal Meet Genki Forest Anywhere Anytime 2022 Bain Cup
- s7 Picture 18 at [51, 688, 179, 77]: text block; 4 uncovered words (0 numbers): Genki Forest’s Target Consumer
- s7 Picture 20 at [50, 263, 660, 414]: chart values; 5 uncovered words (5 numbers): 9.2% 2.6% 45.0% 10.4% 9.1%
- s18 Picture 287 at [629, 443, 179, 318]: chart values; 2 uncovered words (2 numbers): 03 04
- s19 Picture 1 at [0, 2, 1471, 824]: page snapshot under native content; 5 uncovered words (1 numbers): 2022 Bain Cup Case Competition

## Case-2022-Carbonated-case-brief: 2 at start, 2 now
- s1 Picture 36 at [1063, 22, 348, 63]: text block; 4 uncovered words (0 numbers): Peking University Consulting Association
- s2 Picture 43 at [1064, 19, 348, 63]: text block; 4 uncovered words (0 numbers): Peking University Consulting Association

## Case-2022-Fusion-GenkiForest: 3 at start, 2 now
- s5 Picture 22 at [47, 296, 211, 131]: text block; 3 uncovered words (0 numbers): Urban White Collar
- s5 Picture 24 at [242, 544, 467, 119]: chart values; 2 uncovered words (2 numbers): 65% 28%

## Case-2022-IIVA-GenkiForest: 8 at start, 4 now
- s8 Picture 197 at [440, 239, 641, 470]: text block; 21 uncovered words (6 numbers): 15 25 375 400 Strong in CVS, Generally has good Weak in GS, M&P
- s11 Picture 238 at [21, 119, 1437, 708]: page snapshot under native content; 21 uncovered words (9 numbers): 54% Negotia CVS/GS 1.09 0.64 chain power Store... 1.00 1.0 margin Less profit sharing
- s15 Picture 58 at [52, 460, 222, 300]: chart values; 2 uncovered words (2 numbers): 13% 1%
- s16 Picture 40 at [9, 131, 861, 188]: text block; 16 uncovered words (1 numbers): restaurants with 20% ex-factory Focus marketing “Genki in the restaurant” ish mil ids to

## Case-2022-Shibaco-GenkiForest: 10 at start, 6 now
- s1 Picture 1 at [53, 0, 1417, 827]: page snapshot under native content; 8 uncovered words (1 numbers): Growth Strategy for Genki Forest Shiba Co. 20/05/2022
- s3 Picture 266 at [23, 597, 679, 156]: text block; 13 uncovered words (0 numbers): Rising health concern Genki's success Consumption upgrade encourages companies to develop the market
- s4 Picture 1 at [0, 88, 1450, 660]: page snapshot under native content; 20 uncovered words (1 numbers): Internal Performance Evaluation Channels: Under-penetration Tier Offerings: Absence of 2nd best seller Brandin
- s5 Picture 250 at [48, 437, 104, 95]: text block; 3 uncovered words (0 numbers): New White Collar
- s6 Picture 677 at [46, 250, 97, 177]: text block; 3 uncovered words (1 numbers): Modern Trade ~30%
- s13 Picture 6 at [40, 128, 1431, 699]: page snapshot under native content; 27 uncovered words (4 numbers): 48% Evoke feeling 46% Proposition relaxation 77% 24% We outdoor Launch make Suggestions activities

## Case-2022-WXYZ-NongfuSpring: 5 at start, 5 now
- s1 photo (original pixels) at [191, 1, 1273, 822]: page snapshot under native content; 3 uncovered words (0 numbers): Ke GOM PANY
- s2 Picture 16 at [48, 271, 1365, 271]: text block; 29 uncovered words (0 numbers): Product Distribution Innovate premium Launch premium product target nutrition, design glass bottle package Tar
- s2 Picture 17 at [58, 541, 941, 158]: text block; 17 uncovered words (0 numbers): Qicha: Mix Match Bravely Target: town youngster, blue collar, Gen Value: value money, unique
- s2 Picture 18 at [47, 544, 952, 155]: text block; 19 uncovered words (2 numbers): Qicha: Mix Match Bravely Target: town youngster, blue collar, Gen Value: value money, unique
- s9 Picture 54 at [190, 162, 402, 378]: chart values; 4 uncovered words (4 numbers): 0% (0.3) 48% 5%

## Case-2024-BASIL-Taikang: 3 at start, 1 now
- s12 Picture 11 at [25, 180, 1446, 648]: page snapshot under native content; 7 uncovered words (0 numbers): Offline Marketing Online Marketing Promotional Activities portfolio;

## Case-2024-BSTORM-DAJIA: 7 at start, 5 now
- s1 Picture 1 at [0, 0, 1471, 782]: page snapshot under native content; 5 uncovered words (1 numbers): 5-Year Growth Strategy for DAJIA
- s3 Picture 1 at [218, 0, 1253, 827]: page snapshot under native content; 4 uncovered words (0 numbers): Competitor Analysis Consumer Analysis
- s4 Picture 290 at [125, 576, 179, 57]: chart values; 2 uncovered words (2 numbers): 2.316 4.284
- s10 Picture 22 at [47, 244, 363, 469]: text block; 6 uncovered words (0 numbers): Daily Medic Reguiar Chock Entertainment ents
- s11 footer logos at [1143, 802, 262, 22]: logo or footer; 3 uncovered words (0 numbers): BAIN COMPANY BSTORM

## Case-2024-CVCJ-JORU: 11 at start, 7 now
- s2 Picture 65 at [1138, 463, 290, 240]: text block; 7 uncovered words (0 numbers): Hindsight venture strategy regular strategic evaluation mechanism
- s2 Picture 66 at [38, 468, 258, 232]: text block; 11 uncovered words (0 numbers): Insight Innovation Technology as strategic support Explore new models of smart
- s5 Picture 64 at [743, 130, 255, 126]: text block; 3 uncovered words (0 numbers): Customer demand Neee
- s8 Picture 134 at [18, 355, 477, 240]: text block; 5 uncovered words (0 numbers): Make care plan stick it
- s8 Picture 136 at [13, 712, 957, 107]: text block; 4 uncovered words (0 numbers): nutritious meal plans, etc.
- s9 Picture 52 at [142, 517, 128, 246]: chart values; 2 uncovered words (2 numbers): 56% 14%
- s11 Picture 58 at [706, 111, 329, 342]: text block; 7 uncovered words (0 numbers): Service introdu- ction:WeChat Video Channel: Science popula-

## Case-2024-SeniorLiving-case-brief: 0 at start, 0 now

## Case-2024-YESS-Vanke: 12 at start, 6 now
- s2 Picture 56 at [178, 453, 424, 201]: text block; 11 uncovered words (0 numbers): high-q comprehensive elderly care service center combining medical and nursing care
- s2 Picture 57 at [601, 455, 419, 199]: text block; 12 uncovered words (0 numbers): To build high-end CCRC providing continuum of care living state with multiple
- s8 Picture 4 at [17, 124, 1421, 663]: page snapshot under native content; 15 uncovered words (0 numbers): Vanke Positioning Elderly Introduce elderly from Gerontechnology Platform Recruiting Amenities Retaining Occup
- s10 Picture 85 at [18, 179, 251, 649]: text block; 7 uncovered words (0 numbers): Heyu Elderly Property rights sales Deposit leasing
- s11 Picture 67 at [307, 215, 397, 389]: text block; 4 uncovered words (0 numbers): Beijing Shenyang Changchun Xian
- s16 Picture 4 at [30, 133, 1412, 613]: page snapshot under native content; 29 uncovered words (1 numbers): Elderly Care Business Model Occupancy Lump-Sum Usage Payment Leasing Yiyuan Suiyuan Heyu of Usage
