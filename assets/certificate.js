// The certificate page (/certificate/?id=<number>): reads one certificate
// of completion from the app's public database and shows it. The number
// starts with the app's letters; each app keeps its records in its own
// Firebase project. Anyone who has a number can read that one record; the
// rules refuse listing (the app's firestore.rules).
// The record is put online by its holder: this page shows what it holds,
// it does not check the exam (see the texts cert_valid and cert_about_1).
(function () {
  'use strict';
  var APPS = {
    pg: { project: 'petrogram-9bc6a', app: 'petrogram', name: 'PetroGram',
          course: 'Oil and Gas Fundamentals', page: '/petrogram/' }
  };
  var main = document.querySelector('main.cert');
  if (!main) return;

  // One block is shown at a time: loading, none (no such certificate), off
  // (the check cannot be made here or now) or ok.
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

  fetch('https://firestore.googleapis.com/v1/projects/' + app.project +
        '/databases/(default)/documents/certificates/' + id)
    .then(function (r) {
      if (r.status === 404) return null;
      if (!r.ok) { var err = new Error('status ' + r.status); err.status = r.status; throw err; }
      return r.json();
    })
    .then(function (doc) {
      var f = doc && doc.fields;
      var name = f && f.name && f.name.stringValue;
      var percent = f && f.percent && f.percent.integerValue;
      var issued = Date.parse(f && f.issued && f.issued.timestampValue);
      if (!name || !percent || isNaN(issued) || (f.app && f.app.stringValue) !== app.app) {
        return show('none', main.dataset.none);
      }
      // Always as text, never as HTML: the name was typed by a person.
      put('c-name', name);
      put('c-course', app.name + ': ' + app.course);
      put('c-result', percent + '%');
      put('c-date', day(issued));
      put('c-id', id);
      // Written again after it was first put online (a new name or result):
      // the database's own time of the last change. Older records and ones
      // never changed show no such row (it is hidden on the page).
      var changed = Date.parse(doc.updateTime), row = main.querySelector('.cert-updated');
      if (row && changed - Date.parse(doc.createTime) > 60 * 1000) {
        put('c-updated', day(changed));
        row.hidden = false;
      }
      var link = main.querySelector('.c-app');
      link.textContent = app.name;
      link.setAttribute('href', link.getAttribute('href').replace(/\/petrogram\/$/, app.page));
      show('ok');
    })
    .catch(function (err) {
      // 401 or 403: the database refuses the lookup, which will not pass by
      // itself. Anything else may: a network or server error.
      var shut = err && (err.status === 401 || err.status === 403);
      show('off', shut ? main.dataset.closed : main.dataset.error);
    });
})();
