// Build A (same content): the slide and its title from the harness; the slide body and the deck's frame are placed
// from the store by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const TITLE = ["Increased willingness of HK residents to live in Guangdong eldercare communities, adequate", "units to accommodate them and supportive policies enable the introduction of HK senior citizens."];
// The deck has no style profile: the title placeholder takes the original's look (Arial 21.5 pt, regular, near-black,
// text from the top at 0.27 in, 12.65 in wide), set on this deck's own title layout, then the title is filled again.
function originalTitle(slide, text) {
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
