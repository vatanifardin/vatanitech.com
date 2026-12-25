// Small behaviours shared by every page: things appear as you scroll,
// cards light up under the pointer, numbers count up, and the little
// feature scenes (converter, flashcard, languages) play while on screen.
(function () {
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const all = (s, r) => Array.from((r || document).querySelectorAll(s));
  const io = 'IntersectionObserver' in window;
  // Each part on its own: an error in one never stops the others. Only when
  // all went well does the page learn that the scripts run (window.VL_READY);
  // else, after 4 seconds, it simply shows everything (see build.py).
  let fine = true;
  const part = (fn) => { try { fn(); } catch (err) { fine = false; if (window.console) console.error(err); } };

  // The apps: a list with every app (a column on wide screens, a grid on
  // narrow ones; it never scrolls sideways), one panel each, and a pager.
  // First, so that nothing else can keep the list from working.
  part(() => {
    const tabs = all('.tab');
    if (!tabs.length) return;
    const list = tabs[0].parentElement, box = list.closest('.showcase');
    const TOP = 96;                     // under the sticky header (as the list's own "top")
    const LOW = 160;                    // a new app shows at least this much of itself
    const count = document.getElementById('count');
    const two = (n) => String(n).padStart(2, '0');
    const panelOf = (t) => document.getElementById(t.getAttribute('aria-controls'));
    let cur = Math.max(0, tabs.findIndex((t) => t.getAttribute('aria-selected') === 'true'));
    // The script now hides the closed panels itself (until then only the
    // page's "js" class did; without scripts every panel is shown).
    if (box) box.classList.add('on');
    const show = (i) => {
      cur = (i + tabs.length) % tabs.length;
      tabs.forEach((t, j) => {
        const on = j === cur;
        t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
        panelOf(t).classList.toggle('off', !on);
      });
      const panel = panelOf(tabs[cur]);
      // The new panel is there at once: what is inside it does not wait to be
      // scrolled to (it would look empty for a moment).
      panel.classList.add('now');
      all('.rv', panel).forEach((el) => el.classList.add('in'));
      if (count) count.textContent = two(cur + 1) + ' / ' + two(tabs.length);
      // Show the new app from its top, if that is above the screen, or so low
      // that little of the app would show (under the grid of apps on a phone,
      // say). The list stays where it is: on wide screens it is held beside
      // the app. The top is that of all the panels' box: the new panel itself
      // is still rising into place, 10px lower.
      const top = panel.parentElement.getBoundingClientRect().top;
      if (top < TOP || top > window.innerHeight - LOW) window.scrollBy({ top: top - TOP, behavior: still ? 'auto' : 'smooth' });
      return panel;
    };
    const KEYS = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(i));
      t.addEventListener('keydown', (e) => {
        if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;   // Back, Forward and the like
        const step = KEYS[e.key];
        if (!step && e.key !== 'Home' && e.key !== 'End') return;
        e.preventDefault();      // the arrows move between apps, not the page
        show(e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1 : cur + step);
        tabs[cur].focus({ preventScroll: true });
      });
    });
    // From the keyboard (or a screen reader), the pager hands the focus to the
    // new app's name, where the page now is: the pager itself is under the
    // panel, and a screen reader then says which app opened.
    const pager = (step) => (e) => {
      const panel = show(cur + step);
      if (e.detail === 0) (panel.querySelector('h3') || panel).focus({ preventScroll: true });
    };
    const prev = document.getElementById('prev'), next = document.getElementById('next');
    if (prev) prev.onclick = pager(-1);
    if (next) next.onclick = pager(1);
    // On wide screens the list stays in view beside the panel, but only when
    // the window is tall enough to show all of it.
    const fit = () => list.classList.toggle('stick', list.offsetHeight + TOP + 16 <= window.innerHeight);
    fit();
    window.addEventListener('resize', fit, { passive: true });
  });

  // Appear on scroll
  part(() => {
  if (io && !still) {
    const seen = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
    }), { threshold: 0.12 });
    all('.rv').forEach((el) => seen.observe(el));
  } else all('.rv').forEach((el) => el.classList.add('in'));
  });

  // Tiles play only while visible ("live"); "seen" stays once shown.
  part(() => {
  if (io) {
    const live = new IntersectionObserver((es) => es.forEach((e) => {
      e.target.classList.toggle('live', e.isIntersecting);
      if (e.isIntersecting) e.target.classList.add('seen');
    }), { threshold: 0.25 });
    all('.tile').forEach((el) => live.observe(el));
  } else all('.tile').forEach((el) => el.classList.add('live', 'seen'));
  });

  // Light under the pointer
  part(() => all('.glow').forEach((el) => el.addEventListener('pointermove', (e) => {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }, { passive: true })));

  // Count up. The page writes each number in its own language ("2,230" and
  // "14,623" in English; "2230" and "14 623" in Azerbaijani and Russian, which
  // group digits only from five on, see build.py number()). The count groups
  // its digits the same way and ends on the page's own text.
  function countUp(el) {
    const end = Number(el.dataset.count), text = el.dataset.text, t0 = performance.now(), dur = 1500;
    const sep = (text.match(/[^0-9]/) || [''])[0], from = sep === ',' ? 1000 : 10000;
    const put = (n) => (sep && n >= from ? String(n).replace(/\B(?=(\d{3})+(?!\d))/g, sep) : String(n));
    (function step(now) {
      const p = Math.min(1, (now - t0) / dur), k = 1 - Math.pow(1 - p, 4);
      el.firstChild.nodeValue = p < 1 ? put(Math.round(end * k)) : text;
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }
  part(() => {
  if (io && !still) {
    const cnt = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.isIntersecting) { countUp(e.target); cnt.unobserve(e.target); }
    }), { threshold: 0.6 });
    all('[data-count]').forEach((el) => {
      if (!el.firstChild) return;
      el.dataset.text = el.firstChild.nodeValue;     // the page's own text, for the end
      el.firstChild.nodeValue = '0';
      cnt.observe(el);
    });
  }
  });

  // Email links: besides opening the mail app (where there is one), copy
  // the address and say so, so the click always does something visible.
  let toast, toastTimer;
  function say(text) {
    if (!toast) {
      toast = document.createElement('div');
      toast.className = 'toast'; toast.setAttribute('role', 'status');
      document.body.appendChild(toast);
    }
    toast.textContent = text;
    toast.classList.add('on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('on'), 3200);
  }
  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise((ok, fail) => {          // older browsers
      const t = document.createElement('textarea');
      t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select();
      try { document.execCommand('copy') ? ok() : fail(); } catch (e) { fail(e); }
      t.remove();
    });
  }
  // The page carries these two messages in its own language (see build.py).
  part(() => {
    const own = document.body.dataset;
    all('a[href^="mailto:"]').forEach((a) => a.addEventListener('click', () => {
      const address = a.getAttribute('href').slice(7).split('?')[0];
      copy(address).then(
        () => say((own.copied || 'Email address copied: ') + address),
        () => say((own.write || 'Write to us at ') + address));
    }));
  });

  // Language menu: close it with a click elsewhere or with Escape.
  part(() => {
    const menu = document.querySelector('.lang');
    if (menu) {
      document.addEventListener('click', (e) => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
      });
    }
  });

  // The menu with the map of the site (build.py, site_menu()). On a wide
  // screen one app is always open, its pages beside the list: the mouse over
  // another app shows that one (after a moment, and a longer one while the
  // mouse moves to the right, as its way to the pages crosses other names), and a click with the mouse goes to its page. On a
  // phone, and from the keyboard, an app opens and closes under its name.
  part(() => {
    const menu = document.querySelector('.menu');
    if (!menu) return;
    const button = menu.querySelector('summary'), panel = menu.querySelector('.menu-panel');
    const apps = all('.m-app', menu), first = apps.find((a) => a.open) || apps[0];
    const wide = window.matchMedia('(min-width: 900px)');
    const only = (app) => apps.forEach((a) => { if (a.open !== (a === app)) a.open = a === app; });
    const close = (back) => { menu.open = false; if (back) button.focus(); };
    let timer = 0, mouse = false, lastX = 0, right = false;
    panel.addEventListener('pointermove', (e) => { right = e.clientX > lastX + 1; lastX = e.clientX; }, { passive: true, capture: true });
    const settle = () => { if (wide.matches && !apps.some((a) => a.open)) only(first); };
    settle();
    wide.addEventListener('change', settle);
    apps.forEach((app) => {
      const name = app.querySelector('summary');
      name.addEventListener('pointerenter', (e) => {
        if (e.pointerType !== 'mouse' || !wide.matches) return;
        clearTimeout(timer);
        timer = setTimeout(() => only(app), right || e.clientX > lastX + 1 ? 280 : 90);
      });
      name.addEventListener('pointerleave', () => clearTimeout(timer));
      name.addEventListener('pointerdown', (e) => { mouse = e.pointerType === 'mouse'; });
      name.addEventListener('click', (e) => {
        const go = mouse && e.detail > 0;
        mouse = false;
        if (!wide.matches) return;
        e.preventDefault();               // on a wide screen one app stays open
        only(app);
        if (go) app.querySelector('.m-big a').click();
      });
      app.addEventListener('toggle', () => {
        if (!app.open) return;
        only(app);                         // browsers without <details name>
        // On a phone the app above closes, and the tapped one moves up with it.
        if (menu.open && !wide.matches && name.getBoundingClientRect().top < panel.getBoundingClientRect().top) name.scrollIntoView({ block: 'nearest' });
      });
    });
    document.addEventListener('click', (e) => {
      if (!menu.open) return;
      if (!menu.contains(e.target) || e.target === panel || e.target.closest('.menu a')) close();
    });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.open) close(true); });
    menu.addEventListener('focusout', (e) => { if (menu.open && e.relatedTarget && !menu.contains(e.relatedTarget)) close(); });
  });

  // The app's screens: on a phone they scroll sideways, and then the keyboard
  // must be able to reach them (the arrows scroll what has the focus).
  part(() => all('.fan').forEach((fan) => {
    const reach = () => { if (fan.scrollWidth > fan.clientWidth + 1 && getComputedStyle(fan).overflowX === 'auto') fan.tabIndex = 0; else fan.removeAttribute('tabindex'); };
    reach();
    window.addEventListener('resize', reach, { passive: true });
  }));

  window.VL_READY = fine;   // the page keeps what the scripts set up (see the top)
  if (still) return;
  const playing = (el) => { const t = el.closest('.tile'); return !t || t.classList.contains('live'); };
  // Lists the page hands over in its own language, as data- attributes.
  const given = (el, name, fallback) => {
    try { return JSON.parse(el.dataset[name]) || fallback; } catch (e) { return fallback; }
  };

  // Converter: real conversions, numbers roll into place
  all('[data-conv]').forEach((box) => {
    const pairs = given(box, 'pairs', [
      ['1', 'bbl', '158.987', 'L'], ['1,000', 'psi', '68.948', 'bar'],
      ['10,000', 'ft', '3,048', 'm'], ['1', 'm³', '6.2898', 'bbl'],
    ]);
    const a = box.querySelector('[data-a]'), ua = box.querySelector('[data-ua]');
    const b = box.querySelector('[data-b]'), ub = box.querySelector('[data-ub]');
    let i = 0;
    const roll = (el, text) => {
      const t0 = performance.now();
      (function step(now) {
        const p = Math.min(1, (now - t0) / 520);
        el.textContent = p < 1 ? text.replace(/[0-9]/g, () => Math.floor(Math.random() * 10)) : text;
        if (p < 1) requestAnimationFrame(step);
      })(t0);
    };
    setInterval(() => {
      if (!playing(box)) return;
      i = (i + 1) % pairs.length;
      roll(a, pairs[i][0]); ua.textContent = pairs[i][1];
      roll(b, pairs[i][2]); ub.textContent = pairs[i][3];
    }, 2600);
  });

  // Flashcard: flip, then the next term
  all('.flash').forEach((card) => {
    const terms = given(card, 'cards', [
      ['Blowout preventer', 'Valves at the wellhead that seal the well if pressure control is lost.'],
      ['Kick', 'An unwanted flow of formation fluid into the wellbore.'],
      ['Porosity', 'The share of a rock’s volume made of pores that can hold fluids.'],
    ]);
    const front = card.querySelector('.front b'), back = card.querySelector('.back span');
    let i = 0, flipped = false;
    setInterval(() => {
      if (!playing(card)) return;
      flipped = !flipped;
      card.classList.toggle('flip', flipped);
      if (!flipped) {
        setTimeout(() => {
          i = (i + 1) % terms.length;
          front.textContent = terms[i][0]; back.textContent = terms[i][1];
        }, 450);
      }
    }, 2700);
  });

  // Seven languages
  all('.langs7').forEach((box) => {
    const word = box.querySelector('.langword'), chips = all('.chip', box);
    const words = (word.dataset.words || '').split('|');
    let i = 0;
    setInterval(() => {
      if (!playing(box)) return;
      word.classList.add('out');
      setTimeout(() => {
        i = (i + 1) % words.length;
        word.textContent = words[i];
        chips.forEach((c, j) => c.classList.toggle('on', j === i));
        word.classList.remove('out');
      }, 360);
    }, 1900);
  });
})();
