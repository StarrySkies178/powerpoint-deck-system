// H10 A: copy of AT Kearney charts slide 80. Title from the build's frame (measured profile), rest placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "AT-Kearney-charts", title: "Excel – Pie chart and column", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
