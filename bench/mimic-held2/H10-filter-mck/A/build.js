// Build A: copy of McKinsey-frequently-used slide 40 (filter). Title from the harness frame;
// frame (unit line, footnote/source, page number) and the exhibit are placed from the store by build.py.
const path = require("path");
process.env.PROFILES = process.env.PROFILES || path.resolve(__dirname, "..");   // mck.profile.json (made by scripts/make_style_profile.py)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "mck", title: "LEVEL 1" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
