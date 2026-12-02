// Build B (changed content, same design): the slide and its title from the harness, the title in the original's look;
// the slide body and the deck's frame are placed and refilled from the store by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const TITLE = ["Growing interest of Macau retirees in Zhuhai-area care homes, spare beds to host them and new",
  "cross-border rules make a Macau senior intake programme viable."];
function originalTitle(slide, text) {   // the deck has no style profile: its title look, set on this deck's own title layout
  const ph = slide._slideLayout._slideObjects.find((o) => o._type === "placeholder" && o.options.placeholder === "title");
  Object.assign(ph.options, { x: 0.296, y: 0.27, w: 12.95, h: 0.775, fontSize: 21.5, bold: false, color: "020204", valign: "top" });
  const i = slide._slideObjects.findIndex((o) => o.options && o.options.placeholder === "title");
  slide._slideObjects.splice(i, 1);
  slide.addText(text.map((t, k) => ({ text: t, options: k < text.length - 1 ? { breakLine: true } : {} })), { placeholder: "title" });
}
(async () => {
  const { pres, slide } = L.start({ ref: "Case-2024-BASIL-Taikang-rebuilt", title: TITLE.join(" ") });
  originalTitle(slide, TITLE);
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
