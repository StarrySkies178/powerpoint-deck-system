// H03 Build A: AT Kearney frame (inline style profile measured from the original, no stored profile exists)
// The org chart itself is placed by build.py from the stored object atk-001.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const PROFILE = require("../profile.js");
(async () => {
  L.P.useStyle(PROFILE);
  const pres = L.HOUSE.newDeck(require("pptxgenjs"), "Organizational chart");
  const slide = pres.addSlide({ masterName: L.HOUSE.LAYOUT.titleOnly });
  L.P.frame(pres, slide, { title: "Multi-layered organization chart variations",
    source: "1.  Place notes if any, above source\nSource: A.T. Kearney" });
  // logo slot: no official AT Kearney logo file in Objects/Brand/logos, so the company name as a text label (Objects/images.md)
  slide.addText("A.T. Kearney", { x: 0.267, y: 0.40, w: 1.6, h: 0.26, fontFace: "Arial", fontSize: 14, bold: true, color: "9B1717", margin: 0, valign: "middle" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
