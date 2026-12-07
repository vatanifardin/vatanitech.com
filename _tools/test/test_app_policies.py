#!/usr/bin/env python3
"""Checks of the privacy policies, terms of use and delete pages of the apps
that _tools/build.py writes. Run: python3 -I _tools/test/test_app_policies.py

The site is built in a temporary copy of this folder, so the real pages do
not change. The build reads PetroGram's and OreGram's app folders: name them
in PETROGRAM_APP and OREGRAM_APP (README.md); without them the test is
skipped.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRE = {'en': '', 'az': 'az/', 'ru': 'ru/'}        # the site's languages
DOC_LANGS = ['en', 'az', 'ru', 'ar', 'es', 'fr', 'zh']
# The apps whose pages are removed before the build (see setUpModule).
# Petro-Rulers left the site on 6 December 2026: its old addresses are now
# pages that lead to PetroGram's (test_petro_rulers_left_the_site.py).
APPS = ('petrogram', 'petro-rulers', 'geo-rulers', 'oregram', 'marinegram', 'quran-guardians')
TMP = OUT = None


def setUpModule():
    global TMP, OUT
    missing = [k for k in ('PETROGRAM_APP', 'OREGRAM_APP') if not os.environ.get(k)]
    if missing:
        raise unittest.SkipTest('set ' + ' and '.join(missing) + ' to the app folders (README.md)')
    TMP = tempfile.mkdtemp(prefix='site-test-')
    OUT = os.path.join(TMP, 'site')
    shutil.copytree(SITE, OUT, ignore=shutil.ignore_patterns('.git'))
    # The apps' pages are removed first: a page the build no longer writes
    # makes the test fail instead of passing on the old copy.
    for pre in PRE.values():
        for app in APPS:
            for folder, _, files in os.walk(os.path.join(OUT, pre + app)):
                if 'index.html' in files:
                    os.remove(os.path.join(folder, 'index.html'))
    run = subprocess.run([sys.executable, '-I', os.path.join(OUT, '_tools', 'build.py')], cwd=OUT,
                         capture_output=True, text=True, encoding='utf-8', errors='replace')
    if run.returncode:
        shutil.rmtree(TMP, ignore_errors=True)
        raise RuntimeError('the build failed:\n' + run.stdout + run.stderr)


def tearDownModule():
    if TMP:
        shutil.rmtree(TMP, ignore_errors=True)


def page(path, l='en', root=None):
    """The page at the address path ('geo-rulers/privacy'), in language l,
    as built here (or as it is in the folder root)."""
    with open(os.path.join(root or OUT, PRE[l] + path, 'index.html'), encoding='utf-8') as f:
        return f.read()


def main(html):
    return html[html.index('<main'):html.index('</main>')]


def sections(html):
    """language -> (the opening tag, the text) of each part of a page."""
    return {m.group(2): (m.group(1), m.group(3))
            for m in re.finditer(r'(<section id="(\w+)"[^>]*>)(.*?)</section>', html, re.S)}


class Case(unittest.TestCase):
    # A failure names the missing or unwanted words, not the whole page.
    def has(self, text, words, where):
        self.assertEqual([w for w in words if w not in text], [], where)

    def lacks(self, text, words, where):
        self.assertEqual([w for w in words if w in text], [], where)


class SevenLanguages(Case):
    """Geo-Rulers has its policy and terms in the languages of the app: all of them on the English page, Arabic from right
    to left, and a menu that leads to each one."""

    def test_english_page_has_every_language(self):
        for path in ('geo-rulers/privacy', 'geo-rulers/terms', 'geo-rulers/delete-account'):
            secs = sections(main(page(path)))
            self.assertEqual(list(secs), DOC_LANGS, path)
            self.assertEqual(secs['ar'][0], '<section id="ar" lang="ar" dir="rtl">', path)
            self.assertEqual(secs['zh'][0], '<section id="zh" lang="zh-Hans">', path)
            nav = re.search(r'<nav class="langs".*?</nav>', page(path), re.S).group(0)
            self.has(nav, [f'href="#{l}"' for l in DOC_LANGS], path)

    def test_azerbaijani_and_russian_pages_link_the_others(self):
        for path in ('geo-rulers/privacy', 'geo-rulers/terms', 'geo-rulers/delete-account'):
            for l in ('az', 'ru'):
                html = page(path, l)
                self.assertEqual(list(sections(main(html))), [l], (path, l))
                self.has(html, [f'href="/{path}/#{x}"' for x in ('ar', 'es', 'fr', 'zh')], (path, l))

    def test_policy_description_counts_the_languages(self):
        for path in ('geo-rulers/privacy',):
            self.has(re.search(r'<meta name="description"[^>]*>', page(path)).group(0), ['in seven languages'], path)


class MessagesKeptOnThePhone(Case):
    """Section 2 of the Geo-Rulers policy says what the app keeps of a
    message to us (lib/direct_message.dart of the app): the
    draft of the message being written, and at most 20 waiting messages, the
    oldest deleted first, with no time limit (the phone's clock may be
    wrong). Geo-Rulers' delete page names the draft too."""

    DRAFT = {'en': 'the draft of the message you are writing to us', 'az': 'mesajın qaralaması',
             'ru': 'черновик сообщения', 'ar': 'مسودة الرسالة', 'es': 'el borrador del mensaje',
             'fr': 'le brouillon du message', 'zh': '留言草稿'}
    OLDEST = {'en': 'the oldest are deleted first', 'az': 'əvvəlcə ən köhnələri silinir',
              'ru': 'сначала удаляются самые старые', 'ar': 'تُحذف الأقدم أولًا',
              'es': 'se borran primero los más antiguos', 'fr': 'les plus anciens sont supprimés en premier',
              'zh': '先删除最早的留言'}
    # The time limit the apps no longer have.
    DAYS = {'en': '30 days at most', 'az': 'ən çoxu 30 gün', 'ru': 'не дольше 30 дней',
            'ar': '30 يومًا على الأكثر', 'es': 'como máximo 30 días', 'fr': '30 jours au maximum',
            'zh': '最长 30 天'}

    def check(self, l, text, where):
        stored = text[text.index('<h2>2.'):text.index('<h2>3.')]
        self.has(stored, [self.DRAFT[l], self.OLDEST[l]], where)
        self.lacks(text, [self.DAYS[l]], where)

    def test_policies_name_the_draft_and_no_time_limit(self):
        for app in ('geo-rulers',):
            secs = sections(main(page(f'{app}/privacy')))
            self.assertEqual(list(secs), DOC_LANGS, app)
            for l, (_, text) in secs.items():
                self.check(l, text, (app, l))
            for l in ('az', 'ru'):
                self.check(l, main(page(f'{app}/privacy', l)), (app, l, 'page'))

    def test_geo_rulers_delete_page_names_the_draft(self):
        secs = sections(main(page('geo-rulers/delete-account')))
        for l, (_, text) in secs.items():
            self.has(text, [self.DRAFT[l]], l)
        for l in ('az', 'ru'):
            self.has(main(page('geo-rulers/delete-account', l)), [self.DRAFT[l]], (l, 'page'))


