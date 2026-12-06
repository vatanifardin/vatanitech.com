#!/usr/bin/env python3
"""Every page the build writes carries its Content-Security-Policy and
Referrer-Policy (page() in build.py), before any script or style sheet; the
policy names the SHA-256 of each inline script of that page and allows every
outside address the page and its scripts use, and nothing more: only
/certificate/ may send requests to another site, and only to PetroGram's
server functions (europe-west1-petrogram-9bc6a.cloudfunctions.net, where
certificateLookup answers; since December 2026 it no longer asks
firestore.googleapis.com). The site is
copied to a temporary folder and built there (app folders as for build.py:
PETROGRAM_APP, OREGRAM_APP, or ~/Developer/<app>, ~/<app>).
  python3 -I -B _tools/test/test_pages_have_csp.py
"""
import base64
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

SITE = Path(__file__).resolve().parents[2]
_WORK = None
COPY = None
WRITTEN = []


def setUpModule():
    """One build for all the tests of this file."""
    global _WORK, COPY, WRITTEN
    _WORK = tempfile.TemporaryDirectory()
    COPY = Path(_WORK.name) / 'site'
    shutil.copytree(SITE, COPY, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
    start = time.time() - 1
    run = subprocess.run([sys.executable, '-I', '-B', str(COPY / '_tools' / 'build.py')], cwd=COPY,
                         env=dict(os.environ), capture_output=True, text=True, encoding='utf-8')
    if run.returncode and 'folder not found' in run.stderr:
        raise unittest.SkipTest('an app folder was not found: ' + run.stderr.strip()[-200:])
    assert run.returncode == 0, run.stderr[-2000:]
    WRITTEN = sorted(p for p in COPY.rglob('*.html') if p.stat().st_mtime >= start)


def tearDownModule():
    if _WORK:
        _WORK.cleanup()


class Page(HTMLParser):
    """The parts of a page the policy is about, in their order."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.events, self._script, self.handlers = [], None, []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k, v in attrs:
            if k.startswith('on') or (v or '').strip().lower().startswith('javascript:'):
                self.handlers.append((tag, k))
        if tag == 'script':
            self._script = [] if 'src' not in a else None
            self.events.append(('script', a.get('src'), None))
        elif tag == 'meta' and (a.get('http-equiv') or '').lower() == 'content-security-policy':
            self.events.append(('csp', a.get('content'), None))
        elif tag == 'meta' and a.get('name') == 'referrer':
            self.events.append(('referrer', a.get('content'), None))
        elif tag == 'link':
            self.events.append(('link', a.get('href'), a.get('rel')))
        elif tag in ('img', 'source', 'iframe', 'embed', 'object', 'video', 'audio', 'form', 'base'):
            self.events.append((tag, a.get('src') or a.get('href') or a.get('data') or a.get('action'), None))

    def handle_data(self, data):
        if self._script is not None:
            self._script.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self._script is not None:
            i = max(i for i, e in enumerate(self.events) if e[0] == 'script')
            self.events[i] = ('script', None, ''.join(self._script))
        if tag == 'script':
            self._script = None


def policy(content):
    rules = {}
    for part in content.split(';'):
        words = part.split()
        if words:
            rules[words[0]] = words[1:]
    return rules


def origin(url):
    s = urlsplit(url)
    return f'{s.scheme}://{s.netloc}' if s.scheme in ('http', 'https') else None


def sha256(text):
    return "'sha256-%s'" % base64.b64encode(hashlib.sha256(text.encode('utf-8')).digest()).decode()


def is_certificate(path):
    return path.parent.name == 'certificate'


class PagesHaveCspTest(unittest.TestCase):
    def test_the_build_writes_every_page(self):
        self.assertGreaterEqual(len(WRITTEN), 75)
        names = {str(p.relative_to(COPY)).replace('\\', '/') for p in WRITTEN}
        for page in ('index.html', '404.html', 'az/404.html', 'certificate/index.html',
                     'privacy/index.html', 'petrogram/privacy/index.html'):
            self.assertIn(page, names)

    def test_policy_comes_first_and_covers_every_script(self):
        for path in WRITTEN:
            page = Page(path.read_text(encoding='utf-8'))
            kinds = [e[0] for e in page.events]
            self.assertEqual(kinds.count('csp'), 1, path)
            self.assertEqual(kinds.count('referrer'), 1, path)
            first_load = min(i for i, e in enumerate(page.events) if e[0] == 'script'
                             or (e[0] == 'link' and 'stylesheet' in (e[2] or '')))
            self.assertLess(kinds.index('csp'), first_load, path)
            self.assertLess(kinds.index('referrer'), first_load, path)
            self.assertEqual(page.events[kinds.index('referrer')][1], 'strict-origin-when-cross-origin')
            rules = policy(page.events[kinds.index('csp')][1])
            self.assertEqual(rules.get('default-src'), ["'self'"], path)
            for name in ('base-uri', 'form-action', 'object-src'):
                self.assertEqual(rules.get(name), ["'none'"], (path, name))
            self.assertNotIn("'unsafe-inline'", rules['script-src'], path)
            self.assertNotIn("'unsafe-eval'", rules['script-src'], path)
            inline = [e[2] for e in page.events if e[0] == 'script' and e[1] is None]
            self.assertTrue(inline, path)
            for code in inline:
                self.assertIn(sha256(code), rules['script-src'], path)
            hashes = [w for w in rules['script-src'] if w.startswith("'sha256-")]
            self.assertEqual(len(hashes), len(inline), path)  # no hash of a script that is not there
            self.assertEqual(page.handlers, [], path)

    def test_every_outside_address_is_allowed(self):
        lists = {'script': 'script-src', 'img': 'img-src', 'source': 'img-src'}
        for path in WRITTEN:
            text = path.read_text(encoding='utf-8')
            page = Page(text)
            rules = policy(next(e[1] for e in page.events if e[0] == 'csp'))
            for kind, url, rel in page.events:
                if kind in ('iframe', 'embed', 'object', 'video', 'audio', 'form', 'base'):
                    self.fail(f'{path}: <{kind}> is not expected on this site')
                if kind == 'link' and rel in ('canonical', 'alternate'):
                    continue  # addresses for search engines, never loaded
                if not url or kind not in ('script', 'link', 'img', 'source'):
                    continue
                if url.startswith('data:'):
                    self.assertIn('data:', rules[lists.get(kind, 'img-src')], (path, url))
                    continue
                o = origin(url)
                if o is None:
                    continue  # this site's own address: 'self'
                if kind == 'link':
                    allowed = rules['style-src'] if 'stylesheet' in (rel or '') else sum(rules.values(), [])
                else:
                    allowed = rules[lists[kind]]
                self.assertIn(o, allowed, (path, kind, url))
            # What the page's own scripts ask for (fetch and the like).
            for kind, url, rel in page.events:
                if kind == 'script' and url:
                    code = (COPY / url.split('?')[0].lstrip('/')).read_text(encoding='utf-8')
                    for host in set(re.findall(r'https?://[A-Za-z0-9.-]+', code)):
                        self.assertIn(host, rules['connect-src'], (path, url, host))

    def test_only_the_certificate_page_may_ask_the_lookup_function(self):
        for path in WRITTEN:
            text = path.read_text(encoding='utf-8')
            page = Page(text)
            rules = policy(next(e[1] for e in page.events if e[0] == 'csp'))
            want = ['https://europe-west1-petrogram-9bc6a.cloudfunctions.net'] if is_certificate(path) else ["'none'"]
            self.assertEqual(rules['connect-src'], want, path)
            # The browser no longer reads the database itself.
            self.assertNotIn('firestore.googleapis.com', text, path)
        self.assertEqual(sum(1 for p in WRITTEN if is_certificate(p)), 3)

    def test_the_style_sheet_loads_nothing_from_outside(self):
        for name in ('site.css', 'fonts.css'):
            css = (COPY / 'assets' / name).read_text(encoding='utf-8')
            self.assertNotIn('@import', css)
            for url in re.findall(r'url\(\s*["\']?([^"\')]+)', css):
                self.assertTrue(url.startswith(('data:', '#', '/')) or origin(url) is None, (name, url))

    def test_fonts_come_only_from_this_site(self):
        # Since 30 November 2026 no page lets a visitor's browser contact
        # Google for fonts (README.md, "Fonts"): every page links the site's
        # own font style sheet, and its policy allows fonts only from here.
        for path in WRITTEN:
            text = path.read_text(encoding='utf-8')
            for host in ('fonts.googleapis.com', 'fonts.gstatic.com'):
                self.assertNotIn(host, text, path)
            rules = policy(next(e[1] for e in Page(text).events if e[0] == 'csp'))
            self.assertEqual(rules['font-src'], ["'self'"], path)
            self.assertEqual(rules['style-src'], ["'self'", "'unsafe-inline'"], path)
            self.assertRegex(text, r'<link href="/assets/fonts\.css\?v=[0-9a-f]{8}" rel="stylesheet">', path)

    def test_every_font_file_is_here_with_its_licence(self):
        css = (COPY / 'assets/fonts.css').read_text(encoding='utf-8')
        site = (COPY / 'assets/site.css').read_text(encoding='utf-8')
        urls = re.findall(r'url\(([^)]+)\)', css)
        self.assertGreaterEqual(len(urls), 4)
        for url in urls:
            self.assertRegex(url, r'^/assets/fonts/[a-z0-9-]+\.woff2$')
            self.assertEqual((COPY / url.lstrip('/')).read_bytes()[:4], b'wOF2', url)
        # Every font site.css asks for has its files and its licence here.
        for family in ('Inter', 'Instrument Serif', 'Playfair Display', 'JetBrains Mono'):
            self.assertIn(f'"{family}"', site)
            self.assertIn(f"font-family: '{family}'", css)
            licence = COPY / 'assets/fonts' / f"OFL-{family.replace(' ', '-')}.txt"
            self.assertIn('SIL OPEN FONT LICENSE', licence.read_text(encoding='utf-8'), family)


if __name__ == '__main__':
    unittest.main()
