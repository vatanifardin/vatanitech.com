#!/usr/bin/env python3
"""The privacy pages take sections 6b to 6h from the app repositories' docs
(build.py: block_6b, blocks_6c). Nothing from there may put HTML or a script
into a page: the build must stop, before any page is written, when a section
number is not "6" and one to three letters, and a clean build must still
pass. The site is copied to a temporary folder and built there.

The app folders are found as build.py finds them (PETROGRAM_APP,
OREGRAM_APP, or ~/Developer/<app>, ~/<app>).
  python3 -I -B _tools/test/test_build_refuses_markup_in_app_docs.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[2]
MARKUP = ('<img/src=x/onerror=alert(document.domain)>', '<svg/onload=alert(1)>')


def app_folder(folder, env):
    places = [Path.home() / 'Developer' / folder, Path.home() / folder]
    if os.environ.get(env):
        places = [Path(os.environ[env]).expanduser()]
    return next((p for p in places if (p / 'docs').is_dir()), None)


PETROGRAM = app_folder('petrogram', 'PETROGRAM_APP')


def build(work, petrogram):
    """Copies the site into [work] and builds it there with the PetroGram
    docs of [petrogram]; returns the copy and the finished process."""
    copy = Path(work) / 'site'
    shutil.copytree(SITE, copy, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__'))
    env = dict(os.environ, PETROGRAM_APP=str(petrogram))
    run = subprocess.run([sys.executable, '-I', '-B', str(copy / '_tools' / 'build.py')], cwd=copy,
                         env=env, capture_output=True, text=True, encoding='utf-8')
    return copy, run


def pages(copy):
    return {p: p.read_text(encoding='utf-8') for p in copy.rglob('*.html')}


@unittest.skipUnless(PETROGRAM, 'PetroGram app folder not found')
class MarkupInAppDocsTest(unittest.TestCase):
    def evil_docs(self, work, in_6b=True, in_6c=True):
        evil = Path(work) / 'petrogram'
        shutil.copytree(PETROGRAM / 'docs', evil / 'docs')
        acc = (evil / 'docs/ACCOUNT_SETUP.md').read_text(encoding='utf-8')
        add = (evil / 'docs/PRIVACY_ADDITIONS.md').read_text(encoding='utf-8')
        a0, p0 = '**English.** 6b. Optional account.', '**6c. Crash reports.**'
        self.assertIn(a0, acc, 'the docs changed: update the markers')
        self.assertIn(p0, add, 'the docs changed: update the markers')
        if in_6b:
            acc = acc.replace(a0, '**English.** 6b' + MARKUP[0] + '. Optional <i>account</i>.', 1)
        if in_6c:
            add = add.replace(p0, '**6c' + MARKUP[1] + '. Crash <b>reports</b>.**', 1)
        (evil / 'docs/ACCOUNT_SETUP.md').write_text(acc, encoding='utf-8')
        (evil / 'docs/PRIVACY_ADDITIONS.md').write_text(add, encoding='utf-8')
        return evil

    def test_markup_in_a_section_number_stops_the_build(self):
        for in_6b, in_6c in ((True, True), (True, False), (False, True)):
            with tempfile.TemporaryDirectory() as work:
                copy, run = build(work, self.evil_docs(work, in_6b, in_6c))
                self.assertNotEqual(run.returncode, 0, run.stdout)
                self.assertIn('build stopped', run.stderr)
                self.assertNotIn('built', run.stdout)
                for path, text in pages(copy).items():
                    for m in MARKUP:
                        self.assertNotIn(m, text, path)
                # Nothing was written: the pages are the ones of the repository.
                self.assertEqual((copy / 'petrogram/privacy/index.html').read_bytes(),
                                 (SITE / 'petrogram/privacy/index.html').read_bytes())

    def test_a_clean_build_still_passes(self):
        with tempfile.TemporaryDirectory() as work:
            copy, run = build(work, PETROGRAM)
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            text = (copy / 'petrogram/privacy/index.html').read_text(encoding='utf-8')
            self.assertIn('<h2>6b. ', text)
            self.assertIn('<h2>6c. ', text)
            self.assertIn('<h2>6ب. ', text)  # the Arabic section 6b


if __name__ == '__main__':
    unittest.main()
