// H05 build B: the same design as McKinsey-frequently-used slide 173, new content.
// Size and title from a style profile measured on slide 173 by scripts/make_style_profile.py (saved in this folder).
const path = require("path");
process.env.PROFILES = __dirname;
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "McKinsey-frequently-used", title: "TWO ROUTES INTO THE NORDIC MARKET", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
