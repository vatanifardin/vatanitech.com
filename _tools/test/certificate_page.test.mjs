// Checks of assets/certificate.js, the script of the certificate page
// (/certificate/?id=<number>). Run from the site folder:
//   node --test _tools/test/certificate_page.test.mjs
// No packages and no network: the script runs in a small stand-in for the
// page (the same blocks, rows and links that certificate() in
// _tools/build.py writes), with a stand-in fetch() that answers like
// PetroGram's server function certificateLookup (200, 400, 404, 429).
// test_certificate_page_markup.py checks that the real page has every part
// the script reads.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const SCRIPT = fs.readFileSync(new URL('../../assets/certificate.js', import.meta.url), 'utf8');
const ID = 'pg-0123456789abcdef0123';
const LOOKUP = 'https://europe-west1-petrogram-9bc6a.cloudfunctions.net/certificateLookup';
const URL_OF = (id) => LOOKUP + '?id=' + id;

// The texts the page hands to the script (data- attributes of main.cert).
const TEXTS = {
  noid: 'NOID text', none: 'NONE text', error: 'ERROR text: try again in a moment',
  framed: 'FRAMED text',
};
// The month names and the order of a date, as _tools/site_texts.py has them
// (English, Azerbaijani, Russian).
const SITE_TEXTS = fs.readFileSync(new URL('../site_texts.py', import.meta.url), 'utf8');
function row(key) {
  const m = new RegExp(`^'${key}': \\('([^']*)', '([^']*)', '([^']*)'\\),`, 'm').exec(SITE_TEXTS);
  assert.ok(m, key + ' not found in site_texts.py');
  return { en: m[1], az: m[2], ru: m[3] };
}
const MONTHS = row('cert_months'), DATEFORM = row('cert_dateform');

