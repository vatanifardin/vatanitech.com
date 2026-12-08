#!/usr/bin/env python3
"""Petro-Rulers left the site on 6 December 2026: the app was never
released, and its tools became part of PetroGram's paid Pro tab.
Run: python3 -I -B _tools/test/test_petro_rulers_left_the_site.py

The site is built in a temporary copy of this folder (the PetroGram and
OreGram app folders must be there, as for build.py), so the real pages do
not change. Checks:
- the home page no longer shows Petro-Rulers (list of apps, panels, hero);
- PetroGram is App 01 and its tab is the one open at the start;
- the band of numbers shows 2,247 glossary terms;
- the old addresses /petro-rulers/, /petro-rulers/privacy/ and
  /petro-rulers/terms/ (and the same under /az/ and /ru/) are small pages,
  closed to search engines, that move on to PetroGram's page, privacy
  policy and terms of use in the same language, with a link as well;
- the sitemap and the website's privacy notice no longer name Petro-Rulers.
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
         'petro-rulers/terms/': 'petrogram/terms/'}
# What the old pages say, in each language.
SAYS = {'en': 'Petro-Rulers is now part of', 'az': 'Petro-Rulers indi', 'ru': 'Petro-Rulers теперь часть'}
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
        raise unittest.SkipTest('an app folder was not found: ' + run.stderr.strip()[-200:])
    assert run.returncode == 0, run.stderr[-2000:]


def tearDownModule():
    if _WORK:
        _WORK.cleanup()


def read(path):
    return (COPY / path).read_text(encoding='utf-8')


class HomePage(unittest.TestCase):
    def test_no_petro_rulers_in_the_list_the_panels_or_the_hero(self):
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            self.assertNotIn('Petro-Rulers', html, l)
            self.assertNotIn('petro-rulers', html, l)
            shapes = re.search(r'data-shapes="([^"]*)"', html).group(1).split(',')
            self.assertNotIn('tools', shapes, l)
            self.assertEqual(shapes[:3], ['mark', 'globe', 'drop'], l)

    def test_petrogram_is_app_01_and_open_at_the_start(self):
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            tabs = re.findall(r'<button class="tab"[^>]*id="tab-([a-z-]+)"[^>]*aria-selected="(true|false)"[^>]*>'
                              r'<span class="n">(\d\d)</span>', html)
            self.assertEqual(tabs[0], ('petrogram', 'true', '01'), l)
            self.assertEqual([s for s, on, _ in tabs if on == 'true'], ['petrogram'], l)
            self.assertEqual([n for _, _, n in tabs], [f'{i + 1:02d}' for i in range(len(tabs))], l)
            panels = re.findall(r'<div class="panel( off)?" role="tabpanel" id="panel-([a-z-]+)"', html)
            self.assertEqual(panels[0], ('', 'petrogram'), l)
            self.assertTrue(all(off for off, _ in panels[1:]), l)
            self.assertIn(f'<span id="count">01 / {len(tabs):02d}</span>', html, l)
        self.assertIn('App 01', read('petrogram/index.html'))

    def test_the_band_counts_2247_glossary_terms(self):
        shown = {'en': '2,247', 'az': '2247', 'ru': '2247'}
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            self.assertIn(f'<span data-count="2247">{shown[l]}</span>', html, l)
            self.assertNotIn('data-count="2230"', html, l)
            self.assertIn('<span data-count="17">17</span>', html, l)   # languages: 14 on 7 December 2026, 17 on 8 December (test_petrogram_languages.py)


class OldAddresses(unittest.TestCase):
    def test_each_old_page_leads_to_petrogram_in_its_language(self):
        for l, pre in PRE.items():
            for old, new in MOVED.items():
                html = read(pre + old + 'index.html')
                where = (l, old)
                target = f'/{pre}{new}'
                self.assertIn('<meta name="robots" content="noindex">', html, where)
                self.assertRegex(html, r'<meta http-equiv="refresh" content="\d+; url=' + re.escape(target) + '">', where)
                main = html[html.index('<main'):html.index('</main>')]
                self.assertIn(f'<a href="{target}">', main, where)
                self.assertIn(SAYS[l], main, where)
                self.assertIn('PetroGram Pro', main, where)
                self.assertIn(f'<html lang="{l}">', html, where)
                self.assertNotIn('rel="canonical"', html, where)

    def test_old_pages_are_not_in_the_sitemap(self):
        sitemap = read('sitemap.xml')
        self.assertNotIn('petro-rulers', sitemap)
        self.assertIn('/petrogram/', sitemap)

    def test_site_privacy_notice_no_longer_lists_petro_rulers(self):
        for l, pre in PRE.items():
            self.assertNotIn('petro-rulers', read(pre + 'privacy/index.html'), l)


if __name__ == '__main__':
    unittest.main()
