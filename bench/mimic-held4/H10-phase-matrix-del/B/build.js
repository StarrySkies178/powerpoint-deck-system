const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres, slide } = L.start({ ref: "Deloitte-timesaver", deckFrame: true, title: "Loan approval runs across four teams" });
  // v2.168: deckFrame: true leaves the page number and footer to the deck frame
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
