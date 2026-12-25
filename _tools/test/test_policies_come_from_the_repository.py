#!/usr/bin/env python3
"""Every app's privacy policy is written in one place: the repository
"privacy-policies", <app>/privacy.<language>.md (owner, 24 December 2026).
build.py reads the files (policy_secs) and keeps no policy text of its own.

Checked here, with the site copied to a temporary folder and built there:
  - a sentence added to a file is on that app's page, in that language, and
    nowhere else;
  - the pages in this repository are the pages the build writes from the
    files as they are now (after a change there: build, and commit both);
  - nothing in a file can become markup or a script: it is shown as text,
    and a link that is not https:// or mailto: stops the build;
  - a missing language, or no folder at all, stops the build before any page
    is written; the languages of a policy are the site's three and every
    language that the app offers (owner, 25 December 2026);
  - the website's own files hold no sentence of a policy.

The folder is found as build.py finds it (POLICIES_REPO, or
~/Developer/privacy-policies, ~/Projects/privacy-policies,
~/privacy-policies); without it the tests are skipped.
  python3 -I -B _tools/test/test_policies_come_from_the_repository.py
"""
import ast
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}
# The apps whose policy is on the site, and the languages of each.
SEVEN = ['en', 'az', 'ru', 'ar', 'es', 'fr', 'zh']
THREE = ['en', 'az', 'ru']
APPS = {'agah': THREE, 'azphalt': THREE,
        'bible-guardians': THREE + ['es', 'fr', 'pt', 'de', 'it', 'pl'],
        'domino-freedom': THREE,
        'marinegram': SEVEN + ['pt', 'tr', 'fil', 'ur', 'hi'],
        'oghuz-legends': THREE + ['tr'],
        'oregram': SEVEN + ['pt', 'tr', 'id', 'de', 'it', 'fa', 'ja', 'ko', 'zhHant'],
        'petrogram': SEVEN + ['pt', 'tr', 'id', 'ms', 'de', 'nl', 'nb', 'fa', 'ja'],
        'quran-guardians': THREE + ['ar', 'tr', 'id', 'fa', 'ur'],
        'torah-guardians': THREE + ['es', 'fr', 'pt', 'de', 'he', 'yi']}
RIGHT_TO_LEFT = ['ar', 'fa', 'ur', 'he', 'yi']


def languages_of_the_apps():
    """APP_LANGS as _tools/build.py writes it (read, not run). That these are
    the apps' own languages is checked in test_petrogram_languages.py."""
    tree = ast.parse((SITE / '_tools' / 'build.py').read_text(encoding='utf-8'))
    found = {n.targets[0].id: n.value for n in tree.body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
             and n.targets[0].id in ('PG_LANGS', 'ORE_CODES', 'APP_LANGS')}
    named = {'PG_CODES': [c for c, _, _ in ast.literal_eval(found['PG_LANGS'])], 'ORE_CODES': ast.literal_eval(found['ORE_CODES'])}
    return {k.value: named[v.id] if isinstance(v, ast.Name) else ast.literal_eval(v)
            for k, v in zip(found['APP_LANGS'].keys, found['APP_LANGS'].values)}


MARKUP = ('<img src=x onerror=alert(document.domain)>', '<script>alert(1)</script>')


def policies_folder():
    places = [Path.home() / 'Developer' / 'privacy-policies', Path.home() / 'Projects' / 'privacy-policies',
              Path.home() / 'privacy-policies']
    if os.environ.get('POLICIES_REPO'):
        places = [Path(os.environ['POLICIES_REPO']).expanduser()]
    return next((p for p in places if (p / 'petrogram' / 'privacy.en.md').is_file()), None)


POLICIES = policies_folder()


def app_folder(folder, env):
    places = [Path.home() / 'Developer' / folder, Path.home() / folder]
    if os.environ.get(env):
        places = [Path(os.environ[env]).expanduser()]
    return next((p for p in places if (p / 'docs').is_dir()), None)


