// H02 Build A: EY case-study slide 235, same content.
// Frame (title, footer texts) from the harness with the EY profile measured from the deck (ey.profile.json, made by
// scripts/make_style_profile.py and corrected by eye from the original); the body is the stored object ey-235 (build.py).
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const fs = require("fs");
const prof = JSON.parse(fs.readFileSync(path.join(__dirname, "ey.profile.json"), "utf8"));
L.P.useStyle(prof);
const pptxgen = require("pptxgenjs");
const pres = L.HOUSE.newDeck(pptxgen, "Bringing patients into focus");
const slide = pres.addSlide({ masterName: L.HOUSE.LAYOUT.titleOnly });
L.P.frame(pres, slide, { title: "Bringing patients into focus", subtitle: "Using analytics to create a 360-degree view" });   // v2.112: the footer and page number come with the deck's frame (build.py)
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("wrote candidate.pptx"));
