// H07 Build A: Roland Berger slide 352 "TOP DOWN", same content.
// Frame (title, rule, logo, footer) drawn here from the reference master's measured positions;
// the diagram itself is the stored object rb-352, placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
const { P, HOUSE } = L;
const EMU = 914400, e = (v) => v / EMU;
// Reference look (no stored profile for this deck): measured from the original picture, original.json and the deck master.
const PROFILE = {
  source: "Roland-Berger-modules.ppt", size: [10.835, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { x: e(734760), y: 1.06, w: 9.361, h: 0.722, text_top: 1.06, align_to: "top", pt: 21, bold: true, colour: "000000", band: null, rule: null },
  body: { pt: 17, label_pt: 17, text: "000000" },
  margins: { left: 0.866, right: 0.701, body_top: 1.3 },
  source_line: { x: 0.8, y: 7.05, pt: 9, colour: "000000" },
  roles: { main: "172F37", secondary: "B2D2DE", accent: "B2D2DE", text: "000000", grey1: "545454", grey2: "848484", grey3: "B4B4B4", grey4: "E4E4E4", panel: "E4E4E4" },
};
const CONTENT = {
  title: "TOP DOWN",
  dt: "Roland Berger Strategy Consultants", ftr: "Module und Variations_E", page: "352",
};
async function main(out, content) {
  P.useStyle(PROFILE);
  const pres = HOUSE.newDeck(pptxgen, content.title);
  const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
  P.frame(pres, slide, { title: content.title });
  // master furniture of the RB deck: rule under the header, logo (a picture in the original master), footer, page
  slide.addShape(pres.shapes.LINE, { x: 0, y: e(762120), w: e(9906120), h: 0, line: { color: "172F37", width: 0.74 } });
  slide.addImage({ path: path.join(__dirname, "rb-logo.jpeg"), x: e(8097840), y: e(262080), w: e(1130400), h: e(307800) });
  const ft = { fontFace: "Arial", fontSize: 9, color: "000000", margin: 0, valign: "top" };
  slide.addText(content.dt, { ...ft, x: e(6610320), y: e(6563880) - 0.015, w: e(2543040), h: e(137880), align: "right" });
  slide.addText(content.ftr, { ...ft, x: e(5688000), y: e(6705720) - 0.005, w: e(3465360), h: e(140040), align: "right" });
  slide.addShape(pres.shapes.LINE, { x: e(9269280), y: e(6734160), w: 0, h: e(123840), line: { color: "172F37", width: 0.74 } });
  slide.addText(content.page, { ...ft, x: e(9387000), y: e(6678360) - 0.015, w: e(519120), h: e(137880), bold: true, align: "left" });
  await L.save(pres, out);
}
module.exports = { main, PROFILE };
if (require.main === module) main(path.join(__dirname, "candidate.pptx"), CONTENT).catch((x) => { console.error(x); process.exit(1); });
