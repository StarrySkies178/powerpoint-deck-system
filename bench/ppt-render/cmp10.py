import json,subprocess,os
from PIL import Image,ImageDraw,ImageChops
s=json.load(open('../clone10/ppt/slides.json'))['slides']
def r(pdf,page,out):
    subprocess.run(['pdftoppm','-r','130','-png','-f',str(page),'-l',str(page),'-singlefile',pdf,out],check=True)
for c in s:
    h=c['case'];n=c['deck_name'];r(f'pdf/{n}.pdf',c['page'],f'png10/{h}-ref')
    for v in 'AB':
        p=f'pdf/clone10-{h}-{v}.pdf'
        if os.path.exists(p): r(p,1,f'png10/{h}-{v}')
    if not os.path.exists(f'png10/{h}-A.png'): print(h,n,'A did not open');continue
    a=Image.open(f'png10/{h}-ref.png').convert('RGB');b=Image.open(f'png10/{h}-A.png').convert('RGB')
    d=ImageChops.difference(a,b) if a.size==b.size else None
    print(h,n,c['page'],a.size,b.size,None if d is None else (d.getbbox(),round(sum(d.convert('L').histogram()[40:])/a.size[0]/a.size[1]*100,3)))
