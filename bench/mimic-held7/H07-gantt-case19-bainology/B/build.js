// H07 build B: changed content in the same design. Frame from the source deck; the Gantt is the stored object
// case19-bainology-027, refilled and with one item fewer (build.py).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2019-Bainology",
    title: "Appendix 7: 2024-2028 Rollout Plan and Key Milestones for the Membership and Online Store Programme",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
