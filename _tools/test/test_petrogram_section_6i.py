#!/usr/bin/env python3
"""PetroGram's privacy policy takes sections 6c to 6j from the app's
docs/PRIVACY_ADDITIONS.md (build.py: blocks_6c). Section 6i (camera, photos
and Pro data on the phone) came on 6 December 2026: the build puts it after
6h in every language (6ط in Arabic). Section 6j (PetroGram's server
functions) is planned by the app's security work (6 December 2026): the
build takes it as an eighth section, after 6i (6ي in Arabic), and still
stops, with a clear message, when a language has a ninth. The site is
copied to a temporary folder and built there, with a copy of PetroGram's
docs that has a 6i (and, where a test says so, a 6j) in every language
(added when the checkout has none yet).

The PetroGram folder is found as build.py finds it (PETROGRAM_APP, or
~/Developer/petrogram, ~/petrogram).
  python3 -I -B _tools/test/test_petrogram_section_6i.py
"""
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_build_refuses_markup_in_app_docs import PETROGRAM, build  # noqa: E402

LAST = re.compile(r'^\*\*6(h|ح)\..*$', re.M)  # section 6h, the last one before 6i


@unittest.skipUnless(PETROGRAM, 'PetroGram app folder not found')
class Sections6iAnd6jTest(unittest.TestCase):
    def docs(self, work, extra=''):
        """A copy of PetroGram's docs with a section 6i in every language,
        and [extra] (a further section) after it."""
        out = Path(work) / 'petrogram'
        shutil.copytree(PETROGRAM / 'docs', out / 'docs')
        path = out / 'docs/PRIVACY_ADDITIONS.md'
        md = path.read_text(encoding='utf-8')
        self.assertEqual(len(LAST.findall(md)), 7, 'the docs changed: update the marker')
        if '**6i.' not in md:
            md = LAST.sub(lambda m: m.group(0) + '\n\n' + ('**6ط. Test camera.** Test body.' if m.group(1) == 'ح'
                                                          else '**6i. Test camera.** Test body.'), md)
        if extra:
            md = re.sub(r'^(\*\*6(i|ط)\..*)$', lambda m: m.group(1) + '\n\n' + extra, md, flags=re.M)
        path.write_text(md, encoding='utf-8')
        return out

    def docs_6j(self, work, extra=''):
        """As docs(), with a section 6j (6ي in Arabic) after 6i in every
        language (when the checkout has none yet), and [extra] after it."""
        out = self.docs(work)
        path = out / 'docs/PRIVACY_ADDITIONS.md'
        md = path.read_text(encoding='utf-8')
        if '**6j.' not in md:
            md = re.sub(r'^(\*\*6(i|ط)\..*)$',
                        lambda m: m.group(1) + '\n\n' + ('**6ي. Test server.** Test body.' if m.group(2) == 'ط'
                                                          else '**6j. Test server.** Test body.'), md, flags=re.M)
        if extra:
            md = re.sub(r'^(\*\*6(j|ي)\..*)$', lambda m: m.group(1) + '\n\n' + extra, md, flags=re.M)
        path.write_text(md, encoding='utf-8')
        return out

    def test_6i_follows_6h_in_every_language(self):
        with tempfile.TemporaryDirectory() as work:
            copy, run = build(work, self.docs(work))
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            text = (copy / 'petrogram/privacy/index.html').read_text(encoding='utf-8')
            for h, i, n in (('6h', '6i', 6), ('6ح', '6ط', 1)):   # six languages, and Arabic
                self.assertEqual(text.count(f'<h2>{i}. '), n, i)
                starts = [m.start() for m in re.finditer(f'<h2>{h}\\. ', text)]
                self.assertEqual(len(starts), n, h)
                for s in starts:
                    self.assertLess(s, text.index(f'<h2>{i}. ', s), (h, s))
                    self.assertEqual(text.find('<h2>', s + 1), text.index(f'<h2>{i}. ', s), (h, s))

    def test_6j_follows_6i_in_every_language(self):
        with tempfile.TemporaryDirectory() as work:
            copy, run = build(work, self.docs_6j(work))
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            text = (copy / 'petrogram/privacy/index.html').read_text(encoding='utf-8')
            for i, j, n in (('6i', '6j', 6), ('6ط', '6ي', 1)):   # six languages, and Arabic
                self.assertEqual(text.count(f'<h2>{j}. '), n, j)
                starts = [m.start() for m in re.finditer(f'<h2>{i}\\. ', text)]
                self.assertEqual(len(starts), n, i)
                for s in starts:
                    self.assertEqual(text.find('<h2>', s + 1), text.index(f'<h2>{j}. ', s), (i, s))

    def test_an_unknown_ninth_section_stops_the_build(self):
        with tempfile.TemporaryDirectory() as work:
            copy, run = build(work, self.docs_6j(work, '**6k. Unknown.** Body.'))
            self.assertNotEqual(run.returncode, 0, run.stdout)
            self.assertIn('build stopped', run.stderr)
            self.assertIn('5 to 8 expected', run.stderr)
            self.assertNotIn('built', run.stdout)


if __name__ == '__main__':
    unittest.main()
