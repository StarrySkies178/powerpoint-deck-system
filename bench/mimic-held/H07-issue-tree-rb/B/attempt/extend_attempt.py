import sys, shutil
ROOT="/home/claude/held"; sys.path.insert(0, ROOT+"/Generators")
import objstore as S
STORE=ROOT+"/Objects/store"; EMU=914400
o=S.get(STORE,"rb-352")
for n in (4,6):
    out=f"/tmp/h07/try/x{n}.pptx"; shutil.copy("/tmp/h07/try/frame.pptx",out)
    x=S.extend(S.set_texts(o,["Text"]*7),n)
    print(n, S.slots(x))
    print(S.place(out,1,x,[v/EMU for v in o["bbox"]],STORE,texts=[f"Item {i}" for i in range(n+2)],colours="original"))
