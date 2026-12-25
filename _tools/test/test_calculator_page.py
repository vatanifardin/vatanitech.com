#!/usr/bin/env python3
"""The page of the hydrostatic pressure calculator (opened by the owner on
25 December 2026): search engines may find it, PetroGram's page leads to it,
and it sends nothing: no form, and no request allowed.
Run: python3 -I -B _tools/test/test_calculator_page.py

It reads the built pages in this folder; nothing is built.
"""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PAGE = 'petrogram/hydrostatic-pressure/'
PAGES = [pre + PAGE for pre in ('', 'az/', 'ru/')]


def read(rel):
    return (SITE / rel).read_text(encoding='utf-8')


class CalculatorTest(unittest.TestCase):
    def test_it_is_open_and_petrograms_page_leads_to_it(self):
        sitemap = read('sitemap.xml')
        for page in PAGES:
            html = read(page + 'index.html')
            self.assertNotIn('noindex', html, page)
            self.assertNotRegex(html, r'Draft|Qaralama|Черновик', page)
            self.assertIn(f'<loc>https://vatanitech.com/{page}</loc>', sitemap)
            app = page[:-len('hydrostatic-pressure/')]
            self.assertIn(f'href="/{page}"', read(app + 'index.html'), app)
            self.assertIn(f'href="/{app}"', html, page)

    def test_it_sends_nothing(self):
        for page in PAGES:
            html = read(page + 'index.html')
            self.assertIn("connect-src 'none'", html, page)
            self.assertNotIn('<form', html, page)

    def test_every_field_has_a_label_and_the_page_says_to_check(self):
        warn = {PAGES[0]: 'Check before use.', PAGES[1]: 'İstifadədən əvvəl yoxlayın.', PAGES[2]: 'Проверьте перед применением.'}
        for page in PAGES:
            html = read(page + 'index.html')
            self.assertIn(warn[page], html)
            for field in re.findall(r'<input id="([^"]+)"', html):
                self.assertIn(f'<label for="{field}">', html, page)
            for source in ('https://iadc.org/', 'https://glossary.slb.com/', 'https://www.nist.gov/'):
                self.assertIn(source, html, page)


if __name__ == '__main__':
    unittest.main()
