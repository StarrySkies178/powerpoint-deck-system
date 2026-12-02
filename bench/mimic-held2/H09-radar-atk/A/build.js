// H09 build A: same content. Native radar charts from the framework's chart generator (S.chartIn type "radar");
// frame, running head and headers come from the stored objects in build.py.
process.env.PROFILES = process.env.PROFILES || require("path").resolve(__dirname, "..");   // AT-Kearney-charts.profile.json (made with scripts/make_style_profile.py)
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const { pres, slide, S } = L.start({ ref: "AT-Kearney-charts", title: "Excel – Radar chart (spider web)" });
const labels = ["A", "B", "C", "D", "E"];
const series = [
  ["Area 1", [9.0, 9.2, 8.1, 3.4, 4.3]], ["Area 2", [3.4, 3.4, 3.4, 6.1, 8.1]],
  ["Area 3", [6.6, 5.7, 1.5, 2.1, 2.4]], ["Area 4", [4.3, 3.7, 1.8, 2.7, 0.6]],
  ["Area 5", [0.5, 0.9, 1.2, 1.4, 1.8]], ["Area 6", [2.6, 2.3, 2.6, 2.3, 2.5]],
  ["Area 7", [0.9, 0.5, 4.1, 4.6, 3.0]], ["Area 8", [3.0, 3.3, 8.6, 6.7, 7.9]],
].map(([name, values]) => ({ name, values }));
// chart boxes = the source slide's chart pictures (atk-051 "Chart 4" and "Chart 13")
const left = { x: 0.219, y: 2.592, w: 4.443, h: 4.403 }, right = { x: 5.321, y: 2.592, w: 4.443, h: 4.403 };
const opts = { legendPos: "b", legendFontSize: 12, catAxisLabelFontSize: 12, valAxisMaxVal: 10, valAxisMinVal: 0, valAxisMajorUnit: 1 };
S.chartIn(pres, slide, { type: "radar", labels, series, highlight: 0, options: { ...opts, valAxisHidden: false, valAxisLineShow: true, valAxisLineColor: "000000", valAxisMajorTickMark: "cross", valAxisLabelFormatCode: ";;;", catAxisLineShow: true, catAxisLineColor: "000000", catGridLine: { color: "000000", size: 0.5 }, valGridLine: { style: "none" } } }, left);
S.chartIn(pres, slide, { type: "radar", labels, series, highlight: 0, options: { ...opts, valAxisHidden: true, catAxisLineShow: true, catAxisLineColor: "000000", catGridLine: { color: "000000", size: 0.5 }, valGridLine: { color: "B4B4B4", size: 0.75 } } }, right);
L.save(pres, path.join(__dirname, "candidate.pptx"));
