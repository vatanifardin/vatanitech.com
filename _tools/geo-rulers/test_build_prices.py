#!/usr/bin/env python3
"""Checks of build_prices.py. Run: python3 tool/prices/test_build_prices.py

No network: the spreadsheets are made here, in memory.
"""

import contextlib
import datetime
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_prices as bp  # noqa: E402

# The published file next to this script (the website's or the app's copy).
REAL = next((p for p in (os.path.join(HERE, '..', '..', x) for x in (
    'geo-rulers/data/prices.json', 'oregram/data/prices.json',
    'assets/market/prices.json')) if os.path.exists(p)), None)
_SUMMARY = None


def setUpModule():
    # In GitHub Actions the tests must not write to the run's page.
    global _SUMMARY
    _SUMMARY = os.environ.pop('GITHUB_STEP_SUMMARY', None)


def tearDownModule():
    if _SUMMARY is not None:
        os.environ['GITHUB_STEP_SUMMARY'] = _SUMMARY


def quiet():
    """Keeps the price tables of main() out of the test output."""
    return contextlib.redirect_stdout(io.StringIO())


def day_in(month, day=10):
    """A date in a month index (for the clock of the checks)."""
    return datetime.date(month // 12, month % 12 + 1, day)


def col(n):
    s = ''
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def xlsx(months=30, first=(2024, 1), drop=None, bad=None, names=None,
         sheet='Monthly Prices', gap_at=None, unit='$/mt'):
    """A small Pink Sheet look-alike. [drop]: a column name to leave out;
    [bad]: (column name, row number from 0, text); [unit]: of the first."""
    names = names or [c for _, c in bp.SERIES]
    header = ['', 'Crude oil, Brent'] + [
        n.title() + (' **' if i % 5 == 0 else '') for i, n in enumerate(names)
        if n != drop]
    units = ['', '($/bbl)'] + ['(%s)' % (unit if i == 0 else '$/mt')
                               for i, n in enumerate(names) if n != drop]
    rows = [['World Bank Commodity Price Data (The Pink Sheet)'], [],
            ['Updated on November 03, 2026'], header, units]
    y, m = first
    for i in range(months):
        if gap_at == i:
            m += 1
        row = ['%04dM%02d' % (y, m), '80'] + [
            str(100 + i + j) for j, n in enumerate(names) if n != drop]
        if bad and bad[1] == i:
            row[header.index(next(h for h in header
                                  if bp._clean(h) == bad[0]))] = bad[2]
        rows.append(row)
        m += 1
        if m > 12:
            y, m = y + 1, 1
    out = ['<worksheet xmlns="%s"><sheetData>' % bp.M[1:-1]]
    for r, row in enumerate(rows):
        out.append('<row r="%d">' % (r + 1))
        for c, text in enumerate(row):
            if text == '':
                continue
            out.append('<c r="%s%d" t="inlineStr"><is><t>%s</t></is></c>'
                       % (col(c), r + 1, text))
        out.append('</row>')
    out.append('</sheetData></worksheet>')
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        z.writestr('xl/workbook.xml',
                   '<workbook xmlns="%s" xmlns:r="%s"><sheets>'
                   '<sheet name="%s" sheetId="1" r:id="rId1"/></sheets></workbook>'
                   % (bp.M[1:-1], bp.R[1:-1], sheet))
        z.writestr('xl/_rels/workbook.xml.rels',
                   '<Relationships xmlns="%s"><Relationship Id="rId1" '
                   'Target="worksheets/sheet1.xml"/></Relationships>' % bp.PR[1:-1])
        z.writestr('xl/worksheets/sheet1.xml', ''.join(out))
    return buf.getvalue()


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


class BuildTest(unittest.TestCase):
    def setUp(self):
        self._start = bp.START
        bp.START = (2024, 1)
        # Every month of these made-up files has ended.
        self._clock = bp.utc_today
        bp.utc_today = lambda: datetime.date(2030, 1, 15)

    def tearDown(self):
        bp.START = self._start
        bp.utc_today = self._clock

    def test_builds_every_series(self):
        d = bp.build(xlsx())
        self.assertEqual(d['v'], 1)
        self.assertEqual(d['asOf'], '2026-06')
        self.assertEqual(list(d['series']), [s for s, _ in bp.SERIES])
        gold = d['series']['gold']
        self.assertEqual(gold['unit'], '$/mt')
        self.assertEqual(gold['start'], '2024-01')
        self.assertEqual(gold['values'][:2], [100, 101])
        self.assertEqual(len(gold['values']), 30)
        self.assertEqual(d['source']['released'], '2026-11-03')
        self.assertIn('CC BY 4.0', d['source']['licence'])
        self.assertNotIn('crude', json.dumps(d).lower())

    def test_missing_values_become_null_and_ends_are_trimmed(self):
        d = bp.build(xlsx(bad=('tin', 0, '…')))
        self.assertEqual(d['series']['tin']['start'], '2024-02')
        d = bp.build(xlsx(bad=('tin', 5, '...')))
        self.assertIsNone(d['series']['tin']['values'][5])

    def test_fails_loudly(self):
        cases = {
            'missing series': dict(drop='gold'),
            'zero price': dict(bad=('copper', 3, '0')),
            'negative price': dict(bad=('copper', 3, '-4')),
            'text for a price': dict(bad=('copper', 3, 'abc')),
            'wrong sheet': dict(sheet='Other'),
            'too short': dict(months=10),
            'month missing': dict(gap_at=7),
        }
        for name, kw in cases.items():
            with self.assertRaises(bp.BuildError, msg=name):
                bp.build(xlsx(**kw))
        with self.assertRaises(bp.BuildError):
            bp.build(b'<html>not a spreadsheet</html>')

    def test_never_a_step_back(self):
        old = bp.build(xlsx(months=30))
        bp.check_against(old, bp.build(xlsx(months=30)))
        bp.check_against(old, bp.build(xlsx(months=31)))
        with self.assertRaises(bp.BuildError):  # older newest month
            bp.check_against(old, bp.build(xlsx(months=29)))
        with self.assertRaises(bp.BuildError):  # a jump of years
            bp.check_against(old, bp.build(xlsx(months=45)))
        fewer = bp.build(xlsx(months=31))
        del fewer['series']['urea']
        with self.assertRaises(bp.BuildError):  # a series disappears
            bp.check_against(old, fewer)
        unit = bp.build(xlsx(months=31))
        unit['series']['gold']['unit'] = '$/kg'
        with self.assertRaises(bp.BuildError):
            bp.check_against(old, unit)
        jump = bp.build(xlsx(months=31))
        jump['series']['gold']['values'][-1] *= 9
        with self.assertRaises(bp.BuildError):
            bp.check_against(old, jump)
        with self.assertRaises(bp.BuildError):
            bp.check_against({'hello': 1}, old)

    def test_main_writes_only_good_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, 'in.xlsx')
            out = os.path.join(tmp, 'data', 'prices.json')
            with open(src, 'wb') as f:
                f.write(xlsx(months=30))
            self.assertEqual(bp.main(['--xlsx', src, '--out', out]), 0)
            first = read(out)
            self.assertEqual(json.loads(first)['asOf'], '2026-06')
            # The same data again: nothing changes.
            self.assertEqual(bp.main(['--xlsx', src, '--out', out]), 0)
            self.assertEqual(read(out), first)
            # An older or broken file: error, the good file stays.
            for bad in (xlsx(months=28), xlsx(drop='zinc'), b'junk'):
                with open(src, 'wb') as f:
                    f.write(bad)
                self.assertEqual(bp.main(['--xlsx', src, '--out', out]), 1)
                self.assertEqual(read(out), first)
            self.assertEqual(os.listdir(os.path.dirname(out)), ['prices.json'])

    def test_link_is_found_on_the_page(self):
        html = ('<a href="https:\\/\\/thedocs.worldbank.org\\/en\\/doc\\/abc-005'
                '\\/related\\/CMO-Historical-Data-Monthly.xlsx">Monthly</a>'
                '<a href="https://evil.example/CMO-Historical-Data-Monthly.xlsx">')
        links = bp.LINK_RE.findall(html.replace('\\/', '/'))
        self.assertEqual(links, ['https://thedocs.worldbank.org/en/doc/abc-005'
                                 '/related/CMO-Historical-Data-Monthly.xlsx'])
        self.assertTrue(bp.LINK_RE.fullmatch(bp.LAST_KNOWN_URL))

    def test_fetch_takes_the_link_from_the_page_or_the_last_known_one(self):
        real = bp._get
        asked = []
        book = xlsx()

        def page_ok(url, limit):
            asked.append(url)
            if url == bp.PAGE_URL:
                return (b'<a href="https://thedocs.worldbank.org/en/doc/new-2027'
                        b'/related/CMO-Historical-Data-Monthly.xlsx">x</a>')
            return book

        def page_down(url, limit):
            asked.append(url)
            if url == bp.PAGE_URL:
                raise OSError('page not reachable')
            return book

        def not_a_file(url, limit):
            return b'<html>Access denied</html>'

        try:
            bp._get = page_ok
            self.assertEqual(bp.build(bp.fetch())['asOf'], '2026-06')
            self.assertEqual(asked[-1], 'https://thedocs.worldbank.org/en/doc/'
                             'new-2027/related/CMO-Historical-Data-Monthly.xlsx')
            bp._get = page_down
            self.assertEqual(bp.build(bp.fetch())['asOf'], '2026-06')
            self.assertEqual(asked[-1], bp.LAST_KNOWN_URL)
            bp._get = not_a_file
            with self.assertRaises(bp.BuildError):
                bp.fetch()
            with tempfile.TemporaryDirectory() as tmp:
                out = os.path.join(tmp, 'prices.json')
                self.assertEqual(bp.main(['--fetch', '--out', out]), 1)
                self.assertFalse(os.path.exists(out))
        finally:
            bp._get = real
        with self.assertRaises(bp.BuildError):  # never plain http
            bp._get('http://example.org/x', 10)

    def test_units_the_apps_cannot_show_are_refused(self):
        for unit in ('$/metric tonne, nominal $', '$/mt\u202e', '\u200f$/mt',
                     '$/m\x9bt', ' '):
            with self.assertRaises(bp.BuildError, msg=repr(unit)):
                bp.build(xlsx(unit=unit))
        self.assertEqual(len('$/metric tonne, nominal $'), 25)
        self.assertEqual(bp.build(xlsx(unit='$/metric tonne, nominal'))
                         ['series']['gold']['unit'], '$/metric tonne, nominal')
        self.assertEqual(bp.build(xlsx())['series']['gold']['unit'], '$/mt')

    def test_a_price_rounded_to_zero_or_absurdly_high_is_refused(self):
        for text in ('0.004', '1e308', '1000001'):
            with self.assertRaises(bp.BuildError, msg=text):
                bp.build(xlsx(bad=('copper', 3, text)))
        d = bp.build(xlsx(bad=('copper', 3, '0.005')))  # rounds to 0.01
        self.assertEqual(d['series']['copper']['values'][3], 0.01)

    def test_a_month_that_has_not_ended_is_refused(self):
        # xlsx(): the newest month is 2026-06.
        for today in (datetime.date(2026, 6, 1), datetime.date(2026, 6, 30),
                      datetime.date(2026, 3, 5)):
            with self.assertRaises(bp.BuildError, msg=str(today)):
                bp.build(xlsx(), today=today)
        self.assertEqual(bp.build(xlsx(), today=datetime.date(2026, 7, 1))['asOf'],
                         '2026-06')
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, 'in.xlsx')
            out = os.path.join(tmp, 'prices.json')
            with open(src, 'wb') as f:
                f.write(xlsx())
            with quiet():
                code = bp.main(['--xlsx', src, '--out', out],
                               today=datetime.date(2026, 6, 20))
            self.assertEqual(code, 1)
            self.assertFalse(os.path.exists(out))

    def test_main_replaces_a_future_dated_file_and_prints_the_prices(self):
        # The file already there says 2026-07 although July has not ended:
        # the honest June file replaces it (it used to fail as "older").
        today = datetime.date(2026, 7, 10)
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, 'in.xlsx')
            out = os.path.join(tmp, 'prices.json')
            with open(out, 'w', encoding='utf-8', newline='\n') as f:
                f.write(bp.encode(bp.build(xlsx(months=31))))
            with open(src, 'wb') as f:
                f.write(xlsx(months=30))
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed), \
                    contextlib.redirect_stderr(io.StringIO()):
                code = bp.main(['--xlsx', src, '--out', out], today=today)
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(read(out))['asOf'], '2026-06')
            # The newest price of every series, published -> new, for the log.
            self.assertIn('  gold: 130 (2026-07) -> 129 (2026-06)',
                          printed.getvalue())


