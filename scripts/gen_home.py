#!/usr/bin/env python3
"""Generates the three homepages (en, fr, ar) from one template so they never drift apart."""
import html
WA = "https://wa.me/212664463723"
PLATFORM = "https://online.europassacademy.com"

L = {
'ar': dict(lang='ar', dir='rtl', out='ar/index.html', pre='../', home='index.html',
 title='أكاديمية يوروباس | الألمانية والفرنسية والإنجليزية والتمريض في الخميسات',
 desc='أكاديمية يوروباس بالخميسات: دورات الألمانية والفرنسية والإنجليزية، تحضير للامتحانات الدولية، وتمريض وAusbildung نحو ألمانيا. اختبر مستواك مجانًا.',
 promo='التسجيل مفتوح في برامج اللغات', pill='اختبار مستوى مجاني', promo_btn='اختبر مستواك',
 nav=[('program-german.html','الألمانية'),('program-french.html','الفرنسية'),('courses.html','الإنجليزية'),('program-nursing-ausbildung.html','التمريض وAusbildung'),('about.html','من نحن'),('blog.html','المدونة'),('contact.html','اتصل بنا')],
 login='منصة الطلاب', start='اختبر مستواك مجانًا',
 badge='أكاديمية لغات وتمريض · الخميسات، المغرب',
 h1a='تعلّم لغة جديدة', h1b='وافتح باب ألمانيا وأوروبا',
 lead='ألمانية، فرنسية، إنجليزية وإسبانية بحصص حضورية وعن بُعد، مع تحضير للامتحانات الدولية ومواكبة كاملة لمن يستهدف الدراسة أو العمل في ألمانيا.',
 checks=['حصص مباشرة مع أساتذة حقيقيين','مجموعات صغيرة وحصص حضورية أو أونلاين','تحضير لـ Goethe وtelc وÖSD وIELTS وDELF','مواكبة في ملف الدراسة والتأشيرة نحو ألمانيا'],
 cta1='اختبر مستواك مجانًا', cta2='تحدّث معنا عبر واتساب', levels='من A1 إلى C1',
 f1=('حصص مباشرة','حضورية بالخميسات أو عبر Zoom'),f2=('منصة اختبارات','اختبارات تدريبية ولوحة تحكم'),f3=('نحو ألمانيا','دراسة أو Ausbildung'),
 exams='الامتحانات الدولية التي نحضّرك لها',
 prog_eyebrow='برامجنا', prog_h='اختر المسار المناسب لهدفك', prog_p='كل برنامج يبدأ باختبار مستوى مجاني ويمشي معك حتى يوم الامتحان.',
 progs=[('🇩🇪','الألمانية','program-german.html','assets/images/ausbildung.jpg',['A1–B2','Goethe','telc','ÖSD'],'من المبتدئ إلى B2، مع تحضير مباشر لامتحانات الألمانية.'),
        ('🇫🇷','الفرنسية','program-french.html','assets/images/trust-team.jpg',['A1–C1','DELF'],'دورات للدراسة والعمل والهجرة، مع تحضير DELF.'),
        ('🇬🇧','الإنجليزية','courses.html','assets/images/kids-english.png',['A1–C1','IELTS','TOEFL'],'إنجليزية عامة ومهنية وللأطفال، وتحضير IELTS وTOEFL.'),
        ('🩺','التمريض وAusbildung','program-nursing-ausbildung.html','assets/images/nursing.jpg',['A2–B2','Ausbildung'],'لغة ألمانية وتأهيل نحو التكوين المهني في ألمانيا.')],
 more='اكتشف البرنامج',
 band_eyebrow='طريقك نحو ألمانيا', band_h='من اختبار A2 إلى الجامعة والتأشيرة',
 band_p='اشرط الوحيد للدراسة في ألمانيا هو امتحان الألمانية بمستوى A2. بعدها نتكفل بالتسجيل في الجامعة وبملف التأشيرة.'.replace('اشرط','الشرط'),
 tiles=[('fa-language','امتحان A2','هو المطلوب للبدء'),('fa-building-columns','تسجيل جامعي','نتكفل بالملف'),('fa-passport','ملف التأشيرة','مواكبة خطوة بخطوة'),('fa-wallet','حساب مغلق','لا يتجاوز 6000 €')],
 plat_eyebrow='المنصة الإلكترونية', plat_h='تدرّب في أي وقت على منصة يوروباس', plat_p='اختبارات تدريبية للألمانية والإنجليزية، تصحيح الكتابة، وحصص مباشرة، بخطة اشتراك بسيطة تبدأ من 200 درهم في الشهر.',
 plat_btn='افتح المنصة',
 steps_h='كيف نبدأ؟', steps=[('اختبر مستواك','اختبار مجاني قصير بالألمانية أو الفرنسية أو الإنجليزية لمعرفة مستواك الحقيقي.'),('اختر برنامجك','نقترح عليك المجموعة والجدول المناسبين: حضوريًا أو أونلاين.'),('تعلّم وتحضّر','حصص مباشرة وتمارين واختبارات تدريبية حتى يوم الامتحان.')],
 why_h='لماذا يوروباس؟', why=[('أساتذة حقيقيون ومجموعات صغيرة','متابعة فردية بدل الحصص المزدحمة.'),('تحضير للامتحانات','اختبارات تدريبية على نمط Goethe وtelc وÖSD وIELTS.'),('مواكبة نحو أوروبا','من اللغة إلى الملف الجامعي أو عقد Ausbildung.'),('حضوري وأونلاين','في الخميسات أو من أي مكان في المغرب.')],
 faq_h='أسئلة شائعة', faq=[('هل يمكنني بدء الدورة من الصفر؟','نعم، نبدأ بمستوى A1 وبعد اختبار مستوى مجاني نحدد لك المجموعة المناسبة.'),('هل الحصص حضورية أم أونلاين؟','كلاهما متاح: حضوريًا في مقرنا بالخميسات، أو مباشرة عبر الإنترنت.'),('هل تساعدون في ملف الدراسة بألمانيا؟','نعم، بعد اجتياز الألمانية A2 نواكبك في التسجيل الجامعي وملف التأشيرة.'),('كيف أتواصل معكم؟','عبر واتساب أو الهاتف أو بزيارة مقرنا في الخميسات.')],
 cta_h='جاهز لتبدأ؟', cta_p='اختبر مستواك مجانًا ودعنا نختار لك المسار المناسب.', cta_b='ابدأ الآن',
 foot_about='أكاديمية لغات وتمريض في الخميسات: الألمانية والفرنسية والإنجليزية، تحضير للامتحانات، ومواكبة نحو ألمانيا.',
 foot_links='روابط', foot_contact='تواصل', addr='Bureaux Al-Atiq, Avenue Hassan I، قرب مسجد العتيق، الخميسات', rights='جميع الحقوق محفوظة'),
'fr': dict(lang='fr', dir='ltr', out='fr/index.html', pre='../', home='index.html',
 title="EuroPass Academy | Allemand, français, anglais et soins infirmiers à Khémisset",
 desc="EuroPass Academy à Khémisset : cours d'allemand, de français et d'anglais, préparation aux examens internationaux, soins infirmiers et Ausbildung vers l'Allemagne. Test de niveau gratuit.",
 promo='Inscriptions ouvertes pour les cours de langues', pill='Test de niveau gratuit', promo_btn='Tester mon niveau',
 nav=[('program-german.html','Allemand'),('program-french.html','Français'),('courses.html','Anglais'),('program-nursing-ausbildung.html','Soins infirmiers & Ausbildung'),('about.html','À propos'),('blog.html','Blog'),('contact.html','Contact')],
 login='Plateforme élèves', start='Test de niveau gratuit',
 badge='Académie de langues et de soins infirmiers · Khémisset, Maroc',
 h1a='Apprenez une nouvelle langue', h1b="et ouvrez la porte de l'Allemagne et de l'Europe",
 lead="Allemand, français, anglais et espagnol, en présentiel ou à distance, avec préparation aux examens internationaux et accompagnement complet pour étudier ou travailler en Allemagne.",
 checks=['Cours en direct avec de vrais professeurs','Petits groupes, en présentiel ou en ligne','Préparation Goethe, telc, ÖSD, IELTS, DELF',"Accompagnement dossier d'études et visa vers l'Allemagne"],
 cta1='Tester mon niveau gratuitement', cta2='Discuter sur WhatsApp', levels='De A1 à C1',
 f1=('Cours en direct','En présentiel à Khémisset ou sur Zoom'),f2=("Plateforme d'examens",'Tests blancs et tableau de bord'),f3=("Vers l'Allemagne",'Études ou Ausbildung'),
 exams='Examens internationaux que nous préparons',
 prog_eyebrow='Nos programmes', prog_h='Choisissez le parcours qui correspond à votre objectif', prog_p="Chaque programme commence par un test de niveau gratuit et vous suit jusqu'au jour de l'examen.",
 progs=[('🇩🇪','Allemand','program-german.html','assets/images/ausbildung.jpg',['A1–B2','Goethe','telc','ÖSD'],"Du niveau débutant au B2, avec préparation directe aux examens d'allemand."),
        ('🇫🇷','Français','program-french.html','assets/images/trust-team.jpg',['A1–C1','DELF'],"Cours pour les études, le travail et l'immigration, avec préparation DELF."),
        ('🇬🇧','Anglais','courses.html','assets/images/kids-english.png',['A1–C1','IELTS','TOEFL'],"Anglais général, professionnel et pour enfants, préparation IELTS et TOEFL."),
        ('🩺','Soins infirmiers & Ausbildung','program-nursing-ausbildung.html','assets/images/nursing.jpg',['A2–B2','Ausbildung'],"Allemand et préparation à la formation professionnelle en Allemagne.")],
 more='Découvrir le programme',
 band_eyebrow="Votre route vers l'Allemagne", band_h="Du test A2 à l'université et au visa",
 band_p="La seule condition pour étudier en Allemagne est un examen d'allemand de niveau A2. Ensuite, nous nous occupons de l'inscription à l'université et du dossier de visa.",
 tiles=[('fa-language','Examen A2','Seul prérequis'),('fa-building-columns',"Inscription universitaire",'Nous gérons le dossier'),('fa-passport','Dossier de visa','Accompagnement pas à pas'),('fa-wallet','Compte bloqué','Ne dépassant pas 6 000 €')],
 plat_eyebrow='Plateforme en ligne', plat_h="Entraînez-vous à tout moment sur la plateforme EuroPass", plat_p="Tests d'entraînement en allemand et en anglais, correction des écrits et cours en direct, avec un abonnement simple à partir de 200 MAD par mois.",
 plat_btn='Ouvrir la plateforme',
 steps_h='Comment commencer ?', steps=[('Testez votre niveau','Un court test gratuit en allemand, français ou anglais pour connaître votre vrai niveau.'),('Choisissez votre programme',"Nous vous proposons le groupe et l'horaire adaptés : en présentiel ou en ligne."),('Apprenez et préparez-vous',"Cours en direct, exercices et tests blancs jusqu'au jour de l'examen.")],
 why_h='Pourquoi EuroPass ?', why=[('De vrais professeurs, de petits groupes','Un suivi individuel plutôt que des classes surchargées.'),("Préparation aux examens",'Tests blancs dans le format Goethe, telc, ÖSD et IELTS.'),("Accompagnement vers l'Europe","De la langue au dossier universitaire ou au contrat d'Ausbildung."),('Présentiel et en ligne','À Khémisset ou depuis n\'importe où au Maroc.')],
 faq_h='Questions fréquentes', faq=[('Puis-je commencer de zéro ?','Oui, nous commençons au niveau A1, et un test de niveau gratuit nous permet de vous placer dans le bon groupe.'),('Les cours sont-ils en présentiel ou en ligne ?','Les deux : en présentiel dans nos locaux à Khémisset, ou en direct sur Internet.'),("Aidez-vous pour le dossier d'études en Allemagne ?","Oui, une fois le niveau A2 d'allemand validé, nous vous accompagnons pour l'inscription universitaire et le visa."),('Comment vous contacter ?','Par WhatsApp, par téléphone ou en passant à notre bureau de Khémisset.')],
 cta_h='Prêt à commencer ?', cta_p='Testez votre niveau gratuitement et nous vous orienterons vers le bon parcours.', cta_b='Commencer maintenant',
 foot_about="Académie de langues et de soins infirmiers à Khémisset : allemand, français, anglais, préparation aux examens et accompagnement vers l'Allemagne.",
 foot_links='Liens', foot_contact='Contact', addr="Bureaux Al-Atiq, Avenue Hassan I, près de la mosquée Al-Atiq, Khémisset", rights='Tous droits réservés'),
'en': dict(lang='en', dir='ltr', out='index.html', pre='', home='index.html',
 title='EuroPass Academy | German, French, English and Nursing in Khemisset, Morocco',
 desc='EuroPass Academy in Khemisset: German, French and English courses, international exam preparation, nursing and Ausbildung placement in Germany. Free level test.',
 promo='Enrollment is open for language programs', pill='Free level test', promo_btn='Test my level',
 nav=[('program-german.html','German'),('program-french.html','French'),('courses.html','English'),('program-nursing-ausbildung.html','Nursing & Ausbildung'),('about.html','About'),('blog.html','Blog'),('contact.html','Contact')],
 login='Student platform', start='Free level test',
 badge='Language & nursing academy · Khemisset, Morocco',
 h1a='Learn a new language', h1b='and open the door to Germany and Europe',
 lead='German, French, English and Spanish, in person or online, with international exam preparation and full support if you plan to study or work in Germany.',
 checks=['Live classes with real teachers','Small groups, in person or online','Goethe, telc, ÖSD, IELTS and DELF preparation','Support with your study and visa file for Germany'],
 cta1='Take the free level test', cta2='Chat on WhatsApp', levels='From A1 to C1',
 f1=('Live classes','In person in Khemisset or on Zoom'),f2=('Exam platform','Practice tests and a dashboard'),f3=('To Germany','Study or Ausbildung'),
 exams='International exams we prepare you for',
 prog_eyebrow='Our programs', prog_h='Choose the path that fits your goal', prog_p='Every program starts with a free level test and goes with you right up to exam day.',
 progs=[('🇩🇪','German','program-german.html','assets/images/ausbildung.jpg',['A1–B2','Goethe','telc','ÖSD'],'From beginner to B2, with direct preparation for the German exams.'),
        ('🇫🇷','French','program-french.html','assets/images/trust-team.jpg',['A1–C1','DELF'],'Courses for study, work and immigration, with DELF preparation.'),
        ('🇬🇧','English','courses.html','assets/images/kids-english.png',['A1–C1','IELTS','TOEFL'],'General, professional and kids English, plus IELTS and TOEFL preparation.'),
        ('🩺','Nursing & Ausbildung','program-nursing-ausbildung.html','assets/images/nursing.jpg',['A2–B2','Ausbildung'],'German language and preparation for vocational training in Germany.')],
 more='Discover the program',
 band_eyebrow='Your route to Germany', band_h='From the A2 exam to university and visa',
 band_p='The only requirement to study in Germany is a German exam at level A2. After that, we take care of your university registration and your visa file.',
 tiles=[('fa-language','A2 exam','The only prerequisite'),('fa-building-columns','University registration','We handle the file'),('fa-passport','Visa file','Step-by-step support'),('fa-wallet','Blocked account','Not exceeding €6,000')],
 plat_eyebrow='Online platform', plat_h='Practice any time on the EuroPass platform', plat_p='Practice tests in German and English, writing correction and live classes, with a simple subscription from 200 MAD a month.',
 plat_btn='Open the platform',
 steps_h='How do we start?', steps=[('Test your level','A short free test in German, French or English to find your real level.'),('Choose your program','We suggest the right group and schedule: in person or online.'),('Learn and prepare','Live classes, exercises and practice tests right up to exam day.')],
 why_h='Why EuroPass?', why=[('Real teachers, small groups','Individual follow-up instead of crowded classes.'),('Exam preparation','Practice tests in the Goethe, telc, ÖSD and IELTS formats.'),('Support towards Europe','From the language to the university file or an Ausbildung contract.'),('In person and online','In Khemisset or from anywhere in Morocco.')],
 faq_h='Frequently asked questions', faq=[('Can I start from zero?','Yes. We start at level A1, and a free level test places you in the right group.'),('Are classes in person or online?','Both: in person at our Khemisset office, or live over the internet.'),('Do you help with the study file for Germany?','Yes. Once you pass German A2, we support you with university registration and your visa.'),('How can I contact you?','By WhatsApp, by phone or by visiting our office in Khemisset.')],
 cta_h='Ready to start?', cta_p='Take the free level test and we will point you to the right path.', cta_b='Start now',
 foot_about='Language and nursing academy in Khemisset: German, French and English, exam preparation and support towards Germany.',
 foot_links='Links', foot_contact='Contact', addr='Bureaux Al-Atiq, Avenue Hassan I, near Al-Atiq Mosque, Khemisset', rights='All rights reserved'),
}
ALT = {'en':'index.html','fr':'fr/index.html','ar':'ar/index.html'}

