#!/usr/bin/env python3
"""Program page template (EN/FR/AR). Data lives in scripts/programs/*.py as dicts."""
import html, sys, os, importlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from header import build as build_header, head_tags
from gen_home import footer, L, WA
E = html.escape
UI = {
 'en': dict(dir='ltr', home='Home', who='Who it\'s for', change='What changes', how='How we teach it', curr='Curriculum', path='The path ahead', why='Why this program', teach='Your teachers', faq='Common questions', cta_t='Find your starting level — free, in 5 minutes', adv='Talk to an Advisor'),
 'fr': dict(dir='ltr', home='Accueil', who='Pour qui', change='Ce qui change', how='Notre méthode', curr='Programme', path='La suite du parcours', why='Pourquoi ce programme', teach='Vos enseignants', faq='Questions fréquentes', cta_t='Découvrez votre niveau — gratuit, en 5 minutes', adv='Parler à un conseiller'),
 'ar': dict(dir='rtl', home='الرئيسية', who='لمن هذا البرنامج', change='ما الذي سيتغيّر', how='كيف ندرّس', curr='المنهج', path='ما بعد البرنامج', why='لماذا هذا البرنامج', teach='أساتذتك', faq='أسئلة شائعة', cta_t='اكتشف مستواك — مجانًا في 5 دقائق', adv='تحدّث مع مستشار'),
}
def block_html(blk, idx, lang, pre):
    soft = idx % 2 == 1
    cls = 'ep-sec ep-sec-soft' if soft else 'ep-sec'
    k = blk['kind']
    def head(eb, h):
        return (f'<div class="ep-center">' + (f'<span class="ep-badge">{E(eb)}</span>' if eb else '') + (f'<h2 class="ep-h2" style="margin-top:14px">{E(h)}</h2>' if h else '') + '</div>')
    if k == 'info3':
        cards=''.join(f'<div class="ep-card"><div class="ic" style="background:var(--ep-soft);color:var(--ep-blue)"><i class="fas {ic}"></i></div><h3>{E(h)}</h3><p>{E(t)}</p></div>' for ic,(h,t) in zip(('fa-user-graduate','fa-arrow-trend-up','fa-chalkboard-user'),blk['items']))
        return f'<section class="ep-sec"><div class="ep-wrap"><div class="ep-cards3" style="margin-top:0">{cards}</div></div></section>', False
    if k == 'levels':
        lv=''.join(f'<div class="ep-lvl"><span class="tag">{E(a)}</span><h3>{E(b)}</h3><p>{E(d)}</p></div>' for a,b,d in blk['items'])
        return f'<section class="{cls}"><div class="ep-wrap">{head(blk["eyebrow"],blk["h"])}<div class="ep-lvlgrid">{lv}</div></div></section>', True
    if k == 'faq':
        faq=''.join(f'<div class="ep-q"><button type="button" aria-expanded="false">{E(q)} <i class="fas fa-chevron-down"></i></button><div class="a" hidden>{a}</div></div>' for q,a in blk['items'])
        return f'<section class="{cls}"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{E(blk["h"])}</h2></div><div class="ep-faq">{faq}</div></div></section>', True
    if k == 'teachers':
        tc=''.join(f'<div><span class="av">{E(n[0])}</span><p style="margin:0"><b>{E(n)}</b><small>{E(r)}</small></p></div>' for n,r in blk['items'])
        return f'<section class="{cls}"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{E(blk["h"])}</h2></div><div class="ep-teach">{tc}</div></div></section>', True
    intro=''.join(f'<p style="color:var(--ep-muted);line-height:1.8;font-size:17px;margin-top:14px">{E(x)}</p>' for x in blk['intro'])
    note=f'<p class="ep-note">{E(blk["note"])}</p>' if blk['note'] else ''
    if blk['img'] and blk['bullets']:
        li=''.join(f'<div><i class="fas fa-check"></i><p style="margin:0"><span>{E(x)}</span></p></div>' for x in blk['bullets'])
        txt=f'<div>' + (f'<span class="ep-badge">{E(blk["eyebrow"])}</span>' if blk['eyebrow'] else '') + f'<h2 class="ep-h2" style="margin-top:14px;font-size:clamp(24px,3vw,34px)">{E(blk["h"])}</h2>{intro}<div class="ep-list">{li}</div></div>'
        pic=f'<div class="ep-photo"><img src="{blk["img"][0]}" alt="{E(blk["img"][1])}" loading="lazy"></div>'
        return f'<section class="{cls}"><div class="ep-wrap"><div class="ep-why">{pic}{txt}</div></div></section>', True
    cards=''
    if blk['cards']:
        n=len(blk['cards']); short=all(len(re.sub('<[^>]+>','',d))<150 for _,d in blk['cards'])
        if n==3 and short:
            cards='<div class="ep-steps">'+''.join(f'<div class="ep-stepc"><div class="n">{i+1}</div><h3>{E(t)}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(blk['cards']))+'</div>'
        else:
            cards='<div class="ep-text2">'+''.join(f'<div class="ep-card"><h3>{E(t)}</h3><p>{d}</p></div>' for t,d in blk['cards'])+'</div>'
    elif intro:
        intro=f'<div style="max-width:820px;margin:18px auto 0;text-align:center">{intro}</div>'
    return f'<section class="{cls}"><div class="ep-wrap">{head(blk["eyebrow"],blk["h"])}{intro}{cards}{note}</div></section>', True

def build(lang, P):
    u=UI[lang]; c=L[lang]; pre=c['pre']; rel=P['file']
    levels=''.join(f'<span>{x}</span>' for x in P['levels'])
    facts=''.join(f'<span><i class="fas {ic}"></i>{E(t)}</span>' for ic,t in P['facts'])
    secs=[]; idx=0; cta=None
    for blk in P['blocks']:
        if blk['kind']=='cta': cta=blk; continue
        h,flip=block_html(blk, idx, lang, pre); secs.append(h)
        if flip: idx+=1
    sections='\n\n'.join(secs)
    adv=P.get('adv') or u['adv']
    cta_t=(cta or {}).get('h') or u['cta_t']; cta_sub=(cta or {}).get('sub','')
    cta_href=pre+P['cta_href'] if P.get('cta_href') else pre+'test-level.html'
    def hh(h): return WA if h.startswith('contact.html') else (pre+h if not h.startswith('http') else h)
    ctas=P.get('ctas') or [(P['cta'],P.get('cta_href','test-level.html')),(adv,'contact.html')]
    cta_html=f'<a class="ep-btn ep-btn-o" href="{hh(ctas[0][1])}">{E(ctas[0][0])}</a>'+''.join(f'<a class="ep-btn ep-btn-out" href="{hh(h_)}">{E(t_)}</a>' for t_,h_ in ctas[1:2])
    photo=P['photo'] if P['photo'].startswith('http') else pre+P['photo']
    extra=''.join(f'<p style="margin-top:14px;color:var(--ep-muted);font-size:15.5px;line-height:1.7">{x}</p>' for x in P.get('hero_extra',[]))
    online=f'<p style="margin-top:18px;font-size:15px"><a href="{P["online"][0]}" style="color:var(--ep-blue);font-weight:700">{E(P["online"][1])} →</a></p>' if P.get('online') else ''
    alt={k:(('' if k=='en' else k+'/')+rel) for k in ('en','fr','ar')}
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{u['dir']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(P['title'])}</title>
<meta name="description" content="{E(P['desc'])}">
<link rel="canonical" href="https://europassacademy.com/{alt[lang]}">
<link rel="alternate" hreflang="en" href="https://europassacademy.com/{alt['en']}">
<link rel="alternate" hreflang="fr" href="https://europassacademy.com/{alt['fr']}">
<link rel="alternate" hreflang="ar" href="https://europassacademy.com/{alt['ar']}">
<link rel="icon" type="image/x-icon" href="{pre}favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/favicon/favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="{pre}assets/favicon/apple-touch-icon.png">
<link rel="manifest" href="{pre}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Changa:wght@400;500;600;700;800&family=Cairo:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<link rel="stylesheet" href="{pre}assets/css/ep-home.css">
{head_tags(lang)}</head>
<body class="ep-home">
{build_header(lang, rel)}
<main id="main">
<section class="ep-hero"><div class="ep-wrap"><div class="ep-hero-grid">
 <div>
  <div class="ep-crumb"><a href="{c['home']}">{E(u['home'])}</a> / {E(P['crumb'])}</div>
  <span class="ep-badge"><span aria-hidden="true">{P['flag']}</span> {E(P['badge'])}</span>
  <h1 style="font-size:clamp(32px,5vw,54px);font-weight:800;margin-top:18px">{E(P['h1'])}</h1>
  <p class="ep-lead" style="margin-top:16px">{E(P['lead'])}</p>
  <div class="ep-levels">{levels}</div>
  <div class="ep-facts">{facts}</div>
  <div class="ep-hero-cta">{cta_html}</div>
  {extra}
  {online}
 </div>
 <div class="ep-photo"><img src="{photo}" alt="{E(P['photo_alt'])}" loading="eager"></div>
</div></div></section>

{sections}

<section class="ep-cta"><div class="ep-wrap"><h2>{E(cta_t)}</h2>{('<p>'+E(cta_sub)+'</p>') if cta_sub else ''}<div class="row"><a class="ep-btn ep-btn-o" href="{cta_href}">{E(P['cta'])}</a><a class="ep-btn ep-btn-wh" href="{WA}"><i class="fab fa-whatsapp"></i> {E(adv)}</a></div></div></section>
</main>
{footer(lang)}
<a class="ep-fixed-wa" href="{WA}" aria-label="WhatsApp"><i class="fab fa-whatsapp"></i></a>
<script src="{pre}assets/js/main.js" defer></script>
<script>
document.querySelectorAll('.ep-q button').forEach(function(btn){{btn.addEventListener('click',function(){{var q=btn.parentNode,a=q.querySelector('.a'),o=q.classList.toggle('open');a.hidden=!o;btn.setAttribute('aria-expanded',o)}})}});
</script>
</body>
</html>
'''
if __name__=='__main__':
    root=os.path.join(os.path.dirname(__file__),'..')
    names=sys.argv[1:] or [f[:-3] for f in os.listdir(os.path.join(os.path.dirname(__file__),'programs')) if f.endswith('.py')]
    for n in names:
        mod=importlib.import_module('programs.'+n)
        for lang,P in mod.DATA.items():
            out=os.path.join(root,('' if lang=='en' else lang+'/')+P['file'])
            open(out,'w',encoding='utf-8').write(build(lang,P)); print('wrote',out)
