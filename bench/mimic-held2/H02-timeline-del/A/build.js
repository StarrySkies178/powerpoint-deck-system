// Build A: a 10 x 7.5 deck in the Deloitte-timesaver profile, with one layout that holds only the title placeholder
// (the footer, page number and logo come from the source deck's own frame, placed by build.py with objstore.frame_object,
// so the harness's "04 Title only" layout, which draws a profile footer and page number, is not used here).
// Title box at the source master's title position (0.405, 0.323 in, no insets). The title is the source slide's: one paragraph, "Calendars" in the title green, a line break, the subtitle in 575757, 20 pt.
const path = require("path"), fs = require("fs");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const pptxgen = require("pptxgenjs");
const prof = JSON.parse(fs.readFileSync(path.resolve(__dirname, "../../../../Style/refs/Deloitte-timesaver.profile.json"), "utf8"));
(async () => {
  L.P.useStyle(prof);
  const pres = L.HOUSE.newDeck(pptxgen, "Calendars");
  const T = prof.title;
  pres.defineSlideMaster({ title: "Title only (frame from source)", background: { color: "FFFFFF" }, objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.405, y: 0.323, w: 9.173, h: 0.75, fontFace: "Arial",
      fontSize: 20, bold: false, color: T.colour, align: "left", valign: "top", margin: 0 }, text: "Title" } }] });
  const slide = pres.addSlide({ masterName: "Title only (frame from source)" });
  slide.addText([{ text: "Calendars", options: { breakLine: true } },
                 { text: "First day of the month is Monday, Tuesday, Wednesday or Thursday", options: { color: T.sub.colour } }],
                { placeholder: "title", fontSize: 20 });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
