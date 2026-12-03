// Build B: same design as slide 21, new content and one year fewer (2 forecast years instead of 3).
const path = require("path");
// the reference deck has no stored profile: one measured by scripts/make_style_profile.py is kept in this case folder
process.env.PROFILES = path.resolve(__dirname, "../profiles");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title: "Growth rate of fresh fruit retail market breakdown", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
