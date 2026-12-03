// H05 build A: copy of McKinsey-frequently-used slide 173 ("2 COLUMN").
// Size and title come from a style profile measured on slide 173 by scripts/make_style_profile.py (saved in this folder,
// since the deck has none in Style/refs); the deck's own frame and the stored object are placed by build.py.
const path = require("path");
process.env.PROFILES = __dirname;
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "McKinsey-frequently-used", title: "2 COLUMN", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
