// EuroPass — shared front-end behavior (no backend; UI prototype only)
document.addEventListener('DOMContentLoaded', () => {
  // Mobile nav drawer
  const navToggle = document.getElementById('nav-toggle');
  const navDrawer = document.getElementById('nav-drawer');
  const navClose = document.getElementById('nav-close');
  if (navToggle && navDrawer) {
    // The drawer slides off-screen using either translate-x-full (English,
    // LTR) or -translate-x-full (Arabic, RTL-mirrored) — detect which one
    // this specific page actually uses instead of hardcoding it, since that
    // mismatch was silently breaking the toggle on Arabic pages: the ARIA
    // attributes updated fine, but the class that actually shows the drawer
    // was never touched.
    const hiddenClass = navDrawer.classList.contains('-translate-x-full') ? '-translate-x-full' : 'translate-x-full';
    navToggle.addEventListener('click', () => {
      navDrawer.classList.remove(hiddenClass);
      navDrawer.setAttribute('aria-hidden', 'false');
      navToggle.setAttribute('aria-expanded', 'true');
    });
    if (navClose) {
      navClose.addEventListener('click', () => {
        navDrawer.classList.add(hiddenClass);
        navDrawer.setAttribute('aria-hidden', 'true');
        navToggle.setAttribute('aria-expanded', 'false');
      });
    }
  }

  // Accordion (FAQ, curriculum)
  document.querySelectorAll('[data-accordion-trigger]').forEach((trigger) => {
    trigger.addEventListener('click', () => {
      const panel = document.getElementById(trigger.getAttribute('aria-controls'));
      const expanded = trigger.getAttribute('aria-expanded') === 'true';
      trigger.setAttribute('aria-expanded', String(!expanded));
      if (panel) panel.classList.toggle('open', !expanded);
    });
  });

  // Program hero switcher
  const programContent = {
    german: {
      eyebrow: 'GERMAN PROGRAM',
      headline: 'Learn German. Train as a Nurse. Build Your Life in Germany.',
      sub: 'From your first German word to a signed Ausbildung contract — language training and job placement, built as one path.',
      cta: 'Explore German Program', href: 'program-german.html',
    },
    french: {
      eyebrow: 'FRENCH PROGRAM',
      headline: 'French that actually gets you speaking.',
      sub: 'DELF-aligned training for study, work, and everyday life — from your first bonjour to real fluency.',
      cta: 'Explore French Program', href: 'program-french.html',
    },
    english: {
      eyebrow: 'ENGLISH PROGRAM',
      headline: 'Four English paths. One goal: real results.',
      sub: 'Business English, Kids English, Communication English, or IELTS/TOEFL — pick the path that matches your goal.',
      cta: 'Explore English Programs', href: 'courses.html',
    },
    nursing: {
      eyebrow: 'NURSING & AUSBILDUNG',
      headline: 'German for healthcare. A real job at the end of it.',
      sub: 'Language training plus placement support — this track ends with a signed Ausbildung contract with a German employer.',
      cta: 'Explore Nursing & Ausbildung', href: 'program-nursing-ausbildung.html',
    },
  };
  const tabs = document.querySelectorAll('.flag-tab[data-program]');
  const heroEyebrow = document.getElementById('hero-eyebrow');
  const heroHeadline = document.getElementById('hero-headline');
  const heroSub = document.getElementById('hero-sub');
  const heroCta = document.getElementById('hero-cta');
  if (tabs.length && heroHeadline) {
    tabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        tabs.forEach((t) => t.setAttribute('aria-selected', 'false'));
        tab.setAttribute('aria-selected', 'true');
        const data = programContent[tab.dataset.program];
        if (!data) return;
        heroHeadline.style.opacity = 0;
        heroSub.style.opacity = 0;
        setTimeout(() => {
          heroEyebrow.textContent = data.eyebrow;
          heroHeadline.textContent = data.headline;
          heroSub.textContent = data.sub;
          heroCta.textContent = data.cta;
          heroCta.href = data.href;
          heroHeadline.style.opacity = 1;
          heroSub.style.opacity = 1;
        }, 120);
      });
    });
  }

  // Course filter chips (Courses hub)
  const filterChips = document.querySelectorAll('[data-filter]');
  const courseCards = document.querySelectorAll('[data-course-category]');
  if (filterChips.length && courseCards.length) {
    filterChips.forEach((chip) => {
      chip.addEventListener('click', () => {
        filterChips.forEach((c) => c.setAttribute('aria-pressed', 'false'));
        chip.setAttribute('aria-pressed', 'true');
        const filter = chip.dataset.filter;
        courseCards.forEach((card) => {
          const show = filter === 'all' || card.dataset.courseCategory === filter;
          card.style.display = show ? '' : 'none';
        });
      });
    });
  }

  // Toast helper
  window.showToast = function (message, type = 'success') {
    const container = document.getElementById('toast-container');
    if (!container) return;
    const colors = {
      success: ['var(--success-50)', 'var(--success-600)'],
      danger: ['var(--danger-50)', 'var(--danger-600)'],
      info: ['var(--info-50)', 'var(--info-600)'],
    };
    const [bg, fg] = colors[type] || colors.success;
    const toast = document.createElement('div');
    toast.className = 'toast px-4 py-3 mb-2 text-sm font-medium';
    toast.style.background = bg;
    toast.style.color = fg;
    toast.setAttribute('role', 'status');
    toast.setAttribute('aria-live', 'polite');
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => { toast.style.transition = 'opacity .3s'; toast.style.opacity = '0'; setTimeout(() => toast.remove(), 300); }, 4000);
  };

  // Generic form intercept (prototype — no backend wired up)
  document.querySelectorAll('form[data-demo-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const requiredInvalid = form.querySelector(':invalid');
      if (requiredInvalid) {
        requiredInvalid.focus();
        window.showToast('Please fill in all required fields.', 'danger');
        return;
      }
      window.showToast(form.dataset.demoForm || 'Submitted — thank you!', 'success');
      form.reset();
    });
  });

  // Scroll-reveal — fade/slide elements in once as they enter the viewport.
  // Opt-in via data-reveal="up|left|right|fade"; staggered groups via
  // data-reveal-group on the parent (children get an incrementing delay).
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const revealEls = document.querySelectorAll('[data-reveal]');
  if (revealEls.length) {
    if (reduceMotion || !('IntersectionObserver' in window)) {
      revealEls.forEach((el) => el.classList.add('is-visible'));
    } else {
      document.querySelectorAll('[data-reveal-group]').forEach((group) => {
        Array.from(group.children).forEach((child, i) => child.style.setProperty('--reveal-index', i));
      });
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const el = entry.target;
            el.classList.add('is-visible');
            el.addEventListener('transitionend', () => el.classList.add('reveal-done'), { once: true });
            io.unobserve(el);
          }
        });
      }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
      revealEls.forEach((el) => io.observe(el));
    }
  }

  // Animated stat counters — data-count-to="2400" data-count-suffix="+"
  const counters = document.querySelectorAll('[data-count-to]');
  if (counters.length && !reduceMotion && 'IntersectionObserver' in window) {
    const countIo = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const target = parseFloat(el.dataset.countTo);
        const suffix = el.dataset.countSuffix || '';
        const duration = 1200;
        const start = performance.now();
        function tick(now) {
          const progress = Math.min((now - start) / duration, 1);
          const eased = 1 - Math.pow(1 - progress, 3);
          el.textContent = Math.round(target * eased).toLocaleString() + suffix;
          if (progress < 1) requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
        countIo.unobserve(el);
      });
    }, { threshold: 0.5 });
    counters.forEach((el) => countIo.observe(el));
  } else if (counters.length) {
    counters.forEach((el) => { el.textContent = parseFloat(el.dataset.countTo).toLocaleString() + (el.dataset.countSuffix || ''); });
  }

  // Scroll-aware navbar (adds a shadow + slightly shrinks once scrolled)
  const siteHeader = document.getElementById('site-header');
  if (siteHeader) {
    const onScroll = () => siteHeader.classList.toggle('is-scrolled', window.scrollY > 12);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Language preference — Arabic is now the default landing experience for
  // every first-time visitor (this business targets Moroccan traffic, and
  // many Moroccan users browse with French or English as their device
  // language despite being Arabic readers, so gating the default purely on
  // navigator.language would under-serve exactly the audience being
  // targeted). English remains one click away via the language switcher,
  // and once a visitor picks either language explicitly, that choice is
  // remembered and never overridden again.
  //
  // isHomepage must explicitly exclude anything already under /ar/ — the
  // redirect target below ('ar/index.html') is a relative path that's only
  // correct starting from the root. Without this check, the same script
  // running on the Arabic homepage itself would try to redirect to a
  // relative 'ar/index.html' from inside /ar/, resolving to the
  // non-existent /ar/ar/index.html — a real bug fixed here previously.
  const langSwitchAr = document.getElementById('lang-switch-ar');
  if (langSwitchAr) {
    langSwitchAr.addEventListener('click', () => localStorage.setItem('europass_lang_pref', 'ar'));
  }
  document.querySelectorAll('#lang-switch-en, #lang-switch-en-mobile').forEach((el) => {
    el.addEventListener('click', () => localStorage.setItem('europass_lang_pref', 'en'));
  });
  document.querySelectorAll('#lang-switch-fr, #lang-switch-fr-mobile').forEach((el) => {
    el.addEventListener('click', () => localStorage.setItem('europass_lang_pref', 'fr'));
  });
  const isHomepage = !/\/(ar|fr)\//.test(window.location.pathname) && /\/(index\.html)?$/.test(window.location.pathname);
  // Search engine crawlers must see this page directly, not get redirected —
  // Google generally runs JavaScript while crawling, so an unguarded
  // redirect here would make Google treat this page as redirecting to the
  // Arabic version rather than as its own independent, indexable page,
  // which directly conflicts with the hreflang setup (that setup assumes
  // both language versions are separately crawlable).
  const isCrawler = /bot|crawl|spider|slurp|googlebot|bingbot|yandex|baiduspider|duckduckbot/i.test(navigator.userAgent);
  if (isHomepage && !isCrawler && !localStorage.getItem('europass_lang_pref')) {
    localStorage.setItem('europass_lang_pref', 'ar');
    window.location.href = 'ar/index.html';
  }
});
// Ausbildung orientation site (ausbildung.europassacademy.com): top banner + menu link on every page.
// Self-contained and wrapped in try/catch so it can never break the rest of the site.
document.addEventListener('DOMContentLoaded', () => {
  try {
    const lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
    const TXT = {
      fr: { lien: 'Ausbildung 2027', bandeau: "Ausbildung en Allemagne 2027 : les offres du jour et vos chances, gratuitement.", cta: 'Voir les offres', fermer: 'Fermer', chemin: '/' },
      ar: { lien: 'التكوين في ألمانيا 2027', bandeau: 'التكوين المهني في ألمانيا 2027: عروض اليوم وحظوظك، مجاناً.', cta: 'شاهد العروض', fermer: 'إغلاق', chemin: '/ar/' },
      en: { lien: 'Ausbildung 2027', bandeau: "Ausbildung in Germany 2027: today's openings and your chances, free.", cta: 'See openings', fermer: 'Close', chemin: '/' }
    };
    const t = TXT[lang] || TXT.en;
    const url = 'https://ausbildung.europassacademy.com' + t.chemin + '?source=site-principal';
    const header = document.getElementById('site-header');

    // 1) Top banner (can be closed; stays hidden 7 days)
    let ferme = 0;
    try { ferme = +localStorage.getItem('ea_bandeau_ausbildung') || 0; } catch (e) { }
    if (header && Date.now() - ferme > 7 * 864e5) {
      const b = document.createElement('div');
      b.id = 'bandeau-ausbildung';
      b.setAttribute('role', 'region');
      b.setAttribute('aria-label', t.lien);
      b.style.cssText = 'background:#0B1A33;color:#fff;font-size:14px;line-height:1.4;padding:9px 44px 9px 16px;position:relative;text-align:center';
      if (document.documentElement.dir === 'rtl') b.style.padding = '9px 16px 9px 44px';
      const p = document.createElement('span'); p.textContent = t.bandeau + ' ';
      const a = document.createElement('a');
      a.href = url; a.textContent = t.cta + (document.documentElement.dir === 'rtl' ? ' ←' : ' →');
      a.style.cssText = 'display:inline-block;margin:2px 6px;background:#CE0011;color:#fff;font-weight:700;padding:4px 12px;border-radius:999px;text-decoration:none;white-space:nowrap';
      const x = document.createElement('button');
      x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', t.fermer);
      x.style.cssText = 'position:absolute;top:50%;transform:translateY(-50%);' + (document.documentElement.dir === 'rtl' ? 'left' : 'right') + ':10px;background:none;border:0;color:#C9D3E6;font-size:22px;line-height:1;cursor:pointer;padding:4px 8px';
      x.addEventListener('click', () => { b.remove(); try { localStorage.setItem('ea_bandeau_ausbildung', String(Date.now())); } catch (e) { } });
      b.append(p, a, x);
      header.parentNode.insertBefore(b, header);
    }

    // 2) Menu link (desktop menu and mobile drawer), right after "Home"
    const lien = (classes) => {
      const l = document.createElement('a');
      l.href = url; l.className = classes; l.textContent = t.lien;
      l.style.color = '#CE0011'; l.style.fontWeight = '700';
      return l;
    };
    // The shared header (data-eph) already carries this link inside its "More" menu.
    if (header && header.hasAttribute('data-eph')) return;
    const nav = header && header.querySelector('nav');
    if (nav && nav.firstElementChild) nav.firstElementChild.after(lien('nav-link text-sm'));
    const tiroir = document.querySelector('#nav-drawer a.nav-link');
    if (tiroir) {
      const l = lien('py-3 border-b nav-link');
      l.style.borderColor = 'var(--border-default)';
      tiroir.after(l);
    }
  } catch (e) { /* never break the page */ }
});
