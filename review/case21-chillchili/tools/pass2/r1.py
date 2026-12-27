"""r1.py deck slide key out.png [crop x0 y0 x1 y1 in page px]: render one slide at the page image's size, original above, rebuilt below"""
import sys, glob, subprocess, tempfile
sys.path.insert(0, "/tmp/nr/nat"); import boxrun, autonat
from PIL import Image
deck, si, key, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
D = tempfile.mkdtemp(); boxrun.only_slides(deck, {si}, D + "/d.pptx")
subprocess.run(["python3", autonat.SOFF, "--headless", "--convert-to", "pdf", "--outdir", D, D + "/d.pptx"], capture_output=True)
subprocess.run(["pdftoppm", "-r", "150", "-png", D + "/d.pdf", D + "/r"])
a = Image.open(sorted(glob.glob(f"/tmp/nr/img/{key}/pg-*.png"))[si - 1]).convert("RGB")
b = Image.open(glob.glob(D + "/r*.png")[0]).convert("RGB").resize(a.size)
c = [int(v) for v in sys.argv[5:9]] if len(sys.argv) > 8 else [0, 0, a.size[0], a.size[1]]
a, b = a.crop(c), b.crop(c)
im = Image.new("RGB", (a.size[0], 2 * a.size[1] + 8), (200, 0, 0)); im.paste(a, (0, 0)); im.paste(b, (0, a.size[1] + 8)); im.save(out)
b.save(out.replace(".png", "-new.png"))
