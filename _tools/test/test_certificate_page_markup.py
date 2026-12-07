#!/usr/bin/env python3
"""Checks of the certificate page as _tools/build.py writes it
(/certificate/, /az/certificate/, /ru/certificate/): every part that
assets/certificate.js reads is on the page, and the texts do not say more
than the page can know.

Run from the site folder:
  python3 -I -B -m unittest discover -s _tools/test -p 'test_*.py'
The site is built in a temporary copy, so the pages of this folder stay as
they are. The build reads the app folders as always (see README.md); to
read them from other folders, name them in PETROGRAM_APP and OREGRAM_APP.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
LANGS = ('en', 'az', 'ru')
VOID = {'meta', 'link', 'br', 'img', 'input', 'hr', 'source', 'area', 'base', 'col', 'embed', 'param', 'track', 'wbr'}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def classes(self):
        return (self.attrs.get('class') or '').split()

    def nodes(self):
        for k in self.kids:
            if isinstance(k, Node):
                yield k
                yield from k.nodes()

    def find(self, cls=None, tag=None, **attrs):
        return [n for n in self.nodes()
                if (cls is None or cls in n.classes()) and (tag is None or n.tag == tag)
                and all(n.attrs.get(k.replace('_', '-')) == v for k, v in attrs.items())]

    def one(self, *args, **kw):
        found = self.find(*args, **kw)
        assert len(found) == 1, (args, kw, len(found))
        return found[0]

    def text(self):
        return ''.join(k if isinstance(k, str) else k.text() for k in self.kids)


class Tree(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.root = self.cur = Node('#root', {}, None)
        self.feed(page)
        self.close()

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def plain(row):
    """A text row as it reads on the page (without its little HTML)."""
    return re.sub(r'<[^>]+>', '', row)


class CertificatePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix='certificate-page-'))
        copy = cls.tmp / 'site'
        shutil.copytree(SITE, copy, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
        r = subprocess.run([sys.executable, '-I', '-B', str(copy / '_tools' / 'build.py')], cwd=copy,
                           env=dict(os.environ), capture_output=True, text=True, encoding='utf-8')
        if r.returncode:
            shutil.rmtree(cls.tmp, ignore_errors=True)
            raise RuntimeError('build.py failed:\n' + r.stdout + r.stderr[-3000:])
        scope = {}
        exec((copy / '_tools' / 'site_texts.py').read_text(encoding='utf-8'), scope)
        cls.tx = scope['TX']
        cls.script = (copy / 'assets' / 'certificate.js').read_text(encoding='utf-8')
        cls.sitemap = (copy / 'sitemap.xml').read_text(encoding='utf-8')
        cls.pages = {}
        for lang in LANGS:
            html = (copy / ('' if lang == 'en' else lang) / 'certificate' / 'index.html').read_text(encoding='utf-8')
            cls.pages[lang] = (html, Tree(html).root)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def each(self):
        """(row index, page, its tree, its main.cert) for each language."""
        return [(i, *self.pages[lang], self.pages[lang][1].one('cert', tag='main')) for i, lang in enumerate(LANGS)]

    def state(self, main, name):
        return main.one('cert-state', data_state=name)

    def test_without_scripts_the_page_says_that_it_needs_them(self):
        for i, _, _, main in self.each():
            noscript = self.state(main, 'loading').one(tag='noscript')
            self.assertEqual(noscript.text().strip(), self.tx['cert_noscript'][i])
            self.assertNotIn(self.tx['cert_error'][i], noscript.text())

    def test_every_text_the_script_shows_is_on_the_page(self):
        keys = set(re.findall(r'main\.dataset\.(\w+)', self.script))
        self.assertEqual(keys, {'noid', 'none', 'error', 'framed', 'months', 'dateform'})
        for i, _, _, main in self.each():
            for key in keys:
                self.assertEqual(main.attrs.get('data-' + key), self.tx['cert_' + key][i], key)
            # The dates are written with the page's own month names.
            self.assertEqual(len(main.attrs['data-months'].split(' ')), 12)
            self.assertEqual(sorted(re.findall(r'\{[dmy]\}', main.attrs['data-dateform'])), ['{d}', '{m}', '{y}'])

    def test_every_block_and_cell_the_script_fills_is_on_the_page(self):
        states = set(re.findall(r"show\('(\w+)'", self.script))
        self.assertEqual(states, {'none', 'off', 'ok'})
        cells = set(re.findall(r"put\('([\w-]+)'", self.script))
        self.assertEqual(cells, {'c-name', 'c-course', 'c-result', 'c-date', 'c-id'})
        classes = set(re.findall(r"querySelector(?:All)?\('\.([\w-]+)'\)", self.script))
        self.assertIn("'.lang-menu a, .foot-langs a'", self.script)
        for i, _, root, main in self.each():
            self.assertFalse('hidden' in self.state(main, 'loading').attrs)
            for name in states:
                block = self.state(main, name)
                self.assertIs(block.parent, main, name)
                self.assertIn('hidden', block.attrs, name)
            for name in ('none', 'off'):
                self.state(main, name).one('cert-why', tag='p')
            ok = self.state(main, 'ok')
            for cls in cells:
                ok.one(cls)
            for cls in classes:
                self.assertTrue(main.find(cls), cls)
            ok.one('c-app', tag='a')
            # The language links that keep the certificate number.
            for box in ('lang-menu', 'foot-langs'):
                hrefs = [a.attrs['href'] for a in root.one(box).find(tag='a')]
                self.assertEqual(hrefs, ['/certificate/', '/az/certificate/', '/ru/certificate/'])

    def test_a_check_that_cannot_be_made_has_its_own_block(self):
        for i, _, _, main in self.each():
            off, none = self.state(main, 'off'), self.state(main, 'none')
            self.assertEqual(off.one(tag='h1').text(), plain(self.tx['cert_h_off'][i]))
            self.assertNotEqual(off.one(tag='h1').text(), none.one(tag='h1').text())
            # Too many lookups, a server error or no connection: the text says
            # to try again later, in every language.
            self.assertEqual(main.attrs['data-error'], self.tx['cert_error'][i])
        self.assertIn('try again', self.tx['cert_error'][0])

    def test_the_lookup_goes_through_petrograms_server(self):
        # Since December 2026 the page asks PetroGram's server function
        # certificateLookup, not the database; its answer has no time of the
        # last change, so the "last updated" row and the "refused" text
        # (a database answer) are gone.
        self.assertIn('https://europe-west1-petrogram-9bc6a.cloudfunctions.net/certificateLookup', self.script)
        self.assertNotIn('firestore', self.script.lower())
        for key in ('cert_updated', 'cert_closed'):
            self.assertNotIn(key, self.tx)
        for _, html, _, main in self.each():
            self.assertFalse(main.find('cert-updated'))
            self.assertFalse(main.find('c-updated'))
            self.assertNotIn('data-closed', main.attrs)
            self.assertNotIn('firestore', html.lower())

    def test_the_page_says_the_server_marks_the_exam_and_issues_the_certificate(self):
        # Since December 2026 the certificate exam is taken online in the app
        # and marked by PetroGram's server, which gives the number and date;
        # the page shows what the server holds. The old wording (the result
        # recorded on the phone, not checked, put online by its holder, and
        # before 29 November 2026 "in our records") is gone in every language.
        old = {'en': ('in our records', 'The holder passed', "on the holder's phone",
                      'does not check the result', 'put online by its holder'),
               'az': ('qeydlərimizdə', 'nəticə ilə verib', 'telefonunda qeyd edir',
                      'nəticəni yoxlamır', 'onlayn yerləşdirib'),
               'ru': ('в наших записях', 'Владелец сдал', 'на его телефоне',
                      'не проверяет результат', 'размещён онлайн его владельцем')}
        new = {'en': ('server', 'marked by', 'not on the phone', 'online'),
               'az': ('server', 'qiymətləndirilir', 'telefonda deyil', 'onlayn'),
               'ru': ('сервер', 'проверяется', 'а не на телефоне', 'онлайн')}
        for i, html, _, main in self.each():
            lang = LANGS[i]
            ok = self.state(main, 'ok')
            valid = ok.one('cert-valid').text().replace('✓', '').strip()
            about = ok.find(tag='li')[0].text()
            self.assertEqual(valid, self.tx['cert_valid'][i])
            self.assertEqual(about, plain(self.tx['cert_about_1'][i]))
            self.assertIn(new[lang][0], valid.lower(), lang)
            for phrase in new[lang]:
                self.assertIn(phrase, about, (lang, phrase))
            # The exam itself is unchanged: timed, 40 questions, pass mark 80%.
            for fact in ('40', '80%'):
                self.assertIn(fact, about, (lang, fact))
            for phrase in old[lang]:
                self.assertNotIn(phrase, html, (lang, phrase))

    def test_the_page_stays_out_of_search_engines(self):
        for _, html, _, _ in self.each():
            self.assertIn('<meta name="robots" content="noindex">', html)
            self.assertRegex(html, r'<script src="/assets/certificate\.js\?v=[0-9a-f]{8}" defer></script>')
        self.assertNotIn('/certificate/', self.sitemap)


if __name__ == '__main__':
    unittest.main()
