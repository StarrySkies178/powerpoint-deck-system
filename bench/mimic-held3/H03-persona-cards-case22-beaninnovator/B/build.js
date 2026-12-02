// Build B (changed content): frame from the harness; the title is the harness's title placeholder, set to the original's place and format.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const TITLE = ["Genki Forest should deepen loyalty with its flavour-driven buyers, while",
  "winning price-driven students with value packs and campus vending"];
(async () => {
  const { pres, slide } = L.start({ ref: "Case-2022-BeAnInnovator-GenkiForest-rebuilt", title: TITLE.join(" ") });
  const t = slide._slideObjects.find((o) => o.options && o.options.placeholder === "title");
  t.text = [{ text: TITLE[0], options: { breakLine: true } }, { text: TITLE[1] }];
  Object.assign(t.options, { x: 0.423, y: 0.283, w: 12.461, h: 0.816, fontFace: "Arial", fontSize: 24.5, bold: true,
    color: "000000", margin: 0, wrap: false, valign: "top", align: "left" });
  Object.assign(t.options._bodyProp, { anchor: "t", wrap: false });
  // pptxgenjs puts a placeholder where its layout says: move this deck's layout title box to the original's place
  const lt = slide._slideLayout._slideObjects.find((o) => o.options && o.options.placeholder === "title");
  Object.assign(lt.options, { x: 0.423, y: 0.283, w: 13.6, h: 0.816 });   // wide enough that line 1 runs off the slide unwrapped, as in the original (its box is wrap="none")
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
