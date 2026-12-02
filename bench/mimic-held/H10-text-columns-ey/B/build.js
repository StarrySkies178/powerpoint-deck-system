// H10 build B (changed content, one column fewer): the frame (title, rules, footer) from the framework with a slide-242 profile;
// the body is the stored object ey-242, cut to three columns with extend() and refilled by build.py.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const { P, HOUSE } = L;
const prof = require("../A/ey242.profile.json");

P.useStyle(prof);
const pres = HOUSE.newDeck(require("pptxgenjs"), "Insight series");
const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
// title in the deck's title font (Arial bold, tracked); the theme font stays Calibri for the object's text
slide.addText([{ text: "Insight series", options: { fontFace: "Arial", charSpacing: 1.85 } }], { placeholder: "title" });

// EY master furniture: grey rule over the title, light rule over the footer, footer texts
slide.addShape(pres.shapes.LINE, { x: 0.495, y: 0.218, w: 9.0, h: 0, line: { color: "767676", width: 0.75 } });
slide.addShape(pres.shapes.LINE, { x: 0.495, y: 6.825, w: 9.0, h: 0, line: { color: "A4A4A4", width: 0.75 } });
const t = (s, x, y, w, h, o) => slide.addText(s, { x, y, w, h, fontFace: "Arial", margin: 0, valign: "top", isTextBox: true, ...o });
t("Page 18", 0.486, 7.0, 0.63, 0.5, { fontSize: 18, color: "9C9C9C", align: "center" });
t("Advisory: research and insight", 3.03, 7.0, 2.3, 0.5, { fontSize: 18, color: "6C6C6C", align: "center" });
t("Page 118", 0.5, 7.0, 1.2, 0.22, { fontSize: 12, color: "000000" });
t("Client briefing pack", 3.05, 7.0, 2.6, 0.22, { fontSize: 12, color: "000000" });

L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
