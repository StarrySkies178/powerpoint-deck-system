// H08 build A: frame in the reference look (in-memory profile measured from the original; Bain has no saved profile),
// then build.py places the deck's own frame object and the slide's stored object bain-032.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const { P, HOUSE } = L;
const TITLE = process.env.H08_TITLE || "Short split arrow - two";
// measured: slide 10.641 x 8.141 in (9729788 x 7443788 EMU); master title box x 0.197, y 0.064, w 10.011, h 0.99, anchor ctr,
// Verdana 26 pt, not bold, black. No rule/footer here: they come from objstore.frame_object.
const PROFILE = {
  source: "Bain-concept-diagrams.pptx", size: [9729788 / 914400, 7443788 / 914400],
  fonts: { latin: "Verdana", body: "Verdana", ea: null },
  title: { x: 0.197, y: 0.064, w: 10.011, h: 0.99, text_top: 0.34, text_bottom: 0.776, align_to: "top", pt: 26, bold: false, colour: "000000", sub: null, band: null, rule: null },
  crumb: null, body: { pt: 20, label_pt: 18, text: "000000" },
  margins: { left: 0.197, right: 0.217, body_top: 1.4 },
  source_line: { x: 0.2, y: 7.62, pt: 8, colour: "000000" }, page: null, footer: null,
  roles: { main: "CC0000", secondary: "777777", accent: "CC0000", text: "000000", grey1: "333333", grey2: "777777", grey3: "B2B2B2", grey4: "DDDDDD", panel: "DDDDDD", tint: "DDDDDD" },
  chart: { value_axis: false, gridlines: false, pt: null }, table: null, panel: null,
};
(async () => {
  P.useStyle(PROFILE);
  const pres = HOUSE.newDeck(require("pptxgenjs"), TITLE);
  const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
  P.frame(pres, slide, { title: TITLE });
  await L.save(pres, path.join(process.cwd(), "candidate.pptx"));
})();
