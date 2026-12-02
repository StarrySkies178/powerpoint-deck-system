// H08 build B: changed content. The frame (title) comes from the harness; the table, rules, "year 1" and
// the team footer are the deck's own stored objects, placed by build.py.
const path = require("path");
// the deck has no style profile in Style/refs: use the one measured by scripts/make_style_profile.py, with this
// slide's own title box (see ../profile/), kept inside this case folder
process.env.PROFILES = path.resolve(__dirname, "../profile");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ title: "Appendix 8: New expansion", ref: "Case-2024-CVCJ-JORU-rebuilt" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