def copy_of_the_policies(work):
    """A copy of the policy files (not of the repository's .git) to change."""
    out = Path(work) / 'policies'
    for app in APPS:
        shutil.copytree(POLICIES / app, out / app)
    return out


def build(work, policies):
    """Copies the site into [work] and builds it there with the policy files
    of [policies]; returns the copy and the finished process."""
    copy = Path(work) / 'site'
    shutil.copytree(SITE, copy, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
    env = dict(os.environ, POLICIES_REPO=str(policies))
    run = subprocess.run([sys.executable, '-I', '-B', str(copy / '_tools' / 'build.py')], cwd=copy,
                         env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return copy, run


def read(path):
    return path.read_text(encoding='utf-8')


def policy_pages(root):
    return {f'{pre}{app}/privacy/index.html': read(root / pre / app / 'privacy' / 'index.html')
            for app in APPS for pre in PRE.values()}


def words(markdown_or_html):
    """The bare words of a policy file or of a page's section: no notes
    between <!-- and -->, no tags, no Markdown marks."""
    x = re.sub(r'<!--.*?-->', '', markdown_or_html, flags=re.S)
    x = re.sub(r'</?(?:strong|span|a)\b[^>]*>', '', x)          # inside a word or beside a bracket
    x = re.sub(r'</?(?:h1|h2|p|ul|li|section|br)\b[^>]*>', ' ', x)
    x = re.sub(r'\[([^\]\n]+)\]\((?:https://|mailto:)[^)\s]+\)', r'\1', x)
    x = x.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    x = re.sub(r'<([\w.+-]+@[\w.-]+)>', r'\1', x)
    x = re.sub(r'(?m)^(#{1,2} |- )', '', x).replace('**', '')
    x = re.sub(r'(?m)^\*([^*\n]+)\*\s*$', r'\1', x)
    return x.split()


@unittest.skipUnless(POLICIES, 'the folder of the privacy policies was not found (POLICIES_REPO)')
class PoliciesComeFromTheRepository(unittest.TestCase):
    def test_every_published_policy_has_its_files(self):
        for app, langs in APPS.items():
            found = sorted(f.name for f in (POLICIES / app).glob('privacy.*'))
            self.assertEqual(found, sorted(f'privacy.{l}.md' for l in langs), app)

    def test_every_policy_is_in_every_language_of_its_app(self):
        """The site's three languages, and all that the app offers: each has
        its place in the menu of languages and on the English page, from
        right to left where it is written so."""
        offered = languages_of_the_apps()
        for app, langs in APPS.items():
            self.assertEqual(set(langs), set(THREE) | set(offered.get(app, [])), app)
            html = read(SITE / app / 'privacy' / 'index.html')
            self.assertEqual(re.findall(r'<section id="(\w+)"', html), langs, app)
            nav = re.search(r'<nav class="langs".*?</nav>', html, re.S).group(0)
            self.assertEqual(re.findall(r'href="#(\w+)"', nav), langs, app)
            self.assertEqual(re.findall(r'<section id="(\w+)" lang="[\w-]+" dir="rtl">', html),
                             [l for l in langs if l in RIGHT_TO_LEFT], app)
            for pre in ('az/', 'ru/'):
                nav = re.search(r'<nav class="langs".*?</nav>', read(SITE / pre / app / 'privacy' / 'index.html'), re.S).group(0)
                # (the site's own three lead to their pages, the others to their place on the English page)
                self.assertEqual([l for l in re.findall(rf'href="/{app}/privacy/#(\w+)"', nav) if l != 'en'],
                                 [l for l in langs if l not in THREE], (app, pre))

    def test_every_language_has_the_same_sections(self):
        """The headings of every language carry the numbers of the English
        ones, in the same order (Arabic letters in PetroGram's and
        OreGram's Arabic)."""
        def numbers(app, l):
            return re.findall(r'(?m)^## (\d+)', read(POLICIES / app / f'privacy.{l}.md'))
        for app, langs in APPS.items():
            for l in langs:
                self.assertEqual(numbers(app, l), numbers(app, 'en'), (app, l))

    def test_every_language_has_the_same_date(self):
        """The day and the year in the line under the title, as in English:
        a policy that changes changes in all its languages."""
        def day(app, l):
            line = read(POLICIES / app / f'privacy.{l}.md').split('\n')[2]
            return re.findall(r'\d{4}', line), sorted(re.findall(r'(?<!\d)\d\d?(?!\d)', line))
        months = {'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6, 'July': 7, 'August': 8,
                  'September': 9, 'October': 10, 'November': 11, 'December': 12}
        for app, langs in APPS.items():
            line = read(POLICIES / app / 'privacy.en.md').split('\n')[2]
            month = next(str(n) for m, n in months.items() if m in line)
            year, numbers = day(app, 'en')
            for l in langs:
                # (Chinese, Japanese and Korean write the month as a number)
                self.assertIn(day(app, l), [(year, numbers), (year, sorted(numbers + [month]))], (app, l))

    def test_the_pages_say_what_the_files_say(self):
        """Word for word, each language of each page in this repository is
        its file (a failure here: build, and commit the pages)."""
        for app, langs in APPS.items():
            english_page = read(SITE / app / 'privacy' / 'index.html')
            for l in langs:
                want = words(read(POLICIES / app / f'privacy.{l}.md'))
                pages = [english_page] + ([read(SITE / PRE[l] / app / 'privacy' / 'index.html')] if l in ('az', 'ru') else [])
                for page in pages:
                    sec = re.search(rf'<section id="{l}"[^>]*>(.*?)</section>', page, re.S)
                    self.assertTrue(sec, (app, l))
                    got = words(sec.group(1))
                    self.assertEqual(len(got), len(want), (app, l))
                    self.assertTrue(got == want, (app, l, next((a, b) for a, b in zip(got, want) if a != b)
                                                  if got != want else ''))
            # the az/ and ru/ pages show their own language only
            for l in ('az', 'ru'):
                page = read(SITE / PRE[l] / app / 'privacy' / 'index.html')
                self.assertEqual(re.findall(r'<section id="(\w+)"', page), [l], (app, l))

    def test_a_clean_build_writes_the_pages_of_this_repository(self):
        with tempfile.TemporaryDirectory() as work:
            copy, run = build(work, POLICIES)
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            for path, text in policy_pages(copy).items():
                self.assertTrue(text == read(SITE / path).replace('\r\n', '\n'), path)

    def test_a_sentence_added_to_a_file_is_on_its_page_only(self):
        new = 'Yeni cümlə: bu yalnız sınaq üçündür.'
        with tempfile.TemporaryDirectory() as work:
            policies = copy_of_the_policies(work)
            with open(policies / 'marinegram' / 'privacy.az.md', 'a', encoding='utf-8', newline='\n') as f:
                f.write('\n' + new + '\n')
            copy, run = build(work, policies)
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            have = sorted(str(p.relative_to(copy)).replace('\\', '/') for p in copy.rglob('*.html') if new in read(p))
            self.assertEqual(have, ['az/marinegram/privacy/index.html', 'marinegram/privacy/index.html'])
            english_page = read(copy / 'marinegram/privacy/index.html')
            az = re.search(r'<section id="az"[^>]*>(.*?)</section>', english_page, re.S).group(1)
            self.assertIn(f'<p>{new}</p>', az)

    def test_every_app_of_the_site_has_its_policy(self):
        """Each app with a page has its policy page, in the sitemap, and no
        policy says it is a draft (owner, 24 December 2026: all ten are
        published)."""
        sitemap = read(SITE / 'sitemap.xml')
        for app in APPS:
            for pre in PRE.values():
                self.assertTrue((SITE / pre / app / 'index.html').is_file(), (app, pre))
                self.assertIn(f'<loc>https://vatanitech.com/{pre}{app}/privacy/</loc>', sitemap)
            for f in (POLICIES / app).glob('privacy.*.md'):
                text = read(f)
                for word in ('<!--', 'draft', 'not published', 'layihə', 'dərc edilməyib', 'проект от', 'не опубликована'):
                    self.assertNotIn(word, text, f.name)

    def test_markup_in_a_file_is_shown_as_text(self):
        with tempfile.TemporaryDirectory() as work:
            policies = copy_of_the_policies(work)
            for i, name in enumerate(('petrogram/privacy.en.md', 'agah/privacy.ru.md')):
                with open(policies / name, 'a', encoding='utf-8', newline='\n') as f:
                    f.write(f'\n## 99. {MARKUP[i]}\n\n- item {MARKUP[1 - i]}\n\nText **{MARKUP[i]}** end.\n')
            copy, run = build(work, policies)
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            for path in copy.rglob('*.html'):
                for m in MARKUP:
                    self.assertNotIn(m, read(path), path)
            self.assertIn('<h2>99. &lt;img src=x onerror=alert(document.domain)&gt;</h2>',
                          read(copy / 'petrogram/privacy/index.html'))

    def stops(self, change, message):
        """The build stops with [message] after [change] to a copy of the
        policy files, and writes no page."""
        with tempfile.TemporaryDirectory() as work:
            policies = copy_of_the_policies(work)
            change(policies)
            copy, run = build(work, policies)
            self.assertNotEqual(run.returncode, 0, run.stdout)
            self.assertIn('build stopped', run.stderr)
            self.assertIn(message, run.stderr)
            self.assertNotIn('built', run.stdout)
            for path, text in policy_pages(copy).items():
                self.assertEqual((copy / path).read_bytes(), (SITE / path).read_bytes(), path)

    def add(self, name, text):
        def change(policies):
            with open(policies / name, 'a', encoding='utf-8', newline='\n') as f:
                f.write('\n' + text + '\n')
        return change

    def test_a_link_that_is_not_https_or_mailto_stops_the_build(self):
        self.stops(self.add('azphalt/privacy.en.md', 'See [this](javascript:alert(1)).'), 'azphalt/privacy.en.md')
        self.stops(self.add('oregram/privacy.fr.md', 'Voir [ceci](http://example.com/).'), 'oregram/privacy.fr.md')

    def test_a_heading_the_build_does_not_know_stops_it(self):
        self.stops(self.add('quran-guardians/privacy.az.md', '### Kiçik başlıq'), 'quran-guardians/privacy.az.md')

    def test_a_private_address_stops_the_build(self):
        self.stops(self.add('marinegram/privacy.ru.md', 'Пишите: someone@' + 'gmail.com'), 'marinegram/privacy.ru.md')

    def test_a_missing_language_stops_the_build(self):
        self.stops(lambda policies: (policies / 'agah' / 'privacy.ru.md').unlink(), 'agah')
        # a language that the app offers, besides the site's three
        self.stops(lambda policies: (policies / 'oghuz-legends' / 'privacy.tr.md').unlink(), 'privacy.tr.md')

    def test_a_file_the_build_does_not_know_stops_it(self):
        self.stops(lambda policies: shutil.copy(policies / 'agah' / 'privacy.ru.md', policies / 'agah' / 'privacy.xx.md'),
                   'privacy.xx.md')

    def test_without_the_folder_the_build_stops(self):
        with tempfile.TemporaryDirectory() as work:
            empty = Path(work) / 'nothing-here'
            empty.mkdir()
            copy, run = build(work, empty)
            self.assertNotEqual(run.returncode, 0, run.stdout)
            self.assertIn('build stopped', run.stderr)
            self.assertIn('POLICIES_REPO', run.stderr)
            self.assertNotIn('built', run.stdout)

    def test_the_website_keeps_no_policy_text(self):
        """One place to edit: no long sentence of a policy file is written in
        the website's own files (_tools). The files that made PetroGram's and
        OreGram's policies until 24 December 2026 are gone."""
        for gone in ('privacy_old.html', 'privacy_texts.py', 'server_texts.py'):
            self.assertFalse((SITE / '_tools' / gone).exists(), gone)
        tools = '\n'.join(read(p) for p in (SITE / '_tools').glob('*.py'))
        # (the old policies of Petro-Rulers and Geo-Rulers, no longer on the
        # site, stay in solo_texts.py and share a few general sentences)
        for app in APPS:
            for l in THREE:
                text = re.sub(r'<!--.*?-->', '', read(POLICIES / app / f'privacy.{l}.md'), flags=re.S)
                title = re.search(r'(?m)^# (.+)$', text).group(1)
                self.assertNotIn(f'# {title}\n', tools, (app, l))
                long_ones = [p for p in text.split('\n') if len(p) > 200 and not p.startswith(('#', '-', '*'))]
                self.assertTrue(long_ones, (app, l))
                kept = [p[:80] for p in long_ones if p in tools]
                self.assertEqual(kept, [], (app, l))


@unittest.skipUnless(POLICIES, 'the folder of the privacy policies was not found (POLICIES_REPO)')
class PetroGramSections(unittest.TestCase):
    """PetroGram's policy has the parts 6b to 6j after section 6, in that
    order, in every language (Arabic letters in Arabic). Until 24 December
    2026 the build took them from the app's docs; the app's docs still keep
    a copy (docs/ACCOUNT_SETUP.md part 3, docs/PRIVACY_ADDITIONS.md), and it
    must say what the policy says."""

    LETTERS = 'bcdefghij'
    ARABIC = ['ب', 'ج', 'د', 'هـ', 'و', 'ز', 'ح', 'ط', 'ي']

    def headings(self, l):
        return re.findall(r'(?m)^## (\S+?)[.．、]', read(POLICIES / 'petrogram' / f'privacy.{l}.md'))

    def test_6b_to_6j_in_order_in_every_language(self):
        for l in APPS['petrogram']:
            parts = ['6' + x for x in (self.ARABIC if l == 'ar' else self.LETTERS)]
            got = self.headings(l)
            a = got.index('6')
            self.assertEqual(got[a + 1:a + 1 + len(parts)], parts, l)
            self.assertEqual(got[a + 1 + len(parts)], '7', l)

    def test_the_apps_docs_say_the_same(self):
        app = app_folder('petrogram', 'PETROGRAM_APP')
        if not app:
            self.skipTest('the PetroGram app folder was not found (PETROGRAM_APP)')
        docs = read(app / 'docs' / 'PRIVACY_ADDITIONS.md')
        names = re.findall(r'(?m)^## (.+)$', docs[docs.index('\n## English\n'):])
        self.assertEqual(len(names), 7, names)
        differ = []
        for l, name in zip(SEVEN, names):
            policy = ' '.join(read(POLICIES / 'petrogram' / f'privacy.{l}.md').split())
            i = docs.index(f'\n## {name}\n')
            j = docs.find('\n## ', i + 3)
            found = re.findall(r'\*\*(6\S+?)\s(.+?)[.。]\*\*\s(.+)', docs[i:j if j > 0 else None])
            self.assertEqual(len(found), 8, (l, 'sections 6c to 6j in the docs'))
            for num, title, body in found:
                if f'## {num.rstrip(".")}. {title} {" ".join(body.split())}' not in policy:
                    differ.append((l, num))
        self.assertEqual(differ, [], 'the docs of the PetroGram app and its privacy policy say different things: '
                         'make the docs say what the policy says')


if __name__ == '__main__':
    unittest.main()
