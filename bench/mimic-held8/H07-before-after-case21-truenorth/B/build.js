// H07 build B: same design, new content. The title's lines fit the harness title box, so it comes through the harness frame (deck
// frame mode); everything else is placed by build.py from case21-truenorth-012 and the deck's frame.
const L = require("../../../lib/bench_lib.js");
const title = "Channel expansion: Xianfeng should grow app membership and\noffice catering channels with a focus on repeat orders";
(async () => {
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title, deckFrame: true });
  await L.save(pres, "candidate.pptx");
})();