def build(code):
    c=L[code]; e=html.escape; pre=c['pre']
    def alt(k):  # relative link to another language homepage
        return (pre+ALT[k]) if pre else ALT[k]
    langs=''.join(f'<a href="{alt(k)}"{" class=on" if k==code else ""} hreflang="{k}">{k.upper()}</a>' for k in ('ar','fr','en'))
    nav=''.join(f'<a href="{h}">{e(t)}</a>' for h,t in c['nav'])
    checks=''.join(f'<li><i class="fas fa-check"></i>{e(t)}</li>' for t in c['checks'])
    exams=''.join(f'<span class="ep-exam">{x}</span>' for x in ['DELE','DELF','TOEFL','IELTS','ÖSD','telc','Goethe'])
    progs=''.join(f'''<a class="ep-prog" href="{h}"><div class="ep-prog-img"><img src="{pre}{img}" alt="{e(n)}" loading="lazy"><div class="ep-prog-flag">{fl}</div></div><div class="ep-prog-b"><h3>{e(n)}</h3><div class="ep-tags">{''.join(f'<span class="ep-tag">{e(t)}</span>' for t in tags)}</div><p>{e(d)}</p><span class="ep-state live"><i class="fas fa-circle"></i>{e(c['more'])}</span></div></a>''' for fl,n,h,img,tags,d in c['progs'])
    tiles=''.join(f'<div class="ep-tile"><i class="fas {ic}"></i><b>{e(b)}</b><span>{e(s)}</span></div>' for ic,b,s in c['tiles'])
    steps=''.join(f'<div class="ep-stepc"><div class="n">{i+1}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i,(t,d) in enumerate(c['steps']))
    why=''.join(f'<div><i class="fas fa-check"></i><p><b>{e(t)}</b><span>{e(d)}</span></p></div>' for t,d in c['why'])
    faq=''.join(f'<div class="ep-q"><button type="button" aria-expanded="false">{e(q)} <i class="fas fa-chevron-down"></i></button><div class="a" hidden>{e(a)}</div></div>' for q,a in c['faq'])
    ldir=c['dir']
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{ldir}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<link rel="canonical" href="https://europassacademy.com/{ALT[code]}">
<link rel="alternate" hreflang="en" href="https://europassacademy.com/index.html">
<link rel="alternate" hreflang="fr" href="https://europassacademy.com/fr/index.html">
<link rel="alternate" hreflang="ar" href="https://europassacademy.com/ar/index.html">
<link rel="alternate" hreflang="x-default" href="https://europassacademy.com/ar/index.html">
<link rel="icon" type="image/x-icon" href="{pre}favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/favicon/favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="{pre}assets/favicon/apple-touch-icon.png">
<link rel="manifest" href="{pre}site.webmanifest">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"EducationalOrganization","name":"EuroPass Academy","url":"https://europassacademy.com","telephone":"+212664463723","email":"hello@europassacademy.com","address":{{"@type":"PostalAddress","streetAddress":"Bureaux Al-Atiq, Avenue Hassan I","addressLocality":"Khemisset","addressRegion":"Rabat-Salé-Kénitra","addressCountry":"MA"}}}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Changa:wght@400;500;600;700;800&family=Cairo:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
<link rel="stylesheet" href="{pre}assets/css/ep-home.css">
</head>
<body class="ep-home">
<div class="ep-bar"><div class="ep-promo"><span>{e(c['promo'])}</span><span class="pill">{e(c['pill'])}</span><a class="go" href="{pre}test-level.html">{e(c['promo_btn'])} →</a></div></div>
<header class="ep-head" id="site-header">
 <div class="ep-wrap"><div class="ep-head-in">
  <a href="{c['home']}" class="ep-logo"><img src="{pre}assets/images/europass-academy-logo.png" alt="EuroPass Academy" width="52" height="52" style="height:52px;width:auto"><span class="hidden sm:inline" translate="no">EuroPass <b>Academy</b></span></a>
  <nav class="ep-nav" aria-label="Primary">{nav}</nav>
  <div class="ep-head-act">
   <div class="ep-lang-links">{langs}</div>
   <a class="ep-btn ep-btn-ghost ep-hide-sm" href="{PLATFORM}">{e(c['login'])}</a>
   <a class="ep-btn ep-btn-o ep-btn-sm ep-hide-sm" href="{pre}test-level.html">{e(c['start'])}</a>
   <button class="ep-burger" id="burger" aria-label="Menu" aria-expanded="false"><i class="fas fa-bars"></i></button>
  </div>
 </div></div>
 <div class="ep-mnav" id="mnav" hidden>{nav}<a href="{PLATFORM}">{e(c['login'])}</a><a href="{pre}test-level.html">{e(c['start'])}</a></div>
