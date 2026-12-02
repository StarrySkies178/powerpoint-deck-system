// H01 build B: changed content. build.js writes the frame (title, source); build.py places the stored slide object.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const { HOUSE } = L;
(async () => {
  const pptxgen = require("pptxgenjs");
  const title = "Genki Forest tea drinks could bring about 21.8 Bn CNY of revenue in 2027";
  const source = "Note: See Appendix E for the outlet model\nSource: Genki Forest Channel Data, CICC Research, Store Survey, BeAniNnovator Analysis";
  // No style profile exists for this deck: the frame is the house layout, set to the original's look
  // (title 25 pt bold black Arial at 0.44 in / 0.47 in; source 9.5 pt black at the foot).
  L.P.useStyle(null);
  const pres = HOUSE.newDeck(pptxgen, title);
  const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
  // pptxgenjs keeps a placeholder's own look, so the title and source are text boxes in the original's look
  const box = { fontFace: "Arial", margin: 0, isTextBox: true };
  slide.addText(title, { ...box, x: 0.444, y: 0.43, w: 12.85, h: 0.5, fontSize: 25, bold: true, color: "000000", valign: "middle", wrap: false, objectName: "title" });
  slide.addText(source, { ...box, x: 0.395, y: 6.99, w: 9.5, h: 0.36, fontSize: 9.5, color: "000000", valign: "top", objectName: "source" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
