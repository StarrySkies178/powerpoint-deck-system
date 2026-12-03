const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres, slide } = L.start({ ref: "Deloitte-timesaver", title: "Loan approval runs across four teams" });
  slide.slideNumber = null;   // the page number comes from the deck's own frame ("161"), not the harness layout's counter
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
