// H10 build A: copy of EY-graphics slide 94 (labelled rows). Slide shell only; objects are placed by build.py.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../prof");   // EY profile made by scripts/make_style_profile.py (10 x 7.5 in)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "EY-graphics", title: "", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
