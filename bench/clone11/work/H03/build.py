"""clone11 H03 build B: Vaccine 12 (puzzle of four levers, four action boxes) with new content:
a language-learning app growing its learner community. One item more: action box 1 gets a fourth bullet."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H03-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H03-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
sh = {x.name: x for x in s.shapes if not x.name.startswith(("action box", "action label", "connector"))}

sc.set_title(sh["title"], ["Grow a loyal learner community, through building a learner-",
                           "centric study ecosystem"])
sc.set_paragraphs(sh["title badge number"], ["3"])

lines = {
    "puzzle heading cohesion": ["Loyalty"],
    "puzzle text cohesion": ["Launch study clubs", "to build a sense of", "belonging"],
    "puzzle heading connection": ["Mentors"],
    "puzzle text connection": ["Turn top tutors", "and power learners", "into ambassadors", "to widen the app’s", "overall reach"],
    "puzzle centre": ["Learner", "Network"],
    "puzzle text content": ["Publish bite-size", "grammar videos to", "lift learners’ daily", "study streaks"],
    "puzzle heading content": ["Lessons"],
    "puzzle text collaboration": ["Partner with travel", "and culture brands", "to blend into the", "learners’ routines"],
    "puzzle heading collaboration": ["Partnerships"],
    "KOL results": ["180K+", "subscribers", "1.2M", "views"],
    "source": ["Source: app analytics, team analysis"],
}
for name, paras in lines.items(): sc.set_paragraphs(sh[name], paras)

F, T = False, True
bullets = {
    "action 1 bullets": [[("Free ", F), ("trial classes", T)], [("Monthly ", F), ("speaking clubs", T)],
                         [("Peer reviews", T), (" and fast tutor replies", F)]],
    "action 3 bullets": [[("Daily live ", F), ("pronunciation drills", T), (" on weekday evenings", F)],
                         [("Culture ", F), ("tips and quizzes", T), (" via social media", F)]],
    "action 2 bullets": [[("Recruit top tutors,", T), (" posting short clips on YouTube", F)]],
    "action 4 bullets": [[("Co-host ", F), ("travel quizzes", T)], [("Co-brand ", F), ("phrase cards", T)],
                         [("Co-run online ", F), ("challenges", T)]],
}
for name, paras in bullets.items():
    for p, segs in zip(sh[name].text_frame.paragraphs, paras): sc.fill_para(p, segs)   # each from its own runs

# one item more: a second bullet in action box 2, a copy of its bullet box one two-line bullet lower
el = sc.repeat_shape(s, sh["action 2 bullets"], 0, 0.48)
extra = next(x for x in s.shapes if x._element is el)
sc.fill_para(extra.text_frame.paragraphs[0], [("Host live Q&A,", T), (" twice a week", F)])
sc.set_span(extra, height_in=0.36)                  # one line: the copy must not reach down over the results

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
