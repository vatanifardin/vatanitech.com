// The sums of the hydrostatic pressure calculator (assets/hydrostatic.js) and
// what it accepts, without a browser.
// Run: node --test _tools/test/hydrostatic_calculator.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const site = new URL('../../', import.meta.url);
const read = (rel) => readFileSync(new URL(rel, site), 'utf8');
const sandbox = {};
vm.runInNewContext(read('assets/hydrostatic.js'), sandbox);
const calc = sandbox.HYDROSTATIC;

// Worked apart from the script, with decimal arithmetic and NIST's factors:
// density, unit, depth, unit, then psi, bar, MPa, and psi with 0.052.
const EXAMPLES = [
  [1200, 'kgm3', 3000, 'm', 5120.403808, 353.0394, 35.30394, 5125.525163],
  [1000, 'kgm3', 10, 'm', 14.223344, 0.980665, 0.0980665, 14.23757],
  [1000, 'kgm3', 1000, 'm', 1422.334391, 98.0665, 9.80665, 1423.75699],
  [1.03, 'gcm3', 100, 'm', 146.500442, 10.10085, 1.010085, 146.64697],
  [1.85, 'gcm3', 4500, 'm', 11840.933807, 816.403612, 81.6403612, 11852.776939],
  [10, 'ppg', 10000, 'ft', 5194.804231, 358.169128, 35.8169128, 5200],
  [13.5, 'ppg', 12000, 'ft', 8415.582855, 580.233988, 58.0233988, 8424],
  [8.33, 'ppg', 1, 'ft', 0.432727, 0.029835, 0.0029835, 0.43316],
  [8.6, 'ppg', 2500.5, 'm', 3665.046871, 252.696076, 25.2696076, 3668.712598],
  [16.2, 'ppg', 15250, 'ft', 12833.763854, 884.856832, 88.4856832, 12846.6],
  [1500, 'kgm3', 8202.1, 'ft', 5333.754138, 367.749387, 36.7749387, 5339.088882],
  [0.85, 'gcm3', 250, 'm', 302.246058, 20.839131, 2.0839131, 302.54836],
  [3000, 'kgm3', 15000, 'm', 64005.047604, 4412.9925, 441.29925, 64069.064533],
];
const near = (a, b) => assert.ok(Math.abs(a - b) <= 2e-6 * Math.max(1, Math.abs(b)), `${a} is not ${b}`);

test('thirteen worked examples', () => {
  for (const [rho, u, h, v, psi, bar, mpa, field] of EXAMPLES) {
    const p = calc.pressure(rho, u, h, v);
    near(p.psi, psi); near(p.bar, bar); near(p.mpa, mpa); near(p.field, field);
    near(p.psift * (v === 'ft' ? h : h / 0.3048), psi);        // gradient x depth is the pressure again
    near(p.kpam * (v === 'm' ? h : h * 0.3048) / 1000, mpa);
  }
});

test('the depth may be zero: no fluid above, no pressure', () => {
  assert.equal(calc.read('0', calc.DEPTH.ft, true).value, 0);
  assert.equal(calc.pressure(9.625, 'ppg', 0, 'ft').psi, 0);
});

test('what is accepted and what is not', () => {
  const D = calc.DENSITY.kgm3, H = calc.DEPTH.m;
  for (const [text, value] of [['1200', 1200], [' 1200 ', 1200], ['12.5', 12.5], ['12.', 12], ['.5', 0.5], ['0012', 12]])
    assert.equal(calc.read(text, D, false).value, value, text);
  const wrong = { empty: ['', '   '], comma: ['12,5', '1,200', ','], negative: ['-5', '-0.1', '\u22125', '- 5'],
                  zero: ['0', '0.000'], bad: ['abc', '1.2.3', '1 200', '1e3', '+5', '12kg', '.', '-', 'NaN', 'Infinity', '٣'],
                  big: ['3001', '999999999999999999999999'] };
  for (const [why, texts] of Object.entries(wrong))
    for (const text of texts) assert.equal(calc.read(text, D, false).error, why, JSON.stringify(text));
  assert.equal(calc.read('15000', H, true).value, 15000);
  assert.equal(calc.read('15000.1', H, true).error, 'big');
});

test('numbers are written with a dot and no separators', () => {
  for (const [n, text] of [[0, '0'], [64005.0476, '64005.0'], [353.0394, '353.04'], [9.80665, '9.807'], [0.432727, '0.4327'],
                           [0.0029831, '0.002983'], [0.0000025, '< 0.0001']])
    assert.equal(calc.write(n), text);
  for (const [rho, u, h, v] of EXAMPLES)
    for (const n of Object.values(calc.pressure(rho, u, h, v))) assert.match(calc.write(n), /^\d+(\.\d+)?$/);
});

test('the example in the text is what the calculator says', () => {
  const p = calc.pressure(1200, 'kgm3', 3000, 'm');
  assert.equal(calc.write(p.psi), '5120.4'); assert.equal(calc.write(p.bar), '353.04'); assert.equal(calc.write(p.mpa), '35.30');
  for (const lang of ['', 'az/', 'ru/']) {
    const page = read(lang + 'petrogram/hydrostatic-pressure/index.html');
    for (const x of ['35303940', '35.30', '353.04', '5120.4']) assert.ok(page.includes(x), lang + x);
  }
});

test('the script sends and stores nothing', () => {
  assert.doesNotMatch(read('assets/hydrostatic.js'), /fetch|XMLHttpRequest|sendBeacon|WebSocket|localStorage|sessionStorage|cookie|indexedDB|innerHTML/);
});