class GeoRulersPages(Case):
    """Geo-Rulers is a tool app without an account: its pages are its own,
    not OreGram's."""

    def test_policy_is_the_tool_apps(self):
        for l, camera in (('en', 'camera'), ('az', 'kamera'), ('ru', 'камер')):
            text = main(page('geo-rulers/privacy', l))
            self.has(text, [camera], l)
            self.lacks(text, ('scoreboard', 'sign-in', 'Sign in', 'Firebase', 'Firestore', 'Petro', 'OreGram'), l)

    def test_terms_are_the_tool_apps(self):
        for l in PRE:
            self.lacks(main(page('geo-rulers/terms', l)), ('Petro', 'OreGram', 'scoreboard'), l)

    def test_delete_page_says_there_is_no_account(self):
        said = {'en': 'Geo-Rulers has no account', 'az': 'Geo-Rulers-da hesab yoxdur',
                'ru': 'В Geo-Rulers нет аккаунта'}
        for l in PRE:
            html = page('geo-rulers/delete-account', l)
            self.has(re.search(r'<title>(.*?)</title>', html).group(1), [said[l]], l)
            self.has(main(html), [said[l]], l)
            self.lacks(main(html), ('<ol>', 'Delete my account', 'Hesabımı sil', 'Delete my PetroGram account',
                                    'scoreboard'), l)

    def test_app_page_has_no_delete_link(self):
        for l, pre in PRE.items():
            self.lacks(page('geo-rulers', l), ['delete-account'], l)
            self.has(page('oregram', l), [f'href="/{pre}oregram/delete-account/"'], l)


class DeleteByEmail(Case):
    """Way 2 (by email) deletes an account only once its owner has confirmed
    from the account's address, in every language."""

    CONFIRM = {'en': 'confirmed from that address', 'az': 'həmin ünvandan təsdiqlədikdən',
               'ru': 'подтверждения с этого адреса', 'ar': 'تؤكد من ذلك العنوان',
               'es': 'confirmado desde esa dirección', 'fr': 'confirmation depuis cette adresse',
               'zh': '从该地址确认'}

    def check(self, secs, app):
        for l, (_, text) in secs.items():
            way2 = re.findall(r'<ol>(.*?)</ol>', text, re.S)[1]
            steps = re.findall(r'<li>(.*?)</li>', way2, re.S)
            self.assertEqual(len(steps), 3, (app, l))
            self.has(steps[2], [self.CONFIRM[l]], (app, l))

    def test_way_2_asks_for_confirmation(self):
        for app in ('petrogram', 'oregram'):
            secs = sections(main(page(f'{app}/delete-account')))
            self.assertEqual(list(secs), DOC_LANGS, app)
            self.check(secs, app)
            for l in ('az', 'ru'):
                self.check(sections(main(page(f'{app}/delete-account', l))), app)
        self.has(page('petrogram/delete-account'), ['Delete my PetroGram account'], 'subject')


