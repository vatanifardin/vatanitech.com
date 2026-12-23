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
            self.assertIn(f'<a class="btn ad-btn" href="{pre}/marinegram/advertise/">{word}</a>', header, p.relative_to(SITE))
            footer = html[html.index('<footer'):html.index('</footer>')]
            self.assertEqual(footer.count(f'<a href="{pre}/marinegram/advertise/">{word}</a>'), 1, p.relative_to(SITE))

    def test_in_three_more_places_of_the_home_page(self):
        for lang, (pre, word) in WORD.items():
            html = (SITE / pre.lstrip('/') / 'index.html').read_text(encoding='utf-8')
            button = f'<a class="btn ad-btn" href="{pre}/marinegram/advertise/">'
            panel = html[html.index('id="panel-marinegram"'):html.index('id="panel-quran-guardians"')]
            contact = html[html.index('id="contact"'):html.index('</main>')]
            # The card is outside the panels: a closed app would hide it.
            card = html[html.index('class="showcase-foot"'):html.index('id="principles"')]
            self.assertIn('ad-home', card, lang)
            for place in (panel, contact, card):
                self.assertEqual(place.count(button), 1, lang)
            self.assertEqual(html.count(button), 4, lang)   # these three and the header's

    def test_the_page_it_leads_to_is_there(self):
        for pre, _ in WORD.values():
            self.assertTrue((SITE / pre.lstrip('/') / 'marinegram/advertise/index.html').is_file(), pre)


if __name__ == '__main__':
    unittest.main()
