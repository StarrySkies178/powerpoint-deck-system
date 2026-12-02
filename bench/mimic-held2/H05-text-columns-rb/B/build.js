// H05 build B: same design as slide 241 "Text blocks (4)" of Roland-Berger-modules, new content.
// Planned with 5 columns; extend(rb-241, 5) breaks the object (report.md, Tool gaps), so B keeps 4 columns.
// The deck has no style profile, so the slide's measured look (original.json: size, title box, font, colours)
// is given to the framework as an in-build profile (P.useStyle), then the harness's frame fills the title.
// Logo, rule, footer and page number come from the deck's own frame (build.py, objstore.frame_object),
// so the profile names no rule, footer or page number.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const { P, HOUSE } = L;

const PROFILE = {
  source: "Roland-Berger-modules.ppt (slide 241, measured from original.json)",
  size: [10.835, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { text_top: 1.055, text_bottom: 1.824, align_to: "top", x: 0.804, y: 1.102, w: 9.361, h: 0.722,
    pt: 21, lines: 1, bold: true, colour: "000000", anchor: "t", sub: null, band: null, rule: null },
  body: { pt: 13, label_pt: 12, text: "000000" },
  margins: { left: 0.75, right: 0.759, body_top: 2.0 },
  source_line: null, page: null, footer: null,
  roles: { main: "B2D2DE", secondary: "FFAA00", accent: "FFAA00", text: "000000",
    grey1: "545454", grey2: "848484", grey3: "B4B4B4", grey4: "E4E4E4", panel: "E4E4E4", tint: "E4E4E4" },
  chart: { value_axis: false, gridlines: false, pt: null },
};

const TITLE = process.env.H05_TITLE || "Four levers to lift plant margin by 2025";
const OUT = process.env.H05_OUT || path.join(__dirname, "candidate.pptx");

(async () => {
  P.useStyle(PROFILE);
  const pres = HOUSE.newDeck(require("pptxgenjs"), TITLE);
  const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
  P.frame(pres, slide, { title: TITLE });
  await L.save(pres, OUT);
  console.log("wrote", OUT);
})();
