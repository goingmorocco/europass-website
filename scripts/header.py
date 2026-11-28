"""Shared site header (desktop nav + 'More' menu + mobile panel) for EN / FR / AR. Used by gen_home.py and apply_header.py."""
import html, os
E = html.escape
ONLINE = 'https://online.europassacademy.com'
def ausb(lang): return 'https://ausbildung.europassacademy.com' + ('/ar/' if lang=='ar' else '/') + '?source=site-principal'
ROOT = os.path.join(os.path.dirname(__file__), '..')
MULTI = set(os.listdir(os.path.join(ROOT, 'ar')))  # pages that exist in all three languages

T = {
 'en': dict(main=[('program-german.html','German'),('program-french.html','French'),('courses.html','English'),('program-nursing-ausbildung.html','Nursing & Ausbildung'),('about.html','About')],
   more='More', cta='Free level test', menu='Menu', primary='Primary',
   groups=[('Learn',[('test-level.html','Free level test',0),('program-nursing.html','Nursing program',0),('blog.html','Blog',0),('contact.html','Contact',0),('@ausb','Ausbildung 2027',1)]),
           ('Student area',[('@online','Online platform',0),('@login.html','Student login',0),('@signup.html','Sign up',0),('@student-dashboard.html','My dashboard',0)]),
           ('Staff',[('@teacher-dashboard.html','Teacher portal',0),('@admin-dashboard.html','Admin / CRM',0),('@europass-student-tracker.html','Student tracker',0)])]),
 'fr': dict(main=[('program-german.html','Allemand'),('program-french.html','Français'),('courses.html','Anglais'),('program-nursing-ausbildung.html','Soins & Ausbildung'),('about.html','À propos')],
   more='Plus', cta='Test de niveau gratuit', menu='Menu', primary='Principal',
   groups=[('Apprendre',[('test-level.html','Test de niveau gratuit',0),('program-nursing.html','Programme infirmier',0),('blog.html','Blog',0),('contact.html','Contact',0),('@ausb','Ausbildung 2027',1)]),
           ('Espace élève',[('@online','Plateforme en ligne',0),('@login.html','Connexion élève',0),('@signup.html','Inscription',0),('@student-dashboard.html','Mon tableau de bord',0)]),
           ('Équipe',[('@teacher-dashboard.html','Portail enseignant',0),('@admin-dashboard.html','Admin / CRM',0),('@europass-student-tracker.html','Suivi des élèves',0)])]),
 'ar': dict(main=[('program-german.html','الألمانية'),('program-french.html','الفرنسية'),('courses.html','الإنجليزية'),('program-nursing-ausbildung.html','التمريض وAusbildung'),('about.html','من نحن')],
   more='المزيد', cta='اختبر مستواك مجانًا', menu='القائمة', primary='التنقل الرئيسي',
   groups=[('تعلّم',[('test-level.html','اختبار المستوى المجاني',0),('program-nursing.html','برنامج التمريض',0),('blog.html','المدونة',0),('contact.html','اتصل بنا',0),('@ausb','التكوين في ألمانيا 2027',1)]),
           ('فضاء الطالب',[('@online','المنصة الإلكترونية',0),('@login.html','دخول الطلاب',0),('@signup.html','التسجيل',0),('@student-dashboard.html','لوحتي',0)]),
           ('الفريق',[('@teacher-dashboard.html','بوابة الأستاذ',0),('@admin-dashboard.html','الإدارة / CRM',0),('@europass-student-tracker.html','تتبع الطلاب',0)])]),
}
CHEV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>'
BURG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

def active_for(rel):
    if rel.startswith('program-german'): return 'program-german.html'
    if rel.startswith('program-french'): return 'program-french.html'
    if rel=='courses.html' or rel.startswith('course-'): return 'courses.html'
    if rel=='program-nursing-ausbildung.html': return rel
    return rel

def build(lang, rel):
    t=T[lang]; r='' if lang=='en' else '../'   # prefix to reach root-only pages / assets
    def link(h):
        if h=='@ausb': return ausb(lang)
        if h=='@online': return ONLINE
        if h.startswith('@'): return r+h[1:]
        return h
    def lhref(k):
        if rel in MULTI:
            if k==lang: return rel
            tgt=('' if k=='en' else k+'/')+rel
            return tgt if lang=='en' else '../'+tgt
        tgt='index.html' if k=='en' else k+'/index.html'
        return tgt if lang=='en' else '../'+tgt
    langs=''.join(f'<a href="{lhref(k)}" id="lang-switch-{k}"{" class=on aria-current=true" if k==lang else ""} hreflang="{k}" lang="{k}">{k.upper()}</a>' for k in ('ar','fr','en'))
    langs_m=langs.replace('id="lang-switch-','id="lang-switch-m-')
    act=active_for(rel)
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==act else ""}>{E(x)}</a>' for h,x in t['main'])
    grp=''.join(f'<div class="eph-grp"><h4>{E(g)}</h4>'+''.join(f'<a href="{link(h)}"{" class=hot" if hot else ""}>{E(x)}</a>' for h,x,hot in items)+'</div>' for g,items in t['groups'])
    mgrp=''.join(f'<details><summary>{E(g)}{CHEV}</summary>'+''.join(f'<a href="{link(h)}"{" class=hot" if hot else ""}>{E(x)}</a>' for h,x,hot in items)+'</details>' for g,items in t['groups'])
    mmain=''.join(f'<a href="{h}">{E(x)}</a>' for h,x in t['main'])
    cta=f'test-level.html'
    return f'''<header id="site-header" class="eph" data-eph>
 <div class="eph-wrap">
  <a class="eph-logo" href="index.html" aria-label="EuroPass Academy"><img src="{r}assets/images/europass-academy-logo.png" alt="EuroPass Academy" width="50" height="50"></a>
  <nav class="eph-nav" aria-label="{E(t['primary'])}">{nav}<details class="eph-more"><summary>{E(t['more'])}{CHEV}</summary><div class="eph-panel">{grp}</div></details></nav>
  <div class="eph-act"><div class="eph-lang">{langs}</div><a class="eph-cta" href="{cta}">{E(t['cta'])}</a></div>
  <button class="eph-burger" type="button" aria-label="{E(t['menu'])}" aria-expanded="false">{BURG}</button>
 </div>
 <div class="eph-m">{mmain}{mgrp}<div class="eph-lang">{langs_m}</div><a class="eph-cta" href="{cta}">{E(t['cta'])}</a></div>
</header>'''

def head_tags(lang):
    r='' if lang=='en' else '../'
    return f'<link rel="stylesheet" href="{r}assets/css/ep-header.css">\n<script src="{r}assets/js/ep-header.js" defer></script>\n'
