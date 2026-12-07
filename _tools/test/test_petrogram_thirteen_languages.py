#!/usr/bin/env python3
"""PetroGram is in thirteen languages since 7 December 2026 (Portuguese,
Turkish, Indonesian, Malay, German and Persian added to its seven).
Run: python3 -I -B _tools/test/test_petrogram_thirteen_languages.py

The site is built in a temporary copy of this folder (the PetroGram and
OreGram app folders must be there, as for build.py), so the real pages do
not change. Checks, in English, Azerbaijani and Russian:
- the band of numbers on the home page counts 14 languages across the apps
  (PetroGram's pt, ms and de are new to the site; tr, fa and id were
  already counted through Quran Guardians);
- PetroGram's languages tile, on the home page and on its own page, names
  thirteen languages and shows a chip and a word for each, in the app's
  order; OreGram's and Geo-Rulers' tiles still show their seven;
- PetroGram's page says thirteen languages in its description and lead,
  and Persian beside Arabic as right to left;
- PetroGram's privacy policy is still in seven languages (it is not
  translated into the new six).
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
PG_CODES = ['EN', 'AZ', 'RU', 'AR', 'ES', 'FR', '中文', 'PT', 'TR', 'ID', 'MS', 'DE', 'FA']
OLD_CODES = PG_CODES[:7]
THIRTEEN_H = {'en': 'Thirteen languages', 'az': 'On üç dil', 'ru': 'Тринадцать языков'}
SEVEN_H = {'en': 'Seven languages', 'az': 'Yeddi dil', 'ru': 'Семь языков'}
IN_THIRTEEN = {'en': 'in thirteen languages', 'az': 'on üç dildə', 'ru': 'на тринадцати языках'}
IN_SEVEN = {'en': 'in seven languages', 'az': 'yeddi dildə', 'ru': 'на семи языках'}
PERSIAN = {'en': 'Persian', 'az': 'fars', 'ru': 'персидск'}
RTL = {'en': 'right-to-left', 'az': 'sağdan sola', 'ru': 'справа налево'}
_WORK = None
COPY = None


def setUpModule():
    global _WORK, COPY
    _WORK = tempfile.TemporaryDirectory()
    COPY = Path(_WORK.name) / 'site'
    shutil.copytree(SITE, COPY, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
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


def panel(html, slug):
    """The home page's panel of one app."""
    start = html.index(f'id="panel-{slug}"')
    end = html.find('role="tabpanel"', start + 1)
    return html[start:end if end > 0 else len(html)]


def lang_tiles(html):
    """[(heading, chips, words)] of every languages tile in the html."""
    found = []
    for m in re.finditer(r'<div class="langs7"><div class="langword" data-words="([^"]*)">.*?<div class="chips">(.*?)</div>'
                         r'.*?<h4>(.*?)</h4>', html, re.S):
        chips = re.findall(r'<span class="chip[^"]*">([^<]*)</span>', m.group(2))
        found.append((m.group(3), chips, m.group(1).split('|')))
    return found


class HomePage(unittest.TestCase):
    def test_the_band_counts_14_languages(self):
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            self.assertIn('<span data-count="14">14</span>', html, l)
            self.assertNotIn('data-count="11"', html, l)

    def test_petrogram_panel_shows_thirteen_languages(self):
        for l, pre in PRE.items():
            tiles = lang_tiles(panel(read(pre + 'index.html'), 'petrogram'))
            self.assertEqual(len(tiles), 1, l)
            heading, chips, words = tiles[0]
            self.assertEqual(heading, THIRTEEN_H[l], l)
            self.assertEqual(chips, PG_CODES, l)
            self.assertEqual(len(words), len(chips), l)   # site.js lights chip i with word i

    def test_oregram_panel_keeps_its_seven(self):
        for l, pre in PRE.items():
            tiles = lang_tiles(panel(read(pre + 'index.html'), 'oregram'))
            self.assertEqual([(h, c) for h, c, _ in tiles], [(SEVEN_H[l], OLD_CODES)], l)


class PetroGramPage(unittest.TestCase):
    def test_description_and_lead_say_thirteen(self):
        for l, pre in PRE.items():
            html = read(pre + 'petrogram/index.html')
            desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
            self.assertIn(IN_THIRTEEN[l], desc, l)
            lead = re.search(r'<p class="lead[^"]*"[^>]*>(.*?)</p>', html, re.S).group(1)
            self.assertIn(IN_THIRTEEN[l], lead, l)
            self.assertNotIn(IN_SEVEN[l], lead, l)

    def test_languages_tile_shows_thirteen(self):
        for l, pre in PRE.items():
            tiles = lang_tiles(read(pre + 'petrogram/index.html'))
            self.assertEqual([(h, c) for h, c, _ in tiles], [(THIRTEEN_H[l], PG_CODES)], l)
            self.assertEqual(len(tiles[0][2]), 13, l)

    def test_persian_is_named_as_right_to_left(self):
        for l, pre in PRE.items():
            paras = re.findall(r'<p class="rv"[^>]*>([^<]*)</p>', read(pre + 'petrogram/index.html'))
            rtl = [p for p in paras if RTL[l] in p]
            self.assertEqual(len(rtl), 1, l)
            self.assertIn(PERSIAN[l], rtl[0], l)

    def test_privacy_policy_is_still_in_seven_languages(self):
        for l, pre in PRE.items():
            html = read(pre + 'petrogram/index.html')
            card = re.search(r'<span class="label">[^<]*</span><h3>[^<]*</h3><p>([^<]*)<a href="/' + re.escape(pre)
                             + r'petrogram/privacy/">', html).group(1)
            self.assertIn(IN_SEVEN[l], card, l)


class OtherApps(unittest.TestCase):
    def test_oregram_and_geo_rulers_pages_keep_their_seven(self):
        for l, pre in PRE.items():
            for slug in ('oregram', 'geo-rulers'):
                tiles = lang_tiles(read(pre + slug + '/index.html'))
                self.assertEqual([(h, c) for h, c, _ in tiles], [(SEVEN_H[l], OLD_CODES)], (l, slug))


if __name__ == '__main__':
    unittest.main()
