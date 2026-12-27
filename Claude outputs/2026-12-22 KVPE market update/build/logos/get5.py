import re
exec(open('get.py').read().split('def one')[0])
def show(k,us):
    n=50;o=[]
    for u in us:
        try:
            b,base=g(u)
            if b[:6].lstrip()[:1]!=b'<' or b'<svg' in b[:500]: L=[u]
            else:
                t=b.decode('utf8','ignore');L=[urllib.parse.urljoin(base,x) for x in dict.fromkeys(re.findall(r'["\'(=]([^"\'()\s\\=]+\.(?:svg|png|webp|jpg|jpeg|ico)[^"\'()\s\\]*)',t))][:25]
                o.append((base,re.findall(r'<title[^>]*>([^<]*)',t)[:1],len(L)))
            for x in L:
                try:
                    c,_=g(x)
                    if b'<svg' in c[:600]: open(f'{k}__{n}.svg','wb').write(c)
                    else:
                        im=Image.open(io.BytesIO(c)).convert('RGBA')
                        if max(im.size)<40 or max(im.size)>1600: continue
                        im.save(f'{k}__{n}.png')
                    o.append((n,x[-60:]));n+=1
                except Exception: pass
        except Exception as e:o.append((u,repr(e)[:50]))
    return k,o
J=dict(shengshi=['http://www.cgpinvestment.com/','https://zdb.pedaily.cn/company/show8932/','https://pitchhub.36kr.com/organization/1678229328131076'],futeng=['https://www.fortera-capital.com/','http://www.fortera-capital.com/','https://fortera-capital.com/','https://www.vbdata.cn/orgDetail/bab6f31aa430447f597a04203929e829','https://www.google.com/s2/favicons?domain=fortera-capital.com&sz=256'],boquan=['https://www.cyzone.cn/capital/b803b7b2eb21ffa5','https://zhuanlan.zhihu.com/p/637090996','https://www.sohu.com/a/866344866_121124035'])
with ThreadPoolExecutor(12) as p:
    for r in p.map(lambda kv:show(*kv),J.items()): print(r[0],*r[1],sep='\n   ')
