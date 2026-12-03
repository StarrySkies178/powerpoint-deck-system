// H10 B: same design as AT Kearney charts slide 80, new content (title from the build's frame; rest by build.py).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "AT-Kearney-charts", slide: 80, title: "Sales 2025 – Regions and segments", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
