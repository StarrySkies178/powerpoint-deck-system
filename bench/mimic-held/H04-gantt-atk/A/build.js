// H04-gantt-atk, Build A: the frame in the AT Kearney look (profile measured from the picture);
// build.py then places the slide's own stored object atk-015 and the deck's red banner (atk-096 element 4).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const prof = require(path.resolve(__dirname, "../atk.profile.json"));
L.P.useStyle(prof);   // no Style/refs profile exists for this deck: use the one measured for this case
const { pres, slide } = L.start({
  title: "Think-cell – Gantt chart example",
  source: "1.  Place notes if any, above source\nSource: Any data presented in text or chart format should have a source identified; notes and sources are 8 point Arial, regular text",
});
// logo slot: no official logo file in Brand/logos, so the company name as a plain text label (Objects/images.md)
slide.addText("A.T. Kearney", { x: 0.27, y: 0.4, w: 1.6, h: 0.3, fontFace: "Arial", fontSize: 16, bold: true, color: "9B1717", margin: 0, valign: "middle" });
slide.addText("15", { x: 9.43, y: 7.23, w: 0.3, h: 0.2, fontFace: "Arial", fontSize: 9, color: "9C9C9C", align: "right", margin: 0, valign: "top" });
L.save(pres, path.resolve(__dirname, "candidate.pptx"));
