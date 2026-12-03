// H04-timeline-bain, build A: the slide's own size and title; build.py then places the deck's frame and the stored timeline.
const path = require("path");
const L = require("../../../lib/bench_lib.js");
const pptxgen = require(require.resolve("pptxgenjs", { paths: [path.resolve(__dirname, "../../../lib")] }));
const HOUSE = L.HOUSE;

// Bain-concept-diagrams: 10.641 x 8.141 in, Verdana; title placeholder of its master (0.197, 0.064, 10.011, 0.99), 26 pt, centred vertically
const SW = 10.641, SH = 8.141;
HOUSE.FONT.latin = "Verdana";
const pres = new pptxgen();
pres.defineLayout({ name: "BAIN", width: SW, height: SH });
pres.layout = "BAIN";
pres.theme = { headFontFace: "Verdana", bodyFontFace: "Verdana" };
pres.title = "Timeline with images";
const slide = pres.addSlide();
slide.addText(
  [
    { text: "Timeline with images", options: { fontSize: 26, breakLine: true } },
    { text: "(replace images below with relevant images that visualize the timeline event)", options: { fontSize: 18 } },
  ],
  { x: 0.197, y: 0.064, w: 10.011, h: 0.99, fontFace: "Verdana", color: "000000", valign: "middle", align: "left",
    margin: 0, objectName: "Title", isTextBox: true }
);
const out = path.join(__dirname, "candidate.pptx");
pres.writeFile({ fileName: out }).then(() =>
  HOUSE.finalize(out, {
    name: "Bain",
    colors: { dk1: "000000", lt1: "FFFFFF", dk2: "FFFFFF", lt2: "FFFFFF", accent1: "DDDDDD", accent2: "FFFFFF",
      accent3: "CC0000", accent4: "B2B2B2", accent5: "777777", accent6: "333333", hlink: "000000", folHlink: "CC0000" },
  })
);
