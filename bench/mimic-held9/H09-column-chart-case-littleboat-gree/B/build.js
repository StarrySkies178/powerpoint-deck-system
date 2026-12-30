// H09 build B: new content in the same design; title from the build's frame (deck profile measured from slide 5)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Case-2017-LittleBoat-GREE-digital",
    title: "Smart-home buyers spend more every year and weigh energy saving above the price tag", deckFrame: true });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
