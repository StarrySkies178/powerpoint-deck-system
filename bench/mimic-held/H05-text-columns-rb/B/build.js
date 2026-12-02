// H05 Build B: same design as rb slide 217, new content (post-merger integration project).
// Frame (title, rule under the header, footer) from a style profile measured off the original picture
// (no RB profile exists in Style/refs); the exhibit itself is the stored object rb-217, placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const PROFILE = {
  source: "Roland-Berger-modules.ppt (measured from original.png, slide 217)",
  size: [10.835, 7.5],
  fonts: { latin: "Arial", body: "Arial", ea: null },
  title: { text_top: 1.06, align_to: "top", x: 0.804, y: 1.06, w: 9.361, h: 0.722, pt: 21, lines: 1, bold: true,
           colour: "000000", anchor: "t", sub: null, band: null,
           rule: { x: 0, y: 0.83, w: 10.835, colour: "173037" } },
  body: { pt: 12, label_pt: 12, text: "000000" },
  margins: { left: 0.749, right: 0.754, body_top: 2.0 },
  source_line: null, page: null, footer: null,
  roles: { main: "366B7E", secondary: "B2D2DE", accent: "366B7E", text: "000000",
           grey1: "6C6C6C", grey2: "848484", grey3: "B4B4B4", grey4: "E4E4E4", panel: "E4E4E4", tint: "E4E4E4" },
  chart: { value_axis: false, gridlines: false, pt: null },
};
(async () => {
  L.P.useStyle(PROFILE);
  const { pres, slide } = L.start({ title: "Integration project: three phases in 18 weeks" });
  // footer: document name | page number, bottom right as on every RB module slide
  slide.addText("Module und Variations_E   |", { x: 6.6, y: 7.3, w: 3.58, h: 0.22, fontFace: "Arial", fontSize: 10, color: "000000", align: "right", valign: "top", margin: 0 });
  slide.addText("217", { x: 10.27, y: 7.25, w: 0.4, h: 0.22, fontFace: "Arial", fontSize: 10, bold: true, color: "000000", align: "left", valign: "top", margin: 0 });
  // logo slot: no official RB logo file in Brand/logos, so the company name as a text label (Objects/images.md)
  slide.addText([{ text: "Roland Berger", options: { bold: true, fontSize: 18, color: "173037", breakLine: true } },
                 { text: "Strategy Consultants", options: { fontSize: 11, color: "173037" } }],
                { x: 8.83, y: 0.24, w: 1.9, h: 0.46, fontFace: "Arial", align: "left", valign: "top", margin: 0, lineSpacingMultiple: 0.85 });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
