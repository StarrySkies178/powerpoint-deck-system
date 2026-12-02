// H06 Build A: the Maps deck slide 8 (Shanghai district map), same content.
// No style profile exists for Maps-world-US-China, so the slide frame is set from the original picture
// (original.json: 10 x 7.5 in, title 28 pt Microsoft YaHei, not bold, black, text left 0.565 in, top 0.319 in).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const PROFILE = {
  source: "Maps-world-US-China.pptx (read from the slide picture)",
  size: [10.0, 7.5],
  fonts: { latin: "Microsoft YaHei", ea: "Microsoft YaHei" },
  title: { x: 0.565, y: 0.319, w: 6.0, h: 0.54, text_top: 0.319, align_to: "top", pt: 28, bold: false, colour: "000000", band: null, rule: null },
  body: { pt: 16, label_pt: 16, text: "000000" },
  margins: { left: 0.565, right: 0.396, body_top: 1.0 },
  source_line: null, page: null, footer: null,
  roles: { main: "6C6C6C", secondary: "9C9C9C", accent: "848484", text: "000000",
           grey1: "6C6C6C", grey2: "848484", grey3: "9C9C9C", grey4: "E4E4E4", panel: "E4E4E4" },
};
(async () => {
  L.P.useStyle(PROFILE);
  const { pres } = L.start({ title: "上海市地图" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
