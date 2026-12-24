#!/usr/bin/env python3
"""The site shows exactly the languages the PetroGram app has, so the two
cannot drift apart again (thirteen on 7 December 2026 while the app already
had sixteen the next day).
Run: python3 -I -B _tools/test/test_petrogram_languages.py

The one place it reads PetroGram's languages from is the app itself:
languageMenuOrder in lib/strings.dart of the PetroGram folder (found as
build.py finds it: PETROGRAM_APP, or ~/Developer/petrogram, ~/petrogram).
Against that list it checks:
- PG_LANGS in _tools/build.py (the site's one list of them): the same codes
  in the same order, with a chip, a word and a name row (lname_<code>) each;
- the other apps' lists in APP_LANGS, against each app's own code, for every
  app folder that is on this computer (one that is not is left out);
- the built site, in English, Azerbaijani and Russian (built in a temporary
  copy, so the real pages do not change): PetroGram's languages tile on the
  home page and on its own page shows a chip and a word for every language
  and names each one, under the number word of that many; its page says that
  number in its description and lead; the band of numbers on the home page
  counts every language of all the apps once; OreGram's
  tiles show its sixteen; Persian is named beside Arabic as right to left;
  PetroGram's page says its privacy policy is in seven languages, and the
  policy page has seven.

When the app gets a new language, this test fails until the site has it:
add it to PG_LANGS and its name row, then the number words below and in
site_texts.py (pg_lang_h, pg_desc, pg_lead).
"""

import ast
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
# The heading of the languages tile and the words of the description and the
# lead, for each number of languages PetroGram has had.
NUMBER_WORDS = {
    16: {'en': ('Sixteen languages', 'in sixteen languages'),
         'az': ('On altı dil', 'on altı dildə'),
         'ru': ('Шестнадцать языков', 'на шестнадцати языках')},
}
# OreGram's tile: sixteen languages since 24 December 2026 (seven before).
ORE_H = {'en': 'Sixteen languages', 'az': 'On altı dil', 'ru': 'Шестнадцать языков'}
ORE_CHIPS = ['EN', 'AZ', 'RU', 'AR', 'ES', 'FR', '简体', 'PT', 'TR', 'ID', '日本語', 'DE', 'FA', '한국어', 'IT', '繁體']
IN_SEVEN = {'en': 'in seven languages', 'az': 'yeddi dildə', 'ru': 'на семи языках'}
PERSIAN = {'en': 'Persian', 'az': 'fars', 'ru': 'персидск'}
RTL = {'en': 'right-to-left', 'az': 'sağdan sola', 'ru': 'справа налево'}
# Where each other app keeps its list of languages: (file, pattern of the
# list). An enum lists bare names; a list of strings, quoted codes.
APP_LISTS = {
    # OreGram: the languages its menu offers.
    'oregram': ('lib/strings.dart', r'const List<AppLang> languageMenuOrder = \[([^\]]*)\]'),
    'marinegram': ('lib/i18n.dart', r'enum AppLang \{([^}]*)\}'),
    'quran-guardians': ('lib/strings.dart', r'const appLanguages = \[([^\]]*)\]'),
    'domino-freedom': ('lib/strings.dart', r'const languages = \[([^\]]*)\]'),
    # Bible Guardians: one file of texts for each language; Torah Guardians:
    # one entry of Strings.translations; Oghuz Legends: one column of the
    # game's table. See codes_of().
    'bible-guardians': ('lib/l10n/app_*.arb', r'app_(\w+)\.arb'),
    'torah-guardians': ('lib/strings.dart', r"^    '([a-z]{2})': Strings\._\("),
    'oghuz-legends': ('game/Assets/Localization/Source/strings.csv', r'\((\w+)\)'),
    # Agah (a program for Windows, not a Flutter app): one entry of its texts
    # for each language of its window.
    'agah': ('ui/strings.js', r"^([a-z]{2}): \{ "),
}
# The folder's name, where it is not the app's address name.
FOLDERS = {'bible-guardians': 'bible_app', 'torah-guardians': 'torah_app', 'agah': 'agah-repo'}


def app_folder(folder, env=None):
    places = [Path.home() / 'Developer' / folder, Path.home() / folder, SITE.parent / folder]
    if env and os.environ.get(env):
        places = [Path(os.environ[env]).expanduser()]
    return next((p for p in places if any((p / d).is_dir() for d in ('lib', 'game', 'ui'))), None)


PETROGRAM = app_folder('petrogram', 'PETROGRAM_APP')


