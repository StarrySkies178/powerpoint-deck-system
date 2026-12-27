import re,urllib.request,urllib.parse,io,json,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S=dict(deepseek='deepseek.com',moonshot='moonshot.cn',kimi='kimi.com',shengshu='shengshu.com',robotera='robotera.com',xsquare='x2robot.com',gigaai='gigaai.cc',sunrise='sunrise-ai.com',ai2='ai2robotics.com',infrawaves='infrawaves.com',
metax='metax-tech.com',biren='birentech.com',horizon='horizon.auto',enflame='enflame-tech.com',moore='moorethreads.com',blacksesame='blacksesame.com',eswin='eswinmaterial.com',eswin2='eswin.com',sensetime='sensetime.com',ubtech='ubtrobot.com',smarter='smartermicro.com',
sicarrier='sicarrier.com',stepfun='stepfun.com',xpeng='xiaopeng.com',xpeng2='xpeng.com',pragmatik='pragmatik.ai',galbot='galbot.com',agibot='agibot.com',agibot2='zhiyuan-robot.com',sharpa='sharpa.com',modelbest='modelbest.cn',galaxea='galaxea-ai.com',spirit='spirit-ai.com',hello='hello-inc.com',hello2='helloglobal.com',sudu='sudu.ai',unipat='unipat.ai',
cxmt='cxmt.com',innolight='innolight.com',luxshare='luxshare-ict.com',crpower='cr-power.com',victory='shpcb.com',shein='shein.com',muyuan='muyuanfoods.com',eastroc='szeastroc.com',dongshan='dsbj.com',hkc='hkc.com',hkc2='szhk.com.cn',lingyi='lingyiitech.com',montage='montage-tech.com',
chinalife='e-chinalife.com',futeng='futengcapital.com',hamilton='hamiltonlane.com',shengshi='shengshiinvest.com',shengshi2='ssinvest.com.cn',nrl='nrl-capital.cn',schroders='schroders.com')
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36','Accept-Language':'zh-CN,zh;q=0.9,en'}
def g(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=10);return r.read(3000000),r.geturl()
def one(kv):
    k,d=kv;res=[];ti='';cand=[]
    for h in('https://www.'+d,'https://'+d,'http://www.'+d):
        try:
            b,base=g(h);t=b.decode('utf8','ignore');m=re.search(r'<title[^>]*>([^<]*)',t);ti=(m.group(1).strip()[:50] if m else '')
            for l in re.findall(r'<link[^>]+>',t):
                if re.search(r'rel=["\']?[^>]*icon',l):
                    q=re.search(r'href=["\']?([^"\'\s>]+)',l)
                    if q:cand.append(urllib.parse.urljoin(base,q.group(1)))
            cand+=[urllib.parse.urljoin(base,x) for x in set(re.findall(r'["\'(]([^"\'()\s\\]+\.(?:svg|png|webp|jpg)[^"\'()\s\\]*)',t)) if 'logo' in x.lower()][:8]
            cand+=[urllib.parse.urljoin(base,'/apple-touch-icon.png'),urllib.parse.urljoin(base,'/favicon.ico')];break
        except Exception as e: ti='ERR '+repr(e)[:50]
    cand.append(f'https://www.google.com/s2/favicons?domain={d}&sz=256');cand.append(f'https://icons.duckduckgo.com/ip3/{d}.ico')
    n=0
    for u in dict.fromkeys(cand):
        try:
            b,_=g(u)
            if b[:300].lstrip()[:5] in(b'<svg ',b'<?xml') or b'<svg' in b[:600]: open(f'{k}__{n}.svg','wb').write(b);res.append((n,'svg',u[-70:]));n+=1;continue
            im=Image.open(io.BytesIO(b));
            if im.format=='ICO': im.size=max(im.info.get('sizes',{im.size}))
            im=im.convert('RGBA')
            if max(im.size)<48: continue
            im.save(f'{k}__{n}.png');res.append((n,im.size,u[-70:]));n+=1
        except Exception: pass
    return k,d,ti,res
with ThreadPoolExecutor(16) as p:
    for r in p.map(one,S.items()): print(r[0],r[1],'|',r[2],'|',r[3])
