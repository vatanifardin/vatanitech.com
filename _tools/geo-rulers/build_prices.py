#!/usr/bin/env python3
"""Builds prices.json for the Geo-Rulers Market page.

Reads the World Bank "Pink Sheet" monthly file
(CMO-Historical-Data-Monthly.xlsx, CC BY 4.0) and writes the monthly
average prices of the metals and minerals the app shows, as one small
JSON file.

  python3 -I tool/prices/build_prices.py --xlsx data_src/worldbank/CMO-Historical-Data-Monthly.xlsx --out assets/market/prices.json
  python3 -I build_prices.py --fetch --out geo-rulers/data/prices.json

  python3 -I build_prices.py --check new.json --against old.json

--fetch finds the address of the current file on the World Bank page
(it changes about once a year), downloads it and builds from it. It
takes the file only from https addresses on worldbank.org (also after a
redirect).
--print-url only prints the address that --fetch would use.
--check only checks a finished prices.json, with --against the file
already published: nothing is downloaded, read from a spreadsheet or
written. The monthly workflow runs it once more before it commits.
--accept-revisions: the World Bank really revised past months (checked
by hand); the comparison of the months both files have is skipped.

Python 3 standard library only. The spreadsheet is treated as untrusted
data: it is read as a zip of XML files, nothing in it is run.

The script fails loudly (exit code 1, nothing written) when the result
looks wrong: a series is missing, a value is not positive (also after
rounding) or implausibly large, a unit is not one the apps can show, the
newest month has not ended yet or is older than in the file already
there, the file shrank, published months changed a lot, or a new month
moves more than three-fold (check_against). Every file also has to pass
the rules of the apps' own reader (check_app_rules).
"""

import argparse
import datetime
import io
import json
import math
import os
import re
import statistics
import sys
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

FORMAT_VERSION = 1
SHEET_NAME = 'Monthly Prices'
PAGE_URL = 'https://www.worldbank.org/en/research/commodity-markets'
FILE_NAME = 'CMO-Historical-Data-Monthly.xlsx'
# The address on 25 November 2026; used when the page cannot be read.
LAST_KNOWN_URL = ('https://thedocs.worldbank.org/en/doc/'
                  '74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/'
                  + FILE_NAME)
USER_AGENT = 'geo-rulers-prices/1 (monthly data build)'
MAX_DOWNLOAD = 8 * 1024 * 1024  # the file is about 0.6 MB
MAX_XML = 64 * 1024 * 1024  # largest unpacked part we are willing to read

# The first month kept in the output.
START = (1960, 1)

# The highest monthly average ever in the file is 55,385 (tin, $/mt): a
# price above this is a broken file, not a market.
MAX_PRICE = 1e6
# The longest unit the apps show ("$/troy oz" has 9 characters).
MAX_UNIT = 24
# A new month's price is at most this many times, or this fraction of,
# the month before. The file has two larger moves, both long ago
# (phosphate rock 1977 x4.0, urea 1974 x4.4), so only new months are held
# to it.
MAX_STEP = 3

# Our id -> the column name in the spreadsheet (compared in lower case,
# without the "*" marks and extra spaces). Every one must be found.
SERIES = [
    ('gold', 'gold'),
    ('silver', 'silver'),
    ('platinum', 'platinum'),
    ('copper', 'copper'),
    ('aluminium', 'aluminum'),
    ('nickel', 'nickel'),
    ('zinc', 'zinc'),
    ('lead', 'lead'),
    ('tin', 'tin'),
    ('iron_ore', 'iron ore, cfr spot'),
    ('coal_au', 'coal, australian'),
    ('coal_za', 'coal, south african'),
    ('potash', 'potassium chloride'),
    ('phosphate_rock', 'phosphate rock'),
    ('dap', 'dap'),
    ('tsp', 'tsp'),
    ('urea', 'urea'),
]

M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
PR = '{http://schemas.openxmlformats.org/package/2006/relationships}'


