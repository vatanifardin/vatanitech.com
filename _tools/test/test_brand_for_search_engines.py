#!/usr/bin/env python3
"""So that Google knows "Vatani Tech" as a name (it changed searches to
"Watani Tech"), 6 December 2026.
Run: python3 -I -B _tools/test/test_brand_for_search_engines.py

The site is built in a temporary copy of this folder (the folder of the
apps' privacy policies must be there, as for build.py), so the real pages do
not change. Checks:
- the home page of each language (/, /az/, /ru/) says who the studio is in
  schema.org JSON-LD (Organization and WebSite), valid JSON, the same in
  every language, with a logo of at least 112 x 112 that is on the site;
  apart from these and the apps' pages, no page has such data;
- each app's page says what the app is (one MobileApplication,
  SoftwareApplication or VideoGame), with no rating, download link or price;
- every page names the site in og:site_name;
- the home page's heading (h1) shows the name "Vatani Tech";
- each home page links to PetroGram's page in its own language;
- every address of the sitemap has a <lastmod> day, never after today; a
  second build changes no day, and a damaged or future day becomes today.
"""

import datetime
import html
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}
APPS = ['agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'marinegram', 'oghuz-legends',
        'oregram', 'petrogram', 'quran-guardians', 'torah-guardians']
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
_WORK = None
COPY = None


def build():
    run = subprocess.run([sys.executable, '-I', '-B', str(COPY / '_tools' / 'build.py')], cwd=COPY,
                         env=dict(os.environ), capture_output=True, text=True, encoding='utf-8')
    if run.returncode and 'folder not found' in run.stderr:
        raise unittest.SkipTest('a folder the build needs was not found: ' + run.stderr.strip()[-200:])
    assert run.returncode == 0, run.stderr[-2000:]


