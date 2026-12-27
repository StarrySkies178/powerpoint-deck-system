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
J=dict(dongshan=['https://www.dsbj.com/Public/Uploads/uploadfile/images/20181226/20181226114352_5c22f8f8517c1.png'],eastroc=['https://commons.wikimedia.org/w/index.php?search=Eastroc+logo&title=Special:MediaSearch&type=image','https://companieslogo.com/eastroc-beverage/logo/'],crnew=['https://www.crpower.com.cn/','https://en.wikipedia.org/wiki/China_Resources_Power','https://en.wikipedia.org/wiki/China_Resources'],hkc=['https://www.hkcglobal.com/','https://en.wikipedia.org/wiki/HKC_Corporation','https://hkc-eu.com/'],shengshi=['https://www.shengshicapital.com/','https://www.sscapital.com.cn/','https://www.ssvc.com.cn/'],futeng=['https://www.futengcap.com/','https://www.ftcapital.cn/'])
with ThreadPoolExecutor(12) as p:
    for r in p.map(lambda kv:show(*kv),J.items()): print(r[0],*r[1],sep='\n   ')