</header>

<main id="main">
<section class="ep-hero"><div class="ep-wrap"><div class="ep-hero-grid">
 <div>
  <span class="ep-badge"><i class="fas fa-graduation-cap"></i>{e(c['badge'])}</span>
  <h1 style="font-size:clamp(32px,5vw,56px);font-weight:800;margin-top:18px">{e(c['h1a'])} <span class="ep-hl-o">{e(c['h1b'])}</span></h1>
  <p class="ep-lead" style="margin-top:18px">{e(c['lead'])}</p>
  <ul class="ep-hero-checks">{checks}</ul>
  <div class="ep-hero-cta"><a class="ep-btn ep-btn-o" href="{pre}test-level.html"><i class="fas fa-arrow-up-right-from-square"></i> {e(c['cta1'])}</a><a class="ep-btn ep-btn-out" href="{WA}"><i class="fab fa-whatsapp"></i> {e(c['cta2'])}</a></div>
  <div class="ep-levels"><span>A1</span><span>A2</span><span>B1</span><span>B2</span><span>C1</span><em>{e(c['levels'])}</em></div>
 </div>
 <div class="ep-hero-media">
  <div class="ep-hero-photo" style="background-image:url('{pre}assets/images/trust-team.jpg')"></div>
  <div class="ep-float f1"><div class="ep-ic ep-ic-b"><i class="fas fa-video"></i></div><div><b>{e(c['f1'][0])}</b><small>{e(c['f1'][1])}</small></div></div>
  <div class="ep-float f2"><div class="ep-ic ep-ic-g"><i class="fas fa-chart-line"></i></div><div><b>{e(c['f2'][0])}</b><small>{e(c['f2'][1])}</small></div></div>
  <div class="ep-float f3"><div class="ep-ic ep-ic-o"><i class="fas fa-plane-departure"></i></div><div><b>{e(c['f3'][0])}</b><small>{e(c['f3'][1])}</small></div></div>
 </div>
