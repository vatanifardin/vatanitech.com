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
# policy and terms of use (terms: _tools/solo_texts_pc.py), and so have the
# other four (_tools/solo_texts_four.py).
NEW = ('agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'oghuz-legends', 'torah-guardians')
WRITTEN = {'agah': 'Agah', 'azphalt': 'Azphalt'}
THE_FOUR = tuple(s for s in NEW if s not in WRITTEN)
# What the terms of the four must go on saying while it is true of the app
# (the facts are at the top of solo_texts_four.py).
TERMS_SAY = {
    # tips unlock nothing; the one text under a licence, with its owners
    'bible-guardians': {'en': ['A tip unlocks nothing', 'CC BY 3.0 BR'], 'az': ['Bəxşiş heç nəyi açmır', 'CC BY 3.0 BR'],
                        'ru': ['Чаевые ничего не открывают', 'CC BY 3.0 BR']},
    # true before and after crystals, ads, rooms and the account are switched on
    'domino-freedom': {'en': ['it is not switched on yet', 'never an advantage', 'No ad interrupts a game', 'the balance goes below zero'],
                       'az': ['hələ işə salınmayıb', 'heç vaxt üstünlük vermir', 'Heç bir reklam oyunu yarımçıq kəsmir', 'balans sıfırdan aşağı düşür'],
                       'ru': ['ещё не включено', 'никогда — преимущество', 'Игру реклама никогда не прерывает', 'баланс опускается ниже нуля']},
    # 13 and over; the shop is for trying out
    'oghuz-legends': {'en': ['aged 13 and over', 'no real money is taken'], 'az': ['13 yaşdan yuxarı', 'real pul tutulmur'],
                      'ru': ['от 13 лет', 'настоящие деньги не списываются']},
    # no rulings; the AI translation nobody has reviewed; no rabbi has reviewed the times
    'torah-guardians': {'en': ['does not give rulings', 'scholars have not reviewed it yet', 'a rabbi has not reviewed'],
                        'az': ['hökm vermir', 'alimlər onu hələ yoxlamayıb', 'hələ ravvin yoxlamayıb'],
                        'ru': ['не выносит решений', 'учёные его ещё не проверяли', 'раввин эти настройки ещё не проверял']},
}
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


class TorahGuardiansSaysWhoTranslated(unittest.TestCase):
    def test_the_home_page_and_its_own_page_name_the_ai_translation(self):
        # True while its terms say it too (TERMS_SAY above).
        say = {'en': 'an AI translation that scholars have not reviewed yet', 'az': 'süni intellektin tərcüməsidir və alimlər onu hələ yoxlamayıb',
               'ru': 'сделан искусственным интеллектом, и учёные его ещё не проверяли'}
        for lang, pre in PRE.items():
            for page in ('index.html', 'torah-guardians/index.html'):
                self.assertIn(say[lang], (SITE / pre / page).read_text(encoding='utf-8'), (lang, page))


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

    def test_every_app_has_the_same_three_buttons_on_the_home_page(self):
        # Owner, 24 and 25 December 2026: "Discover" opens the app's own page,
        # "Download" the part of it about the stores, and "Technical support"
        # writes to support with the app's name. Only MarineGram has a
        # fourth, for businesses (Advertise).
        for lang, pre in PRE.items():
            html = (SITE / pre / 'index.html').read_text(encoding='utf-8')
            panels = re.findall(r'role="tabpanel" id="panel-([a-z-]+)"(.*?)(?=role="tabpanel"|class="showcase-foot")', html, re.S)
            self.assertEqual(len(panels), 10, lang)
            self.assertEqual([s for s, _ in panels], sorted(s for s, _ in panels), lang)    # by the alphabet
            for slug, panel in panels:
                actions = re.search(r'<div class="actions[^>]*>(.*?)</div>', panel, re.S).group(1)
                links = re.findall(r'<a class="([^"]+)" href="([^"]+)">([^<]*)', actions)
                self.assertEqual(len(links), 4 if slug == 'marinegram' else 3, (lang, slug))
                self.assertEqual(links[0][:2], ('btn solid', f'/{pre}{slug}/'), (lang, slug))
                self.assertTrue((SITE / pre / slug / 'index.html').is_file(), (lang, slug))
                self.assertEqual(links[1][:2], ('btn dl-btn', f'/{pre}{slug}/#download'), (lang, slug))
                self.assertEqual(links[2][0], 'btn', (lang, slug))
                self.assertRegex(links[2][1], r'^mailto:support@vatanitech\.com\?subject=\S+$', (lang, slug))
                self.assertEqual(links[2][2].strip(), WORDS[lang], (lang, slug))

    def test_the_four_have_a_policy_and_terms(self):
        """Each of the four other apps has both, in the sitemap; its page
        leads to each three times, the menu, a card and the footer; its terms say what the
        app does today, in every language."""
        sitemap = (SITE / 'sitemap.xml').read_text(encoding='utf-8')
        for slug in THE_FOUR:
            for lang, pre in PRE.items():
                own = (SITE / pre / slug / 'index.html').read_text(encoding='utf-8')
                for kind in ('privacy', 'terms'):
                    path = f'/{pre}{slug}/{kind}/'
                    html = (SITE / pre / slug / kind / 'index.html').read_text(encoding='utf-8')
                    self.assertIn(f'<loc>https://vatanitech.com{path}</loc>', sitemap)
                    self.assertEqual(own.count(f'href="{path}"'), 3, path)
                    self.assertRegex(html, r'<h1[^>]*>[^<]*' + slug.replace('-', ' ').title(), path)
                    self.assertIn('support@vatanitech.com', html, path)
                    self.assertNotIn('{MAIL}', html, path)
                    self.assertIn(f'href="/{pre}{slug}/"', html, path)
                terms = (SITE / pre / slug / 'terms' / 'index.html').read_text(encoding='utf-8')
                own_part = re.search(rf'<section id="{lang}".*?</section>', terms, re.S).group(0)
                for words in TERMS_SAY[slug][lang]:
                    self.assertIn(words, own_part, (slug, lang))

    def test_the_four_terms_have_the_same_parts_in_every_language(self):
        for slug in THE_FOUR:
            html = (SITE / slug / 'terms' / 'index.html').read_text(encoding='utf-8')
            shape = [[(t, len(re.findall(f'<{t}[ >]', part))) for t in ('h1', 'h2', 'p', 'li')]
                     for part in re.findall(r'<section id="\w+".*?</section>', html, re.S)]
            self.assertEqual(len(shape), 3, slug)
            self.assertTrue(shape[0] == shape[1] == shape[2], (slug, shape))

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
                    self.assertGreaterEqual(own.count(f'href="{path}"'), 3, path)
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
