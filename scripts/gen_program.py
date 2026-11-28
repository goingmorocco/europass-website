#!/usr/bin/env python3
"""Program page template (EN/FR/AR). Data lives in scripts/programs/*.py as dicts."""
import html, sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from header import build as build_header, head_tags
from gen_home import footer, L, WA
E = html.escape
UI = {
 'en': dict(dir='ltr', home='Home', who='Who it\'s for', change='What changes', how='How we teach it', curr='Curriculum', path='The path ahead', why='Why this program', teach='Your teachers', faq='Common questions', cta_t='Find your starting level — free, in 5 minutes', adv='Talk to an Advisor'),
 'fr': dict(dir='ltr', home='Accueil', who='Pour qui', change='Ce qui change', how='Notre méthode', curr='Programme', path='La suite du parcours', why='Pourquoi ce programme', teach='Vos enseignants', faq='Questions fréquentes', cta_t='Découvrez votre niveau — gratuit, en 5 minutes', adv='Parler à un conseiller'),
 'ar': dict(dir='rtl', home='الرئيسية', who='لمن هذا البرنامج', change='ما الذي سيتغيّر', how='كيف ندرّس', curr='المنهج', path='ما بعد البرنامج', why='لماذا هذا البرنامج', teach='أساتذتك', faq='أسئلة شائعة', cta_t='اكتشف مستواك — مجانًا في 5 دقائق', adv='تحدّث مع مستشار'),
}
def build(lang, P):
    u=UI[lang]; c=L[lang]; pre=c['pre']; rel=P['file']
    levels=''.join(f'<span>{x}</span>' for x in P['levels'])
    facts=''.join(f'<span><i class="fas {ic}"></i>{E(t)}</span>' for ic,t in P['facts'])
    info=''.join(f'<div class="ep-card"><div class="ic" style="background:var(--ep-soft);color:var(--ep-blue)"><i class="fas {ic}"></i></div><h3>{E(h)}</h3><p>{E(t)}</p></div>' for ic,(h,t) in zip(('fa-user-graduate','fa-arrow-trend-up','fa-chalkboard-user'),P['info']))
    lv=''.join(f'<div class="ep-lvl"><span class="tag">{E(a)}</span><h3>{E(b)}</h3><p>{E(d)}</p></div>' for a,b,d in P['curriculum'])
    steps=''.join(f'<div class="ep-stepc"><div class="n">{i+1}</div><h3>{E(t)}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(P['path']))
    why=''.join(f'<div class="ep-card"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t,d in P['why'])
    teach=''.join(f'<div><span class="av">{E(n[0])}</span><p style="margin:0"><b>{E(n)}</b><small>{E(P["teacher_role"])}</small></p></div>' for n in P['teachers'])
    faq=''.join(f'<div class="ep-q"><button type="button" aria-expanded="false">{E(q)} <i class="fas fa-chevron-down"></i></button><div class="a" hidden>{a}</div></div>' for q,a in P['faq'])
    teach_sec=f'<section class="ep-sec ep-sec-soft"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{E(u["teach"])}</h2></div><div class="ep-teach">{teach}</div></div></section>' if P.get('teachers') else ''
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
  <div class="ep-hero-cta"><a class="ep-btn ep-btn-o" href="{pre}test-level.html">{E(P['cta'])}</a><a class="ep-btn ep-btn-out" href="{WA}"><i class="fab fa-whatsapp"></i> {E(u['adv'])}</a></div>
  {online}
 </div>
 <div class="ep-photo"><img src="{P['photo']}" alt="{E(P['photo_alt'])}" loading="eager"></div>
</div></div></section>

<section class="ep-sec"><div class="ep-wrap"><div class="ep-cards3">{info}</div></div></section>

<section class="ep-sec ep-sec-soft"><div class="ep-wrap"><div class="ep-center"><span class="ep-badge">{E(u['curr'])}</span><h2 class="ep-h2" style="margin-top:14px">{E(P['curr_h'])}</h2></div><div class="ep-lvlgrid">{lv}</div></div></section>

<section class="ep-sec"><div class="ep-wrap"><div class="ep-center"><span class="ep-badge">{E(P['path_eyebrow'])}</span><h2 class="ep-h2" style="margin-top:14px">{E(P['path_h'])}</h2></div><div class="ep-steps">{steps}</div></div></section>

<section class="ep-sec ep-sec-soft"><div class="ep-wrap"><div class="ep-center"><span class="ep-badge">{E(u['why'])}</span><h2 class="ep-h2" style="margin-top:14px">{E(P['why_h'])}</h2></div><div class="ep-text2">{why}</div></div></section>

{teach_sec}

<section class="ep-sec"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{E(P['faq_h'])}</h2></div><div class="ep-faq">{faq}</div></div></section>

<section class="ep-cta"><div class="ep-wrap"><h2>{E(u['cta_t'])}</h2><div class="row"><a class="ep-btn ep-btn-o" href="{pre}test-level.html">{E(P['cta'])}</a><a class="ep-btn ep-btn-wh" href="{WA}"><i class="fab fa-whatsapp"></i> {E(u['adv'])}</a></div></div></section>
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
