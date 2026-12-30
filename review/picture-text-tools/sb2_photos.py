"""sb2_photos.py original_page.png outdir : the four dark photo panels of Shibaco slide 2 cut from the original page
picture at full resolution, their white text removed (inpainted from the surrounding photo, OpenCV Telea), so the
text can be native on top."""
import sys, os, numpy as np, cv2
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
im = cv2.imread(src)
PANELS = {"photo_a": ((1176, 340, 1694, 501), [(358, 394), (403, 438), (444, 480)]),
          "photo_b": ((1176, 583, 1694, 750), [(604, 642), (650, 688), (690, 728)]),
          "photo_c1": ((1176, 825, 1694, 978), [(841, 880), (885, 922), (928, 966)]),
          "photo_c2": ((1176, 985, 1694, 1134), [(998, 1037), (1041, 1079), (1082, 1120)])}
for name, ((x0, y0, x1, y1), bands) in PANELS.items():
    crop = im[y0:y1, x0:x1].copy(); m = np.zeros(crop.shape[:2], np.uint8)
    bright = (crop.min(2) > 150)
    for a, b in bands:
        m[max(a - y0, 0):b - y0, 6:-6] = bright[max(a - y0, 0):b - y0, 6:-6]
    m = cv2.dilate(m * 255, np.ones((7, 7), np.uint8), iterations=1)
    res = cv2.inpaint(crop, m, 6, cv2.INPAINT_TELEA)
    cv2.imwrite(os.path.join(out, name + ".png"), res)
    print(name, crop.shape, int((m > 0).sum()))
