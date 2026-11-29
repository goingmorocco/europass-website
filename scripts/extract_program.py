#!/usr/bin/env python3
"""One-off: pull the real copy out of the OLD program pages (commit 00c5626) into scripts/programs/<name>.py data files."""
import subprocess, sys, re, os, pprint
from bs4 import BeautifulSoup
OLD='00c5626'
def load(path):
    return BeautifulSoup(subprocess.check_output(['git','show',f'{OLD}:{path}']).decode(),'html.parser')
def tx(e): return re.sub(r'\s+',' ',e.get_text(' ',strip=True)).strip() if e else ''
def inner(e): return re.sub(r'\s+',' ',''.join(str(c) for c in e.contents)).strip()
def clean_html(h):  # keep only href on links, restyle later by CSS
    h=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>',lambda m:'<a href="%s" style="color:var(--ep-blue);font-weight:700">'%m.group(1).replace('../',''),h); return h

LV=re.compile(r'^[ABC][12]\b')
def block(s, last):
    hs=s.find_all('h2'); h3=s.find_all('h3'); btn=s.find_all('button'); ps=s.find_all('p')
    if last: return dict(kind='cta', h=tx(hs[0]) if hs else '', sub=tx(s.find('p')) if s.find('p') else '')
    if btn and any(LV.match(tx(x)) for x in btn):
        items=[]
        for bt in btn:
            t=tx(bt); mm=re.match(r'^([ABC][12])\s*[—–:\-]\s*(.*)$',t); tag,ttl=(mm.group(1),mm.group(2)) if mm else (t.split()[0],t)
            items.append((tag,ttl,tx(bt.find_next_sibling('div'))))
        return dict(kind='levels', eyebrow=tx(ps[0]) if ps and ps[0] is not None and hs and ps[0].sourceline<=hs[0].sourceline else '', h=tx(hs[0]) if hs else '', items=items)
    if (btn or s.find_all('details')) and hs:
        qs=[]
        for bt in (s.find_all('summary') or btn):
            ans=bt.find_next_sibling('div') or bt.find_next('div'); qs.append((tx(bt),clean_html(inner(ans))))
        return dict(kind='faq', h=tx(hs[0]), items=qs)
    if not hs and not h3 and len(ps)==6: return dict(kind='info3', items=[(tx(ps[i]),tx(ps[i+1])) for i in (0,2,4)])
    if not hs and len(ps)>=3:
        t=[tx(p) for p in ps]; return dict(kind='teachers', h=t[0], items=[(t[i],t[i+1]) for i in range(1,len(t)-1,2)])
    blk=dict(kind='generic', eyebrow='', h=tx(hs[0]) if hs else '', intro=[], img=None, bullets=[], cards=[], note='')
    if hs and ps and ps[0].sourceline is not None and hs[0].sourceline is not None and ps[0].sourceline<hs[0].sourceline and len(tx(ps[0]))<70: blk['eyebrow']=tx(ps[0])
    im=s.find('img')
    if im: blk['img']=(im['src'],im.get('alt',''))
    blk['bullets']=[tx(l) for l in s.find_all('li')]
    used=set()
    if im:
        pass
    elif len(h3)>=2:
        for x in h3:
            n=x.find_next('p'); blk['cards'].append((tx(x),clean_html(inner(n)))); used.add(id(n))
    else:
        for d in s.find_all('div'):
            dp=[c for c in d.find_all('p',recursive=False)]
            if len(dp)==2 and not any(dd.find('p') for dd in d.find_all('div')):
                blk['cards'].append((tx(dp[0]),clean_html(inner(dp[1])))); used.update(id(x) for x in dp)
    rest=[p for p in ps if id(p) not in used and tx(p)!=blk['eyebrow'] and not p.find_parent('li')]
    if blk['cards'] and rest and rest[-1].sourceline is not None and max((x.sourceline or 0) for x in s.find_all(['h3','div']) if x.find('p'))<=(rest[-1].sourceline or 0) and len(rest)>=1:
        blk['note']=tx(rest[-1]); rest=rest[:-1]
    blk['intro']=[tx(p) for p in rest]
    if not blk['cards'] and not im and len(blk['intro'])>=4 and len(blk['intro'])%2==0 and all(len(blk['intro'][i])<45 for i in range(0,len(blk['intro']),2)):
        raw=[p for p in rest]; blk['cards']=[(tx(raw[i]),clean_html(inner(raw[i+1]))) for i in range(0,len(raw),2)]; blk['intro']=[]
    return blk

def extract(path):
    b=load(path); head=b.head
    title=tx(head.find('title')); md=head.find('meta',attrs={'name':'description'})
    m=b.find('main') or b.body
    secs=m.find_all('section',recursive=False) or m.find_all('section')
    P=dict(file=os.path.basename(path),title=title,desc=md['content'] if md else '')
    # hero
    h=secs[0]; spans=h.find_all('span')
    P['flag']=tx(spans[0]); P['badge']=tx(spans[1]); P['h1']=tx(h.find('h1')); P['crumb']=P['h1']
    P['lead']=tx(h.find('h1').find_next('p'))
    lv=[tx(s) for s in h.find_all('span') if re.fullmatch(r'[ABC][12]',tx(s))]; P['levels']=lv
    P['facts']=[('fa-calendar-week' if i==0 else 'fa-tag',tx(s)) for i,s in enumerate([s for s in h.find_all('span') if s.find('i')])]
    ctas=[a for a in h.find_all('a') if 'btn' in ' '.join(a.get('class',[]))]
    P['ctas']=[(tx(a),a['href'].replace('../','')) for a in ctas]
    lead_p=h.find('h1').find_next('p'); P['hero_extra']=[clean_html(inner(x)) for x in h.find_all('p') if x is not lead_p and not x.find('a',class_=lambda c:c and 'btn' in ' '.join(c)) and not x.find_parent('a') and x is not (ol[0].parent if False else None) and x.find_parent('div') is lead_p.find_parent('div')]
    P['cta']=tx(ctas[0]); P['cta_href']=ctas[0]['href'].replace('../',''); P['adv']=tx(ctas[1]) if len(ctas)>1 else ''
    ol=[a for a in h.find_all('a') if 'online' in a.get('href','') or re.search(r'program-(german|french)\.html',a.get('href',''))]
    if ol and not any(a is c for c in ctas for a in [ol[0]]):
        a=ol[0]; a['href']=a['href'].replace('../',''); rest=tx(a.parent).replace(tx(a),'').strip(); P['online']=(a['href'],(tx(a)+(' '+rest if rest else '')).rstrip('.'))
    img=h.find('img'); P['photo']=img['src'].replace('../','') if img else ''; P['photo_alt']=img.get('alt','') if img else ''
    rest=secs[1:]; blocks=[]
    for s_ in rest:
        blk=block(s_, s_ is rest[-1])
        if blk: blocks.append(blk)
    P['blocks']=blocks
    return P
if __name__=='__main__':
    name,fname=sys.argv[1],sys.argv[2]
    data={}
    for lang,pre in (('en',''),('fr','fr/'),('ar','ar/')):
        data[lang]=extract(pre+fname)
    out=os.path.join(os.path.dirname(__file__),'programs',name+'.py')
    open(out,'w',encoding='utf-8').write('DATA='+pprint.pformat(data,width=140,sort_dicts=False)+'\n'); print('wrote',out)