// ------------------------------------------------------- a small fake DOM
class El {
  constructor(tag, attrs = {}, children = []) {
    this.tagName = tag.toUpperCase();
    this.attrs = { ...attrs };
    this.children = [];
    this.parentNode = null;
    this.text = '';
    for (const c of children) this.append(typeof c === 'string' ? new Text(c) : c);
  }
  append(c) { c.parentNode = this; this.children.push(c); return c; }
  getAttribute(n) { return Object.hasOwn(this.attrs, n) ? this.attrs[n] : null; }
  setAttribute(n, v) { this.attrs[n] = String(v); }
  hasAttribute(n) { return Object.hasOwn(this.attrs, n); }
  get hidden() { return this.hasAttribute('hidden'); }
  set hidden(v) { if (v) this.attrs.hidden = ''; else delete this.attrs.hidden; }
  get lang() { return this.getAttribute('lang') || ''; }
  get textContent() { return this.text + this.children.map((c) => c.textContent).join(''); }
  set textContent(v) { this.children = []; this.text = String(v); }
  // Names are typed by people: the script must never write HTML.
  set innerHTML(v) { throw new Error('innerHTML used'); }
  set outerHTML(v) { throw new Error('outerHTML used'); }
  insertAdjacentHTML() { throw new Error('insertAdjacentHTML used'); }
  get dataset() {
    const out = {};
    for (const [k, v] of Object.entries(this.attrs)) {
      if (k.startsWith('data-')) out[k.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase())] = v;
    }
    return out;
  }
  get classes() { return (this.getAttribute('class') || '').split(/\s+/).filter(Boolean); }
  *walk() { for (const c of this.children) if (c instanceof El) { yield c; yield* c.walk(); } }
  querySelectorAll(sel) {
    const groups = sel.split(',').map((g) => g.trim().split(/\s+/).map(compound));
    return [...this.walk()].filter((el) => groups.some((chain) => matches(el, chain, this)));
  }
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
}
class Text {
  constructor(s) { this.textContent = s; }
}
// One part of a selector: tag, .class and [attr="value"], as the script uses them.
function compound(s) {
  const tag = (/^[a-z]+/i.exec(s) || [''])[0].toUpperCase();
  const classes = [...s.matchAll(/\.([\w-]+)/g)].map((x) => x[1]);
  const attrs = [...s.matchAll(/\[([\w-]+)(?:="([^"]*)")?\]/g)].map((x) => [x[1], x[2]]);
  return (el) => (!tag || el.tagName === tag) && classes.every((c) => el.classes.includes(c))
    && attrs.every(([n, v]) => (v === undefined ? el.hasAttribute(n) : el.getAttribute(n) === v));
}
function matches(el, chain, root) {
  if (!chain[chain.length - 1](el)) return false;
  let i = chain.length - 2;
  for (let p = el.parentNode; i >= 0 && p && p !== root.parentNode; p = p.parentNode) if (chain[i](p)) i--;
  return i < 0;
}
const h = (tag, attrs, ...children) => new El(tag, attrs, children);

// The page as certificate() and page() in _tools/build.py write it.
function makePage(lang, dates = true) {
  const pre = lang === 'en' ? '' : '/' + lang;
  const links = () => ['en', 'az', 'ru'].map((l) => h('a', { href: (l === 'en' ? '' : '/' + l) + '/certificate/', lang: l }, l));
  const row = (cls) => h('div', { class: 'cert-row' }, h('dt', {}, 'label'), h('dd', { class: cls }));
  const main = h('main', { class: 'doc cert', 'data-noid': TEXTS.noid, 'data-none': TEXTS.none,
    'data-error': TEXTS.error, 'data-framed': TEXTS.framed,
    ...(dates ? { 'data-months': MONTHS[lang], 'data-dateform': DATEFORM[lang] } : {}) },
  h('div', { class: 'cert-state', 'data-state': 'loading' }, h('p', { class: 'cert-wait' }, 'Looking up')),
  h('div', { class: 'cert-state', 'data-state': 'none', hidden: '' }, h('h1', {}, 'No certificate'), h('p', { class: 'cert-why' })),
  h('div', { class: 'cert-state', 'data-state': 'off', hidden: '' }, h('h1', {}, 'Not available'), h('p', { class: 'cert-why' })),
  h('div', { class: 'cert-state', 'data-state': 'ok', hidden: '' },
    h('p', { class: 'cert-valid' }, 'published by its holder'),
    h('dl', { class: 'cert-card' },
      h('div', { class: 'cert-row cert-who' }, h('dt', {}, 'Awarded to'), h('dd', { class: 'c-name' })),
      row('c-course'), row('c-result'), row('c-date'), row('c-id'),
      h('div', { class: 'cert-row' }, h('dt', {}, 'Issued by'), h('dd', {}, 'Vatani Tech · ', h('a', { class: 'c-app', href: pre + '/petrogram/' }))))));
  const body = h('body', {},
    h('header', {}, h('details', { class: 'lang' }, h('div', { class: 'lang-menu' }, ...links()))),
    main,
    h('footer', {}, h('nav', { class: 'foot-langs' }, ...links())));
  const html = h('html', { lang }, body);
  return { html, main, body };
}

// A certificate as certificateLookup answers it: the public fields only,
// the date of issue in ISO form.
// [change] replaces fields (a field set to undefined is left out of the
// answer, as JSON would).
function record(change = {}) {
  const out = { app: 'petrogram', cert: 'fundamentals', name: 'Aysel Mammadova', percent: 92,
    issued: '2026-11-28T09:15:42.123Z', ...change };
  for (const k of Object.keys(out)) if (out[k] === undefined) delete out[k];
  return out;
}
const answer = (status, body) => () => Promise.resolve({ status, ok: status >= 200 && status < 300, json: () => Promise.resolve(body) });
// A 200 whose body is not JSON (a proxy's page, say).
const notJson = () => Promise.resolve({ status: 200, ok: true, json: () => Promise.reject(new SyntaxError('Unexpected token <')) });

// Runs the script on a fresh page; resolves once it has settled.
async function run({ search = '?id=' + ID, lang = 'en', fetch = answer(200, record()), framed = false,
  dates = true, noLocaleData = false } = {}) {
  const { html, main, body } = makePage(lang, dates);
  const document = {
    documentElement: html,
    querySelector: (s) => body.querySelector(s),
    querySelectorAll: (s) => body.querySelectorAll(s),
  };
  const asked = [], opts = [];
  const win = {};
  win.self = win;
  if (framed === 'throws') Object.defineProperty(win, 'top', { get() { throw new Error('blocked'); } });
  else win.top = framed ? {} : win;
  const context = vm.createContext({
    document, window: win, location: { search }, URLSearchParams,
    fetch: (url, opt) => { asked.push(url); opts.push(opt); return fetch(url, opt); },
  });
  // A browser without month names for the language (Chrome has none for
  // Azerbaijani): its own date text is of no use.
  if (noLocaleData) vm.runInContext("Date.prototype.toLocaleDateString = function () { return '2026 M11 30'; };", context);
  vm.runInContext(SCRIPT, context);
  for (let i = 0; i < 20; i++) await new Promise((r) => setImmediate(r));
  const state = (s) => main.querySelector(`.cert-state[data-state="${s}"]`);
  const shown = main.querySelectorAll('.cert-state').filter((el) => !el.hidden).map((el) => el.getAttribute('data-state'));
  return {
    main, asked, opts, shown,
    why: shown.length === 1 ? (state(shown[0]).querySelector('.cert-why') || { textContent: '' }).textContent : '',
    text: (cls) => main.querySelector('.' + cls).textContent,
    links: body.querySelectorAll('.lang-menu a, .foot-langs a').map((a) => a.getAttribute('href')),
  };
}

// ------------------------------------------------------------- the checks
test('the script asks only PetroGram\'s server function, never the database itself', () => {
  assert.doesNotMatch(SCRIPT, /firestore\.googleapis\.com/);
  assert.match(SCRIPT, /https:\/\/europe-west1-petrogram-9bc6a\.cloudfunctions\.net\/certificateLookup/);
});

test('a well-formed number is looked up with one GET to certificateLookup, without cookies', async () => {
  const r = await run();
  assert.deepEqual(r.asked, [URL_OF(ID)]);
  assert.equal(r.opts.length, 1);
  const opt = r.opts[0] || {};
  assert.ok(opt.method === undefined || opt.method === 'GET', opt.method);
  assert.equal(opt.credentials, 'omit');
  assert.equal(opt.body, undefined);
  assert.equal(opt.headers, undefined);   // a plain GET: no CORS preflight
});

test('404 shows "no certificate"', async () => {
  const r = await run({ fetch: answer(404, { error: 'not found' }) });
  assert.deepEqual(r.shown, ['none']);
  assert.equal(r.why, TEXTS.none);
  assert.deepEqual(r.asked, [URL_OF(ID)]);
});

test('400 (the server finds the number malformed) shows "no certificate"', async () => {
  const r = await run({ fetch: answer(400, { error: 'invalid id' }) });
  assert.deepEqual(r.shown, ['none']);
  assert.equal(r.why, TEXTS.none);
});

test('429 (too many lookups), a server error or a failed connection says "try again later", not "no certificate"', async () => {
  for (const fetch of [answer(429, { error: 'too many requests' }), answer(500, {}), answer(503, {}),
    answer(401, {}), answer(403, {}), notJson, () => Promise.reject(new TypeError('Failed to fetch'))]) {
    const r = await run({ fetch });
    assert.deepEqual(r.shown, ['off']);
    assert.equal(r.why, TEXTS.error);
  }
});

test('a malformed number, an unknown app or no number never asks the server', async () => {
  for (const search of ['?id=pg-0123', '?id=xx-0123456789abcdef0123', '?id=%3Cb%3Ex%3C%2Fb%3E',
    '?id=pg-0123456789abcdef012g', '?id=pg-0123456789abcdef01234', '?id=pg_0123456789abcdef0123',
    '?id=pg-0123456789abcdef0123%26x%3D1', '?id=pg-01234%2056789abcdef0123']) {
    const r = await run({ search });
    assert.deepEqual(r.shown, ['none']);
    assert.equal(r.why, TEXTS.none);
    assert.deepEqual(r.asked, []);
  }
  const r = await run({ search: '' });
  assert.deepEqual(r.shown, ['none']);
  assert.equal(r.why, TEXTS.noid);
  assert.deepEqual(r.asked, []);
});

test('an answer without the needed fields, or of another app, shows "no certificate"', async () => {
  for (const fields of [{ name: undefined }, { name: '' }, { name: 42 }, { percent: undefined }, { percent: '92' },
    { percent: NaN }, { percent: 101 }, { percent: -1 }, { issued: undefined }, { issued: 'not a date' },
    { issued: 1764321342123 }, { issued: 'November 28, 2026' }, { app: 'oregram' }, { app: undefined }]) {
    const r = await run({ fetch: answer(200, record(fields)) });
    assert.deepEqual(r.shown, ['none'], JSON.stringify(fields));
    assert.equal(r.why, TEXTS.none);
  }
  for (const body of [null, [], 'text']) {
    const r = await run({ fetch: answer(200, body) });
    assert.deepEqual(r.shown, ['none'], JSON.stringify(body));
  }
});

test('a certificate shows its name, result, number and app, as text', async () => {
  const name = '<img src=x onerror="alert(1)"> Aysel';
  const r = await run({ fetch: answer(200, record({ name, extra: 'ignored' })) });
  assert.deepEqual(r.shown, ['ok']);
  assert.equal(r.text('c-name'), name);
  assert.equal(r.main.querySelector('.c-name').children.length, 0);
  assert.equal(r.text('c-result'), '92%');
  assert.equal(r.text('c-id'), ID);
  assert.equal(r.text('c-course'), 'PetroGram: Oil and Gas Fundamentals');
  assert.equal(r.text('c-app'), 'PetroGram');
  assert.equal(r.main.querySelector('.c-app').getAttribute('href'), '/petrogram/');
});

test('a result that is not a whole number is shown as the server sends it', async () => {
  const r = await run({ fetch: answer(200, record({ percent: 92.5 })) });
  assert.deepEqual(r.shown, ['ok']);
  assert.equal(r.text('c-result'), '92.5%');
});

test('the issue date is the UTC day, said so, in every language', async () => {
  // 30 November 22:30 UTC is already 1 December in Baku.
  const issued = '2026-11-30T22:30:00Z';
  const want = { en: /^November 30, 2026 \(UTC\)$/, az: /^30 noyabr 2026 \(UTC\)$/, ru: /^30 ноября 2026( г\.)? \(UTC\)$/ };
  for (const lang of ['en', 'az', 'ru']) {
    const r = await run({ lang, fetch: answer(200, record({ issued })) });
    assert.deepEqual(r.shown, ['ok']);
    assert.match(r.text('c-date'), want[lang]);
  }
});

test('the date does not depend on the month names of the browser', async () => {
  const issued = '2026-11-30T22:30:00Z';
  const want = { en: 'November 30, 2026 (UTC)', az: '30 noyabr 2026 (UTC)', ru: '30 ноября 2026 г. (UTC)' };
  for (const lang of ['en', 'az', 'ru']) {
    const r = await run({ lang, noLocaleData: true, fetch: answer(200, record({ issued })) });
    assert.equal(r.text('c-date'), want[lang]);
  }
  // Each month by its own name.
  for (let month = 1; month <= 12; month++) {
    const r = await run({ lang: 'az', fetch: answer(200, record({ issued: `2027-${String(month).padStart(2, '0')}-01T00:00:00Z` })) });
    assert.equal(r.text('c-date'), `1 ${MONTHS.az.split(' ')[month - 1]} 2027 (UTC)`);
  }
});

test('a page without its month names still shows the date', async () => {
  const r = await run({ dates: false, fetch: answer(200, record({ issued: '2026-11-30T22:30:00Z' })) });
  assert.equal(r.text('c-date'), 'November 30, 2026 (UTC)');
});

test('the language links keep the certificate number, and nothing else of the address', async () => {
  const r = await run({ search: '?id=%20PG-0123456789ABCDEF0123%20&utm_source=x', fetch: answer(404, {}) });
  assert.equal(r.links.length, 6);
  for (const href of r.links) assert.match(href, /^(\/az|\/ru)?\/certificate\/\?id=pg-0123456789abcdef0123$/);
  assert.deepEqual(r.links.slice(0, 3), ['/certificate/?id=' + ID, '/az/certificate/?id=' + ID, '/ru/certificate/?id=' + ID]);
});

test('a number that is not well formed is carried over encoded', async () => {
  const r = await run({ search: '?id=a%22b%26c', fetch: answer(404, {}) });
  for (const href of r.links) assert.match(href, /\/certificate\/\?id=a%22b%26c$/);
});

test('without a number the language links stay as they are', async () => {
  const r = await run({ search: '' });
  assert.deepEqual(r.links.slice(0, 3), ['/certificate/', '/az/certificate/', '/ru/certificate/']);
});

test('inside another site\'s frame the certificate is never looked up or shown', async () => {
  for (const framed of [true, 'throws']) {
    const r = await run({ framed });
    assert.deepEqual(r.asked, []);
    assert.deepEqual(r.shown, ['off']);
    assert.equal(r.why, TEXTS.framed);
    assert.equal(r.text('c-name'), '');
  }
});

// ------------------------------------------- the paid specialist certificates
// PetroGram issues five kinds (functions/src/certificate/kinds.ts in the app
// repository); the record's `cert` says which, and the page names its course.
const COURSES = {
  fundamentals: 'Oil and Gas Fundamentals',
  drilling: 'Drilling',
  production: 'Production',
  well_control: 'Well Control Practice',
  wireline: 'Well Logging and Wireline',
};

test('each kind of certificate shows its own course', async () => {
  for (const [cert, course] of Object.entries(COURSES)) {
    const r = await run({ fetch: answer(200, record({ cert })) });
    assert.deepEqual(r.shown, ['ok'], cert);
    assert.equal(r.text('c-course'), 'PetroGram: ' + course);
  }
});

test('an unknown or missing kind shows "no certificate", never a blank course', async () => {
  for (const cert of ['nope', '', undefined, 42, 'constructor', '__proto__', 'toString']) {
    const r = await run({ fetch: answer(200, record({ cert })) });
    assert.deepEqual(r.shown, ['none'], String(cert));
  }
});