class BuildError(Exception):
    pass


# ---------- reading the spreadsheet ----------

def _read_part(z, name):
    try:
        info = z.getinfo(name)
    except KeyError:
        raise BuildError('the spreadsheet has no part "%s"' % name)
    if info.file_size > MAX_XML:
        raise BuildError('part "%s" is too large (%d bytes)' % (name, info.file_size))
    data = z.read(name)
    # No DTDs or entities: a spreadsheet never needs them.
    if b'<!DOCTYPE' in data or b'<!ENTITY' in data:
        raise BuildError('part "%s" has a DTD; refusing to read it' % name)
    return ET.fromstring(data)


def _col_index(ref):
    """'BR7' -> 69 (A = 0)."""
    n = 0
    for ch in ref:
        if 'A' <= ch <= 'Z':
            n = n * 26 + (ord(ch) - 64)
        else:
            break
    return n - 1


def read_sheet(xlsx_bytes, sheet_name=SHEET_NAME):
    """Returns the rows of the sheet: a list of {column index: text}."""
    try:
        z = zipfile.ZipFile(io.BytesIO(xlsx_bytes))
    except zipfile.BadZipFile:
        raise BuildError('the file is not an xlsx (zip) file')
    with z:
        wb = _read_part(z, 'xl/workbook.xml')
        rid = None
        for s in wb.iter(M + 'sheet'):
            if (s.get('name') or '').strip().lower() == sheet_name.lower():
                rid = s.get(R + 'id')
        if rid is None:
            raise BuildError('sheet "%s" not found' % sheet_name)
        rels = _read_part(z, 'xl/_rels/workbook.xml.rels')
        target = None
        for rel in rels.iter(PR + 'Relationship'):
            if rel.get('Id') == rid:
                target = rel.get('Target')
        if not target or '..' in target:
            raise BuildError('sheet "%s" has no file' % sheet_name)
        part = target.lstrip('/')
        if not part.startswith('xl/'):
            part = 'xl/' + part
        shared = []
        if 'xl/sharedStrings.xml' in z.namelist():
            for si in _read_part(z, 'xl/sharedStrings.xml').findall(M + 'si'):
                shared.append(''.join(t.text or '' for t in si.iter(M + 't')))
        rows = []
        for row in _read_part(z, part).iter(M + 'row'):
            cells = {}
            for c in row.findall(M + 'c'):
                ref = c.get('r')
                if not ref:
                    continue
                kind = c.get('t')
                if kind == 'inlineStr':
                    text = ''.join(t.text or '' for t in c.iter(M + 't'))
                else:
                    v = c.find(M + 'v')
                    if v is None or v.text is None:
                        continue
                    text = v.text
                    if kind == 's':
                        try:
                            text = shared[int(text)]
                        except (ValueError, IndexError):
                            continue
                cells[_col_index(ref)] = text
            rows.append(cells)
        return rows


def _clean(name):
    return re.sub(r'\s+', ' ', name.replace('*', '')).strip().lower()


MONTH_RE = re.compile(r'^(\d{4})M(\d{2})$')
RELEASE_RE = re.compile(r'Updated on (\w+) (\d{1,2}), (\d{4})')
MONTH_NAMES = ['january', 'february', 'march', 'april', 'may', 'june', 'july',
               'august', 'september', 'october', 'november', 'december']


def month_index(year, month):
    return year * 12 + (month - 1)