def setUpModule():
    global _WORK, COPY
    _WORK = tempfile.TemporaryDirectory()
    COPY = Path(_WORK.name) / 'site'
    shutil.copytree(SITE, COPY, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
    build()


def tearDownModule():
    if _WORK:
        _WORK.cleanup()


def read(rel):
    return (COPY / rel).read_text(encoding='utf-8')


def home(lang):
    return read(PRE[lang] + 'index.html')


def graph(lang):
    found = LD.findall(home(lang))
    assert len(found) == 1, (lang, len(found))
    data = json.loads(found[0])
    return data, {node['@type']: node for node in data['@graph']}


def lastmods():
    rows = re.findall(r'<url>(.*?)</url>', read('sitemap.xml'))
    return {re.search(r'<loc>(.*?)</loc>', r).group(1): r for r in rows}


class BrandForSearchEnginesTest(unittest.TestCase):
    def test_home_pages_say_who_the_studio_is(self):
        first = None
        for lang in PRE:
            data, nodes = graph(lang)
            self.assertEqual(data['@context'], 'https://schema.org')
            self.assertEqual(set(nodes), {'Organization', 'WebSite'})
            org, site = nodes['Organization'], nodes['WebSite']
            self.assertEqual(org['name'], 'Vatani Tech')
            self.assertEqual(org['legalName'], 'Vatani Tech LLC')
            self.assertEqual(org['contactPoint'], {'@type': 'ContactPoint', 'contactType': 'customer support', 'email': 'support@vatanitech.com'})
            self.assertEqual(org['url'], 'https://vatanitech.com/')
            self.assertEqual(org['email'], 'support@vatanitech.com')
            self.assertEqual(org['founder'], {'@type': 'Person', 'name': 'Fardin Vatani', 'sameAs': [
                'https://www.linkedin.com/in/fardin-vatani', 'https://github.com/vatanifardin']})
            self.assertEqual(org['address'], {'@type': 'PostalAddress', 'addressCountry': 'AZ'})
            self.assertEqual(org['sameAs'], ['https://www.linkedin.com/company/vatani-tech/'])
            self.assertEqual(site['name'], 'Vatani Tech')
            self.assertEqual(site['url'], 'https://vatanitech.com/')
            self.assertEqual(site['publisher'], {'@id': org['@id']})
            first = first or data
            self.assertEqual(data, first, lang)   # the same studio in every language

    def test_logo_is_a_square_png_of_at_least_112(self):
        logo = graph('en')[1]['Organization']['logo']
        self.assertEqual(logo['@type'], 'ImageObject')
        self.assertTrue(logo['url'].startswith('https://vatanitech.com/'))
        png = (COPY / logo['url'].split('vatanitech.com/', 1)[1]).read_bytes()
        self.assertEqual(png[:8], b'\x89PNG\r\n\x1a\n')
        width, height = struct.unpack('>II', png[16:24])
        self.assertEqual((width, height), (logo['width'], logo['height']))
        self.assertEqual(width, height)
        self.assertGreaterEqual(width, 112)

    def test_the_data_cannot_end_its_script_early(self):
        for lang in PRE:
            self.assertNotIn('</', LD.findall(home(lang))[0])

    def test_each_app_says_what_it_is(self):
        kinds = {'agah': 'SoftwareApplication', 'azphalt': 'VideoGame', 'domino-freedom': 'VideoGame', 'oghuz-legends': 'VideoGame'}
        allowed = {'@context', '@type', '@id', 'name', 'description', 'url', 'image', 'applicationCategory', 'operatingSystem',
                   'creativeWorkStatus', 'publisher', 'gamePlatform', 'inLanguage'}
        for app in APPS:
            for lang in PRE:
                text = read(f'{PRE[lang]}{app}/index.html')
                found = LD.findall(text)
                self.assertEqual(len(found), 1, (app, lang))
                self.assertNotIn('</', found[0])
                data = json.loads(found[0])
                self.assertEqual(data['@type'], kinds.get(app, 'MobileApplication'), app)
                self.assertEqual(data['url'], f'https://vatanitech.com/{PRE[lang]}{app}/')
                self.assertEqual(data['description'], html.unescape(re.search(r'<meta name="description" content="([^"]*)"', text).group(1)))
                self.assertIn(data['name'], re.search(r'<title>(.*?)</title>', text).group(1))
                self.assertEqual(data['operatingSystem'], 'Windows' if app in ('agah', 'azphalt') else 'Android, iOS')
                self.assertTrue((COPY / data['image'].split('vatanitech.com/', 1)[1]).is_file(), app)
                # Only facts that exist: no aggregateRating, review, offers,
                # downloadUrl or installUrl before an app is in a store.
                self.assertLessEqual(set(data), allowed, app)

    def test_each_app_has_a_title_and_description_that_say_what_it_is(self):
        for lang in PRE:
            seen = set()
            for app in APPS:
                text = read(f'{PRE[lang]}{app}/index.html')
                title = html.unescape(re.search(r'<title>(.*?)</title>', text).group(1))
                desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', text).group(1))
                self.assertRegex(title, r'^[^:]+: .+ · Vatani Tech$')
                self.assertLessEqual(len(title), 65, title)          # longer ones are cut in Google's results
                self.assertTrue(80 <= len(desc) <= 170, (len(desc), desc))
                seen.add(title)
            self.assertEqual(len(seen), len(APPS), lang)

    def test_only_the_home_pages_and_the_apps_pages_have_it(self):
        homes = {PRE[l] + x for l in PRE for x in ['index.html'] + [f'{a}/index.html' for a in APPS]}
        for path in COPY.rglob('*.html'):
            rel = str(path.relative_to(COPY)).replace('\\', '/')
            if rel not in homes:
                self.assertNotIn('application/ld+json', path.read_text(encoding='utf-8'), rel)

    def test_every_page_names_the_site(self):
        pages = list(COPY.rglob('index.html')) + list(COPY.rglob('404.html'))
        self.assertGreaterEqual(len(pages), 75)
        for path in pages:
            text = path.read_text(encoding='utf-8')
            self.assertEqual(text.count('<meta property="og:site_name" content="Vatani Tech">'), 1, path)

    def test_the_heading_shows_the_name(self):
        for lang in PRE:
            h1 = re.search(r'<h1[^>]*>(.*?)</h1>', home(lang), re.S).group(1)
            self.assertIn('Vatani Tech', re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h1)), lang)

    def test_each_home_page_links_to_its_petrogram_page(self):
        for lang in PRE:
            self.assertIn(f'href="/{PRE[lang]}petrogram/"', home(lang), lang)

    def test_every_sitemap_address_has_a_day(self):
        today = datetime.date.today().isoformat()
        rows = lastmods()
        self.assertGreaterEqual(len(rows), 51)   # 63 until Geo-Rulers' 12 pages left (23 December 2026)
        for loc, row in rows.items():
            day = re.fullmatch(r'<loc>[^<]*</loc><lastmod>(\d{4}-\d{2}-\d{2})</lastmod>(<xhtml:link [^>]*/>)+', row)
            self.assertTrue(day, loc)
            self.assertLessEqual(day.group(1), today, loc)

    def test_a_second_build_keeps_the_days_and_mends_bad_ones(self):
        today = datetime.date.today().isoformat()
        before = lastmods()
        store = COPY / '_tools' / 'lastmod.json'
        known = json.loads(store.read_text(encoding='utf-8'))
        known['/marinegram/'][1] = '2999-01-01'   # the clock was far ahead
        known['/oregram/'] = 'damaged'
        store.write_text(json.dumps(known), encoding='utf-8')
        build()
        after = lastmods()
        self.assertEqual(set(after), set(before))
        for loc in after:
            if loc.endswith(('.com/marinegram/', '.com/oregram/')):
                self.assertIn(f'<lastmod>{today}</lastmod>', after[loc], loc)
            else:
                self.assertEqual(after[loc], before[loc], loc)


if __name__ == '__main__':
    unittest.main()