def codes_in(text):
    """The language codes of a Dart enum body or list: 'en, az' or "'en', 'az'"
    (zhHant, OreGram's Traditional Chinese, is one code)."""
    return re.findall(r'[a-z]{2,3}(?:[A-Z][a-z]+)?', re.sub(r'//[^\n]*', '', text).replace('AppLang.', ''))


def codes_of(slug, folder, file, pattern):
    """The languages of an app other than PetroGram, or None when its folder has no such file."""
    if '*' in file:
        return [re.search(pattern, p.name).group(1) for p in folder.glob(file)] or None
    if not (folder / file).is_file():
        return None
    text = (folder / file).read_text(encoding='utf-8-sig')
    if slug == 'oghuz-legends':
        return re.findall(pattern, text.split('\n', 1)[0])
    if slug in ('torah-guardians', 'agah'):
        return re.findall(pattern, text, re.M)
    body = re.search(pattern, text)
    return codes_in(body.group(1)) if body else []


def app_languages():
    """PetroGram's languages, in the order of its languageMenuOrder."""
    dart = (PETROGRAM / 'lib' / 'strings.dart').read_text(encoding='utf-8')
    body = re.search(r'const List<AppLang> languageMenuOrder = \[(.*?)\];', dart, re.S).group(1)
    return re.findall(r'AppLang\.([a-z]+)', re.sub(r'//[^\n]*', '', body))


def build_lists():
    """PG_LANGS and APP_LANGS as _tools/build.py writes them (read, not run:
    running build.py builds the site)."""
    tree = ast.parse((SITE / '_tools' / 'build.py').read_text(encoding='utf-8'))
    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            found[node.targets[0].id] = node.value
    pg = ast.literal_eval(found['PG_LANGS'])
    names = {'PG_CODES': [c for c, _, _ in pg], 'ORE_CODES': ast.literal_eval(found['ORE_CODES'])}
    apps = {ast.literal_eval(k): (names[v.id] if isinstance(v, ast.Name) else ast.literal_eval(v))
            for k, v in zip(found['APP_LANGS'].keys, found['APP_LANGS'].values)}
    return pg, apps


def site_texts():
    space = {}
    exec((SITE / '_tools' / 'site_texts.py').read_text(encoding='utf-8'), space)
    return space['TX']


_WORK = None
COPY = None


