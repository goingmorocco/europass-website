#!/usr/bin/env python3
"""Courses overview page (EN/FR/AR): course cards from the old page, new design."""
import html, sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup
from header import build as build_header, head_tags
from gen_home import footer, L, WA
E=html.escape
OLD='c10d34b~2'
def tx(e): return re.sub(r'\s+',' ',e.get_text(' ',strip=True)).strip() if e else ''
def shell(lang, REL, TITLE, DESC, body):
    PRE=L[lang]['pre']; DIR='rtl' if lang=='ar' else 'ltr'
    ALT={k:(('' if k=='en' else k+'/')+REL) for k in ('en','fr','ar')}
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{DIR}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<link rel="canonical" href="https://europassacademy.com/{ALT[lang]}">
<link rel="alternate" hreflang="en" href="https://europassacademy.com/{ALT['en']}">
<link rel="alternate" hreflang="fr" href="https://europassacademy.com/{ALT['fr']}">
<link rel="alternate" hreflang="ar" href="https://europassacademy.com/{ALT['ar']}">
<link rel="icon" type="image/x-icon" href="{PRE}favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="{PRE}assets/favicon/favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="{PRE}assets/favicon/apple-touch-icon.png">
<link rel="manifest" href="{PRE}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Changa:wght@400;500;600;700;800&family=Cairo:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<link rel="stylesheet" href="{PRE}assets/css/ep-home.css">
{head_tags(lang)}</head>
<body class="ep-home">
{build_header(lang, REL)}
<main id="main">
{body}
</main>
{footer(lang)}
<a class="ep-fixed-wa" href="{WA}" aria-label="WhatsApp"><i class="fab fa-whatsapp"></i></a>
<script src="{PRE}assets/js/main.js" defer></script>
<script>
document.querySelectorAll('.ep-q button').forEach(function(btn){{btn.addEventListener('click',function(){{var q=btn.parentNode,a=q.querySelector('.a'),o=q.classList.toggle('open');a.hidden=!o;btn.setAttribute('aria-expanded',o)}})}});
</script>
</body>
</html>
'''
def page(lang):
    pre={'en':'','fr':'fr/','ar':'ar/'}[lang]
    b=BeautifulSoup(subprocess.check_output(['git','show',f'{OLD}:{pre}courses.html']).decode(),'html.parser')
    title=tx(b.find('title')); md=b.find('meta',attrs={'name':'description'}); desc=md['content'] if md else ''
    m=b.find('main') or b.body; secs=m.find_all('section',recursive=False)
    h=secs[0]; ps=h.find_all('p'); eb=tx(ps[0]); h1=tx(h.find('h1')); sub=str(ps[1]) if len(ps)>1 else ''
    sub=re.sub(r' (class|style|data-[a-z-]+)="[^"]*"','',sub); sub=re.sub(r'href="([^"]*)"',lambda x:'href="%s" style="color:var(--ep-blue);font-weight:700"'%x.group(1).replace('../',''),sub)
    cards=[]
    for h3 in secs[1].find_all('h3'):
        card=h3.find_parent('div').find_parent('div')
        img=card.find('img'); tag=tx(h3.find_previous('span')); a=h3.find_next('a')
        cards.append((tx(h3),tag,tx(h3.find_next('p')),a['href'].replace('../',''),img['src'].replace('../','') if img else ''))
    t=secs[2]; tp=[tx(x) for x in t.find_all('p')]; th=tx(t.find('h2')) if t.find('h2') else ''
    pre_=L[lang]['pre']
    prog=''.join(f'<a class="ep-prog" href="{href}"><div class="ep-prog-img"><img src="{src if src.startswith("http") else pre_+src}" alt="{E(n)}" loading="lazy"></div><div class="ep-prog-b"><div class="ep-tags"><span class="ep-tag">{E(tag)}</span></div><h3>{E(n)}</h3><p>{E(d)}</p><span class="ep-state live">{E(tx(secs[1].find("a",href=href)))} </span></div></a>' for n,tag,d,href,src in cards)
    teach=''.join(f'<div><span class="av">{E(tp[i][0])}</span><p style="margin:0"><b>{E(tp[i])}</b><small>{E(tp[i+1])}</small></p></div>' for i in range(1,len(tp)-1,2))
    body=f'''<section class="ep-hero"><div class="ep-wrap ep-center"><span class="ep-badge">{E(eb)}</span><h1 style="font-size:clamp(30px,4.6vw,50px);font-weight:800;margin-top:18px">{E(h1)}</h1><div class="ep-lead" style="margin-top:14px">{sub}</div></div></section>
<section class="ep-sec"><div class="ep-wrap"><div class="ep-progs">{prog}</div></div></section>
<section class="ep-sec ep-sec-soft"><div class="ep-wrap"><div class="ep-center"><span class="ep-badge">{E(tp[0])}</span><h2 class="ep-h2" style="margin-top:14px">{E(th)}</h2></div><div class="ep-teach">{teach}</div></div></section>'''
    return shell(lang,'courses.html',title,desc,body)
if __name__=='__main__':
    root=os.path.join(os.path.dirname(__file__),'..')
    for lang in ('en','fr','ar'):
        out=os.path.join(root,('' if lang=='en' else lang+'/')+'courses.html'); open(out,'w',encoding='utf-8').write(page(lang)); print('wrote',out)