</div></div></section>

<section class="ep-exams"><div class="ep-wrap ep-center"><p class="ep-exams-t" style="color:var(--ep-muted);margin-bottom:14px">{e(c['exams'])}</p><div class="ep-exam-row">{exams}</div></div></section>

<section id="programs" class="ep-sec"><div class="ep-wrap">
 <div class="ep-center"><span class="ep-badge">{e(c['prog_eyebrow'])}</span><h2 class="ep-h2" style="margin-top:14px">{e(c['prog_h'])}</h2><p class="ep-lead" style="margin-top:12px">{e(c['prog_p'])}</p></div>
 <div class="ep-progs">{progs}</div>
</div></section>

<section class="ep-band"><img class="ep-band-bg" src="{pre}assets/images/trust-team.jpg" alt="" loading="lazy"><div class="ep-wrap ep-center">
 <span class="ep-badge">{e(c['band_eyebrow'])}</span><h2 class="ep-h2" style="margin-top:14px">{e(c['band_h'])}</h2><p class="ep-lead" style="margin-top:12px">{e(c['band_p'])}</p>
 <div class="ep-tiles">{tiles}</div>
</div></section>

<section class="ep-sec ep-sec-soft"><div class="ep-wrap ep-center">
 <span class="ep-badge">{e(c['plat_eyebrow'])}</span><h2 class="ep-h2" style="margin-top:14px">{e(c['plat_h'])}</h2><p class="ep-lead" style="margin-top:12px">{e(c['plat_p'])}</p>
 <div style="margin-top:28px"><a class="ep-btn ep-btn-b" href="{PLATFORM}"><i class="fas fa-laptop"></i> {e(c['plat_btn'])}</a></div>
