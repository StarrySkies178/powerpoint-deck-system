// H07 build B: new content, same design. The slide's title, set through the framework's own master (house.js useStyle) with the look
// measured from the original (no BearingPoint profile exists). The deck frame and the exhibit are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const TITLE = process.argv[2] || "Fighting the market/following the market";
const OUT = process.argv[3] || path.join(__dirname, "candidate.pptx");
// measured from the source slide: title box (0.271, 0.089, 7.831 x 1.028) in, insets 0.098 / 0.051 in, bottom-anchored,
// Arial 28 pt bold black; slide 10.83 x 7.5 in
const PROFILE = {
  source: "BearingPoint-diagrams (slide 9, measured)", size: [9902825 / 914400, 7.5],
  fonts: { latin: "Arial", ea: null },
  title: { x: 0.369, y: 0.089, w: 7.635, h: 1.028, text_bottom: 1.066, align_to: "bottom", pt: 28, bold: true, colour: "000000", band: null, rule: null },
  body: { pt: 12, label_pt: 12, text: "000000" },
  margins: { left: 0.352, right: 0.363, body_top: 1.4 },
  roles: { main: "B3B3FF", secondary: "6600CC", accent: "C9A063", text: "000000", grey1: "635E5B", grey2: "6A6A98", grey3: "A79E99", grey4: "CCCCCC", panel: "FFFFFF" },
  chart: {}, highlight: {},
};
(async () => {
  L.P.useStyle(PROFILE);
  const pres = L.HOUSE.newDeck(require("pptxgenjs"), TITLE);
  const slide = pres.addSlide({ masterName: L.HOUSE.LAYOUT.titleOnly });
  L.P.frame(pres, slide, { title: TITLE });
  await L.save(pres, OUT);
  console.log("wrote", OUT);
})();
