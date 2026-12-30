"""clone11 H08 build B: mono 172 (task network), new content: a chatbot launch plan. One item more: a follow-on
task box above the last task (copy of the Task2a box and its up-arrow)."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

PPT = os.path.join(ROOT, "bench", "clone11", "ppt")
A = os.path.join(PPT, "clone11-H08-A.pptx"); B = os.path.join(PPT, "clone11-H08-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
by = {x.name: x for x in sc._iter_shapes(s.shapes)}

# furniture and headings
sc.fill_para(by["Text Box 2"].text_frame.paragraphs[0], "8")
sc.fill_para(by["Text Box 3"].text_frame.paragraphs[0], "Last Modified: 29/12/2026  16:40")
sc.fill_para(by["Text Box 4"].text_frame.paragraphs[0], "29/12/2026")
sc.fill_para(by["Text Box 5"].text_frame.paragraphs[0], "Northwind Insurance")
sc.set_title(by["Text Box 7"], "Chatbot rollout")
sc.set_title(by["Text Box 8"], "Go-live is possible in week 11 if model and CRM work run side by side")
sc.fill_para(by["Text Box 10"].text_frame.paragraphs[0], "CHATBOT LAUNCH PLAN")
sc.replace_text(s, "<footnote>", "Durations in working weeks; hypercare starts at go-live")
sc.replace_text(s, "<source>", "Project office plan, December 2026")

# one item more: a follow-on task above Task4, a copy of the Task2a box and its up-arrow, moved 3.5 in right
g_new = sc.repeat_shape(s, by["Group 38"], 3.5, 0)
sc.repeat_shape(s, by["Line 15"], 3.5, 0)
new = next(x for x in s.shapes if x._element is g_new)
nt = [x for x in new.shapes if x.has_text_frame and x.text_frame.text.strip()]

tasks = {"Group 29": ("Scope intents", "2 weeks"), "Group 38": ("Train model", "4 weeks"),
         "Group 47": ("Integrate CRM", "5 weeks"), "Group 56": ("Security audit", "3 weeks"),
         "Group 65": ("Pilot test", "3 weeks"), "Group 74": ("Go live", "1 week"),
         "Group 83": ("Activity", "Duration")}
for g, (name, dur) in tasks.items():
    tb = [x for x in by[g].shapes if x.has_text_frame and x.text_frame.text.strip()]
    sc.fill_para(tb[0].text_frame.paragraphs[0], name); sc.fill_para(tb[1].text_frame.paragraphs[0], dur)
sc.fill_para(nt[0].text_frame.paragraphs[0], "Hypercare"); sc.fill_para(nt[1].text_frame.paragraphs[0], "4 weeks")

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
