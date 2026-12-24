#!/usr/bin/env python3
"""The website's own privacy notice: /privacy/, /az/privacy/ and
/ru/privacy/ exist, every page the build writes links its language's one in
the footer, the sitemap lists all three, and each names every outside host
that a page's Content-Security-Policy lets the browser use (so the notice
stays in step with what the site loads). The site is copied to a temporary
folder and built there (with the folder of the apps' privacy policies, as
for build.py).
  python3 -I -B _tools/test/test_site_privacy_page.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRIVACY = {'en': '/privacy/', 'az': '/az/privacy/', 'ru': '/ru/privacy/'}
_WORK = None
COPY = None
WRITTEN = []


def setUpModule():
    global _WORK, COPY, WRITTEN
    _WORK = tempfile.TemporaryDirectory()
    COPY = Path(_WORK.name) / 'site'
    shutil.copytree(SITE, COPY, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
    start = time.time() - 1
    run = subprocess.run([sys.executable, '-I', '-B', str(COPY / '_tools' / 'build.py')], cwd=COPY,
                         env=dict(os.environ), capture_output=True, text=True, encoding='utf-8')
    if run.returncode and 'folder not found' in run.stderr:
        raise unittest.SkipTest('a folder the build needs was not found: ' + run.stderr.strip()[-200:])
    assert run.returncode == 0, run.stderr[-2000:]
    WRITTEN = sorted(p for p in COPY.rglob('*.html') if p.stat().st_mtime >= start)


def tearDownModule():
    if _WORK:
        _WORK.cleanup()


def read(path):
    return path.read_text(encoding='utf-8')


class SitePrivacyPageTest(unittest.TestCase):
    def test_the_page_exists_in_three_languages(self):
        for lang, address in PRIVACY.items():
            text = read(COPY / address.strip('/') / 'index.html')
            self.assertIn(f'<html lang="{lang}">', text)
            self.assertIn(f'<link rel="canonical" href="https://vatanitech.com{address}">', text)
            main = text[text.index('<main'):text.index('</main>')]
            self.assertRegex(main, r'<h1>[^<]+</h1>')
            # The fonts are served from this site since 30 November 2026, so
            # the notice no longer names Google Fonts.
            self.assertNotIn('Google Fonts', main, lang)
            self.assertNotIn('fonts.g', main, lang)
            # The certificate page asks PetroGram's server function, not
            # the database itself (December 2026).
            self.assertNotIn('firestore.googleapis.com', main, lang)
            self.assertNotIn('30 November 2026', main, lang)
            for word in ('GitHub Pages', 'certificateLookup', 'support@vatanitech.com',
                         'href="%s/petrogram/privacy/"' % address[:-len('/privacy/')],
                         'GDPR', '2026'):
                self.assertIn(word, main, (lang, word))

    def test_every_footer_links_it(self):
        self.assertGreaterEqual(len(WRITTEN), 75)
        for path in WRITTEN:
            text = read(path)
            lang = re.search(r'<html lang="([a-z]+)">', text).group(1)
            footer = text[text.index('<footer class="site-footer">'):text.index('</footer>')]
            self.assertIn(f'<a href="{PRIVACY[lang]}">', footer, path)

    def test_the_sitemap_lists_it(self):
        sitemap = read(COPY / 'sitemap.xml')
        for address in PRIVACY.values():
            self.assertIn(f'<loc>https://vatanitech.com{address}</loc>', sitemap)

    def test_it_names_every_outside_host_the_pages_may_use(self):
        hosts = set()
        for path in WRITTEN:
            csp = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]+)">', read(path))
            hosts |= set(re.findall(r'https://([A-Za-z0-9.-]+)', csp.group(1)))
        self.assertEqual(hosts, {'europe-west1-petrogram-9bc6a.cloudfunctions.net'})
        for address in PRIVACY.values():
            text = read(COPY / address.strip('/') / 'index.html')
            main = text[text.index('<main'):text.index('</main>')]
            for host in sorted(hosts):
                self.assertIn(host, main, (address, host))


if __name__ == '__main__':
    unittest.main()
