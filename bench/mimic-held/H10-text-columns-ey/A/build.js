// H10 build A: the frame (title, rules, footer) from the framework with a slide-242 profile;
// the body (intro text, four covers, four captions) is the stored object ey-242, placed by build.py.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const { P, HOUSE } = L;
const prof = require("./ey242.profile.json");

P.useStyle(prof);
const pres = HOUSE.newDeck(require("pptxgenjs"), "Thought leadership");
const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
// title in the deck's title font (Arial bold, tracked); the theme font stays Calibri for the object's text
slide.addText([{ text: "Thought leadership", options: { fontFace: "Arial", charSpacing: 1.85 } }], { placeholder: "title" });

// EY master furniture: grey rule over the title, light rule over the footer, footer texts
slide.addShape(pres.shapes.LINE, { x: 0.495, y: 0.218, w: 9.0, h: 0, line: { color: "767676", width: 0.75 } });
slide.addShape(pres.shapes.LINE, { x: 0.495, y: 6.825, w: 9.0, h: 0, line: { color: "A4A4A4", width: 0.75 } });
const t = (s, x, y, w, h, o) => slide.addText(s, { x, y, w, h, fontFace: "Arial", margin: 0, valign: "top", isTextBox: true, ...o });
t("Page 22", 0.486, 7.0, 0.63, 0.5, { fontSize: 18, color: "9C9C9C", align: "center" });
t("Advisory: focus on performance", 3.03, 7.0, 2.3, 0.5, { fontSize: 18, color: "6C6C6C", align: "center" });
t("Page 242", 0.5, 7.0, 1.2, 0.22, { fontSize: 12, color: "000000" });
t("Useful PowerPoint graphics", 3.05, 7.0, 2.6, 0.22, { fontSize: 12, color: "000000" });

L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
