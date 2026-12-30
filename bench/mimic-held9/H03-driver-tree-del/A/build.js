// H03 A: Deloitte-timesaver slide 43, same content. Title from the harness; frame and tree from the store (build.py).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Deloitte-timesaver", title: "Driver trees", subtitle: "Moons showing base trends", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