def real_file():
    with open(REAL, encoding='utf-8') as f:
        return f.read()


def pink_sheet(old, extra=1, change=None, units=None):
    """A Pink Sheet look-alike holding the series, units and months of
    [old] (a published prices.json), plus [extra] newer months, each with
    the price of the month before. change(sid, month text, cell text) may
    return another cell text."""
    names = [c for _, c in bp.SERIES]
    unit_of = {sid: (units or {}).get(sid, old['series'][sid]['unit'])
               for sid, _ in bp.SERIES}
    header = [''] + [n.title() for n in names]
    unit_row = [''] + ['(%s)' % unit_of[sid] for sid, _ in bp.SERIES]
    rows = [['World Bank Commodity Price Data (The Pink Sheet)'], [],
            ['Updated on December 03, 2026'], header, unit_row]
    start = bp.month_index(*bp.START)
    as_of = bp.parse_month(old['asOf'])
    last = {}
    for m in range(start, as_of + extra + 1):
        row = [bp.month_text(m).replace('-', 'M')]
        for sid, _ in bp.SERIES:
            s = old['series'][sid]
            s0 = bp.parse_month(s['start'])
            v = s['values'][m - s0] if s0 <= m < s0 + len(s['values']) else None
            if v is None and m > as_of:
                v = last.get(sid)
            if v is not None:
                last[sid] = v
            text = '' if v is None else repr(float(v))
            if change:
                text = change(sid, bp.month_text(m), text)
            row.append(text)
        rows.append(row)
    out = ['<worksheet xmlns="%s"><sheetData>' % bp.M[1:-1]]
    for r, row in enumerate(rows):
        out.append('<row r="%d">' % (r + 1))
        for c, text in enumerate(row):
            if text:
                text = text.replace('&', '&amp;').replace('<', '&lt;')
                out.append('<c r="%s%d" t="inlineStr"><is><t>%s</t></is></c>'
                           % (col(c), r + 1, text))
        out.append('</row>')
    out.append('</sheetData></worksheet>')
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        z.writestr('xl/workbook.xml',
                   '<workbook xmlns="%s" xmlns:r="%s"><sheets><sheet name="Monthly '
                   'Prices" sheetId="1" r:id="rId1"/></sheets></workbook>'
                   % (bp.M[1:-1], bp.R[1:-1]))
        z.writestr('xl/_rels/workbook.xml.rels',
                   '<Relationships xmlns="%s"><Relationship Id="rId1" '
                   'Target="worksheets/sheet1.xml"/></Relationships>' % bp.PR[1:-1])
        z.writestr('xl/worksheets/sheet1.xml', ''.join(out))
    return buf.getvalue()


