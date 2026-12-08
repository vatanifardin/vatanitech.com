// The certificate page (/certificate/?id=<number>): looks one certificate
// of completion up through the app's own server and shows it. The number
// starts with the app's letters; each app has its own server function
// (PetroGram's: certificateLookup, a Firebase Cloud Function in
// europe-west1, since December 2026; before, the page read the app's
// database directly). It answers the public fields of that one
// certificate and nothing else: 200 {app, cert, name, percent, issued},
// 404 for no such number, 400 for a malformed one, 429 when one address
// asks too often.
// The exam is marked by PetroGram's server, which issues the number and its
// date: this page shows what the server holds for that number (see the
// texts cert_valid and cert_about_1).
(function () {
  'use strict';
  var APPS = {
    pg: { lookup: 'https://europe-west1-petrogram-9bc6a.cloudfunctions.net/certificateLookup',
          app: 'petrogram', name: 'PetroGram', page: '/petrogram/',
          // The course of each kind of certificate (the record's cert): the free
          // one and the four paid specialist ones. Any other kind: "no certificate".
          courses: { fundamentals: 'Oil and Gas Fundamentals', drilling: 'Drilling', production: 'Production',
                     well_control: 'Well Control Practice', wireline: 'Well Logging and Wireline' } }
  };
  var main = document.querySelector('main.cert');
  if (!main) return;

  // One block is shown at a time: loading, none (no such certificate), off
  // (the check cannot be made here or now: try again later) or ok.
  function show(state, why) {
    main.querySelectorAll('.cert-state').forEach(function (el) {
      el.hidden = el.getAttribute('data-state') !== state;
      var p = !el.hidden && why && el.querySelector('.cert-why');
      if (p) p.textContent = why;
    });
  }
  function put(cls, text) { main.querySelector('.' + cls).textContent = text; }

  var id = (new URLSearchParams(location.search).get('id') || '').trim().toLowerCase();
  // The language links lead to this certificate in the other languages
  // (only the number is carried over, nothing else from the address).
  if (id) {
    document.querySelectorAll('.lang-menu a, .foot-langs a').forEach(function (a) {
      a.setAttribute('href', a.getAttribute('href').replace(/[?#].*$/, '') + '?id=' + encodeURIComponent(id));
    });
  }
  // Inside another site's frame the certificate is not shown at all: that
  // site could make it look like its own.
  var framed;
  try { framed = window.top !== window.self; } catch (err) { framed = true; }
  if (framed) return show('off', main.dataset.framed);

  // Only a well-formed number of a known app is ever sent.
  var m = /^([a-z]{2})-[0-9a-f]{20}$/.exec(id);
  if (!id) return show('none', main.dataset.noid);
  var app = m && APPS[m[1]];
  if (!app) return show('none', main.dataset.none);

  // Dates in UTC, the same for every visitor, and said so. They are written
  // with the page's own month names (data-months, data-dateform): Chrome has
  // none for Azerbaijani and would write "2026 M11 30".
  var months = (main.dataset.months || '').split(' '), form = main.dataset.dateform;
  function day(ms) {
    var d = new Date(ms);
    var text = months.length === 12 && form
      ? form.replace('{d}', d.getUTCDate()).replace('{m}', months[d.getUTCMonth()]).replace('{y}', d.getUTCFullYear())
      : d.toLocaleDateString(document.documentElement.lang || 'en', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
    return text + ' (UTC)';
  }

  // A plain GET without cookies (no preflight, nothing of this site sent).
  fetch(app.lookup + '?id=' + id, { credentials: 'omit' })
    .then(function (r) {
      // 404: no such certificate; 400: the server finds the number malformed.
      if (r.status === 404 || r.status === 400) return null;
      // 429 (too many lookups) and anything else: try again later (catch).
      if (!r.ok) throw new Error('status ' + r.status);
      return r.json();
    })
    .then(function (c) {
      var ok = c && typeof c === 'object' && c.app === app.app &&
        typeof c.cert === 'string' && Object.prototype.hasOwnProperty.call(app.courses, c.cert) &&
        typeof c.name === 'string' && c.name &&
        typeof c.percent === 'number' && c.percent >= 0 && c.percent <= 100 &&
        typeof c.issued === 'string' && /^\d{4}-\d{2}-\d{2}T/.test(c.issued);
      var issued = ok ? Date.parse(c.issued) : NaN;
      if (isNaN(issued)) return show('none', main.dataset.none);
      var name = c.name, percent = c.percent;
      // Always as text, never as HTML: the name was typed by a person.
      put('c-name', name);
      put('c-course', app.name + ': ' + app.courses[c.cert]);
      put('c-result', percent + '%');
      put('c-date', day(issued));
      put('c-id', id);
      var link = main.querySelector('.c-app');
      link.textContent = app.name;
      link.setAttribute('href', link.getAttribute('href').replace(/\/petrogram\/$/, app.page));
      show('ok');
    })
    .catch(function () {
      // Too many lookups (429), a server or network error, or an answer
      // that is not JSON: this may pass, so the page says to try again later.
      show('off', main.dataset.error);
    });
})();
