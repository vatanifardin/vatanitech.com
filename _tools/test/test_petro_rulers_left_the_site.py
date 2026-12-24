#!/usr/bin/env python3
"""Two apps left the site before they were released: Petro-Rulers on
6 December 2026 (its tools became part of PetroGram's paid Pro tab) and
Geo-Rulers on 23 December 2026 (no longer planned).
Run: python3 -I -B _tools/test/test_petro_rulers_left_the_site.py

The site is built in a temporary copy of this folder (the folder of the
apps' privacy policies must be there, as for build.py), so the real pages do
not change. Checks:
- the home page no longer shows either app (list of apps, panels, hero);
- the apps are the owner's list, in the order of the alphabet (24 December
  2026);
- the first app is App 01 and its tab is the one open at the start;
- the band of numbers shows 2,247 glossary terms;
- the old addresses under /petro-rulers/ and /geo-rulers/ (and the same
  under /az/ and /ru/) are small pages, closed to search engines, that move
  on to PetroGram's or OreGram's pages in the same language, with a link as
  well;
- the sitemap and the website's privacy notice name neither app;
- the price file the apps read (geo-rulers/data/prices.json) is still there.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}
MOVED = {'petro-rulers/': 'petrogram/', 'petro-rulers/privacy/': 'petrogram/privacy/',
         'petro-rulers/terms/': 'petrogram/terms/',
         'geo-rulers/': 'oregram/', 'geo-rulers/privacy/': 'oregram/privacy/',
         'geo-rulers/terms/': 'oregram/terms/', 'geo-rulers/delete-account/': 'oregram/'}
# What the old pages say, in each language: how the text begins, and the app it leads to.
SAYS = {'petro-rulers': {'en': ('Petro-Rulers is now part of', 'PetroGram Pro'), 'az': ('Petro-Rulers indi', 'PetroGram Pro'),
                         'ru': ('Petro-Rulers теперь часть', 'PetroGram Pro')},
        'geo-rulers': {'en': ('Geo-Rulers was never released', 'OreGram'), 'az': ('Geo-Rulers heç vaxt buraxılmadı', 'OreGram'),
                       'ru': ('Geo-Rulers так и не вышло', 'OreGram')}}
# The apps on the home page (owner, 23 December 2026; on 24 December 2026
# Domino Global left, there is only Domino Freedom, and Agah came), in the
# order of the alphabet (owner, 24 December 2026).
APPS = ['agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'marinegram', 'oghuz-legends',
        'oregram', 'petrogram', 'quran-guardians', 'torah-guardians']
_WORK = None
COPY = None


def setUpModule():
    global _WORK, COPY
    _WORK = tempfile.TemporaryDirectory()
    COPY = Path(_WORK.name) / 'site'
    shutil.copytree(SITE, COPY, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
    # The old pages are removed first: a page the build no longer writes
    # makes the test fail instead of passing on the copy in the repository.
    for pre in PRE.values():
        for old in MOVED:
            (COPY / pre / old / 'index.html').unlink()
    run = subprocess.run([sys.executable, '-I', '-B', str(COPY / '_tools' / 'build.py')], cwd=COPY,
                         env=dict(os.environ), capture_output=True, text=True, encoding='utf-8')
    if run.returncode and 'folder not found' in run.stderr:
        raise unittest.SkipTest('a folder the build needs was not found: ' + run.stderr.strip()[-200:])
    assert run.returncode == 0, run.stderr[-2000:]


def tearDownModule():
    if _WORK:
        _WORK.cleanup()


def read(path):
    return (COPY / path).read_text(encoding='utf-8')


class HomePage(unittest.TestCase):
    def test_neither_app_is_in_the_list_the_panels_or_the_hero(self):
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            for word in ('Petro-Rulers', 'petro-rulers', 'Geo-Rulers', 'geo-rulers'):
                self.assertNotIn(word, html, (l, word))
            shapes = re.search(r'data-shapes="([^"]*)"', html).group(1).split(',')
            self.assertEqual(shapes[:3], ['mark', 'globe', 'drop'], l)
            self.assertEqual(len(shapes), len(APPS) + 2, l)     # the logo, the Earth and a shape for each app
            hero = read('assets/hero.js')
            makers = hero[hero.index('const makers = {'):hero.index('const spin = {')]
            for shape in shapes:
                self.assertRegex(makers, r'\b' + shape + r':', (l, shape))

    def test_the_first_app_is_app_01_and_open_at_the_start(self):
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            tabs = re.findall(r'<button class="tab"[^>]*id="tab-([a-z-]+)"[^>]*aria-selected="(true|false)"[^>]*>'
                              r'<span class="n">(\d\d)</span>', html)
            self.assertEqual(tabs[0], (APPS[0], 'true', '01'), l)
            self.assertEqual([s for s, _, _ in tabs], APPS, l)
            self.assertEqual([s for s, on, _ in tabs if on == 'true'], [APPS[0]], l)
            self.assertEqual([n for _, _, n in tabs], [f'{i + 1:02d}' for i in range(len(tabs))], l)
            panels = re.findall(r'<div class="panel( off)?" role="tabpanel" id="panel-([a-z-]+)"', html)
            self.assertEqual(panels[0], ('', APPS[0]), l)
            self.assertTrue(all(off for off, _ in panels[1:]), l)
            self.assertIn(f'<span id="count">01 / {len(tabs):02d}</span>', html, l)
        self.assertIn(f'App {APPS.index("petrogram") + 1:02d}', read('petrogram/index.html'))
        self.assertEqual(APPS, sorted(APPS, key=lambda s: s.replace('-', ' ')))

    def test_the_band_counts_2247_glossary_terms(self):
        shown = {'en': '2,247', 'az': '2247', 'ru': '2247'}
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            self.assertIn(f'<span data-count="2247">{shown[l]}</span>', html, l)
            self.assertNotIn('data-count="2230"', html, l)
            self.assertIn('<span data-count="25">25</span>', html, l)   # languages: 17 on 8 December 2026, 23 on 23 December, 25 on 24 December (test_petrogram_languages.py)
            self.assertIn(f'<span data-count="{len(APPS)}">{len(APPS)}</span>', html, l)


class OldAddresses(unittest.TestCase):
    def test_each_old_page_leads_on_in_its_language(self):
        for l, pre in PRE.items():
            for old, new in MOVED.items():
                html = read(pre + old + 'index.html')
                where = (l, old)
                target = f'/{pre}{new}'
                self.assertIn('<meta name="robots" content="noindex">', html, where)
                self.assertRegex(html, r'<meta http-equiv="refresh" content="\d+; url=' + re.escape(target) + '">', where)
                main = html[html.index('<main'):html.index('</main>')]
                self.assertIn(f'<a href="{target}">', main, where)
                for words in SAYS[old.split('/')[0]][l]:
                    self.assertIn(words, main, where)
                self.assertIn(f'<html lang="{l}">', html, where)
                self.assertNotIn('rel="canonical"', html, where)

    def test_old_pages_are_not_in_the_sitemap(self):
        sitemap = read('sitemap.xml')
        self.assertNotIn('petro-rulers', sitemap)
        self.assertNotIn('geo-rulers', sitemap)
        self.assertIn('/petrogram/', sitemap)

    def test_site_privacy_notice_lists_neither(self):
        for l, pre in PRE.items():
            self.assertNotIn('petro-rulers', read(pre + 'privacy/index.html'), l)
            self.assertNotIn('geo-rulers', read(pre + 'privacy/index.html'), l)

    def test_the_price_file_stays(self):
        self.assertEqual(read('geo-rulers/data/prices.json'), read('oregram/data/prices.json'))


if __name__ == '__main__':
    unittest.main()