@unittest.skipUnless(REAL, 'no published prices.json next to this script')
class PublishedFileTest(unittest.TestCase):
    """New World Bank files made from the published prices.json: honest
    ones must pass, broken or poisoned ones must be refused."""

    def setUp(self):
        self.text = real_file()
        self.old = json.loads(self.text)
        self.as_of = bp.parse_month(self.old['asOf'])
        # A day on which the next month (the honest update) has ended.
        self.today = day_in(self.as_of + 2)

    def month(self, offset):
        return bp.month_text(self.as_of + offset)

    def build(self, **kw):
        return bp.build(pink_sheet(self.old, **kw), today=self.today)

    def refused(self, new, accept=False):
        with self.assertRaises(bp.BuildError) as e:
            bp.check_against(self.old, new, self.today, accept)
        return str(e.exception)

    def test_the_published_file_passes_every_check(self):
        for today in (self.today, day_in(self.as_of + 1)):
            self.assertEqual(bp.check_app_rules(self.text, today), self.old)
            bp.check_output(self.old, today)
            bp.check_against(self.old, self.old, today)
        self.assertEqual(bp.encode(self.old), self.text)

    def test_an_honest_next_month_passes(self):
        new = self.build(extra=1)
        bp.check_against(self.old, new, self.today)
        bp.check_app_rules(bp.encode(new), self.today)
        self.assertEqual(new['asOf'], self.month(1))
        self.assertEqual(new['series']['gold']['values'][-2],
                         self.old['series']['gold']['values'][-1])

    def test_a_revision_of_the_last_three_months_by_two_percent_passes(self):
        recent = {self.month(k) for k in (-2, -1, 0)}

        def change(sid, month, text):
            return repr(float(text) * 1.02) if text and month in recent else text
        new = self.build(extra=1, change=change)
        bp.check_against(self.old, new, self.today)
        bp.check_app_rules(bp.encode(new), self.today)

    def test_every_price_times_1000_is_refused(self):
        def times(k):
            return lambda sid, month, text: repr(float(text) * k) if text else text
        with self.assertRaises(bp.BuildError) as e:  # tin above 1,000,000
            self.build(extra=1, change=times(1000))
        self.assertIn('too large', str(e.exception))
        new = self.build(extra=1, change=times(10))
        self.assertIn('10-fold', self.refused(new))
        # Even when someone says the history was revised, the first new
        # month cannot be 10 times the last published one.
        self.assertIn('moves from', self.refused(new, accept=True))
        scaled = self.build(extra=1)  # x1000, bypassing the build's own check
        for s in scaled['series'].values():
            s['values'] = [None if v is None else v * 1000 for v in s['values']]
        self.refused(scaled)
        self.refused(scaled, accept=True)
        with self.assertRaises(bp.BuildError):
            bp.check_output(scaled, self.today)

    def test_a_rewritten_past_is_refused(self):
        def gold_1990(sid, month, text):
            return '1e308' if (sid == 'gold' and month == '1990-01') else text
        with self.assertRaises(bp.BuildError) as e:
            self.build(extra=1, change=gold_1990)
        self.assertIn('too large', str(e.exception))
        new = self.build(extra=1)  # the same, bypassing the build's own check
        new['series']['gold']['values'][bp.parse_month('1990-01') - bp.parse_month('1960-01')] = 1e308
        self.assertIn('1990-01', self.refused(new))
        with self.assertRaises(bp.BuildError):
            bp.check_output(new, self.today)

        def copper_2025(sid, month, text):
            return repr(float(text) * 4) if (sid == 'copper' and text
                                             and month.startswith('2025-')) else text
        self.assertIn('copper', self.refused(self.build(extra=1, change=copper_2025)))

    def test_a_117_fold_climb_in_three_months_is_refused(self):
        gold = self.old['series']['gold']
        a = gold['values'][self.as_of - 2 - bp.parse_month(gold['start'])]
        steps = {self.month(-1): 1, self.month(0): 2, self.month(1): 3}

        def change(sid, month, text):
            return repr(a * 4.9 ** steps[month]) if (sid == 'gold' and month in steps) else text
        new = self.build(extra=1, change=change)
        self.assertGreater(new['series']['gold']['values'][-1], a * 117)
        self.refused(new)
        self.assertIn('moves from', self.refused(new, accept=True))

    def test_a_climb_in_the_new_months_alone_is_refused(self):
        steps = {self.month(1): 2.9, self.month(2): 2.9 ** 2, self.month(3): 2.9 ** 3}

        def change(sid, month, text):
            return repr(float(text) * steps[month]) if (sid == 'urea' and month in steps) else text
        today = day_in(self.as_of + 4)
        new = bp.build(pink_sheet(self.old, extra=3, change=change), today=today)
        bp.check_against(self.old, new, today)  # each step is 2.9-fold: allowed
        steps[self.month(1)] = 3.5
        new = bp.build(pink_sheet(self.old, extra=3, change=change), today=today)
        with self.assertRaises(bp.BuildError):
            bp.check_against(self.old, new, today)

    def test_a_real_revision_checked_by_hand_can_be_accepted(self):
        def change(sid, month, text):
            return repr(float(text) * 1.2) if (sid == 'iron_ore' and text) else text
        new = self.build(extra=1, change=change)
        self.refused(new)
        bp.check_against(self.old, new, self.today, accept_revisions=True)

    def test_a_price_rounded_to_zero_is_refused(self):
        def change(sid, month, text):
            return '0.004' if (sid == 'silver' and month == self.month(-9)) else text
        with self.assertRaises(bp.BuildError) as e:
            self.build(extra=1, change=change)
        self.assertIn('after rounding', str(e.exception))

    def test_long_units_and_direction_marks_are_refused(self):
        for unit in ('US dollars per metric tonne', '$/mt\u200f', '\u202e$/mt'):
            with self.assertRaises(bp.BuildError, msg=repr(unit)):
                self.build(extra=1, units={'zinc': unit})

    def test_months_that_have_not_ended_are_refused(self):
        for extra in (1, 2):  # this month, a month in the future
            with self.assertRaises(bp.BuildError) as e:
                bp.build(pink_sheet(self.old, extra=extra),
                         today=day_in(self.as_of + 1))
            self.assertIn('has not ended', str(e.exception))

    def test_a_future_dated_file_already_there_does_not_jam_the_robot(self):
        future = self.build(extra=1)
        honest = self.build(extra=1)
        # The file already there says this month: it was never honest.
        bp.check_against(future, honest, day_in(self.as_of + 1))
        with self.assertRaises(bp.BuildError):  # a real step back still fails
            bp.check_against(future, self.old, self.today)

    def test_the_apps_rules_refuse_each_bad_file(self):
        good = json.loads(self.text)

        def broken(edit):
            d = json.loads(self.text)
            edit(d)
            return bp.encode(d)
        cases = {
            'zero price': broken(lambda d: d['series']['silver']['values'].__setitem__(5, 0)),
            'true as a price': broken(lambda d: d['series']['gold']['values'].__setitem__(5, True)),
            'text as a price': broken(lambda d: d['series']['gold']['values'].__setitem__(5, '5')),
            'long unit': broken(lambda d: d['series']['zinc'].__setitem__('unit', 'x' * 25)),
            'blank unit': broken(lambda d: d['series']['zinc'].__setitem__('unit', '  ')),
            'ends with a gap': broken(lambda d: d['series']['tin']['values'].append(None)),
            'too many values': broken(lambda d: d['series']['tin'].__setitem__('values', [1] * 3001)),
            'bad start': broken(lambda d: d['series']['tin'].__setitem__('start', '1960-13')),
            'old start': broken(lambda d: d['series']['tin'].__setitem__('start', '1899-12')),
            'prices after asOf': broken(lambda d: d.__setitem__('asOf', self.month(-1))),
            'bad asOf': broken(lambda d: d.__setitem__('asOf', '2026-10\n')),
            'other version': broken(lambda d: d.__setitem__('v', 2)),
            'version true': broken(lambda d: d.__setitem__('v', True)),
            'four series': broken(lambda d: d.__setitem__('series', dict(list(d['series'].items())[:4]))),
            'NaN': self.text.replace('[35,', '[NaN,', 1),
            'not JSON': self.text[:-3],
            'a list': '[]',
            'too large': self.text[:-2] + ' ' * (2 * 1024 * 1024) + '}\n',
        }
        self.assertIn('[NaN,', cases['NaN'])
        for name, text in cases.items():
            with self.assertRaises(bp.BuildError, msg=name):
                bp.check_app_rules(text, self.today)
        # A file with prices of a month after today.
        with self.assertRaises(bp.BuildError):
            bp.check_app_rules(self.text, day_in(self.as_of - 1))
        self.assertEqual(bp.check_app_rules(self.text, self.today), good)

    def test_check_mode_checks_a_finished_file_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            new_path = os.path.join(tmp, 'new.json')
            old_path = os.path.join(tmp, 'old.json')
            summary = os.path.join(tmp, 'summary.md')
            with open(old_path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(self.text)

            def check(data, *more):
                with open(new_path, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(data if isinstance(data, str) else bp.encode(data))
                with quiet():
                    return bp.main(['--check', new_path, '--against', old_path]
                                   + list(more), today=self.today)
            os.environ['GITHUB_STEP_SUMMARY'] = summary
            try:
                self.assertEqual(check(self.build(extra=1)), 0)
                self.assertIn('| gold |', read(summary))
                scaled = self.build(extra=1)
                for s in scaled['series'].values():
                    s['values'] = [None if v is None else v * 1000 for v in s['values']]
                self.assertEqual(check(scaled), 1)
                self.assertIn('Refused', read(summary))
                self.assertEqual(check(scaled, '--accept-revisions'), 1)
                self.assertEqual(check(bp.encode(self.build(extra=1)).replace(',', ', ')), 1)
                extra = self.build(extra=1)
                extra['series']['cobalt'] = extra['series']['tin']
                self.assertEqual(check(extra), 1)
            finally:
                del os.environ['GITHUB_STEP_SUMMARY']
            self.assertEqual(read(old_path), self.text)


class LinkTest(unittest.TestCase):
    FOREIGN = [
        'https://evil.example/worldbank.org/CMO-Historical-Data-Monthly.xlsx',
        'https://notworldbank.org/CMO-Historical-Data-Monthly.xlsx',
        'https://worldbank.org.evil.example/a/worldbank.org/'
        'CMO-Historical-Data-Monthly.xlsx',
    ]
    GOOD = ('https://thedocs.worldbank.org/en/doc/abc/related/'
            'CMO-Historical-Data-Monthly.xlsx')

    def test_only_https_world_bank_hosts_are_trusted(self):
        for url in self.FOREIGN + [
                'http://thedocs.worldbank.org/x.xlsx',
                'https://user@thedocs.worldbank.org/x.xlsx',
                'https://thedocs.worldbank.org:8443/x.xlsx',
                'ftp://thedocs.worldbank.org/x.xlsx', 'not a url']:
            self.assertFalse(bp.trusted_url(url), url)
        for url in (self.GOOD, bp.LAST_KNOWN_URL, bp.PAGE_URL,
                    'https://worldbank.org/x', 'HTTPS://THEDOCS.WORLDBANK.ORG/x'):
            self.assertTrue(bp.trusted_url(url), url)

    def test_a_foreign_link_on_the_page_is_never_taken(self):
        real = bp._get
        try:
            for foreign in self.FOREIGN:
                page = ('<a href="%s">x</a><a href="%s">y</a>' % (foreign, self.GOOD)).encode()
                bp._get = lambda url, limit, page=page: page
                self.assertEqual(bp.find_url(), (self.GOOD, 'World Bank page'))
            page = ''.join('<a href="%s">x</a>' % u for u in self.FOREIGN).encode()
            bp._get = lambda url, limit: page
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(bp.find_url(), (bp.LAST_KNOWN_URL, 'last known address'))
        finally:
            bp._get = real

    def test_redirects_go_only_to_world_bank_hosts(self):
        handler = bp.TrustedRedirects()
        req = urllib.request.Request(self.GOOD)
        for hop in ['http://thedocs.worldbank.org/x.xlsx'] + self.FOREIGN:
            with self.assertRaises(bp.BuildError, msg=hop):
                handler.redirect_request(req, None, 302, 'Found', {}, hop)
        nxt = handler.redirect_request(req, None, 302, 'Found', {},
                                       'https://www.worldbank.org/x.xlsx')
        self.assertEqual(nxt.full_url, 'https://www.worldbank.org/x.xlsx')
        self.assertTrue(any(isinstance(h, bp.TrustedRedirects)
                            for h in bp.OPENER.handlers))

    def test_an_answer_from_another_host_is_refused(self):
        class Answer:
            status = 200

            def __init__(self, url):
                self.url = url

            def geturl(self):
                return self.url

            def read(self, n):
                return b'PK'

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        class Opener:
            def __init__(self, url):
                self.url = url

            def open(self, req, timeout=None):
                return Answer(self.url)
        real = bp.OPENER
        try:
            bp.OPENER = Opener('http://thedocs.worldbank.org/x.xlsx')
            with self.assertRaises(bp.BuildError):
                bp._get(self.GOOD, 10)
            bp.OPENER = Opener(self.GOOD)
            self.assertEqual(bp._get(self.GOOD, 10), b'PK')
        finally:
            bp.OPENER = real


if __name__ == '__main__':
    unittest.main()
