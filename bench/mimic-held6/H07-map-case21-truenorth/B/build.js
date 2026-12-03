// H07 B: same design as slide 10 with new content; build.py places the deck frame and the refilled stored objects.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const title = [
    { text: "Store expansion: Xianfeng can split China into four “Zones” by entry", options: { bold: true, color: "09090A", fontSize: 24, breakLine: true } },
    { text: "stage and reach ~700 stores in four years by sub-franchising", options: { bold: false, color: "09090A", fontSize: 24 } },
  ];
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title, deckFrame: true });
  pres.title = "Store expansion: four Zones and sub-franchising";   // deck property (the slide title is runs)
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
