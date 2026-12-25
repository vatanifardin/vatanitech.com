#!/usr/bin/env python3
"""The hydrostatic pressure calculator is a draft (25 December 2026): search
engines stay out, it is not in the sitemap and no other page links to it. It
sends nothing: no form, and no request allowed. When the owner opens it,
DRAFTS in build.py loses it and the first test here goes.
Run: python3 -I -B _tools/test/test_calculator_is_a_draft.py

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
    def test_it_is_closed_and_linked_from_nowhere(self):
        for page in PAGES:
            self.assertEqual(read(page + 'index.html').count('<meta name="robots" content="noindex">'), 1, page)
        self.assertNotIn(PAGE, read('sitemap.xml'))
        for p in SITE.rglob('*.html'):
            rel = p.relative_to(SITE).as_posix()
            if any(x.startswith(('.', '_')) for x in p.relative_to(SITE).parts) or rel[:-len('index.html')] in PAGES:
                continue
            self.assertNotIn('hydrostatic', p.read_text(encoding='utf-8'), rel)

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
