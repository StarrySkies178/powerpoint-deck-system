# Style profile for this case (the reference deck has none in Style/refs): measured with the framework's
# scripts/make_style_profile.py, then corrected where slide 7 (original.png / original.json) disagrees with the
# deck median, as that script's own docstring asks. Run from the Powerpoint folder.
import subprocess, json, os
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "Case-2021-WhyConsulting-Pagoda-rebuilt.profile.json")
subprocess.run(["python3", "scripts/make_style_profile.py", "Templates/Case-2021-WhyConsulting-Pagoda-rebuilt.pptx", out], check=True, stdout=subprocess.DEVNULL)
p = json.load(open(out))
T = p["title"]
T.update(align_to="top", text_top=0.114, y=0.114, x=0.4, colour="050506")   # slide 7: title text starts at 0.114 in, two lines
T["rule"] = None        # the red rule under the title is part of the stored slide object (its element 0): not drawn twice
p["footer"] = None      # "research" was a fragment of a picture-cut source line, not a footer
p["page"] = None        # slide 7 shows no page number; the deck's frame object carries the footer
json.dump(p, open(out, "w"), indent=1)
