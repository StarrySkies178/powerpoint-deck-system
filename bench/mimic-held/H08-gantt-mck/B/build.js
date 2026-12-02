// H08-gantt-mck, build B (changed content). The slide frame (size, title) comes from a style profile measured
// from the original (original.json + the picture; the McKinsey library has no stored profile). The Gantt grid
// itself is the stored object mck-266, placed by build.py. Footnote, source and page number are the template's
// frame text (cleaned out of the store), drawn here as text boxes at their measured places.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const { P, HOUSE } = L;

const PROFILE = {
  source: "McKinsey-frequently-used.ppt (measured from slide 266 picture)",
  size: [9.799, 7.351],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { text_top: 0.581, text_bottom: 0.848, align_to: "top", x: 0.134, y: 0.581, w: 9.425, h: 0.267,
    pt: 16, lines: 1, bold: false, colour: "000000", anchor: "t", band: null, rule: null },
  body: { pt: 14, label_pt: 14, text: "000000" },
  margins: { left: 0.134, right: 0.24, body_top: 1.38 },
  source_line: null, page: null, footer: null,
  roles: { main: "000000", secondary: "545454", accent: "B46C24", text: "000000",
    grey1: "3C3C3C", grey2: "848484", grey3: "B4B4B4", grey4: "E4E4E4", panel: "F2F2F2" },
  chart: { value_axis: false, gridlines: false, pt: 14 },
};

module.exports = function build(f) {
  P.useStyle(PROFILE);
  const pres = HOUSE.newDeck(require("pptxgenjs"), f.title);
  const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
  P.frame(pres, slide, { title: f.title });
  const t = (text, x, y, w, o = {}) => slide.addText(text, { x, y, w, h: 0.22, fontFace: "Arial", fontSize: 12,
    color: "000000", margin: 0, valign: "top", isTextBox: true, ...o });
  t("*", 0.766, 6.87, 0.2);
  t(f.footnote, 1.766, 6.87, 6.5);
  t("Source:", 0.134, 7.12, 1.2);
  t(f.source, 1.766, 7.12, 6.5);
  t(f.page, 8.915, 7.12, 0.645, { align: "right" });
  return pres;
};

if (require.main === module) {
  const pres = module.exports({ title: "Person-days per workstream", footnote: "Fieldwork weeks 14 and 15 only; week 16 is held as a buffer", source: "Project plan v3, steering committee of 2 April", page: "12" });
  L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("frame written"));
}
