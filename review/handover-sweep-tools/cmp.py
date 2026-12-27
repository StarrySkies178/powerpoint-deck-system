"""cmp.py before.pptx after.pptx out.png slide,slide,... : before|after side by side per slide"""
import sys, glob, subprocess, tempfile, shutil
from PIL import Image
b, a, out, sl = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(",")]
T = tempfile.mkdtemp(); rows = []
for tag, f in (("b", b), ("a", a)):
    shutil.copy(f, f"{T}/{tag}.pptx")
    subprocess.run(["soffice", f"-env:UserInstallation=file://{T}/lo", "--headless", "--convert-to", "pdf", "--outdir", T, f"{T}/{tag}.pptx"], capture_output=True, timeout=3000)
for s in sl:
    ims = []
    for tag in ("b", "a"):
        subprocess.run(["pdftoppm", "-r", sys.argv[5] if len(sys.argv) > 5 else "55", "-png", "-f", str(s), "-l", str(s), f"{T}/{tag}.pdf", f"{T}/{tag}{s}"])
        ims.append(Image.open(glob.glob(f"{T}/{tag}{s}*.png")[0]).convert("RGB"))
    w, h = ims[0].size; r = Image.new("RGB", (2 * w + 8, h), (200, 0, 0)); r.paste(ims[0], (0, 0)); r.paste(ims[1].resize((w, h)), (w + 8, 0)); rows.append(r)
W = max(r.size[0] for r in rows); o = Image.new("RGB", (W, sum(r.size[1] + 6 for r in rows)), "grey"); y = 0
for r in rows: o.paste(r, (0, y)); y += r.size[1] + 6
o.save(out); print(o.size)
