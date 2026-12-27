import re
exec(open('get.py').read().split('def one')[0])
def show(k,us):
    n=20;o=[]
    for u in us:
        try:
            b,base=g(u)
            if b[:6].lstrip()[:1]!=b'<' or b'<svg' in b[:500]: L=[u]
            else:
                t=b.decode('utf8','ignore');L=[urllib.parse.urljoin(base,x) for x in dict.fromkeys(re.findall(r'["\'(=]([^"\'()\s\\=]+\.(?:svg|png|webp|jpg|jpeg|ico)[^"\'()\s\\]*)',t))][:12]
                o.append((base,re.findall(r'<title[^>]*>([^<]*)',t)[:1],len(L)))
            for x in L:
                try:
                    c,_=g(x)
                    if b'<svg' in c[:600]: open(f'{k}__{n}.svg','wb').write(c)
                    else:
                        im=Image.open(io.BytesIO(c)).convert('RGBA')
                        if max(im.size)<48 or max(im.size)>1600: continue
                        im.save(f'{k}__{n}.png')
                    o.append((n,x[-60:]));n+=1
                except Exception: pass
        except Exception as e:o.append((u,repr(e)[:50]))
    return k,o
J=dict(moore=['https://github.com/MooreThreads.png','https://www.moorethreads.com/','https://docs.mthreads.com/'],sicarrier=['https://www.sicarrier.com/'],crpower=['https://www.crpower.com/','https://www.cr-power.com/'],eastroc=['https://www.szeastroc.com/'],dongshan=['https://www.dsbj.com/'],hkc=['https://www.szhk.com.cn/','https://www.hkc.com/','https://global.hkc.com/'],futeng=['https://www.futengcapital.com/','https://www.futeng-capital.com/'],shengshi=['https://www.shengshitouzi.com/','https://www.s-s.com.cn/','https://www.sscapital.cn/'],ds=['https://github.com/deepseek-ai.png'],kimi=['https://github.com/MoonshotAI.png'],robotera=['https://github.com/roboterax.png'],gigaai=['https://github.com/open-gigaai.png'],galaxea=['https://github.com/OpenGalaxea.png'],biren=['https://github.com/BirenResearch.png','https://github.com/birentech.png'],enflame=['https://github.com/EnflameTechnology.png'],cxmt=[],infrawaves=['https://github.com/infrawaves.png','https://infrawaves.com/'])
with ThreadPoolExecutor(12) as p:
    for r in p.map(lambda kv:show(*kv),J.items()): print(r[0],*r[1],sep='\n   ')
