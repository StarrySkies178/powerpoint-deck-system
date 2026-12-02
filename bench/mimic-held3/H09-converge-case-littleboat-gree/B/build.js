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
  // The source deck's theme fonts are Calibri (major and minor). The stored object's runs that used the theme font
  // carry "+mn-lt", so the copy's theme must name Calibri, as a profile's fonts.latin would (no profile exists).
  L.HOUSE.FONT.latin = "Calibri";
  // Text that names no colour inherits the theme's dk1: the source deck's theme (Office: dk1 000000) is used for
  // the copy, as read from Templates/Case-2017-LittleBoat-GREE-digital.pptx ppt/theme/theme1.xml.
  const SRC_THEME = { dk1: "000000", lt1: "FFFFFF", dk2: "1F497D", lt2: "EEECE1", accent1: "4F81BD", accent2: "C0504D",
    accent3: "9BBB59", accent4: "8064A2", accent5: "4BACC6", accent6: "F79646", hlink: "0000FF", folHlink: "800080" };
  const out = path.join(__dirname, "candidate.pptx");
  await pres.writeFile({ fileName: out });
  await L.HOUSE.finalize(out, { colors: SRC_THEME, name: "Reference: Case-2017-LittleBoat-GREE-digital" });
})();
