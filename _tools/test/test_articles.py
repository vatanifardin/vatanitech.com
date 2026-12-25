#!/usr/bin/env python3
"""The articles (25 December 2026): each is on the site in three languages,
in the sitemap, linked from its app's page, names its sources, and has the
same numbers in every language. The sum in the first one is right.
Run: python3 -I -B _tools/test/test_articles.py

It reads the built pages in this folder; nothing is built.
"""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
ARTICLES = {
    'petrogram/': ('petrogram/why-0-052/', ['https://iadc.org/', 'https://glossary.slb.com/', 'https://www.nist.gov/']),
    'oregram/': ('oregram/mineral-resource-and-ore-reserve/', ['https://jorc.org/docs/', 'https://jorc.org/code-update/']),
    'marinegram/': ('marinegram/hours-of-rest/', ['https://www.regjeringen.no/', 'https://faqmlc.ilo.org/']),
    'quran-guardians/': ('quran-guardians/daily-sunnahs/', ['https://hadeethenc.com/en/home'] + [
        f'https://hadeethenc.com/en/browse/hadith/{n}"' for n in
        (58120, 4966, 4723, 3018, 3364, 6220, 3361, 5348, 5866, 4709, 5845)]),
}


def main_of(rel):
    html = (SITE / rel / 'index.html').read_text(encoding='utf-8')
    return html[html.index('<main'):html.index('</main>')]


class ArticlesTest(unittest.TestCase):
    def test_each_can_be_found_and_names_its_sources(self):
        sitemap = (SITE / 'sitemap.xml').read_text(encoding='utf-8')
        for app, (path, sources) in ARTICLES.items():
            for pre in ('', 'az/', 'ru/'):
                self.assertIn(f'<loc>https://vatanitech.com/{pre}{path}</loc>', sitemap)
                self.assertIn(f'href="/{pre}{path}"', main_of(pre + app), pre + app)
                text = main_of(pre + path)
                self.assertIn(f'href="/{pre}{app}"', text, pre + path)
                for s in sources:
                    self.assertIn(f'href="{s}', text, pre + path)

    def test_the_numbers_are_the_same_in_every_language(self):
        def numbers(rel):
            text = main_of(rel).split('</h1>')[1].split('<p class="meta">')[0]
            text = re.sub(r'<p class="biz-lead">.*?</p>', '', text, flags=re.S)
            return sorted(re.findall(r'\d+(?:\.\d+)?', re.sub(r'<[^>]+>', ' ', text)))
        for path, _ in ARTICLES.values():
            for pre in ('az/', 'ru/'):
                self.assertEqual(numbers(pre + path), numbers(path), pre + path)

    def test_the_sum_in_the_first_article(self):
        k = 119.8264 * 9.80665 * 0.3048 / 6894.757
        text = main_of('petrogram/why-0-052/')
        self.assertIn(f'= {k:.5f}<', text)
        self.assertIn(f'{k * 10 * 10000:.1f} psi', text)


if __name__ == '__main__':
    unittest.main()
