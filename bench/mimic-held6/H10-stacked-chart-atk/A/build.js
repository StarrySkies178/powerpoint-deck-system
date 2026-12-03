// H10 build A: frame and title (bench harness), the 100% stacked column chart as a native chart (S.chartIn,
// type "stacked100"); the slide's stored object (sub-heading, "100%" column heads, running head) and the deck's own
// frame are placed by build.py (run after this, cwd A/).
// The reference has no style profile in Style/refs, so the look measured from the original (original.json:
// 10 x 7.5 in, title Arial 24 pt black at 0.27, 0.88) is given as this folder's profile.
process.env.PROFILES = __dirname;
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));

const SPEC = {
  tiers: ["Tier 1", "Tier 2", "Tier 3", "Tier 4", "Tier 5"],
  series: [
    ["Value 1", [20, 27, 90, 20, 15]],
    ["Value 2", [31, 39, 35, 32, 12]],
    ["Value 3", [46, 47, 45, 44, 13]],
    ["Value 4", [23, 23, 23, 23, 15]],
    ["Value 5", [40, 30, 35, 40, 16]],
    ["Value 6", [34, 18, 22, 25, 19]],
    ["Value 7", [20, 20, 20, 20, 20]],
    ["Value 8", [10, 10, 10, 10, 10]],
  ],
  // the eight series colours of the original chart (sampled from original-1920.png)
  colors: ["9B1613", "778141", "363F87", "858175", "FBA347", "ADA99E", "EFEEEC", "CDD772"],
};
// chart picture's box on the source slide (atk-074 part 6) and its plot area measured on original-1920.png
const BOX = { x: 0.22, y: 2.19, w: 9.56, h: 4.81 };
const PLOT = { x0: 0.77, x1: 9.70, y0: 2.62, y1: 6.19 };

function chart(S, pres, slide, spec, box = BOX, plot = PLOT) {
  S.chartIn(pres, slide, {
    type: "stacked100", labels: spec.tiers, colors: spec.colors,
    series: spec.series.map(([name, values]) => ({ name, values })), format: "0",
    options: {
      layout: { x: (plot.x0 - box.x) / box.w, y: (plot.y0 - box.y) / box.h, w: (plot.x1 - plot.x0) / box.w, h: (plot.y1 - plot.y0) / box.h },
      barGapWidthPct: 80, dataLabelFontSize: 14, dataLabelColor: "000000",
      valAxisHidden: false, valAxisLineShow: true, valAxisLineColor: "000000", valAxisLabelFormatCode: "0%", valAxisMaxVal: 1, valAxisMinVal: 0,
      valAxisMajorUnit: 0.1, valAxisLabelFontSize: 10, valAxisLabelColor: "000000", valGridLine: { style: "none" },
      catAxisLineShow: true, catAxisLineColor: "000000", catAxisLabelFontSize: 12, catAxisLabelFontBold: true, catAxisLabelColor: "000000",
      showLegend: true, legendPos: "b", legendFontSize: 10, legendColor: "000000", legendFontFace: "Arial",
    },
  }, box);
}
module.exports = { chart, BOX, PLOT, L };

if (require.main === module) (async () => {
  const { pres, slide, S } = L.start({ ref: "AT-Kearney-charts", title: "Excel – Stacked column chart", deckFrame: true });
  chart(S, pres, slide, SPEC);
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
