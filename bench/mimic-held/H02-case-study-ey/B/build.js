// H02 Build B: same design as slide 235, new case (card fraud), one more step in "What we did".
// Frame (title, footer texts) from the harness with the EY profile measured from the deck (ey.profile.json, made by
// scripts/make_style_profile.py and corrected by eye from the original); the body is the stored object ey-235 (build.py).
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const fs = require("fs");
const prof = JSON.parse(fs.readFileSync(path.join(__dirname, "ey.profile.json"), "utf8"));
L.P.useStyle(prof);
const pptxgen = require("pptxgenjs");
const pres = L.HOUSE.newDeck(pptxgen, "Stopping fraud before it starts");
const slide = pres.addSlide({ masterName: L.HOUSE.LAYOUT.titleOnly });
L.P.frame(pres, slide, { title: "Stopping fraud before it starts", subtitle: "Real-time analytics to protect card customers", source: "Page 22" });
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
