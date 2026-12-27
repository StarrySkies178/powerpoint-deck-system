"""picture_text_pass2.py in_dir out_dir : second picture-text pass (v2.161+), same method as picture_text_pass.py."""
import sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import detext as D
from pptx import Presentation
N = None
JOBS = {
 "Case-2020-DoubleClick": [
  (18, "Picture 65", [N, ("[rb]Muscle Builder[/]", 16), N, "Cory is a 24-year-old MNC employee living in Shanghai. Studying in the US for a long time, Cory follows", N, N,
                      "the local workout culture that aims at muscle building. He used to go to the gym and do strength training",
                      "every day when he finished classes and labs. Cory maintains this habit after moving back to Shanghai and", N,
                      "believes workout is a natural part of his life.", "Both Cory’s company and his apartment provide a multi-purpose gym, which could satisfy his basic", N,
                      "demand. When encountering training bottlenecks, Cory will go to PT studio to seek professional guidance.",
                      "Cory doesn’t think specialty fitness gym is a good choice as all the group classes are too “light” for him."],
   dict(erase=[(975, 278, 1620, 314)])),
  (21, "Picture 61", [N, N, N, "Jason is a 32-year-old programmer working for a well-known Internet company in Shenzhen. The long", N,
                      "working hours and high professional standards have brought him much stress. Moreover, he finds his", N, N,
                      "health condition is deteriorating due to the irregular living routine.", N, N, N,
                      "As a method to release stress, Jason loves to do some high-intensity training. He tried both specialty", N,
                      "fitness gym and PT studio and preferred the former one, as the group class offered by specialty fitness", N, N,
                      "gym is of great value and could bring him to a trouble-free world. Now Jason attends fighting combo group", N,
                      "class twice a week.", N, N, N],
   dict(erase=[(398, 44, 640, 82)], extra=[(327, 156, "[rb]Stress Reliever[/]", 16)])),
 ],
 "Case-2020-Baincraft": [(6, "Picture 294", ["**KPC:** course&environment", N, "**Monthly Freq:** 8", N, "**WTP:** 160", "**COVID-19:** get back in shape"], {})],
}
src, dst = sys.argv[1:3]
for deck, jobs in JOBS.items():
    f = glob.glob(os.path.join(src, deck + "*-rebuilt.pptx"))[0]; prs = Presentation(f)
    for sl, name, spec, kw in jobs:
        s = prs.slides[sl - 1]
        for sh in list(s.shapes):   # native leftovers of the same lines, now written whole from the picture
            if sh.has_text_frame and sh.text_frame.text.strip() in ("Cory will go to PT studio to seek professional guidance.", "Stress Reliever"):
                sh._element.getparent().remove(sh._element)
        pic = [x for x in s.shapes if x.name == name][0]
        print(deck, sl, name, D.apply(s, pic, spec, **kw))
    prs.save(os.path.join(dst, os.path.basename(f)))
