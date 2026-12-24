#!/usr/bin/env python3
"""The footer's "Privacy policies" and "Terms of use" lead to the lists of
every app's documents (/policies/, /terms/) on each page that is not an
app's own; on an app's pages, to that app's documents. Until 24 December
2026 the home page and the others led to PetroGram's without saying so.
Reads the built pages of this folder.
  python3 -I -B _tools/test/test_policy_and_terms_lists.py
"""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}
APPS = ['agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'marinegram', 'oghuz-legends', 'oregram',
        'petrogram', 'quran-guardians', 'torah-guardians']
NO_TERMS = {'bible-guardians', 'domino-freedom', 'oghuz-legends', 'torah-guardians'}


def read(path):
    return (SITE / path).read_text(encoding='utf-8')


class Lists(unittest.TestCase):
    def test_each_list_names_every_app_with_the_document(self):
        sitemap = read('sitemap.xml')
        for pre in PRE.values():
            for folder, kind, apps in (('policies', 'privacy', APPS),
                                       ('terms', 'terms', [a for a in APPS if a not in NO_TERMS])):
                html = read(f'{pre}{folder}/index.html')
                rows = re.search(r'<ul class="app-list">(.*?)</ul>', html, re.S).group(1)
                self.assertEqual(re.findall(r'href="([^"]+)"', rows), [f'/{pre}{a}/{kind}/' for a in apps])
                for a in apps:
                    self.assertTrue((SITE / pre / a / kind / 'index.html').is_file(), (pre, a, kind))
                self.assertIn(f'<loc>https://vatanitech.com/{pre}{folder}/</loc>', sitemap)

    def test_every_footer_leads_to_the_right_documents(self):
        seen = 0
        for path in SITE.rglob('index.html'):
            name = path.relative_to(SITE).as_posix()
            if name.startswith(('_', '.')) or '<footer class="site-footer">' not in read(name):
                continue
            pre = next((p for p in ('az/', 'ru/') if name.startswith(p)), '')
            top = name[len(pre):].split('/')[0]
            html = read(name)
            footer = html[html.index('<footer class="site-footer">'):html.index('</footer>')]
            found = [h for h in re.findall(r'href="([^"#]+)"', re.sub(r'<div class="foot-langs".*', '', footer, flags=re.S))
                     if re.search(r'/(privacy|terms|policies)/$', h) and h != f'/{pre}privacy/']
            if top in APPS:
                want = [f'/{pre}{top}/privacy/'] + ([] if top in NO_TERMS else [f'/{pre}{top}/terms/'])
            else:
                want = [f'/{pre}policies/', f'/{pre}terms/']
            self.assertEqual(found[:len(want)], want, name)
            seen += 1
        self.assertGreater(seen, 75)


if __name__ == '__main__':
    unittest.main()
