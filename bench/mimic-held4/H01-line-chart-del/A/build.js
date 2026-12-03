// Build A: same content. Title through the harness frame with the Deloitte-timesaver profile.
// L.start would also put the profile's footer text and page number on the layout; the brief asks for the deck's own
// frame (objstore.frame_object, placed by build.py) instead, so the profile is applied here without its footer and
// page entries (otherwise both footers are drawn on top of each other). Everything else is L.start unchanged.
const path = require("path"), fs = require("fs");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const ROOT = path.resolve(__dirname, "../../../..");
(async () => {
  const prof = JSON.parse(fs.readFileSync(path.join(ROOT, "Style/refs/Deloitte-timesaver.profile.json"), "utf8"));
  delete prof.footer; delete prof.page;
  L.P.useStyle(prof);
  const pres = L.HOUSE.newDeck(require("pptxgenjs"), "Line charts");
  const slide = pres.addSlide({ masterName: L.HOUSE.LAYOUT.titleOnly });
  L.P.frame(pres, slide, { title: "Line charts", subtitle: "Two" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
