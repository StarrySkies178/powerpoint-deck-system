// H07 build A: the empty 10.83 x 7.5 in slide (the BCG deck's 4:3 size) and its title, set as the source slide's
// title placeholder sets it (box 1.262/0.694/8.314/0.773 in, 22 pt bold Arial, black, centred, top-anchored).
// The BCG deck has no style profile, so the house frame (L.start) is not used; build.py places the deck's own frame
// (objstore.frame_object) and the slide's stored object bcg-051.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
const TITLE = process.env.H07_TITLE || "RECOMMENDED  FORMAT  FOR  TABLES  AND  BOXES";
(async () => {
  const pres = new pptxgen();
  pres.defineLayout({ name: "BCG", width: 10.83, height: 7.5 });
  pres.layout = "BCG";
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  const s = pres.addSlide();
  s.addText(TITLE, {
    x: 1.262, y: 0.694, w: 8.314, h: 0.773, fontFace: "Arial", fontSize: 22, bold: true, color: "000000",
    align: "center", valign: "top", margin: [3.52, 3.52, 1.42, 1.42], isTextBox: true, objectName: "title",
  });
  await L.save(pres, path.resolve(__dirname, "candidate.pptx"));
})();