class OtherPagesUnchanged(Case):
    """MarineGram's and Quran Guardians' policy and terms, and OreGram's pages
    other than delete-account/, stay as they are in the repository (build and
    commit the pages together)."""

    def test_same_as_in_the_repository(self):
        paths = [f'{a}/{k}' for a in ('marinegram', 'quran-guardians', 'oregram') for k in ('privacy', 'terms')]
        for path in paths + ['oregram']:
            for l in PRE:
                self.assertTrue(main(page(path, l)) == main(page(path, l, SITE)), (path, l))


class PagesOfTheAppFolders(Case):
    """PetroGram's policy (sections 6b to 6h come from the app folder) and the
    delete pages of PetroGram and OreGram are in the repository as the build
    writes them: when the apps' docs change, build with the new docs and
    commit the pages together (until 29 November 2026 they still had the old
    section 6h)."""

    def test_same_as_in_the_repository(self):
        for path in ('petrogram/privacy', 'petrogram/delete-account', 'oregram/delete-account'):
            for l in PRE:
                self.assertTrue(main(page(path, l)) == main(page(path, l, SITE)), (path, l))


class AppCheckInPetroGramOnly(Case):
    """PetroGram's policy names App Check (lib/app_check.dart of the app) in
    section 3 and among the services of section 8, in every language. OreGram
    has no App Check, and its policy names none."""

    WORDS = ['App Check', 'Play Integrity', 'DeviceCheck']

    def test_petrogram_names_it_in_sections_3_and_8(self):
        secs = sections(main(page('petrogram/privacy')))
        self.assertEqual(list(secs), DOC_LANGS)
        for l, (_, text) in secs.items():
            for a, b in (('<h2>3.', '<h2>4.'), ('<h2>8.', '<h2>9.')):
                self.has(text[text.index(a):text.index(b)], self.WORDS, (l, a))
        for l in ('az', 'ru'):
            self.has(main(page('petrogram/privacy', l)), self.WORDS, (l, 'page'))

    def test_oregram_names_none(self):
        for l in PRE:
            self.lacks(main(page('oregram/privacy', l)), self.WORDS, l)


class RightsNameEveryPartThatSendsData(Case):
    """Section 10 of the PetroGram and OreGram policies: we hold data from the
    app not only when a person joins the scoreboard, but for every part of the
    app that sends it, and the section points to each of them (6 to 6h)."""

    OLD = {'en': 'only if you join the scoreboard', 'az': 'yalnız reytinqə qoşulsanız',
           'ru': 'только если вы участвуете в рейтинге', 'ar': 'إلا إذا انضممت إلى لوحة المتصدرين',
           'es': 'si te unes a la clasificación', 'fr': 'que si vous rejoignez le classement',
           'zh': '只在您加入排行榜或创建账号时'}
    PARTS = ('6b', '6c', '6d', '6f', '6g', '6h')
    PARTS_AR = ('6ب', '6ج', '6د', '6و', '6ز', '6ح')

    def test_section_10_names_every_part(self):
        for app in ('petrogram', 'oregram'):
            secs = sections(main(page(f'{app}/privacy')))
            self.assertEqual(list(secs), DOC_LANGS, app)
            for l, (_, text) in secs.items():
                rights = text[text.index('<h2>10.'):text.index('<h2>11.')]
                self.has(rights, self.PARTS_AR if l == 'ar' else self.PARTS, (app, l))
                self.lacks(rights, [self.OLD[l]], (app, l))


