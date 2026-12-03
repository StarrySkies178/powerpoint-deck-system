// H09 build B (changed content): blank slide at the reference deck's own size (4:3, 17284700 x 12966700 EMU) with the slide's
// title text box (white bold Arial 35 pt, as in the source slide). Frame and diagram are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
const W = 17284700 / 914400, H = 12966700 / 914400;
(async () => {
  const pres = new pptxgen();
  pres.defineLayout({ name: "REF", width: W, height: H }); pres.layout = "REF";
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  pres.title = "Strategy 1: Phygital";
  const s = pres.addSlide();
  s.addText("Strategy 1: join branch and digital channels into one customer journey; Focus on building the app-to-branch (A2B) route",
    { x: 0.691, y: 0.7125, w: 17.518, h: 1.196, fontFace: "Arial", fontSize: 35, bold: true, color: "FFFFFF",
      align: "center", valign: "top", margin: 0, objectName: "Title", isTextBox: true });
  // v2.144 (G6): the copy keeps the source deck's theme font (Calibri) and text colour (000000) through
  // place(fonts="original", colours="original"); the deck setup no longer names them (it did: HOUSE.FONT.latin and finalize colors).
  const out = path.join(__dirname, "candidate.pptx");
  await pres.writeFile({ fileName: out });
  await L.HOUSE.finalize(out, { name: "Reference: Case-2017-LittleBoat-GREE-digital" });
})();