def month_text(index):
    return '%04d-%02d' % (index // 12, index % 12 + 1)


def parse_month(text):
    m = re.match(r'^(\d{4})-(\d{2})$', text or '')
    if not m or not 1 <= int(m.group(2)) <= 12:
        raise BuildError('bad month "%s"' % text)
    return month_index(int(m.group(1)), int(m.group(2)))


def utc_today():
    """Today's date in UTC (tests replace it, or pass today=)."""
    return datetime.datetime.now(datetime.timezone.utc).date()


def this_month(today=None):
    """The month of [today] (default: now, UTC) as a month index."""
    t = today or utc_today()
    return month_index(t.year, t.month)


def _length(text):
    """The length of a text as the apps count it (UTF-16 code units)."""
    return len(text.encode('utf-16-le', 'surrogatepass')) // 2


def check_unit(sid, unit):
    """A unit must be short plain text: the apps refuse a whole file with a
    unit longer than 24 characters, and a control or direction mark (Unicode
    categories Cc and Cf) could make a number on the screen read wrong."""
    marks = [ch for ch in unit if unicodedata.category(ch) in ('Cc', 'Cf')]
    if not unit.strip() or _length(unit) > MAX_UNIT or marks:
        raise BuildError('unit of "%s" is not one the apps can show: %r'
                         % (sid, unit))


def build(xlsx_bytes, today=None):
    """The prices.json content (a dict) from the bytes of the xlsx file.
    [today]: the date to check the newest month against (default: now)."""
    rows = read_sheet(xlsx_bytes)
    wanted = {col: sid for sid, col in SERIES}

    # The header row is the one that names our columns; units are below it.
    header_at = None
    for i, cells in enumerate(rows[:40]):
        names = {_clean(v) for v in cells.values()}
        if sum(1 for n in wanted if n in names) >= len(wanted) // 2:
            header_at = i
            break
    if header_at is None or header_at + 1 >= len(rows):
        raise BuildError('the header row with the commodity names was not found')
    columns = {}  # series id -> column index
    for col, text in rows[header_at].items():
        sid = wanted.get(_clean(text))
        if sid is not None:
            if sid in columns:
                raise BuildError('column "%s" appears twice' % text)
            columns[sid] = col
    missing = [sid for sid, _ in SERIES if sid not in columns]
    if missing:
        raise BuildError('series not found in the file: ' + ', '.join(missing))
    units = {}
    for sid, col in columns.items():
        unit = (rows[header_at + 1].get(col) or '').strip()
        m = re.match(r'^\((.+)\)$', unit)
        if not m:
            raise BuildError('no unit for "%s" (found "%s")' % (sid, unit))
        units[sid] = re.sub(r'\s+', ' ', m.group(1)).strip()
        check_unit(sid, units[sid])

    released = None
    for cells in rows[:header_at]:
        m = RELEASE_RE.search(cells.get(0) or '')
        if m and m.group(1).lower() in MONTH_NAMES:
            released = '%04d-%02d-%02d' % (
                int(m.group(3)), MONTH_NAMES.index(m.group(1).lower()) + 1,
                int(m.group(2)))

    # Data rows: "1960M01" in the first column, one row per month, in order.
    start = month_index(*START)
    values = {sid: [] for sid in columns}
    expected = None
    for cells in rows[header_at + 2:]:
        m = MONTH_RE.match((cells.get(0) or '').strip())
        if not m:
            continue
        idx = month_index(int(m.group(1)), int(m.group(2)))
        if not 1 <= int(m.group(2)) <= 12:
            raise BuildError('bad month "%s"' % cells.get(0))
        if expected is not None and idx != expected:
            raise BuildError('months are not in order at "%s"' % cells.get(0))
        expected = idx + 1
        if idx < start:
            continue
        if not values[SERIES[0][0]] and idx != start:
            raise BuildError('the file starts after %s' % month_text(start))
        for sid, col in columns.items():
            text = (cells.get(col) or '').strip()
            if text in ('', '…', '...', '..', 'n.a.', 'NA'):
                values[sid].append(None)
                continue
            try:
                v = float(text)
            except ValueError:
                raise BuildError('"%s" is not a number (%s, %s)'
                                 % (text, sid, cells.get(0)))
            if not (v > 0) or v != v or v in (float('inf'),):
                raise BuildError('price not positive: %s (%s, %s)'
                                 % (text, sid, cells.get(0)))
            v = round(v, 2)
            # Again after rounding: 0.004 would be written as 0, and the
            # apps refuse a file with a price of 0.
            if not v > 0:
                raise BuildError('price is 0 after rounding to 2 decimals: '
                                 '%s (%s, %s)' % (text, sid, cells.get(0)))
            if v > MAX_PRICE:
                raise BuildError('price too large: %s (%s, %s)'
                                 % (text, sid, cells.get(0)))
            values[sid].append(int(v) if v == int(v) else v)
    months = len(values[SERIES[0][0]])
    if months < 24:
        raise BuildError('only %d months of data' % months)

    # Months at the end that no series has a price for are not data.
    while months and all(values[s][months - 1] is None for s in values):
        months -= 1
    as_of = start + months - 1

    series = {}
    for sid, _ in SERIES:
        v = values[sid][:months]
        first = next((i for i, x in enumerate(v) if x is not None), None)
        if first is None:
            raise BuildError('series "%s" has no prices' % sid)
        last = max(i for i, x in enumerate(v) if x is not None)
        # A series may run a little behind the others, never far behind.
        if months - 1 - last > 3:
            raise BuildError('series "%s" ends in %s, long before %s'
                             % (sid, month_text(start + last), month_text(as_of)))
        if sum(1 for x in v[-24:] if x is not None) < 12:
            raise BuildError('series "%s" has too many gaps in the last two years' % sid)
        series[sid] = {
            'unit': units[sid],
            'start': month_text(start + first),
            'values': v[first:last + 1],
        }
    with_newest = sum(1 for s in series.values()
                      if parse_month(s['start']) + len(s['values']) - 1 == as_of)
    if with_newest < len(series) * 2 // 3:
        raise BuildError('only %d of %d series have a price for %s'
                         % (with_newest, len(series), month_text(as_of)))
    out = {
        'v': FORMAT_VERSION,
        'asOf': month_text(as_of),
        'frequency': 'monthly average',
        'source': {
            'name': 'World Bank Commodity Price Data (The Pink Sheet)',
            'licence': 'CC BY 4.0',
            'url': PAGE_URL,
            'changes': 'adapted: selected series, values rounded to 2 decimals',
        },
        'series': series,
    }
    if released:
        out['source']['released'] = released
    check_output(out, today)
    return out


def _positive_number(x):
    """A price as the apps take it: a finite number above 0 (not true or
    false, which JSON readers in Python count as numbers)."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return False
    try:
        x = float(x)
    except OverflowError:
        return False
    return math.isfinite(x) and x > 0


def check_output(data, today=None):
    """This script's own rules for a finished file, stricter than the apps'
    reader (check_app_rules): only the series this script makes, units the
    apps can show, every price above 0 and at most MAX_PRICE, and the asOf
    month is the newest month of the series and has ended (an average of
    a month exists only after it)."""
    known = {sid for sid, _ in SERIES}
    as_of = parse_month(data['asOf'])
    newest = None
    for sid, s in data['series'].items():
        if sid not in known:
            raise BuildError('series "%s" is not one this script makes' % sid)
        check_unit(sid, s['unit'])
        start = parse_month(s['start'])
        for i, v in enumerate(s['values']):
            if v is not None and not (_positive_number(v) and v <= MAX_PRICE):
                raise BuildError('price of "%s" in %s is %r, not between 0 '
                                 'and %d' % (sid, month_text(start + i), v,
                                             MAX_PRICE))
        end = start + len(s['values']) - 1
        newest = end if newest is None else max(newest, end)
    if newest != as_of:
        raise BuildError('asOf %s is not the newest month of the series'
                         % data['asOf'])
    if as_of >= this_month(today):
        raise BuildError('newest month %s has not ended yet (today is %s, UTC)'
                         % (data['asOf'], (today or utc_today()).isoformat()))


# ---------- the rules of the apps' reader ----------
# The apps read this file with parsePriceFile (lib/market_data.dart). A
# file that breaks one of its rules is refused whole on every phone, so it
# must never be published. Keep these in step with that function.
APP_MAX_CHARS = 2 * 1024 * 1024
APP_MIN_SERIES = 5
APP_MAX_VALUES = 3000
APP_MONTH_RE = re.compile(r'([0-9]{4})-([0-9]{2})')


def _app_month(text):
    """A month as the apps read it ("2026-10"), or None."""
    m = APP_MONTH_RE.fullmatch(text) if isinstance(text, str) else None
    if not m or not 1 <= int(m.group(2)) <= 12 or int(m.group(1)) < 1900:
        return None
    return month_index(int(m.group(1)), int(m.group(2)))


def _no_constant(name):
    raise ValueError('%s is not JSON' % name)  # NaN, Infinity


def check_app_rules(text, today=None):
    """Raises BuildError unless the apps would take [text] (a prices.json)
    as a new download on [today] (default: now, UTC); returns the parsed
    file. Every series is checked, also one the apps would not show."""
    if _length(text) > APP_MAX_CHARS:
        raise BuildError('the file is too large for the apps')
    try:
        data = json.loads(text, parse_constant=_no_constant)
    except ValueError:
        raise BuildError('the file is not valid JSON')
    if not isinstance(data, dict):
        raise BuildError('not a price file')
    if type(data.get('v')) is not int or data['v'] != FORMAT_VERSION:
        raise BuildError('unknown version %r' % (data.get('v'),))
    declared = _app_month(data.get('asOf'))
    if declared is None:
        raise BuildError('no "asOf" month')
    series = data.get('series')
    if not isinstance(series, dict):
        raise BuildError('no series')
    known = {sid for sid, _ in SERIES}
    count, newest = 0, None
    for sid, s in series.items():
        if not isinstance(s, dict):
            raise BuildError('%s: not a series' % sid)
        unit = s.get('unit')
        if not isinstance(unit, str) or not unit.strip() or _length(unit) > MAX_UNIT:
            raise BuildError('%s: no unit' % sid)
        start = _app_month(s.get('start'))
        if start is None:
            raise BuildError('%s: no start month' % sid)
        values = s.get('values')
        if not isinstance(values, list) or not values or len(values) > APP_MAX_VALUES:
            raise BuildError('%s: no values' % sid)
        for x in values:
            if x is not None and not _positive_number(x):
                raise BuildError('%s: bad price %r' % (sid, x))
        if values[0] is None or values[-1] is None:
            raise BuildError('%s: starts or ends with a gap' % sid)
        count += sid in known
        end = start + len(values) - 1
        newest = end if newest is None else max(newest, end)
    if count < APP_MIN_SERIES:
        raise BuildError('only %d known series' % count)
    if newest > declared:
        raise BuildError('prices after "asOf"')
    if newest > this_month(today):
        raise BuildError('prices from the future')
    return data


# ---------- checks against the file already there ----------

def _prices_by_month(s):
    """{month index: price} of one series, without gaps (and without a
    value no app takes, such as a 0 written by an older script)."""
    start = parse_month(s['start'])
    return {start + i: v for i, v in enumerate(s['values'])
            if v is not None and _positive_number(v)}


def _check_revisions(sid, old, new):
    """(1) The months both files have. The World Bank corrects recent
    months by a few percent; a file that changes the past a lot is a
    broken file (or not the World Bank's)."""
    a, b = _prices_by_month(old), _prices_by_month(new)
    both = sorted(m for m in a if m in b)
    if not both:
        return
    ratios = [b[m] / a[m] for m in both]
    median = statistics.median(ratios)
    if not 0.9 <= median <= 1.1:
        raise BuildError('the published prices of "%s" would change %.3g-fold '
                         '(median of %d months)' % (sid, median, len(both)))
    for m, r in zip(both, ratios):
        if not 0.5 <= r <= 2:
            raise BuildError('the published price of "%s" for %s would change '
                             'from %s to %s' % (sid, month_text(m), a[m], b[m]))
    far = [m for m, r in zip(both, ratios) if not 0.75 <= r <= 1.33]
    lost = [m for m in a if m not in b]
    if len(far) + len(lost) > 3:
        raise BuildError('%d published months of "%s" would change by more '
                         'than a quarter or lose their price (first %s)'
                         % (len(far) + len(lost), sid,
                            month_text(min(far + lost))))


def _check_steps(sid, new, after, before):
    """(2) Every month of [new] after month [after]: at most MAX_STEP times,
    or 1/MAX_STEP of, the price before it. The first one is compared with
    [before], the last published (month, price), when there is one."""
    prev = None
    for m, v in sorted(_prices_by_month(new).items()):
        if m > after:
            ref = before if (before is not None and (prev is None or prev[0] <= after)) else prev
            if ref is not None and not ref[1] / MAX_STEP <= v <= ref[1] * MAX_STEP:
                raise BuildError('price of "%s" moves from %s (%s) to %s (%s); '
                                 'check by hand' % (sid, ref[1], month_text(ref[0]),
                                                    v, month_text(m)))
        prev = (m, v)


def check_against(old, new, today=None, accept_revisions=False):
    """Raises BuildError when [new] would be a step back from [old], the
    file already there, or does not fit with its prices: (1) the months both
    have may change only a little (skipped with [accept_revisions], for a
    real revision checked by hand) and (2) every new month moves at most
    three-fold from the month before, the last published one included."""
    try:
        old_as_of = parse_month(old['asOf'])
        old_series = old['series']
    except (KeyError, TypeError):
        raise BuildError('the existing output file is not a prices file; '
                         'delete it by hand if it should be replaced')
    # A file dated in a month that has not ended was never honest. Keeping
    # it would refuse every honest file after it ("older than"), so the new
    # file replaces it; its own rules (check_output) still apply.
    if old_as_of >= this_month(today):
        warn('the file already there is dated %s, a month that has not '
             'ended: it is replaced, not compared' % old['asOf'])
        return
    new_as_of = parse_month(new['asOf'])
    if new_as_of < old_as_of:
        raise BuildError('newest month %s is older than the %s already there'
                         % (new['asOf'], old['asOf']))
    if new_as_of > old_as_of + 6:
        raise BuildError('newest month jumps from %s to %s; check by hand'
                         % (old['asOf'], new['asOf']))
    for sid, o in old_series.items():
        n = new['series'].get(sid)
        if n is None:
            raise BuildError('series "%s" would disappear' % sid)
        if n['unit'] != o['unit']:
            raise BuildError('unit of "%s" changed from %s to %s'
                             % (sid, o['unit'], n['unit']))
        if parse_month(n['start']) > parse_month(o['start']):
            raise BuildError('series "%s" would start later' % sid)
        if (parse_month(n['start']) + len(n['values'])
                < parse_month(o['start']) + len(o['values'])):
            raise BuildError('series "%s" would end earlier' % sid)
        if not accept_revisions:
            _check_revisions(sid, o, n)
        published = _prices_by_month(o)
        last = max(published) if published else None
        _check_steps(sid, n, old_as_of if last is None else last,
                     None if last is None else (last, published[last]))
    for sid, n in new['series'].items():
        if sid not in old_series:  # a series new in this file
            _check_steps(sid, n, old_as_of, None)
    # A price that moves more than five-fold in a month is a broken file.
    for sid, n in new['series'].items():
        v = [x for x in n['values'][-3:] if x is not None]
        for a, b in zip(v, v[1:]):
            if b > a * 5 or b < a / 5:
                raise BuildError('price of "%s" jumps from %s to %s' % (sid, a, b))


def encode(data):
    """Compact, stable text: the same data always gives the same bytes."""
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'),
                      sort_keys=False) + '\n'


# ---------- what a run says ----------

def _summary(lines):
    """Adds lines to the page of a GitHub Actions run (GITHUB_STEP_SUMMARY),
    when the script runs there."""
    path = os.environ.get('GITHUB_STEP_SUMMARY')
    if path:
        with open(path, 'a', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')


def warn(text):
    print('warning: %s' % text, file=sys.stderr)
    _summary(['', '**Warning:** %s' % text])


def latest(s):
    """(month text, price) of the newest price of one series."""
    for i in range(len(s['values']) - 1, -1, -1):
        if s['values'][i] is not None:
            return month_text(parse_month(s['start']) + i), s['values'][i]
    return None


def report(old, new, error=None):
    """Prints the newest price of every series, published -> new, and the
    same as a table on the run's page; [error]: why the file was refused."""
    rows = []
    published = old.get('series') if isinstance(old, dict) else None
    for sid, n in new['series'].items():
        o = published.get(sid) if isinstance(published, dict) else None
        a = latest(o) if isinstance(o, dict) else None
        b = latest(n)
        rows.append((sid, '%s (%s)' % (a[1], a[0]) if a else '-',
                     '%s (%s)' % (b[1], b[0]) if b else '-'))
    print('newest prices, published -> new:')
    for sid, a, b in rows:
        print('  %s: %s -> %s' % (sid, a, b))
    lines = ['### prices.json to %s' % new['asOf'], '',
             '| series | published | new |', '|---|---|---|']
    lines += ['| %s | %s | %s |' % r for r in rows]
    if error:
        lines += ['', '**Refused:** %s. Nothing was published; the apps keep '
                  'the last good prices.' % error]
    _summary(lines)


# ---------- finding and downloading the current file ----------

def trusted_url(url):
    """True only for an https address on worldbank.org or one of its
    subdomains: the only place the file is taken from, also after a
    redirect (never plain http, another host, a user name or another port)."""
    try:
        parts = urllib.parse.urlsplit(url)
        host, port = parts.hostname, parts.port
    except ValueError:
        return False
    return (parts.scheme == 'https' and host is not None
            and (host == 'worldbank.org' or host.endswith('.worldbank.org'))
            and port in (None, 443) and parts.username is None
            and parts.password is None)


class TrustedRedirects(urllib.request.HTTPRedirectHandler):
    """Follows a redirect only to another trusted address (trusted_url)."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not trusted_url(newurl):
            raise BuildError('refusing a redirect from %s to %s'
                             % (req.full_url, newurl))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(TrustedRedirects)


def _get(url, limit):
    if not trusted_url(url):
        raise BuildError('refusing an address outside https://*.worldbank.org: '
                         + url)
    req = urllib.request.Request(url, headers={
        'User-Agent': USER_AGENT,
        'Accept': '*/*',
    })
    with OPENER.open(req, timeout=60) as resp:
        if resp.status != 200:
            raise BuildError('HTTP %s from %s' % (resp.status, url))
        if not trusted_url(resp.geturl()):
            raise BuildError('the answer came from %s, outside '
                             'https://*.worldbank.org' % resp.geturl())
        data = resp.read(limit + 1)
    if len(data) > limit:
        raise BuildError('answer from %s is larger than %d bytes' % (url, limit))
    return data


LINK_RE = re.compile(
    r'https://[A-Za-z0-9./_-]*worldbank\.org/[A-Za-z0-9./_%-]*'
    + re.escape(FILE_NAME))


def find_url():
    """The address of the current monthly file, and where it came from: the
    first link on the World Bank page that is on a World Bank host."""
    try:
        html = _get(PAGE_URL, 4 * 1024 * 1024).decode('utf-8', 'replace')
        found = LINK_RE.findall(html.replace('\\/', '/'))
        links = [u for u in found if trusted_url(u)]
        if links:
            return links[0], 'World Bank page'
        print('warning: no link to %s on a World Bank host on %s (%d elsewhere)'
              % (FILE_NAME, PAGE_URL, len(found)), file=sys.stderr)
    except Exception as e:  # network errors: use the last known address
        print('warning: could not read %s (%s)' % (PAGE_URL, e), file=sys.stderr)
    return LAST_KNOWN_URL, 'last known address'


def fetch():
    url, origin = find_url()
    print('downloading %s (%s)' % (url, origin))
    try:
        data = _get(url, MAX_DOWNLOAD)
    except BuildError:
        raise
    except Exception as e:
        raise BuildError('download failed: %s' % e)
    if data[:2] != b'PK':
        raise BuildError('the download is not an xlsx file (it starts with %r)'
                         % data[:20])
    return data


# ---------- main ----------

def _read_text(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise BuildError('cannot read %s (%s)' % (path, e))


def _read_old(path):
    """The file already published, as data."""
    try:
        return json.loads(_read_text(path))
    except ValueError:
        raise BuildError('the existing %s is not JSON; delete it by '
                         'hand if it should be replaced' % path)


def main(argv=None, today=None):
    """[today]: the date the checks use (default: now, UTC); for tests."""
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument('--xlsx', help='path of CMO-Historical-Data-Monthly.xlsx')
    src.add_argument('--fetch', action='store_true',
                     help='find and download the current file')
    src.add_argument('--print-url', action='store_true',
                     help='print the address --fetch would download, and stop')
    src.add_argument('--check', metavar='FILE',
                     help='only check a finished prices.json; nothing is written')
    p.add_argument('--out', help='path of prices.json to write')
    p.add_argument('--against', metavar='OLD',
                   help='with --check: the prices.json already published')
    p.add_argument('--accept-revisions', action='store_true',
                   help='the World Bank revised past months (checked by hand): '
                        'do not compare the months both files have')
    args = p.parse_args(argv)

    old = new = None
    try:
        if args.print_url:
            url, origin = find_url()
            print('%s (%s)' % (url, origin))
            return 0
        if args.check:
            if args.out:
                raise BuildError('--check writes nothing: leave out --out')
            text = _read_text(args.check)
            new = check_app_rules(text, today)
            check_output(new, today)
            if text != encode(new):
                raise BuildError('%s is not written the way this script '
                                 'writes prices.json' % args.check)
            if args.against:
                old = _read_old(args.against)
                check_against(old, new, today, args.accept_revisions)
            report(old, new)
            print('ok: %s passes every check (%d series, to %s)'
                  % (args.check, len(new['series']), new['asOf']))
            return 0
        if args.against:
            raise BuildError('--against is only for --check')
        if not args.out:
            raise BuildError('--out is needed')
        if args.fetch:
            raw = fetch()
        else:
            with open(args.xlsx, 'rb') as f:
                raw = f.read()
        new = build(raw, today)
        text = encode(new)
        check_app_rules(text, today)
        old_text = None
        if os.path.exists(args.out):
            old_text = _read_text(args.out)
            old = _read_old(args.out)
            check_against(old, new, today, args.accept_revisions)
        report(old, new)
        n = len(new['series'])
        if old_text == text:
            print('no change: %s is already up to date (%d series, to %s)'
                  % (args.out, n, new['asOf']))
            return 0
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        tmp = args.out + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        os.replace(tmp, args.out)
        print('wrote %s: %d series, to %s, %d bytes (built %s)'
              % (args.out, n, new['asOf'], len(text.encode('utf-8')),
                 datetime.date.today().isoformat()))
        return 0
    except BuildError as e:
        print('ERROR: %s' % e, file=sys.stderr)
        print('Nothing was written.', file=sys.stderr)
        if isinstance(new, dict) and isinstance(new.get('series'), dict):
            try:
                report(old, new, error=str(e))
            except Exception:  # a broken file: the error above says enough
                pass
        else:
            _summary(['', '**Refused:** %s. Nothing was published; the apps '
                      'keep the last good prices.' % e])
        return 1


if __name__ == '__main__':
    sys.exit(main())
