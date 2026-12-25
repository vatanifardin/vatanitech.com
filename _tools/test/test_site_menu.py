#!/usr/bin/env python3
"""The menu with the map of the whole site (owner, 25 December 2026): on
every page, in the page's own language, with every page of the sitemap and
every app's download; and the download part of each app's page, which links
to no store before the app is in it.
Run: python3 -I -B _tools/test/test_site_menu.py

It reads the built pages in this folder; nothing is built.
"""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}
APPS = ['agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'marinegram', 'oghuz-legends',
        'oregram', 'petrogram', 'quran-guardians', 'torah-guardians']
STORES = {'azphalt': ['Steam'], 'agah': ['Windows']}      # the others: both phone stores
SOON = {'en': 'Coming soon', 'az': 'Tezliklə', 'ru': 'Скоро'}


def menu_of(html):
    found = re.findall(r'<nav class="menu-box".*?</nav><!-- menu -->', html, re.S)
    assert len(found) == 1, len(found)
    return found[0]


class SiteMenu(unittest.TestCase):
    def test_every_page_has_the_whole_map_in_its_language(self):
        sitemap = (SITE / 'sitemap.xml').read_text(encoding='utf-8')
        paths = re.findall(r'<loc>https://vatanitech\.com(/[^<]*)</loc>', sitemap)
        want = {l: {p for p in paths if (re.match(r'/(az|ru)/', p) or ['', 'en'])[1] == l} for l in PRE}
        self.assertGreater(len(want['en']), 40)
        n = 0
        for p in SITE.rglob('*.html'):
            if any(x.startswith(('.', '_')) for x in p.relative_to(SITE).parts):
                continue
            html = p.read_text(encoding='utf-8')
            if '<html lang=' not in html:
                continue        # Google's check file, not a page
            n += 1
            lang = re.search(r'<html lang="(\w+)"', html).group(1)
            links = re.findall(r'href="(/[^"#]*)"', menu_of(html))
            self.assertEqual(set(links), want[lang], p.relative_to(SITE))
        self.assertGreater(n, 140)

    def test_the_page_being_read_is_marked_and_its_app_open(self):
        for path, app in (('petrogram/hydrostatic-pressure/', 'PetroGram'), ('marinegram/terms/', 'MarineGram'), ('policies/', None)):
            for pre in PRE.values():
                menu = menu_of((SITE / pre / path / 'index.html').read_text(encoding='utf-8'))
                self.assertEqual(re.findall(r'href="([^"]*)" aria-current="page"', menu), [f'/{pre}{path}'])
                opened = re.findall(r'<details class="m-app"[^>]* open><summary><img[^>]*><span lang="en">([^<]*)', menu)
                self.assertEqual(opened, [app] if app else [])

    def test_every_app_says_where_it_will_be(self):
        for lang, pre in PRE.items():
            home = menu_of((SITE / pre / 'index.html').read_text(encoding='utf-8'))
            for app in APPS:
                self.assertIn(f'href="/{pre}{app}/#download"', home, (lang, app))
                html = (SITE / pre / app / 'index.html').read_text(encoding='utf-8')
                part = html[html.index('id="download"'):]
                part = part[:part.index('</section>')]
                names = re.findall(r'<b lang="en">([^<]*)</b>', part)
                self.assertEqual(names, STORES.get(app, ['App Store', 'Google Play']), (lang, app))
                # Not released: a box and no link. On the day an app is out,
                # its store has an address (STORES in build.py): leave that
                # app out of the checks below.
                self.assertEqual(part.count('<div class="store wait">'), len(names), (lang, app))
                self.assertEqual(part.count(SOON[lang] + '</small>'), len(names), (lang, app))
                self.assertNotIn('<a class="store"', part, (lang, app))
                self.assertNotRegex(html, r'href="https?://[^"]*(apps\.apple|play\.google|steampowered)', (lang, app))


if __name__ == '__main__':
    unittest.main()