</div></section>

<section id="how-it-works" class="ep-sec"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{e(c['steps_h'])}</h2></div><div class="ep-steps">{steps}</div></div></section>

<section id="why" class="ep-sec ep-sec-soft"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{e(c['why_h'])}</h2></div><div class="ep-why" style="grid-template-columns:1fr"><div class="ep-list" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px">{why}</div></div></div></section>

<section id="faq" class="ep-sec"><div class="ep-wrap"><div class="ep-center"><h2 class="ep-h2">{e(c['faq_h'])}</h2></div><div class="ep-faq">{faq}</div></div></section>

<section class="ep-cta"><div class="ep-wrap"><h2>{e(c['cta_h'])}</h2><p>{e(c['cta_p'])}</p><div class="row"><a class="ep-btn ep-btn-o" href="{pre}test-level.html">{e(c['cta_b'])}</a><a class="ep-btn ep-btn-wh" href="{WA}"><i class="fab fa-whatsapp"></i> {e(c['cta2'])}</a></div></div></section>
</main>

<footer class="ep-foot"><div class="ep-wrap">
 <div class="ep-foot-grid">
  <div><a href="{c['home']}" class="ep-logo"><img src="{pre}assets/images/europass-academy-logo.png" alt="" width="46" height="46" style="height:46px;width:auto"><span translate="no">EuroPass <b>Academy</b></span></a><p>{e(c['foot_about'])}</p>
   <div class="ep-soc"><a href="https://instagram.com/europass.maroc" aria-label="Instagram"><i class="fab fa-instagram"></i></a><a href="{WA}" aria-label="WhatsApp"><i class="fab fa-whatsapp"></i></a></div></div>
  <div><h4>{e(c['foot_links'])}</h4><ul>{''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h,t in c['nav'])}</ul></div>
  <div><h4>{e(c['login'])}</h4><ul><li><a href="{PLATFORM}">online.europassacademy.com</a></li><li><a href="{pre}test-level.html">{e(c['start'])}</a></li><li><a href="{pre}privacy.html">Privacy</a></li><li><a href="{pre}terms.html">Terms</a></li></ul></div>
  <div><h4>{e(c['foot_contact'])}</h4><ul><li><i class="fas fa-location-dot"></i> {e(c['addr'])}</li><li dir="ltr"><i class="fas fa-phone"></i> +212 664 463 723</li><li><i class="fas fa-envelope"></i> hello@europassacademy.com</li></ul></div>
 </div>
 <p style="margin-top:40px;font-size:13px;opacity:.6">© 2026 EuroPass Academy. {e(c['rights'])}.</p>
</div></footer>
<a class="ep-fixed-wa" href="{WA}" aria-label="WhatsApp"><i class="fab fa-whatsapp"></i></a>
<script>
(function(){{
 var b=document.getElementById('burger'),m=document.getElementById('mnav');
 b.addEventListener('click',function(){{var o=m.hidden;m.hidden=!o;b.setAttribute('aria-expanded',o)}});
 document.querySelectorAll('.ep-q button').forEach(function(btn){{btn.addEventListener('click',function(){{
  var q=btn.parentNode,a=q.querySelector('.a'),open=q.classList.toggle('open');a.hidden=!open;btn.setAttribute('aria-expanded',open)}})}});
 var h=document.getElementById('site-header');window.addEventListener('scroll',function(){{h.classList.toggle('is-scrolled',window.scrollY>8)}});
}})();
</script>
</body>
</html>
'''

if __name__=='__main__':
    import os
    root=os.path.join(os.path.dirname(__file__),'..')
    for code in L:
        p=os.path.join(root,L[code]['out'])
        open(p,'w',encoding='utf-8').write(build(code)); print('wrote',L[code]['out'])