class ServerInPetroGramOnly(Case):
    """PetroGram 1.3.0 works partly through its server (section 6j of the
    app's docs). Since 7 December 2026 the summary and sections 3, 8 and 10
    of its policy say so too, so that they do not contradict 6j (section 3
    said the app asks the EIA itself), and the policy has a date of its own.
    OreGram has no server: its policy and its date stay as they were."""

    DATE = {'en': '7 December 2026', 'az': '7 dekabr 2026', 'ru': '7 декабря 2026 г.',
            'ar': '7 ديسمبر 2026', 'es': '7 de diciembre de 2026', 'fr': '7 décembre 2026',
            'zh': '2026 年 12 月 7 日'}
    OLD_DATE = {'en': '29 November 2026', 'az': '29 noyabr 2026', 'ru': '29 ноября 2026 г.',
                'ar': '29 نوفمبر 2026', 'es': '29 de noviembre de 2026', 'fr': '29 novembre 2026',
                'zh': '2026 年 11 月 29 日'}

    @staticmethod
    def part(text, a, b):
        return text[text.index(a):text.index(b)]

    def test_petrogram_has_its_own_date(self):
        secs = sections(main(page('petrogram/privacy')))
        self.assertEqual(list(secs), DOC_LANGS)
        for l, (_, text) in secs.items():
            meta = text[text.index('<p class="meta">'):text.index('</p>', text.index('<p class="meta">'))]
            self.has(meta, [self.DATE[l]], l)
            self.lacks(meta, [self.OLD_DATE[l]], l)

    def test_petrogram_summary_and_sections_3_8_10_point_to_6j(self):
        for l, (_, text) in sections(main(page('petrogram/privacy'))).items():
            j = '6ي' if l == 'ar' else '6j'
            for a, b in (('<h2>1.', '<h2>2.'), ('<h2>3.', '<h2>4.'), ('<h2>8.', '<h2>9.'), ('<h2>10.', '<h2>11.')):
                self.has(self.part(text, a, b), [j], (l, a))
            # The new service in section 8, and the market item of section 3
            # says that 1.3.0 no longer asks the EIA itself.
            self.has(self.part(text, '<h2>8.', '<h2>9.'), ['Cloud Functions'], l)
            sec3 = self.part(text, '<h2>3.', '<h2>4.')
            market = sec3[sec3.index('api.eia.gov'):]
            self.has(market[:market.index('</li>')], ['1.3.0', j], l)

    def test_oregram_names_no_server_and_keeps_its_date(self):
        for l, (_, text) in sections(main(page('oregram/privacy'))).items():
            self.lacks(text, ['Cloud Functions', '6j', '6ي', '1.3.0'], l)
            self.has(text, [self.OLD_DATE[l]], l)


class DeleteOnEveryPhone(Case):
    """Way 1 of the PetroGram and OreGram delete pages: another phone or
    tablet still signed in to the same account can upload its copy again
    after the delete, so the note under the steps asks to sign out there
    first, in every language."""

    SIGN_OUT = {'en': 'sign out there first', 'az': 'əvvəlcə orada hesabdan çıxın',
                'ru': 'сначала выйдите из него там', 'ar': 'فسجّل الخروج هناك أولًا',
                'es': 'ciérrala antes allí', 'fr': 'déconnectez-vous d’abord sur cet appareil',
                'zh': '请先在那里退出登录'}

    def check(self, secs, app):
        for l, (_, text) in secs.items():
            note = re.search(r'</ol>\s*<p>(.*?)</p>', text, re.S).group(1)   # under the steps of Way 1
            self.has(note, [self.SIGN_OUT[l]], (app, l))

    def test_way_1_asks_to_sign_out_on_other_phones(self):
        for app in ('petrogram', 'oregram'):
            secs = sections(main(page(f'{app}/delete-account')))
            self.assertEqual(list(secs), DOC_LANGS, app)
            self.check(secs, app)
            for l in ('az', 'ru'):
                self.check(sections(main(page(f'{app}/delete-account', l))), app)


class QuranGuardiansPolicy(Case):
    """The Quran Guardians policy says what the app does since the November
    2026 fixes: the phone's map service gets the position rounded to 0.01
    degree (lib/place.dart), and downloaded recitations and recordings are
    kept out of the Google and iCloud backups."""

    WORDS = {   # (section 2, section 4, the old words of section 4)
        'en': ('kept out of the Google and iCloud backups', 'rounded to about 1 km (0.01 degree)',
               'that service receives the position and'),
        'az': ('Google və iCloud ehtiyat nüsxələrinə daxil edilmir', 'təxminən 1 km-ə qədər (0,01 dərəcə)',
               'həmin xidmət mövqeyi alır'),
        'ru': ('не попадают в резервные копии Google и iCloud', 'округлённые примерно до 1 км (0,01 градуса)',
               'эта служба получает координаты и'),
    }

    def check(self, l, text, where):
        backup, rounded, old = self.WORDS[l]
        self.has(text[text.index('<h2>2.'):text.index('<h2>3.')], [backup], where)
        self.has(text[text.index('<h2>4.'):text.index('<h2>5.')], [rounded], where)
        self.lacks(text, [old], where)

    def test_rounded_position_and_backups(self):
        secs = sections(main(page('quran-guardians/privacy')))
        self.assertEqual(list(secs), list(PRE))
        for l, (_, text) in secs.items():
            self.check(l, text, l)
        for l in ('az', 'ru'):
            self.check(l, main(page('quran-guardians/privacy', l)), (l, 'page'))


if __name__ == '__main__':
    unittest.main()
