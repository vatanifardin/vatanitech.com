#!/usr/bin/env python3
"""The site after 24 December 2026 (owner): Domino Global is gone, Agah is on
the home page, and Agah and Azphalt each have a page in the three languages,
with a privacy policy and terms of use of their own. The four apps that have
neither yet must not lead to a page that does not exist. Also here: every page starts with the
link that skips to its content, says what a shared link shows, and the
moving picture named for each app exists in assets/hero.js.
Run: python3 -I -B _tools/test/test_agah_and_azphalt_pages.py

It reads the built pages in this folder; nothing is built.
"""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}
# The pages of 24 December 2026 (the last four got theirs so that every app
# on the home page has one to discover). Agah and Azphalt have a privacy
# policy and terms of use (terms: _tools/solo_texts_pc.py); the other four
# have a privacy policy and no terms of use yet (NO_TERMS in build.py).
NEW = ('agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'oghuz-legends', 'torah-guardians')
WRITTEN = {'agah': 'Agah', 'azphalt': 'Azphalt'}
NOT_WRITTEN = tuple(s for s in NEW if s not in WRITTEN)
# What each policy must go on saying while it is true of the program: the
# one use of the internet (Agah) or none at all (Azphalt).
SAYS = {
    ('agah', 'privacy'): {'en': 'huggingface.co', 'az': 'huggingface.co', 'ru': 'huggingface.co'},
    ('agah', 'terms'): {'en': 'read the source page yourself', 'az': 'mənbə səhifəni özünüz oxuyun', 'ru': 'прочитайте страницу источника сами'},
    ('azphalt', 'privacy'): {'en': 'does not use the internet', 'az': 'internetdən istifadə etmir', 'ru': 'не использует интернет'},
    ('azphalt', 'terms'): {'en': 'OpenStreetMap contributors', 'az': 'OpenStreetMap contributors', 'ru': 'OpenStreetMap contributors'},
}
WORDS = {'en': 'Technical support', 'az': 'Texniki dəstək', 'ru': 'Техническая поддержка'}


def pages():
    for p in SITE.rglob('*.html'):
        if any(x.startswith(('.', '_')) for x in p.relative_to(SITE).parts):
            continue
        html = p.read_text(encoding='utf-8')
        if '<html lang=' in html:        # not Google's check file
            yield p.relative_to(SITE).as_posix(), html


class DominoGlobalLeft(unittest.TestCase):
    def test_no_page_names_it(self):
        for name, html in pages():
            self.assertNotRegex(html, r'(?i)domino[- ]global', name)
        self.assertNotRegex((SITE / 'sitemap.xml').read_text(encoding='utf-8'), r'(?i)domino-global')
        for f in ('assets/hero.js', 'assets/site.js', 'assets/site.css'):
            self.assertNotRegex((SITE / f).read_text(encoding='utf-8'), r'(?i)domino[- ]global|makeBelt', f)

    def test_domino_freedom_stays(self):
        for pre in PRE.values():
            self.assertIn('id="panel-domino-freedom"', (SITE / pre / 'index.html').read_text(encoding='utf-8'))


class TheNewPages(unittest.TestCase):
    def test_each_exists_in_three_languages_and_is_in_the_sitemap(self):
        sitemap = (SITE / 'sitemap.xml').read_text(encoding='utf-8')
        for slug in NEW:
            for lang, pre in PRE.items():
                html = (SITE / pre / slug / 'index.html').read_text(encoding='utf-8')
                self.assertIn(f'<html lang="{lang}"', html)
                self.assertEqual(html.count('<h1'), 1, (slug, lang))
                self.assertIn(f'<loc>https://vatanitech.com/{pre}{slug}/</loc>', sitemap)

    def test_the_home_page_leads_to_each(self):
        for lang, pre in PRE.items():
            html = (SITE / pre / 'index.html').read_text(encoding='utf-8')
            for slug in NEW:
                start = html.index(f'id="panel-{slug}"')
                end = html.find('role="tabpanel"', start + 1)
                panel = html[start:end if end > 0 else len(html)]
                self.assertIn(f'href="/{pre}{slug}/"', panel, (slug, lang))

    def test_every_app_has_the_same_two_buttons_on_the_home_page(self):
        # Owner, 24 December 2026: "Discover" opens the app's own page, and
        # "Technical support" writes to support with the app's name. Only
        # MarineGram has a third, for businesses (Advertise).
        for lang, pre in PRE.items():
            html = (SITE / pre / 'index.html').read_text(encoding='utf-8')
            panels = re.findall(r'role="tabpanel" id="panel-([a-z-]+)"(.*?)(?=role="tabpanel"|class="showcase-foot")', html, re.S)
            self.assertEqual(len(panels), 10, lang)
            self.assertEqual([s for s, _ in panels], sorted(s for s, _ in panels), lang)    # by the alphabet
            for slug, panel in panels:
                actions = re.search(r'<div class="actions[^>]*>(.*?)</div>', panel, re.S).group(1)
                links = re.findall(r'<a class="([^"]+)" href="([^"]+)">([^<]*)', actions)
                self.assertEqual(len(links), 3 if slug == 'marinegram' else 2, (lang, slug))
                self.assertEqual(links[0][:2], ('btn solid', f'/{pre}{slug}/'), (lang, slug))
                self.assertTrue((SITE / pre / slug / 'index.html').is_file(), (lang, slug))
                self.assertEqual(links[1][0], 'btn', (lang, slug))
                self.assertRegex(links[1][1], r'^mailto:support@vatanitech\.com\?subject=\S+$', (lang, slug))
                self.assertEqual(links[1][2].strip(), WORDS[lang], (lang, slug))

    def test_no_link_to_terms_that_are_not_written(self):
        """The four other apps have a privacy policy (owner, 24 December
        2026) and no terms of use yet: nothing leads to terms, and each app's
        page leads to its policy twice, a card and the footer."""
        sitemap = (SITE / 'sitemap.xml').read_text(encoding='utf-8')
        for slug in NOT_WRITTEN:
            for pre in PRE.values():
                self.assertFalse((SITE / pre / slug / 'terms').exists(), slug)
                path = f'/{pre}{slug}/privacy/'
                html = (SITE / pre / slug / 'privacy' / 'index.html').read_text(encoding='utf-8')
                own = (SITE / pre / slug / 'index.html').read_text(encoding='utf-8')
                self.assertIn(f'<loc>https://vatanitech.com{path}</loc>', sitemap)
                self.assertEqual(own.count(f'href="{path}"'), 2, path)
                self.assertIn('class="grid2"', own, path)
                self.assertRegex(html, r'<h1[^>]*>[^<]*' + slug.replace('-', ' ').title(), path)
                self.assertIn('support@vatanitech.com', html, path)
                self.assertIn(f'href="/{pre}{slug}/"', html, path)
        for name, html in pages():
            for slug in NOT_WRITTEN:
                self.assertNotRegex(html, rf'href="[^"]*/{slug}/terms/', name)

    def test_agah_and_azphalt_have_a_policy_and_terms(self):
        sitemap = (SITE / 'sitemap.xml').read_text(encoding='utf-8')
        for slug, name in WRITTEN.items():
            for lang, pre in PRE.items():
                own = (SITE / pre / slug / 'index.html').read_text(encoding='utf-8')
                for kind in ('privacy', 'terms'):
                    path = f'/{pre}{slug}/{kind}/'
                    html = (SITE / pre / slug / kind / 'index.html').read_text(encoding='utf-8')
                    self.assertIn(f'<loc>https://vatanitech.com{path}</loc>', sitemap)
                    # the app's page leads to it twice: a card and the footer
                    self.assertGreaterEqual(own.count(f'href="{path}"'), 2, path)
                    # it is this program's text, in this page's language
                    self.assertRegex(html, rf'<h1[^>]*>[^<]*{name}', path)
                    self.assertIn(SAYS[slug, kind][lang], html, path)
                    self.assertNotIn('PetroGram privacy', html, path)
                    self.assertNotIn('{MAIL}', html, path)
                    self.assertIn('support@vatanitech.com', html, path)
                    # the other pages of the app lead back to the app's page
                    self.assertIn(f'href="/{pre}{slug}/"', html, path)

    def test_the_two_policies_say_what_the_programs_do(self):
        """Agah goes online for one thing, a model from Hugging Face on the
        user's click; Azphalt for nothing. Neither policy may name an
        account, ads or statistics as something the program has."""
        for slug in WRITTEN:
            html = (SITE / slug / 'privacy' / 'index.html').read_text(encoding='utf-8')
            for word in ('no account', 'no ads', 'no usage statistics', 'no crash reports'):
                self.assertIn(word, html, (slug, word))
            for other in ('Firebase', 'Google Play', 'App Store', 'AdMob'):
                self.assertNotIn(other, html, (slug, other))

    def test_every_link_inside_the_site_leads_somewhere(self):
        for name, html in pages():
            for href in set(re.findall(r'href="(/[^"#?]*)', html)):
                target = SITE / href.lstrip('/')
                self.assertTrue(target.is_file() or (target / 'index.html').is_file(), (name, href))

    def test_azphalt_pictures_and_the_names_of_its_map_data(self):
        for lang, pre in PRE.items():
            html = (SITE / pre / 'azphalt' / 'index.html').read_text(encoding='utf-8')
            shots = re.findall(r'<figure class="shot[^>]*><img src="(/assets/img/[\w-]+\.webp)\?v=\w+" alt="([^"]+)" width="1280" height="720"', html)
            self.assertEqual(len(shots), 4, lang)
            for src, alt in shots:
                self.assertTrue((SITE / src.lstrip('/')).is_file(), src)
            for owner in ('OpenStreetMap', 'Microsoft', 'ESA WorldCover'):     # the licences ask for their names
                self.assertIn(owner, html, (lang, owner))


class EveryPage(unittest.TestCase):
    def test_starts_with_the_link_that_skips_to_the_content(self):
        for name, html in pages():
            body = html[html.index('<body'):]
            first = re.search(r'<a\b[^>]*>', body).group(0)
            self.assertEqual(first, '<a class="skip" href="#main">', name)
            self.assertEqual(len(re.findall(r'<main id="main" tabindex="-1"', html)), 1, name)

    def test_says_what_a_shared_link_shows(self):
        for name, html in pages():
            for tag in ('og:type', 'og:title', 'og:description', 'og:url', 'og:image', 'og:image:width', 'og:image:alt'):
                self.assertEqual(html.count(f'<meta property="{tag}" '), 1, (name, tag))
            self.assertIn('<meta name="twitter:card" content="summary">', html, name)
            image = re.search(r'<meta property="og:image" content="https://vatanitech\.com(/[^"]+)">', html).group(1)
            self.assertTrue((SITE / image.lstrip('/')).is_file(), (name, image))

    def test_no_heading_level_is_skipped_on_an_app_page(self):
        for slug in ('petrogram', 'oregram', 'marinegram', 'quran-guardians') + NEW:
            html = (SITE / slug / 'index.html').read_text(encoding='utf-8')
            levels = [int(n) for n in re.findall(r'<h([1-6])\b', html)]
            for a, b in zip(levels, levels[1:]):
                self.assertLessEqual(b, a + 1, (slug, a, b))

    def test_the_moving_picture_of_each_app_exists(self):
        hero = (SITE / 'assets/hero.js').read_text(encoding='utf-8')
        makers = hero[hero.index('const makers = {'):]
        makers = makers[:makers.index('};')]
        known = set(re.findall(r'(\w+):', makers))
        named = set()
        for name, html in pages():
            for shapes in re.findall(r'data-shapes="([^"]*)"', html):
                named.update(shapes.split(','))
        self.assertIn('eye', named)
        self.assertEqual(named - known, set())


if __name__ == '__main__':
    unittest.main()
