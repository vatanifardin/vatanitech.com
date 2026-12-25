// The hydrostatic pressure calculator (/petrogram/hydrostatic-pressure/).
// Everything is worked out here, in the visitor's browser: nothing is sent
// and nothing is stored. The page's texts come from its data- attributes
// (hydro() in _tools/build.py). The first half is plain arithmetic, tested by
// _tools/test/hydrostatic_calculator.test.mjs; the second half is the page.
(function () {
  'use strict';
  // The factors, from NIST SP 811, Appendix B.8, except the two that are exact
  // by definition of the prefix (g/cm3, m).
  var G = 9.80665;                       // standard acceleration of free fall, m/s2
  var PSI = 6894.757, BAR = 100000;      // pascals in one psi, one bar
  var FOOT = 0.3048;                     // metres in one foot
  // For each unit: how many kg/m3 (or metres) it is, and the most this page
  // takes. The limits are ours, to catch a slip of the finger: they lie
  // above any usual drilling fluid and deeper than any well.
  var DENSITY = { kgm3: { is: 1, max: 3000 }, gcm3: { is: 1000, max: 3 }, ppg: { is: 119.8264, max: 25 } };
  var DEPTH = { m: { is: 1, max: 15000 }, ft: { is: FOOT, max: 49200 } };

  // What was typed: { value } or { error }. Only digits and one dot; no
  // thousands separators, no comma, no "1e5".
  function read(text, unit, zero) {
    var s = String(text).trim();
    if (!s) return { error: 'empty' };
    if (s.indexOf(',') >= 0) return { error: 'comma' };
    if (/^[-\u2212\u2013]\s*(\d|\.\d)/.test(s)) return { error: 'negative' };
    if (!/^(\d+\.?\d*|\.\d+)$/.test(s)) return { error: 'bad' };
    var n = Number(s);
    if (n > unit.max) return { error: 'big' };
    if (n === 0 && !zero) return { error: 'zero' };
    return { value: n };
  }

  // Pressure = density x g x true vertical depth, in pascals; and the same
  // with the oilfield's rounded constant, psi = 0.052 x lb/gal x ft.
  function pressure(density, densityUnit, depth, depthUnit) {
    var rho = density * DENSITY[densityUnit].is, h = depth * DEPTH[depthUnit].is;
    var pa = rho * G * h;
    return {
      psi: pa / PSI, bar: pa / BAR, mpa: pa / 1e6,
      psift: rho * G * FOOT / PSI, kpam: rho * G / 1000,
      field: 0.052 * (rho / DENSITY.ppg.is) * (h / FOOT)
    };
  }

  // A number as the page writes it: a dot, no thousands separators, and only
  // as many digits as mean something.
  function write(n) {
    if (n === 0) return '0';
    if (n >= 1000) return n.toFixed(1);
    if (n >= 10) return n.toFixed(2);
    if (n >= 1) return n.toFixed(3);
    return n >= 0.0001 ? n.toFixed(Math.min(8, 3 - Math.floor(Math.log(n) / Math.LN10))) : '< 0.0001';
  }

  var calc = { DENSITY: DENSITY, DEPTH: DEPTH, read: read, pressure: pressure, write: write };
  if (typeof document === 'undefined') { globalThis.HYDROSTATIC = calc; return; }   // the test

  var box = document.querySelector('.calc');
  if (!box) return;
  box.hidden = false;
  var say = JSON.parse(box.getAttribute('data-say'));
  var fields = ['density', 'depth'].map(function (name) {
    var input = box.querySelector('#hp-' + name);
    return { name: name, input: input, unit: box.querySelector('#hp-' + name + '-unit'),
             note: box.querySelector('#hp-' + name + '-note'), units: name === 'density' ? DENSITY : DEPTH, last: input.value, turned: null };
  });
  var out = box.querySelector('.calc-out'), hint = box.querySelector('.calc-hint');

  function note(f, why, wrong) {
    var unit = f.unit.options[f.unit.selectedIndex];
    var text = why ? say[why === 'empty' ? 'comma' : why].replace('{max}', f.units[f.unit.value].max).replace('{unit}', unit.text) : '';
    if (f.note.textContent !== text) f.note.textContent = text;
    f.input.setAttribute('aria-invalid', wrong ? 'true' : 'false');
  }

  // After a comma was turned away: is the number still in doubt? Whoever types
  // "12,5" goes on with the 5 and would be left with 125, ten times too much.
  // So the message stays, and there is no result, until the number gets its
  // dot, is made shorter or is typed again.
  function doubt(before, now) {
    var dots = function (s) { return s.split('.').length; };
    return now.length > before.length && dots(now) <= dots(before);
  }

  function update() {
    var got = fields.map(function (f) {
      var r = read(f.input.value, f.units[f.unit.value], f.name === 'depth');
      if (f.turned !== null && f.input.value !== f.turned) {
        if (doubt(f.turned, f.input.value)) r = { error: 'comma' };
        else f.turned = null;
      }
      note(f, r.error === 'empty' && f.turned === null ? '' : r.error || (f.turned !== null ? 'comma' : ''), !!r.error && r.error !== 'empty');
      return r;
    });
    var ok = !got[0].error && !got[1].error;
    hint.hidden = ok; out.hidden = !ok;
    if (!ok) return;
    var p = pressure(got[0].value, fields[0].unit.value, got[1].value, fields[1].unit.value);
    Object.keys(p).forEach(function (k) { out.querySelector('[data-r="' + k + '"]').textContent = write(p[k]); });
  }

  fields.forEach(function (f) {
    f.input.addEventListener('input', function (e) {
      var typed = f.input.value;
      if (typed.indexOf(',') >= 0) {     // typed, pasted or dropped: the field stays as it was
        var at = Math.max(0, (f.input.selectionStart || 0) - Math.max(0, typed.length - f.last.length));
        f.input.value = f.last;
        try { f.input.setSelectionRange(at, at); } catch (e) { /* the place of the cursor is a nicety */ }
        if (f.turned === null) f.turned = f.last;     // a second comma does not settle the first
      } else if (typed.length < f.last.length || e.inputType === 'insertFromPaste') f.turned = null;   // a fresh start
      f.last = f.input.value;
      update();
    });
    f.unit.addEventListener('change', update);
  });
  // A page the browser brings back may come with the numbers typed before.
  fields.forEach(function (f) { if (f.input.value.indexOf(',') >= 0) f.input.value = ''; f.last = f.input.value; });
  update();
})();
