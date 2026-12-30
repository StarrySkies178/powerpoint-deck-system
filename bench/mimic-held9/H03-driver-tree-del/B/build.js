// H03 B: same design, changed content (EBITDA driver tree, six markets instead of five periods).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Deloitte-timesaver", title: "Driver trees", subtitle: "EBITDA drivers by market", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
