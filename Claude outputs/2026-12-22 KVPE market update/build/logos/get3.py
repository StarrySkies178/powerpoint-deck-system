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
J=dict(pragmatik=['https://pragmatik.com/','https://www.google.com/s2/favicons?domain=pragmatik.com&sz=256'],sudu=['https://www.sudo.ai/','https://www.sudorobotics.com/','https://sudu.tech/','https://www.sudurobotics.com/'],eswin=['https://www.eswinsi.com/','https://www.eswin.com/'],eastroc=['https://www.szeastroc.com/images/logo.png','https://www.google.com/s2/favicons?domain=szeastroc.com&sz=256'],dongshan=['https://www.google.com/s2/favicons?domain=dsbj.com&sz=256','https://www.dsbj.com/cn/'],hkc=['https://www.google.com/s2/favicons?domain=hkc.com&sz=256','https://www.hkc.cn/'],crnew=['https://www.crc.com.cn/','https://www.google.com/s2/favicons?domain=crc.com.cn&sz=256','https://www.crpower.com.hk/'],muyuan=['https://www.muyuanfoods.com/'],lingyi=['https://www.lingyiitech.com/'],nrl=[],innolight=['https://www.google.com/s2/favicons?domain=innolight.com&sz=256'])
with ThreadPoolExecutor(12) as p:
    for r in p.map(lambda kv:show(*kv),J.items()): print(r[0],*r[1],sep='\n   ')
