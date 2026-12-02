# Build B: the same stored object with new content: every text refilled with set_texts(fixed=...), the frame's source
# texts refilled the same way. No count change: extend() cannot re-count any part of this object cleanly (report.md,
# Tool gaps). The object's picture charts (bars, three pies)
# carry their numbers baked into the pixels: no store tool can give them new numbers, so they are left out (report.md,
# Tool gaps). The other parts are lifted with element() and placed at their own size and place, in their own order.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
ST = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2024-BASIL-Taikang-rebuilt.pptx")
OUT = os.path.join(HERE, "candidate.pptx"); E = 914400

fr = o.frame_object(DECK, 7, "case24-basil")
fr = o.set_texts(fr, [], fixed={"Xinhuanet,": "IAS Macao,", "HKFTU Greater Bay Area": "Zhuhai Civil Affairs Bureau", "Service": "Report"})
print(o.place(OUT, 1, fr, [v / E for v in fr["bbox"]], ST,   # set_texts re-measures the frame's bbox to its contents
            layer="back", colours="original", fonts="original"))

ob = o.get(ST, "case24-basil-007")
ob = o.set_texts(ob, [], fixed={
    "Strategy Recommendation": "Market Entry Plan",
    "Increased Willingness of HK residents\nto seek eldercare in Guangdong": ["Growing Interest of Macau retirees", "to move into Zhuhai care homes"],
    "3": "4",
    "Supportive Policies": [["Enabling ", "Rules"]],
    "Benefit of moving into mainland eldercare homes\nSpacious room": ["Main reasons to choose mainland care homes", "Lower monthly fees"],
    "Nice environment": "Larger private rooms",
    "Lower price": "Family close by",
    "Over 80% of seniors willing to move to GBA": "Over 70% of retirees open to moving to Zhuhai",
    "Vacant Units in Guangdong Communities": "Spare Beds in Western GBA Care Homes",
    "Guangzhou": "Zhuhai", "Shenzhen": "Zhongshan", "Foshan": "Jiangmen",
    "2014": "2016",
    "Residential Care Services\nScheme in Guangdong": ["Cross-boundary Elderly Care", "Allowance in Guangdong"],
    "2019": "2020",
    "Interim Measures for Participation\nin Social Insurance by Hong Kong\nResidents in the Mainland": [["Rules on ", "Medical Insurance Cover"], "for Macau Residents Living", "in Zhuhai and Hengqin"],
    "2023": "2022",
    "Memorandum of Cooperation": "Framework Agreement",
    "on Care for the Elderly": "on Senior Care Services",
    "2024": "2025",
    "Elderly Health Care\nVoucher GBA Pilot Scheme": ["Macau Elderly Care", "Subsidy Zhuhai Pilot"],
    "24-hour care and nursing\nIndividual care plan formulation\nMonthly medical consultation\nTransport and escort to hospitals":
        ["Round-the-clock nursing", "Personal care plan per resident", "Fortnightly doctor visits", "Escort to clinics in Macau"],
    "Corporate with TAIKANG\nPENSION, providing consultation\nto younger potential customers\ne.g. children of current customers":
        ["Partner with MACAU SOCIAL", "WELFARE BUREAU, referring", "seniors on its waiting list", "e.g. seniors in subsidised homes"],
    "Provide transport to eligible\nmedical institutions\nHelp the elderly in need use\nmedical vouchers":
        ["Run shuttle buses to partner", "hospitals in Zhuhai", "Help residents claim the", "Macau care subsidy"],
    "Positive Outcome": "Expected Result",
    "Lowering vacancy": [["Lifting ", "bed-use"]],
    "community": "partner homes",
    "Improved asset utilization efficiency": "Higher bed utilisation",
    "Shortening payback period": "Faster return on capital",
})
CHART_PICS = ("cbb0a7385ee51646.png", "cbdbb1172b7ed4ec.png", "70fb3122e6570d02.png", "697b120e58b01f4f.png")  # bars, 3 pies
n = len(o.elements(ob)); left_out = []
for i in range(n):
    el = o.element(ob, i)
    if any(("MEDIA:" + m) in el["xml"] for m in CHART_PICS): left_out.append(i); continue
    o.place(OUT, 1, el, [v / E for v in el["bbox"]], ST, colours="original", fonts="original")
print("placed", n - len(left_out), "elements; left out (picture charts):", left_out)