def setUpModule():
    global _WORK, COPY
    if PETROGRAM is None:
        raise unittest.SkipTest('the PetroGram app folder was not found (PETROGRAM_APP)')
    _WORK = tempfile.TemporaryDirectory()
    COPY = Path(_WORK.name) / 'site'
    shutil.copytree(SITE, COPY, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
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


def panel(html, slug):
    """The home page's panel of one app."""
    start = html.index(f'id="panel-{slug}"')
    end = html.find('role="tabpanel"', start + 1)
    return html[start:end if end > 0 else len(html)]


def lang_tiles(html):
    """[(heading, chips, words, text)] of every languages tile in the html."""
    found = []
    for m in re.finditer(r'<div class="langs7"><div class="langword" data-words="([^"]*)">.*?<div class="chips">(.*?)</div>'
                         r'.*?<h[34]>(.*?)</h[34]><p>(.*?)</p>', html, re.S):
        chips = re.findall(r'<span class="chip[^"]*">([^<]*)</span>', m.group(2))
        found.append((m.group(3), chips, m.group(1).split('|'), m.group(4)))
    return found


class TheListsMatchTheApps(unittest.TestCase):
    def test_pg_langs_is_the_apps_list(self):
        pg, apps = build_lists()
        app = app_languages()
        self.assertGreaterEqual(len(app), 7)
        self.assertEqual([c for c, _, _ in pg], app, 'PG_LANGS in build.py is not languageMenuOrder of the app')
        self.assertEqual(apps['petrogram'], app)
        for code, chip, word in pg:
            self.assertTrue(chip and word and '|' not in word, code)
        self.assertEqual(len({chip for _, chip, _ in pg}), len(pg), 'two languages share a chip')

    def test_every_language_has_its_name_and_its_number_words(self):
        tx = site_texts()
        app = app_languages()
        for code in app:
            self.assertIn('lname_' + code, tx, code)
        self.assertIn(len(app), NUMBER_WORDS, f'PetroGram has {len(app)} languages: add their number words here '
                      'and in site_texts.py (pg_lang_h, pg_desc, pg_lead)')

    def test_the_other_apps_lists(self):
        _, apps = build_lists()
        self.assertEqual(set(apps) - {'petrogram'}, set(APP_LISTS))
        for slug, (file, pattern) in APP_LISTS.items():
            folder = app_folder(FOLDERS.get(slug, slug))
            codes = codes_of(slug, folder, file, pattern) if folder else None
            if codes is None:
                continue   # that app is not on this computer
            with self.subTest(slug):
                self.assertTrue(codes, f'{slug}: no list of languages in {file}')
                self.assertEqual(sorted(codes), sorted(apps[slug]), slug)


class HomePage(unittest.TestCase):
    def test_the_band_counts_every_language_once(self):
        _, apps = build_lists()
        total = len(set().union(*apps.values()))
        self.assertGreaterEqual(total, len(app_languages()))
        for l, pre in PRE.items():
            html = read(pre + 'index.html')
            self.assertIn(f'<span data-count="{total}">{total}</span>', html, l)

    def test_petrogram_panel_shows_all_its_languages(self):
        self.check_tile(lambda pre: panel(read(pre + 'index.html'), 'petrogram'))

    def test_oregram_panel_shows_its_sixteen(self):
        for l, pre in PRE.items():
            tiles = lang_tiles(panel(read(pre + 'index.html'), 'oregram'))
            self.assertEqual([(h, c) for h, c, _, _ in tiles], [(ORE_H[l], ORE_CHIPS)], l)

    def check_tile(self, html_of):
        pg, _ = build_lists()
        tx = site_texts()
        app = app_languages()
        for i, (l, pre) in enumerate(PRE.items()):
            tiles = lang_tiles(html_of(pre))
            self.assertEqual(len(tiles), 1, l)
            heading, chips, words, text = tiles[0]
            self.assertEqual(heading, NUMBER_WORDS[len(app)][l][0], l)
            self.assertEqual(chips, [chip for _, chip, _ in pg], l)
            self.assertEqual(len(chips), len(app), l)
            self.assertEqual(len(words), len(chips), l)   # site.js lights chip i with word i
            low = text.lower()
            for code in app:
                self.assertIn(tx['lname_' + code][i].lower(), low, (l, code))


class PetroGramPage(unittest.TestCase):
    def test_description_and_lead_give_the_number(self):
        n = len(app_languages())
        for l, pre in PRE.items():
            html = read(pre + 'petrogram/index.html')
            desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
            self.assertIn(NUMBER_WORDS[n][l][1], desc, l)
            lead = re.search(r'<p class="lead[^"]*"[^>]*>(.*?)</p>', html, re.S).group(1)
            self.assertIn(NUMBER_WORDS[n][l][1], lead, l)

    def test_languages_tile_shows_all_of_them(self):
        HomePage.check_tile(self, lambda pre: read(pre + 'petrogram/index.html'))

    def test_persian_is_named_as_right_to_left(self):
        for l, pre in PRE.items():
            paras = re.findall(r'<p class="rv"[^>]*>([^<]*)</p>', read(pre + 'petrogram/index.html'))
            rtl = [p for p in paras if RTL[l] in p]
            self.assertEqual(len(rtl), 1, l)
            self.assertIn(PERSIAN[l], rtl[0], l)

    def test_privacy_policy_in_as_many_languages_as_the_page_says(self):
        policy = read('petrogram/privacy/index.html')
        self.assertEqual(len(re.findall(r'<section id="\w+"', policy)), 7, 'the privacy policy is no longer in seven '
                         'languages: change prv_p in site_texts.py and this test')
        for l, pre in PRE.items():
            html = read(pre + 'petrogram/index.html')
            card = re.search(r'<span class="label">[^<]*</span><h3>[^<]*</h3><p>([^<]*)<a href="/' + re.escape(pre)
                             + r'petrogram/privacy/">', html).group(1)
            self.assertIn(IN_SEVEN[l], card, l)


class OtherApps(unittest.TestCase):
    def test_oregrams_page_shows_its_sixteen(self):
        _, apps = build_lists()
        for l, pre in PRE.items():
            html = read(pre + 'oregram/index.html')
            tiles = lang_tiles(html)
            self.assertEqual([(h, c) for h, c, _, _ in tiles], [(ORE_H[l], ORE_CHIPS)], l)
            # one chip and one word for each language of the app's menu
            self.assertEqual((len(tiles[0][1]), len(tiles[0][2])), (len(apps['oregram']),) * 2, l)
            for part in (r'<meta name="description" content="([^"]*)"', r'<p class="lead[^"]*"[^>]*>(.*?)</p>'):
                self.assertIn(NUMBER_WORDS[16][l][1], re.search(part, html, re.S).group(1), (l, part))


if __name__ == '__main__':
    unittest.main()
