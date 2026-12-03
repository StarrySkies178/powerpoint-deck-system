// H07 A: slide frame and title only; build.py places the deck frame and the stored objects of slide 10.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const title = [
    { text: "Store expansion: Xianfeng can segment areas into four “Zones” with", options: { bold: true, color: "09090A", fontSize: 24, breakLine: true } },
    { text: "different priority levels and adopt sub-franchise operation model", options: { bold: false, color: "09090A", fontSize: 24 } },
  ];
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title, deckFrame: true });
  pres.title = "Store expansion: Xianfeng can segment areas into four Zones";   // deck property (the slide title is runs)
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
