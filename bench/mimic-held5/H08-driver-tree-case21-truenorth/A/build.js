// Build A: copy of Case-2021-TrueNorth slide 21 (driver tree). Title from the harness; the rest is placed by build.py.
const path = require("path");
// the reference deck has no stored profile: one measured by scripts/make_style_profile.py is kept in this case folder
process.env.PROFILES = path.resolve(__dirname, "../profiles");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title: "Growth rate of whole fruit retail market breakdown", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
