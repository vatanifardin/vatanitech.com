#!/usr/bin/env python3
"""Every page has the Advertise button in its header and an Advertise link
in its footer, and the home page has three more buttons: under the list of
apps, in MarineGram's panel and under the email address (owner, 23 December
2026). Each leads to the page for businesses in the page's own language.
Run: python3 -I -B _tools/test/test_advertise_button.py

It reads the built pages in this folder; nothing is built.
"""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
WORD = {'en': ('', 'Advertise'), 'az': ('/az', 'Reklam'), 'ru': ('/ru', 'Реклама')}


class AdvertiseButton(unittest.TestCase):
    def test_in_the_header_and_the_footer_of_every_page(self):
        pages = [p for p in SITE.rglob('*.html') if not any(x.startswith(('.', '_')) for x in p.relative_to(SITE).parts)]
        self.assertGreater(len(pages), 60)
        for p in pages:
            html = p.read_text(encoding='utf-8')
            if '<html lang=' not in html:
                continue        # Google's check file, not a page
            lang = re.search(r'<html lang="(\w+)"', html).group(1)
            pre, word = WORD[lang]
            header = html[html.index('<header'):html.index('</header>')]
            self.assertIn(f'<a class="btn biz-btn" href="{pre}/marinegram/advertise/">{word}</a>', header, p.relative_to(SITE))
            footer = html[html.index('<footer'):html.index('</footer>')]
            self.assertEqual(footer.count(f'<a href="{pre}/marinegram/advertise/">{word}</a>'), 1, p.relative_to(SITE))

    def test_in_three_more_places_of_the_home_page(self):
        for lang, (pre, word) in WORD.items():
            html = (SITE / pre.lstrip('/') / 'index.html').read_text(encoding='utf-8')
            button = f'<a class="btn biz-btn" href="{pre}/marinegram/advertise/">'
            start = html.index('id="panel-marinegram"')
            panel = html[start:html.index('role="tabpanel"', start + 1)]     # up to the next app's panel
            contact = html[html.index('id="contact"'):html.index('</main>')]
            # The card is outside the panels: a closed app would hide it.
            card = html[html.index('class="showcase-foot"'):html.index('id="principles"')]
            self.assertIn('biz-home', card, lang)
            for place in (panel, contact, card):
                self.assertEqual(place.count(button), 1, lang)
            self.assertEqual(html.count(button), 4, lang)   # these three and the header's

    def test_no_class_name_an_ad_blocker_hides(self):
        # Ad blockers hide every element whose class is on their lists
        # (EasyList and AdGuard have ".ad-btn" and ".ad-card"): on a desktop
        # browser with one, the Advertise buttons were not there at all
        # (owner, 24 December 2026). So the classes of this page and its
        # buttons start with "biz-", and no class of the site may look like
        # an advertisement's.
        looks_like_an_ad = re.compile(r'^(ads?|adv|advert\w*|sponsor\w*|banner|promo\w*)([-_].*)?$|[-_]ads?$', re.I)
        css = (SITE / 'assets/site.css').read_text(encoding='utf-8')
        names = set(re.findall(r'\.(-?[A-Za-z_][\w-]*)', re.sub(r'/\*.*?\*/|url\([^)]*\)', '', css, flags=re.S)))
        for p in SITE.rglob('*.html'):
            if any(x.startswith(('.', '_')) for x in p.relative_to(SITE).parts):
                continue
            for classes in re.findall(r'\sclass="([^"]*)"', p.read_text(encoding='utf-8')):
                names.update(classes.split())
        self.assertGreater(len(names), 100)
        self.assertEqual(sorted(n for n in names if looks_like_an_ad.search(n)), [])

    def test_the_page_says_that_the_app_is_not_released(self):
        # Whoever pays must know that nobody can see a post yet (25 December
        # 2026). On the day MarineGram is in the stores the notice goes, and
        # this test with it.
        words = {'en': 'MarineGram is not released yet.', 'az': 'MarineGram hələ buraxılmayıb.', 'ru': 'MarineGram ещё не выпущен.'}
        for lang, (pre, _) in WORD.items():
            html = (SITE / pre.lstrip('/') / 'marinegram/advertise/index.html').read_text(encoding='utf-8')
            self.assertIn(words[lang], html, lang)
            self.assertLess(html.index(words[lang]), html.index('$30</b>'), lang)   # before the price

    def test_the_page_says_that_port_listings_are_on_the_map_too(self):
        # As the app does it (owner, 25 December 2026): in the first
        # paragraph and again under the price, so the two never disagree.
        words = {'en': 'card on the map', 'az': 'limanın kartında göstərilir', 'ru': 'на карт'}
        for lang, (pre, _) in WORD.items():
            html = (SITE / pre.lstrip('/') / 'marinegram/advertise/index.html').read_text(encoding='utf-8')
            before, after = html[html.index('<main'):].split('$30</b>', 1)
            self.assertIn(words[lang], before, lang)
            self.assertIn(words[lang], after, lang)

    def test_the_page_it_leads_to_is_there(self):
        for pre, _ in WORD.values():
            self.assertTrue((SITE / pre.lstrip('/') / 'marinegram/advertise/index.html').is_file(), pre)


if __name__ == '__main__':
    unittest.main()
