// Build B: slide 33 of case21-truenorth refilled with new content. The title comes from the harness frame; the deck's own frame
// (logo, source line) and the slide's stored object are placed by build.py.
const path = require("path");
// The deck has no profile in Style/refs: the case folder holds one measured by scripts/make_style_profile.py (unedited).
process.env.PROFILES = path.resolve(__dirname, "..");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title: "Coffee consumer survey questionnaire" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
