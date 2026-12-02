// Build B: same design, new content. Title through the harness (profile made for build A), the rest by build.py.
const path = require("path");
process.env.PROFILES = path.join(__dirname, "../A");   // the profile made by scripts/make_style_profile.py for build A
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Case-2024-CVCJ-JORU-rebuilt", title: "Appendix 12: New openings" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
