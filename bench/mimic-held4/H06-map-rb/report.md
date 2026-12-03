A: built (the rocket's colours wrong: gap 1)
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Frame: frame_object("/tmp/conv/Roland-Berger-modules.pptx", 433, "rb") at (0, 0, 10.835, 7.5), layer="back": RB logo (a picture in the deck), rule, footer "Module und Variations_E | 433".
- rb-433 (China map, 62 shapes) at its own bbox, scale 1, colours and fonts "original".
- rb-433c1 (the rocket, vectorised from the slide's OLE frame) placed at the OLE frame's box on slide 433 (1.073, 1.474, 1.281, 0.814 in; the stored bbox is on a 16:9 grid, same aspect), colours and fonts "original".
- Slide 10.835 x 7.5 in via pptxgen defineLayout, blank, no house frame. Nothing redrawn, no picture of the slide.
A matches the original closely except the rocket's colours.

## Build B
One item fewer: extend(map, 29, indices=[...labels..., 宁夏 last]) drops Ningxia's label and merges it into its neighbour. New labels: set_texts(map, [], fixed={...}) short province names plus invented store counts ("黑 4", "粤 18" ...). Two more provinces highlighted: recolour_elements(map, [Guangdong, Sichuan], "accent2"); Beijing stays. Fixes: city names too long (white text off the land), switched to short names; first try merged 北京 (gap 2). Left: "台 3" runs slightly into the sea.

## Tool gaps
1. place(colours="original") on rb-433c1: original_colours applied the slide's role_src (accent1 3333FF, accent2 6CAAC0, nothing for accent3): blue flame, grey-blue inner flame, green-yellow fins, where the slide has a red FF0000 flame, yellow FFFF00 inner flame, blue 0000FF fins. The vectorised rocket keeps no per-colour originals. A and B; not recoloured by hand.
2. extend(rb-433, 29, indices=[..., 北京 last]): removed the label and a small shape inside Beijing and merged a larger neighbour; Beijing's own territory stayed, unlabelled (under 0.3 in, _extend_map does not count it as a territory). Not blocking (宁夏 dropped instead).

## deck_lint (house style)
A 4 E (slide size, 宋体, #3333FF, no title) / 2 W (empty, thin); B 4 E / 3 W (+ contrast: white on #6CAAC0).
