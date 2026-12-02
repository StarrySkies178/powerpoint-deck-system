// Build A: the deck's own title through the harness; the slide's stored object and frame are placed by build.py.
const path = require("path");
process.env.PROFILES = __dirname;   // the deck has no stored profile: one made by scripts/make_style_profile.py, kept in this folder
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Case-2024-CVCJ-JORU-rebuilt", title: "Appendix 11: New expansion" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
