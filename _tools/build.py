#!/usr/bin/env python3
"""Builds every page of vatanitech.com as plain HTML, in three languages.

Run:  python3 -I _tools/build.py   (from the site folder)

English is the top of the site (/, /petrogram/ ...); Azerbaijani is the same
pages under /az/ and Russian under /ru/. Every text of the site is one row of
site_texts.py (English, Azerbaijani, Russian); the page layout is here.

Other inputs in this folder: flat_map.json (from make_land.py), terms.json
(the app's terms of use in 7 languages), delete_texts.py (the page for
deleting an account, in 7 languages), georulers_texts.py (what the delete
page and terms of the mining app, OreGram, say differently from
PetroGram's). The apps' privacy policies are not here: the build reads them
from the repository "privacy-policies" (policy_secs() below).
The folder name starts with "_", so GitHub Pages does not publish it.
"""
import hashlib, html, json, os, re
from pathlib import Path
from urllib.parse import quote

T = Path(__file__).resolve().parent
OUT = T.parent


def rd(p):
    """Read a text file (always UTF-8, on the Mac and on the PC)."""
    return Path(p).read_text(encoding='utf-8')


def wr(p, text):
    """Write a text file: UTF-8, Unix line ends, folders made as needed."""
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


# ------------------------------------------------------------- languages
SITE = 'https://vatanitech.com'
LANGS = ('en', 'az', 'ru')                  # the order of the rows in site_texts.py
NAMES = {'en': 'English', 'az': 'Azərbaycanca', 'ru': 'Русский'}
PRE = {'en': '', 'az': '/az', 'ru': '/ru'}  # where each language lives on the site
LOCALE = {'en': 'en_US', 'az': 'az_AZ', 'ru': 'ru_RU'}
L = 'en'                                    # the language being built (set in the loop at the end)

exec(rd(T / 'site_texts.py'))               # defines TX
for _k, _row in TX.items():
    assert len(_row) == len(LANGS) and all(_row), ('a text is missing in site_texts.py', _k)


def t(key):
    """A text of the site in the language being built."""
    return TX[key][LANGS.index(L)]


def e(key):
    """The same, made safe to sit inside an HTML attribute."""
    return html.escape(t(key))


def u(path):
    """A link to a page of the site, in the language being built."""
    return PRE[L] + path


def data(value):
    """A list or table handed to the scripts through a data- attribute."""
    return html.escape(json.dumps(value, ensure_ascii=False))


MARK = ('<svg viewBox="0 0 120 100" aria-hidden="true">'
        '<polyline points="15,15 60,85 105,15" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
        '<polyline points="36.7,15 60,51.4 83.3,15" fill="none" stroke="#2cc4b8" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def fonts():
    # The fonts are served from this site (assets/fonts.css and
    # assets/fonts/, since 30 November 2026), so no visitor's browser
    # contacts Google. One style sheet for every language: a browser
    # downloads only the font files a page uses. (The italic accent font,
    # Instrument Serif, has no Cyrillic letters and no Azerbaijani "ə", so
    # site.css gives those two languages Playfair Display instead.)
    # The text font (Inter, one file per alphabet) is asked for at once, before
    # the style sheet names it: the big headings are then drawn once, not
    # first in the browser's own font and again when Inter arrives (24
    # December 2026). The addresses are those of fonts.css, to the letter.
    sets = {'en': ('latin',), 'az': ('latin', 'latin-ext'), 'ru': ('latin', 'cyrillic')}[L]
    pre = ''.join(f'<link rel="preload" href="/assets/fonts/inter-normal-{s}.woff2" as="font" type="font/woff2" crossorigin>\n' for s in sets)
    return f'{pre}<link href="{own("/assets/fonts.css")}" rel="stylesheet">'


def ico(body):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')


I_OFFLINE = ico('<path d="M2 8.5a15 15 0 0 1 20 0"/><path d="M5.5 12.2a10 10 0 0 1 13 0"/><path d="M9 15.8a5 5 0 0 1 6 0"/><circle cx="12" cy="19.2" r=".9" fill="currentColor"/><path d="M4 3l16 18"/>')
I_FOCUS = ico('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>')
I_CHECK = ico('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16 9.5"/>')
I_SHIELD = ico('<path d="M12 3l7 3v5.5c0 4.4-3 8-7 9.5-4-1.5-7-5.1-7-9.5V6l7-3z"/><path d="M9 12l2.2 2.2L15 10.5"/>')
I_SWAP = ico('<path d="M7 4v14m0 0l-3-3m3 3l3-3M17 20V6m0 0l-3 3m3-3l3 3"/>')
I_GLOBE = ico('<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9s1.3-6.4 3.8-9z"/>')
I_FLAME = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.5c1 3.2 4.5 4.8 4.5 9.2a4.5 4.5 0 0 1-9 0c0-1.7.8-2.9 1.7-3.8.3 1.3 1 2 1.7 2C11 7.800 10.400 5.200 12 2.500z"/></svg>'


# The accent colour of an app's pages (a light tone of the app's own colour
# and a lighter one), in place of the studio's teal: see --acc in site.css.
ACCENT = {'oregram': ('226,176,64', '255,226,150'),
          'marinegram': ('86,156,255', '176,214,255'), 'quran-guardians': ('52,190,130', '160,236,200'),
          'domino-freedom': ('60,200,140', '170,240,205'),
          'bible-guardians': ('152,126,255', '212,200,255'), 'torah-guardians': ('104,196,250', '188,230,255'),
          'oghuz-legends': ('236,96,80', '255,194,178'), 'azphalt': ('255,146,66', '255,208,166'),
          'agah': ('255,184,48', '255,226,160')}


def lang_links(path):
    """The same page in each language (the one being read is marked)."""
    return ''.join(
        f'<a href="{PRE[l]}{path}" lang="{l}" hreflang="{l}"' + (' aria-current="true"' if l == L else '') + f'>{NAMES[l]}</a>'
        for l in LANGS)


def own(src):
    """The address of one of the site's own scripts or style sheets, with a
    short fingerprint of what is in it ("/assets/site.js?v=1a2b3c4d"). A new
    version of the file gets a new address, so a browser never puts a new page
    together with an old copy it kept (GitHub Pages lets it keep one 10 minutes).
    Line ends are read as in the repository (the PC's copy has Windows ones),
    so the Mac and the PC give the same fingerprint."""
    data = (OUT / src.lstrip('/')).read_bytes().replace(b'\r\n', b'\n')
    return f'{src}?v={hashlib.sha1(data).hexdigest()[:8]}'


def app_icon(slug):
    """The address of an app's icon (assets/img/<slug>-icon.png), with its
    fingerprint as for the scripts: a new icon shows at once, not an old copy
    the browser kept (29 November 2026: Quran Guardians' new icon)."""
    return own(f'/assets/img/{slug}-icon.png')


# PetroGram's server functions (Firebase Cloud Functions, region
# europe-west1). The certificate page asks certificateLookup there and
# nowhere else (connect-src; assets/certificate.js has the full address).
CERT_LOOKUP_ORIGIN = 'https://europe-west1-petrogram-9bc6a.cloudfunctions.net'


def csp(inline, connect):
    """The page's rules for the browser (Content-Security-Policy, as a <meta>:
    GitHub Pages cannot send it as a header), and how much of the address it
    tells other sites (Referrer-Policy). Scripts run only from this site and
    from the page's own inline scripts, each named by the SHA-256 of its exact
    text ([inline]): any other inline script, such as one smuggled into a
    text, does not run. Styles from here and from the pages' style="..."
    attributes; fonts only from here (assets/fonts/); images from here
    and data: (site.css draws one); requests only to [connect]; no <base>,
    forms or plugins. A new inline script or another outside host must be
    added here (README.md), and /privacy/ must say what the site loads."""
    import base64
    hashes = ''.join(" 'sha256-%s'" % base64.b64encode(hashlib.sha256(s.encode('utf-8')).digest()).decode('ascii')
                     for s in inline)
    rules = (f"default-src 'self'; script-src 'self'{hashes}; "
             "style-src 'self' 'unsafe-inline'; "
             "font-src 'self'; img-src 'self' data:; "
             f"connect-src {connect}; base-uri 'none'; form-action 'none'; object-src 'none'")
    return (f'<meta http-equiv="Content-Security-Policy" content="{rules}">\n'
            '<meta name="referrer" content="strict-origin-when-cross-origin">\n')


# Who the studio is, for search engines (schema.org JSON-LD on the home page
# of every language, brand_data()): so that Google knows "Vatani Tech" as a
# name and stops changing it to "Watani Tech" (6 December 2026). The logo is
# the square icon of branding/vatani-tech (icon-512.png, also og:image). The
# founder's own profiles are the founder's sameAs, not the studio's.
BRAND = 'Vatani Tech'
ORG_SAME_AS = ['https://www.linkedin.com/company/vatani-tech/']   # the studio's own profiles (owner, 6 December 2026)
FOUNDER_SAME_AS = ['https://www.linkedin.com/in/fardin-vatani', 'https://github.com/vatanifardin']


def brand_data():
    """The text of the home page's <script type="application/ld+json">: the
    studio (Organization) and the website (WebSite). "</" is written "<\\/",
    so that no text can end the script early."""
    org = {
        '@type': 'Organization',
        '@id': f'{SITE}/#organization',
        'name': BRAND,
        'legalName': 'Vatani Tech LLC',   # as on the Advertise page (bank_details.txt), 25 December 2026
        'alternateName': 'VataniTech',
        'url': f'{SITE}/',
        'logo': {'@type': 'ImageObject', 'url': f'{SITE}/assets/img/icon-512.png', 'width': 512, 'height': 512},
        'image': f'{SITE}/assets/img/icon-512.png',
        'email': 'support@vatanitech.com',   # the address the pages show (owner, 6 December 2026)
        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'email': 'support@vatanitech.com'},
        'founder': {'@type': 'Person', 'name': 'Fardin Vatani', 'sameAs': FOUNDER_SAME_AS},
        # The country only (owner, 6 December 2026): the pages say Baku, and
        # the company is to be registered in Ganja.
        'address': {'@type': 'PostalAddress', 'addressCountry': 'AZ'},
    }
    if ORG_SAME_AS:
        org['sameAs'] = ORG_SAME_AS
    site = {
        '@type': 'WebSite',
        '@id': f'{SITE}/#website',
        'name': BRAND,
        'alternateName': 'VataniTech',
        'url': f'{SITE}/',
        'inLanguage': list(LANGS),
        'publisher': {'@id': f'{SITE}/#organization'},
    }
    text = json.dumps({'@context': 'https://schema.org', '@graph': [org, site]}, ensure_ascii=False, separators=(',', ':'))
    return text.replace('</', '<\\/')


# What each app is, for search engines (schema.org JSON-LD on the app's own
# page in every language, 25 December 2026): the kind of program and the kind
# of use ("ReferenceApplication" ... are the names Google lists). Only facts:
# no rating, no download link and no price, because none of them exists yet.
# On the day an app is in a store, its "creativeWorkStatus" goes and its
# download link (installUrl) and price (offers) come (README, "The day an app
# is released").
APP_KIND = {
    'agah': ('SoftwareApplication', 'BusinessApplication'), 'azphalt': ('VideoGame', 'GameApplication'),
    'bible-guardians': ('MobileApplication', 'ReferenceApplication'), 'domino-freedom': ('VideoGame', 'GameApplication'),
    'marinegram': ('MobileApplication', 'ReferenceApplication'), 'oghuz-legends': ('VideoGame', 'GameApplication'),
    'oregram': ('MobileApplication', 'ReferenceApplication'), 'petrogram': ('MobileApplication', 'ReferenceApplication'),
    'quran-guardians': ('MobileApplication', 'ReferenceApplication'), 'torah-guardians': ('MobileApplication', 'ReferenceApplication'),
}


def app_data(slug, desc):
    """The text of the <script type="application/ld+json"> of an app's page:
    its name, what it is ([desc], the page's own description), where it runs
    (RUNS_ON) and the languages of the app (APP_LANGS)."""
    kind, use = APP_KIND[slug]
    runs = ['Windows'] if slug in RUNS_ON else ['Android', 'iOS']
    node = {
        '@context': 'https://schema.org',
        '@type': kind,
        '@id': f'{SITE}/{slug}/#app',   # the same app in every language of the site
        'name': 'PetroGram' if slug == 'petrogram' else NAME[slug],
        'description': desc,
        'url': SITE + u(f'/{slug}/'),
        'image': f'{SITE}/assets/img/{slug}-icon.png',
        'applicationCategory': use,
        'operatingSystem': ', '.join(runs),
        'creativeWorkStatus': 'In development',
        'publisher': {'@type': 'Organization', '@id': f'{SITE}/#organization', 'name': BRAND, 'url': f'{SITE}/'},
    }
    if kind == 'VideoGame':
        node['gamePlatform'] = ['PC game'] if slug in RUNS_ON else runs
    if slug in APP_LANGS:
        node['inLanguage'] = [{'zhHant': 'zh-Hant'}.get(c, c) for c in APP_LANGS[slug]]
    return json.dumps(node, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def page(key, body, path='/', scripts=(), found=True, name=None, app=None, moved=None):
    """One whole page. key picks its title and description in site_texts.py;
    path is its address in English ("/petrogram/"), the same in every language.
    name: another app, whose name replaces PetroGram in the
    title and description; app: that app's folder on the site, for the footer;
    moved: for an old address (MOVED), the page it leads on to."""
    title, desc = html.escape(t(key + '_title')), html.escape(t(key + '_desc'))
    if name:
        title, desc = (x.replace('PetroGram', name) for x in (title, desc))
    tags = ''.join(f'<script src="{own(s)}" defer></script>\n' for s in scripts)
    inline = []  # the text of every inline script of the page, for csp()
    if moved:   # an old address: search engines stay out, and the page moves on by itself
        seo = (f'<meta name="robots" content="noindex">\n'
               f'<meta http-equiv="refresh" content="{MOVED_WAIT}; url={u(moved)}">\n')
        switch = lang_links(path)
    elif found:   # tell search engines where the page is and where its other languages are
        seo = (f'<link rel="canonical" href="{SITE}{u(path)}">\n'
               # proves to Google Search Console that the site is ours (not a secret)
               + '<meta name="google-site-verification" content="VTXQPLOQSYm-PyBicOfBXb4ScrtuZDwoSpe1uawuOJQ">\n'
               + ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PRE[l]}{path}">\n' for l in LANGS)
               + f'<link rel="alternate" hreflang="x-default" href="{SITE}{path}">\n')
        switch = lang_links(path)
        if path == '/':   # the home page says who the studio is (brand_data())
            # Not run by the browser (a data block), but named in the policy
            # all the same, as every inline script of the site is.
            inline.append(brand_data())
            seo += f'<script type="application/ld+json">{inline[-1]}</script>\n'
        elif path.strip('/') in APP_KIND:   # an app's own page says what the app is
            inline.append(app_data(path.strip('/'), html.unescape(desc)))
            seo += f'<script type="application/ld+json">{inline[-1]}</script>\n'
    else:       # the "not found" page: its language menu leads to the home pages
        seo = '<meta name="robots" content="noindex">\n'
        switch = lang_links('/')
        if L == 'en':
            # GitHub Pages shows this one page for every wrong address, so a
            # wrong address under /az/ or /ru/ is sent on to that language's own page.
            inline.append('(function(){var m=location.pathname.match(/^\\/(az|ru)(\\/|$)/);'
                          "if(m&&!/\\/404\\.html$/.test(location.pathname))location.replace('/'+m[1]+'/404.html')})()")
            seo += f'<script>{inline[-1]}</script>\n'
    # On an app's pages the footer leads to that app's own page, privacy
    # policy and terms of use (PetroGram's own page is left out: owner,
    # 9 December 2026). On every other page (home, website privacy,
    # certificate, "not found", the old addresses) it leads to the lists of
    # all the apps' policies and terms (LISTS): until 24 December 2026 those
    # pages led to PetroGram's without saying so (owner). Every page also
    # links the website's own privacy notice (/privacy/).
    fapp = app or ('petrogram' if path.startswith('/petrogram/') else None)
    foot = '' if fapp in (None, 'petrogram') else f'''<a href="{u(f'/{fapp}/')}">{name or NAME[fapp]}</a>
      '''
    # Every app has a privacy policy and terms of use of its own.
    foot += f'''<a href="{u(f'/{fapp}/privacy/' if fapp else LISTS['privacy'])}">{t('privacy' if fapp else 'pols')}</a>
      '''
    foot += f'''<a href="{u(f'/{fapp}/terms/' if fapp else LISTS['terms'])}">{t('terms')}</a>
      '''
    foot += f'''<a href="{u('/privacy/')}">{t('sitepriv')}</a>'''
    # The page for businesses (AD_PATH), in the footer of every page (owner,
    # 23 December 2026: the Advertise button in several places; until then
    # only MarineGram's pages had this link).
    foot += f'''
      <a href="{u(AD_PATH)}">{t('ad_foot')}</a>'''
    # The header's last button leads to the page for businesses (AD_PATH) on
    # every page of the site (owner, 23 December 2026); on a phone, where
    # only one button fits, it is the one that stays (assets/site.css).
    # An app's pages wear the app's own accent colour.
    tint = ' style="--acc:{};--acc2:{}"'.format(*ACCENT[app]) if app in ACCENT else ''
    # The page's first script. "js": things wait to appear as you scroll, as
    # long as site.js may still say that the scripts run (VL_READY): once every
    # script has had its turn (DOMContentLoaded comes after them, however slow
    # the connection) without that, or after 4 seconds, everything shows.
    # "js-one": of the apps on the home page only the open one shows, until
    # every script has had its turn; then the list's own "on" keeps it so, or,
    # if site.js did not set the list up, every app shows (assets/site.css).
    inline.append("(function(h){h.classList.add('js','js-one');"
                  "function late(){if(!window.VL_READY)h.classList.remove('js')}setTimeout(late,4000);"
                  "document.addEventListener('DOMContentLoaded',function(){h.classList.remove('js-one');late()})"
                  "})(document.documentElement)")
    first = f'<script>{inline[-1]}</script>'
    # Only the certificate page sends requests (connect-src) to another site:
    # the certificate, from PetroGram's server function certificateLookup
    # (assets/certificate.js; since December 2026, before it read the app's
    # database directly). Fonts come from this site (fonts(), csp()).
    connect = CERT_LOOKUP_ORIGIN if path == '/certificate/' else "'none'"
    # What a shared link shows (24 December 2026): a small card with the
    # picture beside the text ("summary"); on an app's pages the picture is
    # the app's own icon (256 x 256), elsewhere the studio's (512 x 512).
    share, side, share_alt = ((f'{SITE}/assets/img/{app}-icon.png', 256, html.escape(t('icon_alt_of').format(name or NAME[app]))) if app
                              else (f'{SITE}/assets/img/icon-512.png', 512, BRAND))
    # A keyboard or screen reader user can jump past the header to the page
    # itself (the first link of every page; it shows only when it has the
    # focus). The arrows of the buttons are decoration: not read aloud.
    body = body.replace('<main', '<main id="main" tabindex="-1"', 1)
    assert 'id="main"' in body, ('a page without <main>', key)
    body = body.replace('<span class="arr">', '<span class="arr" aria-hidden="true">')
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
{csp(inline, connect)}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#04060c">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{share}">
<meta property="og:image:width" content="{side}">
<meta property="og:image:height" content="{side}">
<meta property="og:image:alt" content="{share_alt}">
<meta name="twitter:card" content="summary">
<meta property="og:url" content="https://vatanitech.com{u(path)}">
<meta property="og:locale" content="{LOCALE[L]}">
{seo}<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
{fonts()}
<link rel="stylesheet" href="{own('/assets/site.css')}">
{first}
</head>
<body data-copied="{e('copied')}" data-write="{e('write_to')}"{tint}>
<a class="skip" href="#main">{t('skip')}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{u('/')}" aria-label="{e('home_aria')}">{MARK}<b>Vatani</b> <span>Tech</span></a>
    <nav class="nav" aria-label="{e('nav_main')}">
      <a href="{u('/#apps')}">{t('nav_apps')}</a>
      <a href="{u('/#principles')}">{t('nav_how')}</a>
      <a class="btn nav-contact" href="{u('/#contact')}">{t('nav_contact')}</a>
      <a class="btn biz-btn" href="{u(AD_PATH)}">{t('ad_foot')}</a>
    </nav>
    <details class="lang">
      <summary aria-label="{L.upper()} · {e('lang')}: {NAMES[L]}">{I_GLOBE}<span>{L.upper()}</span></summary>
      <div class="lang-menu">{switch}</div>
    </details>
    {site_menu(path if found and not moved else None, fapp)}
  </div>
</header>
{body}
<footer class="site-footer">
  <div class="wrap">
    <a class="brand" href="{u('/')}" aria-label="{e('home_aria')}">{MARK}<b>Vatani</b> <span>Tech</span></a>
    <span>© 2026 Vatani Tech · {t('foot_place')}</span>
    <nav aria-label="{e('nav_footer')}">
      {foot}
      <a href="mailto:support@vatanitech.com">support@vatanitech.com</a>
    </nav>
    <div class="foot-base">
      <nav class="foot-langs" aria-label="{e('lang')}">{switch}</nav>
      <span class="made">{t('foot_made')}</span>
    </div>
  </div>
  <div class="wordmark" aria-hidden="true">Vatani Tech</div>
</footer>
{tags}</body>
</html>
'''


# ------------------------------------------------- the living feature tiles
# On another app's page the same tiles show that app's texts: V names, for a
# row of site_texts.py, the row to use instead (set in geo(), empty otherwise).
V = {}


def tt(key):
    return t(V.get(key, key))


# The level of a tile's heading: h4 on the home page, where a tile stands
# under its app's name (h3); h3 on an app's own page, where it stands right
# under the section's h2 (no level is skipped: app_page()).
HX = 'h4'


def tile(cls, viz, cap, title, text, d=0):
    return (f'<article class="tile glow rv {cls}" style="--d:{d:.2f}s">\n<div class="viz">{viz}</div>\n'
            f'<div class="cap">{cap}</div><{HX}>{title}</{HX}><p>{text}</p>\n</article>')


# The names that are English in every language, wherever the style sheet writes
# in capital letters: in Azerbaijani the capital of "i" is "İ", so a browser
# made "MARİNEGRAM", "WİNDOWS" and "İPHONE" of them (25 December 2026).
EN_NAMES = re.compile(r'(?<![\w-])(Vatani Tech|(?:Bible|Quran|Torah) Guardians|Domino Freedom|Oghuz Legends|'
                      r'MarineGram|Android|iPhone|Windows)(?![\w])')


def en_names(text):
    """A text with those names marked as English (nothing to do in English)."""
    return text if L == 'en' else EN_NAMES.sub(r'<span lang="en">\1</span>', text)


def app_page(make, *args):
    """The body of an app's own page (petro(), geo(), solo()), its tiles'
    headings one level up."""
    global HX
    HX = 'h3'
    try:
        return make(*args)
    finally:
        HX = 'h4'


def t_map(cls, d=0, pins=None):
    dots = ''.join(f'M{(lon + 180) * 2:g} {(84 - lat) * 2:g}h0' for lon, lat in json.loads(rd(T / 'flat_map.json')))
    # Well-known oil and gas regions (lon, lat).
    pins = pins or [(-102.5, 32), (-90, 27.5), (-113, 55.5), (-42, -24.5), (2.5, 58.5), (6, 4.8),
            (50.5, 40.3), (50.5, 27), (73, 61.5), (118.5, 38.5), (116, -20.5)]
    marks = ''.join(
        f'<g transform="translate({(lon + 180) * 2:g} {(84 - lat) * 2:g})"><circle class="ring" r="3" style="--d:{(i * 0.37) % 2.8:.2f}s"/><circle class="core" r="2.6"/></g>'
        for i, (lon, lat) in enumerate(pins))
    viz = (f'<div class="vmap"><svg viewBox="0 0 720 284" role="img" aria-label="{html.escape(tt("map_aria"))}">'
           f'<path class="dots" d="{dots}"/>{marks}</svg></div>')
    return tile(cls, viz, tt('map_cap'), tt('map_h'), tt('map_p'), d)


def t_conv(cls, d=0):
    pairs = tt('conv_pairs')     # site.js rolls through them; the first one is shown at the start
    viz = (f'<div class="conv" data-conv data-pairs="{data(pairs)}" role="img" aria-label="{e("conv_aria")}">'
           f'<div class="row"><span class="num" data-a>{pairs[0][0]}</span><span class="unit" data-ua>{pairs[0][1]}</span></div>'
           f'<div class="swap">{I_SWAP}</div>'
           f'<div class="row out"><span class="num" data-b>{pairs[0][2]}</span><span class="unit" data-ub>{pairs[0][3]}</span></div></div>')
    return tile(cls, viz, t('conv_cap'), tt('conv_h'), tt('conv_p'), d)


def t_flash(cls, d=0):
    cards = tt('flash_cards')    # site.js flips through them
    viz = (f'<div class="flash" data-cards="{data(cards)}" role="img" aria-label="{e("flash_aria")}"><div class="flash-in">'
           f'<div class="face front"><small>{tt("flash_term")}</small><b>{cards[0][0]}</b></div>'
           f'<div class="face back"><small>{tt("flash_meaning")}</small><span>{cards[0][1]}</span></div>'
           '</div></div>')
    return tile(cls, viz, tt('flash_cap'), tt('flash_h'), tt('flash_p'), d)


def t_quiz(cls, d=0, opts=('Bottom oil pressure', 'Blowout preventer', 'Barrel of petroleum')):
    viz = (f'<div class="quiz" role="img" aria-label="{e("quiz_aria")}">'
           f'<div class="q"><span>{tt("quiz_q")}</span>'
           '<span class="ringbox"><svg viewBox="0 0 44 44"><circle class="tr" cx="22" cy="22" r="18"/><circle class="pr" cx="22" cy="22" r="18"/></svg>8/10</span></div>'
           f'<div class="opt"><i></i>{opts[0]}</div>'
           f'<div class="opt ok"><i>✓</i>{opts[1]}</div>'
           f'<div class="opt"><i></i>{opts[2]}</div>'
           f'<span class="streak">{I_FLAME} {t("quiz_streak")}</span></div>')
    return tile(cls, viz, t('quiz_cap'), tt('quiz_h'), tt('quiz_p'), d)


def t_lang(cls, d=0, words='Knowledge|Bilik|Знание|معرفة|Conocimiento|Savoir|知识|Conhecimento|Bilgi|Pengetahuan'
                             '|知識|Wissen|دانش|지식|Conoscenza|知識',
           codes=('EN', 'AZ', 'RU', 'AR', 'ES', 'FR', '简体', 'PT', 'TR', 'ID', '日本語', 'DE', 'FA', '한국어', 'IT', '繁體'), p=None):
    # (the words and codes it shows when none are given: OreGram's sixteen, ORE_CODES below;
    # it has both kinds of Chinese, so its chips name the writing: 简体 and 繁體)
    chips = ''.join(f'<span class="chip{" on" if i == 0 else ""}">{c}</span>' for i, c in enumerate(codes))
    viz = (f'<div class="langs7"><div class="langword" data-words="{words}">{words.split("|")[0]}</div>'
           f'<div class="chips">{chips}</div></div>')
    return tile(cls, viz, t('lang_cap'), tt('lang_h'), p or tt('lang_p'), d)


def t_market(cls, d=0, chips=None):
    l1 = 'M0 122 C 30 112, 50 92, 80 98 S 130 62, 160 72 S 210 112, 240 94 S 300 32, 330 46 S 385 24, 410 30'
    l2 = 'M0 142 C 40 134, 70 122, 100 128 S 160 102, 200 110 S 260 132, 300 114 S 380 72, 410 80'
    viz = (f'<div class="chart"><svg viewBox="0 0 420 170" role="img" aria-label="{e("market_aria")}">'
           '<defs><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--teal)" stop-opacity=".32"/><stop offset="1" style="stop-color:var(--teal)" stop-opacity="0"/></linearGradient></defs>'
           '<line class="grid" x1="0" x2="420" y1="40" y2="40"/><line class="grid" x1="0" x2="420" y1="85" y2="85"/><line class="grid" x1="0" x2="420" y1="130" y2="130"/>'
           f'<path class="area" fill="url(#ar)" d="{l1} L410 170 L0 170 Z"/>'
           f'<path class="l2" pathLength="1" d="{l2}"/><path class="l1" pathLength="1" d="{l1}"/>'
           '<g class="end" transform="translate(410 30)"><circle class="ring" r="4"/><circle r="4" style="fill:var(--teal-2)"/></g>'
           '</svg><div class="chips">'
           + ''.join(f'<span class="chip{" on" if i == 0 else ""}">{c}</span>' for i, c in enumerate(chips or ['Brent', 'WTI', 'Henry Hub', t('market_rigs')]))
           + '</div></div>')
    return tile(cls, viz, t('market_cap'), tt('market_h'), tt('market_p'), d)


def t_talk(cls, d=0):
    viz = (f'<div class="talk" role="img" aria-label="{e("talk_aria")}">'
           f'<div class="ask">{tt("talk_q")}</div>'
           f'<div class="ans"><small>{t("talk_model")}</small><div class="ln"></div><div class="ln"></div><div class="ln"></div></div></div>')
    return tile(cls, viz, t('talk_cap'), tt('talk_h'), tt('talk_p'), d)


def t_offline(cls, d=0):
    viz = f'<div class="offline"><span></span><span></span><span></span><div class="core">{I_OFFLINE}</div></div>'
    return tile(cls, viz, t('off_cap'), t('off_h'), tt('off_p'), d)


def t_more(cls, d=0, width=520):
    viz = (f'<div class="chips" style="justify-content:center;max-width:{width}px">'
           + ''.join(f'<span class="chip">{i}</span>' for i in tt('more_items')) + '</div>')
    return tile(cls, viz, tt('more_cap'), tt('more_h'), tt('more_p'), d)


# ---- Agah (the assistant for Windows that answers from your own PDF
# manuals, 24 December 2026): a question with its answer, which is a line
# quoted from the manual and the page it stands on; and a question the
# documents do not answer, which Agah refuses. Both are made-up examples (no
# real manual says them); the words on the cards are the app's own (ui/strings.js
# of its repository: "What the document says", "Not found in the documents",
# "This code is not in any of the documents: ").
I_PAGE = ico('<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M10 12h5M10 16h5"/>')
I_NOTFOUND = ico('<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/><path d="M8.6 8.6l4.8 4.8M13.4 8.6l-4.8 4.8"/>')


def t_answer(cls, d=0):
    viz = (f'<div class="talk cite" role="img" aria-label="{e("ag_ans_aria")}">'
           f'<div class="ask">{t("ag_q")}</div>'
           f'<div class="ans"><small>{t("ag_says")}</small><q>{t("ag_quote")}</q>'
           f'<span class="src">{I_PAGE}{t("ag_src")}</span></div></div>')
    return tile(cls, viz, t('cap_ask'), t('ag_h1'), t('ag_p1'), d)


def t_refuse(cls, d=0):
    viz = (f'<div class="talk cite" role="img" aria-label="{e("ag_nf_aria")}">'
           f'<div class="ask">{t("ag_q2")}</div>'
           f'<div class="ans nf"><small>{I_NOTFOUND}{t("ag_nf")}</small><span>{t("ag_nf_p")}</span></div></div>')
    return tile(cls, viz, t('cap_honest'), t('ag_h2'), t('ag_p2'), d)


# ---- MarineGram: a ship on the waves, a propeller, a ship's frame turning.
def t_ship(cls, d=0):
    boxes = ''.join(f'<rect class="box{" a" if (i + r) % 3 == 0 else ""}" x="{140 + i * 23}" y="{88 - r * 18}" width="21" height="16"/>'
                    for r in range(3) for i in range(8 - r) if not (r == 2 and i < 2))
    wave = lambda y: 'M-90 %d ' % y + ' '.join('q20 -9 40 0 t40 0' for _ in range(8))
    viz = (f'<div class="ship"><svg viewBox="0 0 420 150" role="img" aria-label="{e("mg_ship_aria")}">'
           f'<g class="boat">{boxes}<path class="hullp" d="M92 60h30v46h-30z M100 46h12v14h-12z M70 106h290l-22 26h-246z"/></g>'
           f'<path class="sea" d="{wave(134)}"/><path class="sea b" d="{wave(144)}"/></svg>'
           '<div class="chips">' + ''.join(f'<span class="chip{" on" if c == t("mg_ship_types")[2] else ""}">{c}</span>' for c in t('mg_ship_types'))
           + '</div></div>')
    return tile(cls, viz, t('gr_cap_read'), t('mg_ships_h'), t('mg_ships_p'), d)


def t_prop(cls, d=0):
    blade = '<path d="M100 100C78 70 84 34 100 24c20 12 22 46 0 76z"{}/>'
    blades = ''.join(blade.format(f' transform="rotate({a} 100 100)"' if a else '') for a in (0, 90, 180, 270))
    viz = (f'<div class="prop"><svg viewBox="0 0 200 200" role="img" aria-label="{e("mg_tech_aria")}">'
           '<circle class="ring o" cx="100" cy="100" r="96"/><circle class="ring" cx="100" cy="100" r="82"/>'
           f'<g class="blades">{blades}</g><circle class="hub" cx="100" cy="100" r="13"/></svg></div>')
    return tile(cls, viz, t('lang_cap'), t('mg_tech_h'), t('mg_tech_p'), d)


def t_hull(cls, d=0):
    # the frames of a hull from stern to bow: place along the ship, width, depth
    ribs = [(-120, 26, 26), (-90, 56, 42), (-60, 70, 50), (-30, 76, 52), (0, 78, 52), (30, 76, 52), (60, 68, 50), (90, 50, 44), (120, 20, 30)]
    viz = ('<div class="hull3" aria-hidden="true"><div>'
           + ''.join(f'<i style="--z:{z}px;--w:{w}px;--h:{h}px"></i>' for z, w, h in ribs)
           + '<b class="keel"></b><b class="deck"></b></div></div>')
    return tile(cls, viz, t('cap_3d'), t('mg_3d_h'), t('mg_3d_p'), d)


# ---- Quran Guardians (first called Hafiz; its key and folder are "quran-guardians" since 28 November 2026): a verse with its translation, words hidden for memorising, the
# days of review. The verse is the first of the Quran, letter for letter as
# in the Tanzil text the app uses (never change it).
BASMALA = 'بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ'


def t_verse(cls, d=0):
    viz = (f'<div class="verse"><div class="ref">1 : 1</div>'
           f'<div class="ar" lang="ar" dir="rtl" role="img" aria-label="{e("hz_verse_aria")}">{BASMALA}</div>'
           '<div class="tr" aria-hidden="true"><i></i><i></i></div><div class="chips">'
           + ''.join(f'<span class="chip{" on" if i == 0 else ""}">{c}</span>' for i, c in enumerate(['EN', 'TR', 'FA', 'UR', 'ID', 'AZ']))
           + f'</div><a class="src" href="https://tanzil.net" rel="noopener">{t("hz_src")}</a></div>')
    return tile(cls, viz, t('gr_cap_read'), t('hz_h1'), t('hz_p1'), d)


def t_hide(cls, d=0):
    # the first word stays; the others fade one after another ("first words")
    words = ''.join('<span><b style="{}">{}</b></span>'.format(f'--d:{(i - 1) * .5:.1f}s' if i else 'animation:none', w)
                    for i, w in enumerate(BASMALA.split()))
    viz = (f'<div class="hidebox"><div class="hide" lang="ar" dir="rtl" role="img" aria-label="{e("hz_hide_aria")}">{words}</div>'
           '<div class="chips">' + ''.join(f'<span class="chip{" on" if i == 1 else ""}">{c}</span>' for i, c in enumerate(t('hz_modes'))) + '</div></div>')
    return tile(cls, viz, t('flash_cap'), t('hz_h2'), t('hz_hide_p'), d)


def t_sched(cls, d=0):
    days = (1, 3, 7, 14, 30, 60, 120)
    nodes = ''.join(f'<circle cx="{30 + i * 60}" cy="44" r="8" style="--d:{i * .75:.2f}s"/><text x="{30 + i * 60}" y="78" text-anchor="middle">{n}</text>'
                    for i, n in enumerate(days))
    viz = (f'<div class="sched"><svg viewBox="0 0 420 110" role="img" aria-label="{e("hz_sched_aria")}">'
           '<line class="rail" x1="30" x2="390" y1="44" y2="44"/><line class="go" pathLength="1" x1="30" x2="390" y1="44" y2="44"/>'
           f'{nodes}<text class="u" x="210" y="104" text-anchor="middle">{t("hz_days")}</text></svg></div>')
    return tile(cls, viz, t('quiz_cap'), tt('hz_sched_h'), tt('hz_sched_p'), d)


# ---- Bible Guardians: the days of a reading plan, ticked off one by one.
def t_plan(cls, d=0):
    days = ''.join(f'<circle cx="{21 + i % 10 * 42}" cy="{20 + i // 10 * 38}" r="9" style="--d:{i * .22:.2f}s"/>' for i in range(30))
    viz = (f'<div class="sched plan"><svg viewBox="0 0 420 116" role="img" aria-label="{e("bb_plan_aria")}">{days}</svg>'
           + chips_of(t('bb_plan_chips')) + '</div>')
    return tile(cls, viz, t('cap_day'), t('bb_plan_h'), t('bb_plan_p'), d)


def chips_of(words, on=0):
    """A row of small labels, one of them lit (none: on=None)."""
    return '<div class="chips">' + ''.join(f'<span class="chip{" on" if i == on else ""}">{w}</span>' for i, w in enumerate(words)) + '</div>'


# ---- Torah Guardians: a verse in Hebrew over its English (JPS 1917). It is
# Psalm 119:105, letter for letter as in the app's own text (Miqra according
# to the Masorah, CC BY-SA 4.0, named under it): never change it. It was
# chosen because it does not hold the Name.
TG_VERSE = 'נֵר־לְרַגְלִ֥י דְבָרֶ֑ךָ וְ֝א֗וֹר לִנְתִיבָתִֽי׃'
TG_ENGLISH = 'Thy word is a lamp unto my feet, And a light unto my path.'
TG_SOURCE = 'https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah'


def t_hebrew(cls, d=0):
    viz = (f'<div class="verse"><div class="ref">119 : 105</div>'
           f'<div class="he" lang="he" dir="rtl" role="img" aria-label="{e("tg_verse_aria")}">{TG_VERSE}</div>'
           f'<div class="en" lang="en">{TG_ENGLISH}</div>'
           f'<a class="src" href="{TG_SOURCE}" rel="noopener">{t("tg_src")}</a></div>')
    return tile(cls, viz, t('gr_cap_read'), t('tg_h1'), t('tg_p1'), d)


def t_sky(cls, d, aria, chips, cap, title, text, on=0):
    """The sun going over the sky (Torah Guardians: the times of the day;
    Azphalt: the real sun over Baku)."""
    viz = (f'<div class="sky"><svg viewBox="0 0 420 150" role="img" aria-label="{e(aria)}">'
           '<path class="arc" d="M60 134A150 118 0 0 1 360 134"/>'
           '<g class="sun"><circle class="halo" r="22"/><circle class="disc" r="11"/></g>'
           '<path class="land" d="M14 134H406"/></svg>' + chips_of(t(chips), on) + '</div>')
    return tile(cls, viz, t(cap), t(title), t(text), d)


# ---- Oghuz Legends: two heroes, their health, and their sabres crossing.
def t_duel(cls, d=0):
    a, b = t('og_duel_names')
    # a curved sabre, its hilt at (0, 0), the blade going up
    sabre = ('<path class="blade" d="M-4 -8C-7 -46 0 -84 24 -112C16 -82 10 -46 5 -8Z"/>'
             '<path class="hilt" d="M-13 -8H14"/><path class="hilt" d="M0 -8V14"/>')
    viz = (f'<div class="duel" role="img" aria-label="{e("og_duel_aria")}">'
           f'<div class="bars"><span class="hp"><b>{a}</b><i></i></span><span class="clock">60</span><span class="hp r"><b>{b}</b><i></i></span></div>'
           '<svg viewBox="0 0 420 150" aria-hidden="true"><circle class="shield" cx="210" cy="78" r="56"/><circle class="shield in" cx="210" cy="78" r="42"/>'
           f'<g transform="translate(160 132) rotate(32)"><g class="sw a">{sabre}</g></g>'
           f'<g transform="translate(260 132) scale(-1 1) rotate(32)"><g class="sw b">{sabre}</g></g>'
           '<g transform="translate(210 62)"><circle class="spark" r="7"/></g></svg></div>')
    return tile(cls, viz, t('cap_fight'), t('og_h1'), t('og_p1'), d)


# ---- Azphalt: a road that leads to the Flame Towers.
def t_drive(cls, d=0):
    flame = lambda x, h, w: (f'<path class="tower" d="M{x - w} 92C{x - w - 3} {92 - h * .5:g} {x - w * .4:g} {92 - h * .8:g} {x + w * .25:g} {92 - h}'
                             f'C{x + w * .7:g} {92 - h * .75:g} {x + w + 3} {92 - h * .45:g} {x + w} 92Z"/>')
    blocks = ''.join(f'<path class="block" d="M{x} 92v-{h}h{w}v{h}z"/>'
                     for x, h, w in ((22, 14, 26), (54, 22, 18), (78, 12, 34), (252, 16, 24), (282, 28, 16), (304, 18, 30), (340, 24, 18), (364, 12, 34)))
    viz = (f'<div class="drive"><svg viewBox="0 0 420 170" role="img" aria-label="{e("ap_drive_aria")}">'
           f'{blocks}<path class="block" d="M129 92v-30h16v30zM131 62v-6h12v6z"/>'      # the Maiden Tower
           + flame(192, 74, 11) + flame(222, 62, 10) + flame(170, 54, 9)
           + '<path class="land" d="M8 92H412"/><path class="road" d="M204 92L78 170H342L216 92Z"/>'
           '<path class="edge" d="M204 92L78 170M216 92L342 170"/>'
           '<path class="lane" pathLength="100" d="M210 94V170"/>'
           '<g class="car"><path class="body" d="M243 150q2 -14 9 -14h26q7 0 9 14l3 3v10h-50v-10z"/><path class="glass" d="M250 148q2 -8 5 -8h20q3 0 5 8z"/>'
           '<path class="lamp" d="M243 156h8M279 156h8"/></g></svg></div>')
    return tile(cls, viz, t('cap_drive'), t('ap_h1'), t('ap_p1'), d)


# ---- The domino games: a chain of dominoes being laid, players round a table.
PIPS = {1: ((15, 15),), 2: ((8, 8), (22, 22)), 3: ((8, 8), (15, 15), (22, 22)), 4: ((8, 8), (22, 8), (8, 22), (22, 22)),
        5: ((8, 8), (22, 8), (15, 15), (8, 22), (22, 22)), 6: ((8, 8), (22, 8), (8, 15), (22, 15), (8, 22), (22, 22))}


def domino(x, y, a, b, upright=False, i=0):
    """One domino at (x, y) with a and b pips; a double stands upright."""
    w, h = (30, 60) if upright else (60, 30)
    bx, by = (0, 30) if upright else (30, 0)
    pips = ''.join(f'<circle cx="{px}" cy="{py}" r="2.6"/>' for px, py in PIPS[a])
    pips += ''.join(f'<circle cx="{px + bx}" cy="{py + by}" r="2.6"/>' for px, py in PIPS[b])
    mid = '<line x1="5" x2="25" y1="30" y2="30"/>' if upright else '<line x1="30" x2="30" y1="5" y2="25"/>'
    return (f'<g transform="translate({x} {y})"><g class="pc" style="--d:{i * .7:.2f}s">'
            f'<rect width="{w}" height="{h}" rx="6"/>{mid}{pips}</g></g>')


def t_domino(cls, d, cap, title, text):
    chain = [(20, 60, 6, 4, False), (84, 45, 4, 4, True), (118, 60, 4, 1, False), (182, 60, 1, 3, False),
             (246, 45, 3, 3, True)]
    pieces = ''.join(domino(x, y, a, b_, up, i) for i, (x, y, a, b_, up) in enumerate(chain))
    viz = f'<div class="domino"><svg viewBox="0 30 296 90" role="img" aria-label="{e("dm_chain_aria")}">{pieces}</svg></div>'
    return tile(cls, viz, cap, title, text, d)


def t_table(cls, d, cap, title, text):
    seats = ''.join(
        f'<g class="seat" transform="translate({x} {y})" style="--d:{i * 1.5:.1f}s"><circle class="ring" r="21"/><circle class="bg" r="16"/>'
        '<circle class="me" cy="-4" r="5"/><path class="me" d="M-9 10a9 8 0 0 1 18 0z"/></g>'
        for i, (x, y) in enumerate(((150, 26), (256, 95), (150, 164), (44, 95))))
    viz = (f'<div class="dtable"><svg viewBox="0 0 300 190" role="img" aria-label="{e("dm_table_aria")}">'
           '<rect class="top" x="84" y="56" width="132" height="78" rx="20"/>'
           '<path class="bone" d="M112 88h24v14h-24z M138 88h24v14h-24z M164 81h14v28h-14z M124 88v14 M150 88v14 M164 95h14"/>'
           f'{seats}</svg></div>')
    return tile(cls, viz, cap, title, text, d)


# ---- Each app's own examples for the shared tiles (see V above), and the
# places on its map. The app's page and its tab on the home page both use them.
VSET = {
    'oregram': dict(map_aria='gr_map_aria', map_h='gr_c5_h', map_p='gr_c5_p', conv_pairs='gr_conv_pairs', conv_h='gr_c1_h', conv_p='gr_c1_p',
                    flash_cards='gr_flash_cards', flash_h='gr_c2_h', flash_p='gr_c2_p', quiz_q='gr_quiz_q', quiz_h='gr_quiz_h', quiz_p='gr_quiz_p',
                    off_p='gr_c9_p', market_h='gr_c7_h', market_p='gr_c7_p', talk_q='gr_talk_q', more_items='gr_more_items'),
    'marinegram': dict(map_aria='mg_map_aria', map_h='mg_h1', map_p='mg_p1', flash_cards='mg_flash_cards', flash_h='mg_h2', flash_p='mg_p2', off_p='mg_off_p',
                       more_items='mg_more_items', more_cap='cap_career', more_h='mg_more_h', more_p='mg_more_p'),
    'petrogram': dict(lang_h='pg_lang_h'),   # all of PG_LANGS (its sentence of names: pg_lang())
    'quran-guardians': dict(lang_h='hz_lang_h', lang_p='hz_lang_p', off_p='hz_off_p', more_items='hz_free_items', more_cap='cap_free', more_h='hz_h3', more_p='hz_p3'),
    'domino-freedom': dict(off_p='df_p1', more_items='df_more_items', more_cap='cap_collect', more_h='df_more_h', more_p='df_more_p'),
    'bible-guardians': dict(lang_h='bb_lang_h', lang_p='bb_lang_p', off_p='bb_off_p', more_items='bb_more_items', more_h='bb_more_h', more_p='bb_more_p'),
    'torah-guardians': dict(hz_sched_h='tg_rev_h', hz_sched_p='tg_rev_p', off_p='tg_off_p'),
    'oghuz-legends': dict(flash_term='og_flash_front', flash_meaning='og_flash_back', flash_cards='og_flash_cards', flash_cap='cap_tales',
                          flash_h='og_h2', flash_p='og_p2', more_items='og_stages', more_cap='map_cap', more_h='og_h3', more_p='og_p3'),
    'azphalt': dict(more_items='ap_places', more_cap='map_cap', more_h='ap_h3', more_p='ap_p3'),
    'agah': dict(off_p='ag_off_p', lang_h='ag_lang_h', lang_p='ag_lang_p',
                 more_items='ag_checks', more_cap='cap_checked', more_h='ag_h3', more_p='ag_p3'),
}
# Well-known mining regions and great ports (lon, lat).
MINES = [(118, -22), (121.5, -30.7), (-69, -24), (-76, -11), (-50, -6), (27.5, -26), (27, -12), (-2, 6),
         (-116, 40.7), (-81, 46.5), (88, 69.3), (67, 48), (110, 41), (137, -4)]
PORTS = [(103.8, 1.3), (4.5, 51.9), (121.5, 31.2), (32.5, 30), (-79.5, 9), (-118.2, 33.7), (-46.3, -24), (31, -29.9),
         (55.3, 25.2), (151.2, -33.9), (-74, 40.7), (49.9, 40.4)]
# The word "question" in Agah's three languages (they light up in turn).
AGAH_LANGS = ('Sual|Question|Вопрос', ('AZ', 'EN', 'RU'))
ORE_QUIZ = ('Nominal stripping ratio', 'Net smelter return', 'New surface reserve')
HAFIZ_LANGS = ('Read|Читать|Oku|بخوان|اقرأ|پڑھیں|Baca|Oxu', ('EN', 'RU', 'TR', 'FA', 'AR', 'UR', 'ID', 'AZ'))
# The first words of Genesis in the eight Bibles of Bible Guardians, as each
# edition has them (they light up in turn).
BIBLE_LANGS = ('In the beginning|Am Anfang|En el principio|Au commencement|Nel principio|Na początku|No princípio|В начале',
               ('EN', 'DE', 'ES', 'FR', 'IT', 'PL', 'PT', 'RU'))
# PetroGram's languages: the one list the site has of them, in the app's own
# order (languageMenuOrder in the app's lib/strings.dart). Each is the app's
# code, its chip and the word "knowledge" in it (site.js lights chip i with
# word i); its name is the row lname_<code> of site_texts.py. The tile, its
# sentence of names and the band's count of languages all come from here.
# Seven until 7 December 2026, then thirteen (pt tr id ms de fa), sixteen
# since 8 December 2026 (nl nb ja). When the app gets a language, add it here
# and its name row, and change the number word in pg_lang_h, pg_desc and
# pg_lead: _tools/test/test_petrogram_languages.py checks all of it against
# the app.
PG_LANGS = [
    ('en', 'EN', 'Knowledge'), ('az', 'AZ', 'Bilik'), ('ru', 'RU', 'Знание'), ('ar', 'AR', 'معرفة'),
    ('es', 'ES', 'Conocimiento'), ('fr', 'FR', 'Savoir'), ('zh', '中文', '知识'), ('pt', 'PT', 'Conhecimento'),
    ('tr', 'TR', 'Bilgi'), ('id', 'ID', 'Pengetahuan'), ('ms', 'MS', 'Ilmu'), ('de', 'DE', 'Wissen'),
    ('fa', 'FA', 'دانش'), ('nl', 'NL', 'Kennis'), ('nb', 'NB', 'Kunnskap'), ('ja', '日本語', '知識'),
]
PG_CODES = [code for code, _, _ in PG_LANGS]

# Every app's languages, as its own code offers them (23 December 2026):
# PetroGram's are PG_LANGS; OreGram: languageMenuOrder in lib/strings.dart
# (the languages its menu offers);
# MarineGram: AppLang in lib/i18n.dart; Quran Guardians: appLanguages in
# lib/strings.dart; Domino Freedom: languages in lib/strings.dart; Bible
# Guardians: lib/l10n/app_*.arb; Torah Guardians: Strings.translations in
# lib/strings.dart; Oghuz Legends: the columns of its string table; Agah:
# the languages of ui/strings.js. Azphalt has no list of languages. The band
# of numbers on the home page counts the languages of them all (STATS).
# OreGram: sixteen since the evening of 24 December 2026 (ten that morning,
# seven before); zhHant is Traditional Chinese, a language of its own in the
# app's menu and in the count. Its number word is in the rows lang_h,
# gr_lead, gr_desc and gr_page_lead of site_texts.py.
ORE_CODES = ['en', 'az', 'ru', 'ar', 'es', 'fr', 'zh', 'pt', 'tr', 'id', 'ja', 'de', 'fa', 'ko', 'it', 'zhHant']
APP_LANGS = {
    'petrogram': PG_CODES,
    'oregram': ORE_CODES,
    'marinegram': ['en', 'az', 'ru', 'ar', 'es', 'fr', 'zh', 'fil', 'pt', 'tr', 'ur', 'hi'],
    'quran-guardians': ['en', 'ru', 'tr', 'fa', 'ar', 'ur', 'id', 'az'],
    'domino-freedom': ['az', 'en', 'ru'],
    'bible-guardians': ['en', 'de', 'es', 'fr', 'it', 'pl', 'pt', 'ru'],
    'torah-guardians': ['en', 'he', 'fr', 'es', 'ru', 'de', 'pt', 'yi'],
    'oghuz-legends': ['az', 'tr', 'en', 'ru'],
    'agah': ['az', 'en', 'ru'],
}
ALL_LANGS = sorted(set().union(*APP_LANGS.values()))


def vset(slug):
    V.clear()
    V.update(VSET.get(slug, {}))


def lang_names(codes):
    """The languages' names as a sentence of the page's language (the row
    pg_lang_p, "A, B and C. The specialist ..."), from the rows lname_<code>."""
    names = [t('lname_' + c) for c in codes]
    text = t('pg_lang_p').format(', '.join(names[:-1]), names[-1])
    return text[:1].upper() + text[1:]


def pg_lang(cls, d=0):
    """PetroGram's languages tile (its tab on the home page and its own page),
    all of PG_LANGS, where OreGram keeps the sixteen of t_lang()."""
    vset('petrogram')
    tile_ = t_lang(cls, d, '|'.join(w for _, _, w in PG_LANGS), [c for _, c, _ in PG_LANGS],
                   p=lang_names(PG_CODES))
    V.clear()
    return tile_


def panel_tiles(slug, k):
    """The living tiles of an app's tab on the home page (three to five)."""
    vset(slug)
    if slug == 'oregram':
        tiles = [t_map('w7', 0, MINES), t_conv('w5', .08), t_flash(''), t_quiz('', .08, ORE_QUIZ), t_lang('', .16)]
    elif slug == 'marinegram':
        tiles = [t_map('w7', 0, PORTS), t_ship('w5', .08), t_flash(''), t_prop('', .08), t_hull('', .16), t_more('w8', .16, 620)]
    # The tiles go two to a row and a wide one (w7, w8) takes a whole row
    # (assets/site.css), so the wide ones and the pairs are kept together.
    elif slug == 'quran-guardians':
        tiles = [t_verse('w7'), t_hide('w5', .08), t_lang('', .08, *HAFIZ_LANGS), t_sched('w8', .16)]
    elif slug == 'domino-freedom':
        tiles = [t_domino('w7', 0, t('cap_light'), t('df_h3'), t('df_p3')), t_offline('', .08),
                 t_table('', .16, t('cap_players'), t('df_h2'), t('df_p2')),   # the others are computer players
                 t_more('w8', .16, 620)]
    elif slug == 'bible-guardians':
        tiles = [t_lang('w7', 0, *BIBLE_LANGS), t_plan('', .08), t_offline('', .16), t_more('w8', .16, 620)]
    elif slug == 'torah-guardians':
        tiles = [t_hebrew('w7'), t_sky('', .08, 'tg_day_aria', 'tg_day_chips', 'cap_day', 'tg_day_h', 'tg_day_p', 2), t_sched('', .16)]
    elif slug == 'oghuz-legends':
        tiles = [t_duel('w7'), t_flash('', .08), t_more('', .16)]
    elif slug == 'azphalt':
        tiles = [t_drive('w7'), t_sky('', .08, 'ap_sky_aria', 'ap_sky_chips', 'cap_sky', 'ap_h2', 'ap_p2'), t_more('', .16)]
    elif slug == 'agah':
        tiles = [t_answer('w7'), t_refuse('', .08), t_offline('', .16), t_more('w8', .16, 620)]
    else:
        raise SystemExit(f'build stopped: no tiles for the panel of {slug}')
    V.clear()
    return tiles


def phone(img, alt, i=None, size=(506, 1100), cls=''):
    """A screen of an app in a phone's frame (size: the picture's own, so
    that its place is kept while it loads; cls: "tall" keeps PetroGram's
    shape, "wide" the 9:16 of OreGram's screens)."""
    st = f' style="--i:{i};--a:{abs(i)}"' if i is not None else ''
    return (f'<div class="phone{cls}"{st}><img src="{own(f"/assets/img/{img}")}" alt="{html.escape(alt)}" '
            f'width="{size[0]}" height="{size[1]}" loading="lazy" decoding="async"></div>')


def band(words):
    one = ''.join(f'<span class="{"f" if i % 2 == 0 else ""}">{w}<i>✦</i></span>' for i, w in enumerate(words))
    return f'<div class="band" aria-hidden="true"><div class="band-track">{one}{one}</div></div>'


# The apps that are still being made: address name, name, the start of its
# rows, and the colour of the glow under the icon (rows of site_texts.py: the
# texts of an app are its rows "<key>_sub", "<key>_lead" ...). The icon is
# assets/img/<address name>-icon.png. An app in PAGES or SOLO has its own page
# at /<address name>/, and its panel links to it. MarineGram (rows "mg_...")
# and Quran Guardians (rows "hz_...") joined on 27 November 2026; Bible
# Guardians, Torah Guardians, Oghuz Legends and Azphalt on 23 December 2026
# (owner), each with a panel here; Agah, the assistant for PDF manuals, on
# 24 December 2026 (owner: the new product), when Azphalt and Agah also got
# a page of their own (SOLO). Three left before they were released:
# Petro-Rulers on 6 December 2026 (its tools became part of PetroGram's paid
# Pro tab), Geo-Rulers on 23 December 2026 (owner: no longer planned), whose
# old addresses lead on (MOVED below), and Domino Global on 24 December 2026
# (owner: only Domino Freedom goes on; it had a panel and no address).
SOON = [
    ('oregram', 'OreGram', 'gr', '184,134,11'),
    ('marinegram', 'MarineGram', 'mg', '30,111,217'),
    ('quran-guardians', 'Quran Guardians', 'hz', '212,175,55'),
    ('domino-freedom', 'Domino Freedom', 'df', '22,160,102'),
    ('bible-guardians', 'Bible Guardians', 'bb', '104,58,190'),
    ('torah-guardians', 'Torah Guardians', 'tg', '40,92,200'),
    ('oghuz-legends', 'Oghuz Legends', 'og', '176,40,34'),
    ('azphalt', 'Azphalt', 'ap', '92,84,200'),
    ('agah', 'Agah', 'ag', '255,176,0'),
]
# The platforms on an app's panel, where they are not Android and iPhone.
RUNS_ON = {'azphalt': ('Windows PC',), 'agah': ('Windows PC',)}
SOON_BY = {a[0]: a for a in SOON}
# The order of the tabs on the home page (owner, 26 November 2026; MarineGram
# and Quran Guardians added at the end on 27 November 2026; Petro-Rulers, the
# first, left on 6 December 2026, so PetroGram is App 01; Geo-Rulers, the
# second, left on 23 December 2026, when four apps joined: the other two
# Guardians after the first, then the two games; Domino Global, the third,
# left on 24 December 2026, when Agah joined at the end). Since 24 December
# 2026 (owner) the apps stand in the order of the alphabet, so a new app goes
# to its place by name, not to the end; the build stops if the list is not
# sorted. An app's number ("App 02") is its place in this list. The first
# tab is open at the start.
ORDER = ['agah', 'azphalt', 'bible-guardians', 'domino-freedom', 'marinegram', 'oghuz-legends',
         'oregram', 'petrogram', 'quran-guardians', 'torah-guardians']
_names = [dict({a[0]: a[1] for a in SOON}, petrogram='PetroGram')[s].lower() for s in ORDER]
if _names != sorted(_names):
    raise SystemExit('ORDER: the apps are not in the order of the alphabet: ' + ', '.join(_names))


def num(slug):
    return f'{ORDER.index(slug) + 1:02d}'


# The two pages that list every app's privacy policy and every app's terms of
# use (owner, 24 December 2026): the footer of each page that is not an
# app's leads to them.
LISTS = {'privacy': '/policies/', 'terms': '/terms/'}


# Where each app will be found (owner, 25 December 2026: every app has its
# download, Azphalt on Steam, the apps for phones in the App Store and on
# Google Play; Agah is a program for Windows, and its place is not chosen
# yet). None: not there yet, and the site says "coming soon". On the day an
# app is out, put the address of its page in that store here: the menu, the
# home page and the app's own page then lead to it ("The day an app is
# released" in README.md has the rest).
STORES = {s: {'ios': None, 'play': None} for s in ORDER}
STORES['azphalt'] = {'steam': None}
STORES['agah'] = {'windows': None}
STORE_NAMES = {'ios': ('App Store', 'iPhone'), 'play': ('Google Play', 'Android'),
               'steam': ('Steam', 'Windows PC'), 'windows': ('Windows', 'PC')}
I_PHONE = ico('<rect x="7" y="2.5" width="10" height="19" rx="2.4"/><path d="M10.8 18.6h2.4"/>')
I_PC = ico('<rect x="3" y="4" width="18" height="12" rx="1.8"/><path d="M9 20h6M12 16v4"/>')


def out_now(slug):
    """Whether the app is in a store (STORES)."""
    return any(STORES[slug].values())


def dl_word(slug):
    return t('dl' if out_now(slug) else 'dl_soon')


def dl_button(slug, here=False):
    """The button to the app's download section (stores()). here: on the
    app's own page."""
    to = '#download' if here else u(f'/{slug}/#download')
    return f'<a class="btn dl-btn" href="{to}">{dl_word(slug)} <span class="arr">{"↓" if here else "→"}</span></a>'


def stores(slug):
    """The app's stores, one box each: a link once the app is there."""
    out = ''
    for s, link in STORES[slug].items():
        name, on = STORE_NAMES[s]
        inside = (f'{I_PHONE if s in ("ios", "play") else I_PC}<span><b lang="en">{name}</b>'
                  f'<small><span lang="en">{on}</span> · {t("dl_open") if link else t("soon")}</small></span>')
        out += f'<a class="store" href="{html.escape(link)}">{inside}</a>' if link else f'<div class="store wait">{inside}</div>'
    return f'<div class="stores">{out}</div>'


def dl_section(slug, name, icon, alt, glow, text, mail, motto=''):
    """On an app's own page: where to get it. motto: OreGram's third slogan."""
    return f'''<section class="block" id="download" style="padding-top:20px">
  <div class="wrap">
    <div class="soon rv">
      <div class="orbit"><img src="{icon}" alt="{alt}" width="256" height="256" loading="lazy" decoding="async"{glow}></div>
      <p class="label">{t('dl')}{f' / {motto}' if motto else ''}</p>
      <h2>{en_names(t('dl_h').format(name))}</h2>
      {stores(slug)}
      <p>{text}</p>
      <div class="actions" style="justify-content:center;margin-top:28px"><a class="btn" href="{mail}">{t('next_cta')} <span class="arr">→</span></a></div>
    </div>
  </div>
</section>'''


def more_of(name):
    """'Discover PetroGram'. Russian: "о" becomes "об" before a name that
    starts with a vowel (об OreGram, об Azphalt)."""
    more = t('discover_of').format(name)
    if L == 'ru' and name[:1] in 'AEIOU':
        more = more.replace(' о ', ' об ')
    return more


def extras(slug):
    """What the site itself has for an app, beside its page:
    (address, what it is, its name)."""
    out = []
    if slug == 'petrogram':
        out.append((HYDRO, t('hp_label'), t('hp_card_h')))
    if slug in ARTICLES:
        out.append((ARTICLES[slug][0], t('art_label'), t(ARTICLES[slug][1] + '_card')))
    if slug == 'marinegram':
        out.append((AD_PATH, t('ad_label'), t('ad_card_h')))
    return out


def on_site(slug):
    """On the home page, in an app's panel: what is already on the site for it."""
    rows = ''.join(f'<a href="{u(p)}"><small>{kind}</small><span>{en_names(name)}</span></a>' for p, kind, name in extras(slug) if p != AD_PATH)
    return f'\n      <div class="on-site"><p class="label">{t("on_site")}</p>{rows}</div>' if rows else ''


def site_menu(path, fapp):
    """The button with three lines at the end of the header, on every page:
    the map of the whole site (owner, 25 December 2026). Every app, and under
    each one its page, its download, its calculator and article, support and
    its texts; then the pages of the website itself. On a wide screen the
    mouse over an app shows its pages beside the list; on a phone a tap opens
    them under its name (assets/site.js, site.css). Without scripts it works
    with clicks. path: the page being read (None: not a page of the map), which
    is marked; fapp: its app, which is open."""
    names = dict(NAME, petrogram='PetroGram')

    def a(to, inside, cls=''):
        here = ' aria-current="page"' if to == path else ''
        return f'<a{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} href="{u(to)}"{here}>{inside}</a>'

    apps = ''
    for s in ORDER:
        tint = ' style="--acc:{};--acc2:{}"'.format(*ACCENT[s]) if s in ACCENT else ' style="--acc:44,196,184;--acc2:127,240,228"'
        big = [a(f'/{s}/', f'<span>{en_names(more_of(names[s]))}</span>'),
               a(f'/{s}/#download', f'<span>{t("dl")}</span>' + ('' if out_now(s) else f'<i>{t("soon")}</i>'))]
        big += [a(p, f'<span><small>{kind}</small>{en_names(n)}</span>') for p, kind, n in extras(s)]
        mail = f'mailto:support@vatanitech.com?subject={quote(t("support_cta") + ": " + names[s])}'
        small = [f'<a href="{mail}">{t("support_cta")}</a>', a(f'/{s}/privacy/', t('privacy')), a(f'/{s}/terms/', t('terms'))]
        if f'/{s}/delete-account/' in PATHS:
            small.append(a(f'/{s}/delete-account/', t('delete-account')))
        apps += (f'<details class="m-app" name="m-app"{tint}{" open" if s == fapp else ""}>'
                 f'<summary><img src="{app_icon(s)}" alt="" width="30" height="30" loading="lazy" decoding="async"><span lang="en">{names[s]}</span></summary>'
                 f'<div class="m-sub"><p class="m-name" lang="en">{names[s]}</p><div class="m-big">{"".join(big)}</div><div class="m-small">{"".join(small)}</div></div></details>\n')
    site = [a('/', t('menu_home')), a('/#apps', t('nav_apps')), a('/#principles', t('nav_how')), a('/#contact', t('nav_contact')),
            a(LISTS['privacy'], t('pols')), a(LISTS['terms'], t('trms')), a('/privacy/', t('sitepriv'))]
    return f'''<nav class="menu-box" aria-label="{e('menu_aria')}"><details class="menu">
      <summary><span class="lines" aria-hidden="true"><i></i><i></i><i></i></span><span class="menu-word">{t('menu')}</span></summary>
      <div class="menu-panel"><div class="wrap">
        <div class="m-apps"><p class="label">{t('nav_apps')}</p>
{apps}</div>
        <div class="m-site"><p class="label">{t('menu_site')}</p>{''.join(site)}{a(AD_PATH, t('ad_foot') + ' <span class="arr" aria-hidden="true">→</span>', 'btn m-biz')}</div>
      </div></div>
    </details></nav><!-- menu -->'''


def app_list(kind):
    """The page LISTS[kind]: one row for each app, in the order of the
    alphabet."""
    k = 'pols' if kind == 'privacy' else 'trms'
    names = dict(NAME, petrogram='PetroGram')
    rows = '\n'.join(f'''<li><a href="{u(f'/{s}/{kind}/')}"><img src="{app_icon(s)}" alt="" width="44" height="44">'''
                     f'<span>{names[s]}</span></a></li>' for s in ORDER)
    return f'''<main class="doc">
<p class="label"><span class="n" lang="en">Vatani Tech /</span> {t(k)}</p>
<section id="{L}" lang="{L}">
<h1>{t(k)}</h1>
<p>{t(k + '_p')}</p>
<ul class="app-list">
{rows}
</ul>
</section>
</main>'''


# The mining app with its own pages: the name as the big heading of its page.
# OreGram's terms and delete page are PetroGram's with its own differences
# (georulers_texts.py); its privacy policy is its own file (policy_secs()).
PAGES = {
    'oregram': 'Ore<em class="s">Gram</em>',
}


# The apps with a page, a privacy policy and terms of use of their own (see
# solo() and solo_doc(); no page for deleting an account: they have none):
# the name as the big heading, and the shapes of the hero.
SOLO = {
    'marinegram': ('Marine<em class="s">Gram</em>', 'anchor,globe'),
    'quran-guardians': ('Quran <em class="s">Guardians</em>', 'shield'),
    'azphalt': ('Az<em class="s">phalt</em>', 'towers'),
    'agah': ('Agah', 'eye'),   # one short word: not split in two
    'bible-guardians': ('Bible <em class="s">Guardians</em>', 'cross'),
    'domino-freedom': ('Domino <em class="s">Freedom</em>', 'chain'),
    'oghuz-legends': ('Oghuz <em class="s">Legends</em>', 'sabres'),
    'torah-guardians': ('Torah <em class="s">Guardians</em>', 'star'),
}


def tn(key, name):
    """A text of the rows "gr_...": they are written for OreGram, and
    another app's name takes its place (also in lists)."""
    v = t(key)
    if isinstance(v, str):
        return v.replace('OreGram', name)
    return [x.replace('OreGram', name) for x in v]


def app_tab(slug):
    """One app in the list of apps on the home page: its number, icon and
    name, in the app's own colour (PetroGram: the studio's teal)."""
    on = slug == ORDER[0]
    name = 'PetroGram' if slug == 'petrogram' else SOON_BY[slug][1]
    tint = f' style="--acc:{ACCENT[slug][0]}"' if slug in ACCENT else ''
    return (f'      <button class="tab" type="button" role="tab" id="tab-{slug}" aria-controls="panel-{slug}" aria-selected="{str(on).lower()}"'
            f'{"" if on else TABOFF}{tint}><span class="n">{num(slug)}</span>'
            f'<img src="{app_icon(slug)}" alt="" width="32" height="32" loading="lazy" decoding="async"><span class="nm" lang="en">{name}</span></button>\n')


def support(name):
    """The second button of every app's panel on the home page (owner, 24
    December 2026: the same two in each, the app's page and technical
    support): an email to support with the app's name in its subject."""
    subject = quote(t('support_cta') + ': ' + name)
    return f'<a class="btn" href="mailto:support@vatanitech.com?subject={subject}">{t("support_cta")} <span class="arr">→</span></a>'


def soon_panel(app):
    slug, name, k, glow = app
    runs = ''.join(f'<span class="chip" lang="en">{x}</span>' for x in RUNS_ON.get(slug, ('Android', 'iPhone')))
    cards = '\n        '.join(panel_tiles(slug, k))
    acc = ACCENT[slug]
    if slug not in PAGES and slug not in SOLO:
        raise SystemExit(f'build stopped: {slug} has no page for its "Discover" button to open')
    own = f'<a class="btn solid" href="{u(f"/{slug}/")}"><span>{en_names(more_of(name))}</span> <span class="arr">→</span></a>'
    return f'''    <div class="panel{panel_off(slug)}" role="tabpanel" id="panel-{slug}" aria-labelledby="tab-{slug}" style="--acc:{acc[0]};--acc2:{acc[1]}">
      <div class="app-line">
        <img src="{app_icon(slug)}" alt="{html.escape(t('icon_alt_of').format(name))}" width="68" height="68" loading="lazy" decoding="async" style="--glow:rgba({glow},.9)">
        <div><h3 lang="en" tabindex="-1">{name}</h3><div class="sub">{tn(k + '_sub', name)}</div></div>
        <div class="chips"><span class="chip on">{t('dev')}</span>{runs}</div>
      </div>
      <p class="app-lead">{tn(k + '_lead', name)}</p>
      <div class="bento">
        {cards}
      </div>
      <div class="actions" style="margin-top:26px">{own}{dl_button(slug)}{support(name)}{ad_hero(slug)}</div>{on_site(slug)}
    </div>

'''


def pg_panel():
    """PetroGram's panel on the home page, with tiles of its own. The panels
    come in the order of the list (ORDER), also when all of them show."""
    return f'''    <div class="panel{panel_off('petrogram')}" role="tabpanel" id="panel-petrogram" aria-labelledby="tab-petrogram">
      <div class="app-line rv">
        <img src="{app_icon('petrogram')}" alt="{e('icon_alt')}" width="68" height="68" loading="lazy" decoding="async">
        <div><h3 lang="en" tabindex="-1">PetroGram</h3><div class="sub">{t('pg_sub')}</div></div>
        <div class="chips"><span class="chip on">{t('soon')}</span><span class="chip" lang="en">Android</span><span class="chip" lang="en">iPhone</span></div>
      </div>
      <div class="bento">
        {t_map('w7')}
        {t_conv('w5', .08)}
        {t_flash('', 0)}
        {t_quiz('', .08)}
        {pg_lang('', .16)}
      </div>
      <div class="actions rv" style="margin-top:26px"><a class="btn solid" href="{u('/petrogram/')}">{t('discover')} <span class="arr">→</span></a>{dl_button('petrogram')}{support('PetroGram')}</div>{on_site('petrogram')}
    </div>

'''


# ------------------------------------------------------------------ home
TABOFF = ' tabindex="-1"'   # a tab that is not open


def panel_off(slug):
    """The class of a panel that is not open: the scripts hide it (without
    them every panel shows, see assets/site.css)."""
    return '' if slug == ORDER[0] else ' off'


# The pictures of the home page's hero, in turn: the shape (assets/hero.js),
# its caption (a row of site_texts.py; none: the studio's name) and, for an
# app, the app whose colour (ACCENT) the shape and its number wear. The
# studio's three come first (the logo, the Earth and PetroGram's oil drop),
# then the other apps in the order of ORDER (owner, 28 November 2026; by
# the alphabet since 24 December 2026). PetroGram keeps the studio's teal. Each picture
# takes HERO_EACH seconds in all, its forming included (owner, 29 November
# 2026: 5 seconds in total): 2.6 seconds to form (MORPH in assets/hero.js),
# then still for the rest, 2.4 seconds. A new one every 5 seconds.
HERO = [('mark', None, None), ('globe', 'cap_globe', None), ('drop', 'cap_drop', None),
        ('eye', 'cap_ag', 'agah'), ('towers', 'cap_ap', 'azphalt'), ('cross', 'cap_bb', 'bible-guardians'),
        ('chain', 'cap_df', 'domino-freedom'), ('anchor', 'cap_mg', 'marinegram'),
        ('sabres', 'cap_og', 'oghuz-legends'), ('crystal', 'cap_gr', 'oregram'),
        ('shield', 'cap_hz', 'quran-guardians'), ('star', 'cap_tg', 'torah-guardians')]
HERO_EACH = 5


def caption(k, key):
    """A caption under the hero picture: [number, text, its language, app].
    The studio's name is all English; an app's caption ("PetroGram · oil &
    gas") gives the app's name apart, so that hero.js keeps it in English
    capital letters on every page (an Azerbaijani capital i has a dot)."""
    no = f'{k + 1:02d}'
    if not key:
        return [no, 'Vatani Tech', 'en']
    app, dot, rest = t(key).partition(' · ')
    return [no, rest, '', app] if dot else [no, t(key)]


# The band of numbers under the hero: the apps all together. The number of
# apps follows ORDER by itself; the languages and the glossary terms were
# counted in each app's own code on 28 November 2026 (every count made twice,
# the second time without seeing the first): change one when an app changes.
# The last fact is true of every app, not of one (owner, 29 November 2026). The labels are rows of
# site_texts.py; a Russian one gives its three forms, as for 1, 3 and 5
# ("язык|языка|языков"), and plural() picks one by the last digits.
STATS = [
    (len(ORDER), 'st_apps'),
    # Every language of APP_LANGS once: 11 from 28 November 2026, 14 from
    # 7 December (PetroGram's pt ms de), 17 from 8 December (its nl nb ja),
    # 23 from 23 December (MarineGram's fil hi, Bible Guardians' it pl,
    # Torah Guardians' he yi), 25 from 24 December (OreGram's ko zhHant).
    (len(ALL_LANGS), 'st_langs'),
    (2247, 'st_terms'),     # the glossaries: PetroGram 517 (6 December 2026), OreGram 600, MarineGram 1,130
    # Android, iPhone and Windows (Azphalt), as the panels' chips say.
    # Change it if an app comes to another.
    (3, 'st_platforms'),
]


def number(n):
    """A number as the page's language writes it: 2,247 in English; 2247 in
    Azerbaijani and Russian, which group digits (with a no-break space) only
    from five digits on: 14 623."""
    if L == 'en':
        return f'{n:,}'
    return str(n) if n < 10000 else f'{n:,}'.replace(',', ' ')


def plural(n, text):
    """The form of a label that goes with the number n: a row may give
    three, "1|2-4|5+" (Russian); otherwise the text as it is."""
    forms = text.split('|')
    if len(forms) != 3:
        return text
    if n % 10 == 1 and n % 100 != 11:
        return forms[0]
    return forms[1] if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else forms[2]


def stat(k, n, key, sign=''):
    """One fact in the band of numbers: it counts up from 0 when seen."""
    delay = f' style="--d:{k * .08:.2f}s"' if k else ''
    after = f'<small>{sign}</small>' if sign else ''
    return f'    <div class="stat rv"{delay}><b><span data-count="{n}">{number(n)}</span>{after}</b><span>{en_names(plural(n, t(key)))}</span></div>\n'


def home():
    caps = {s: caption(k, key) for k, (s, key, app) in enumerate(HERO)}
    tints = {s: ACCENT[app][0] for s, key, app in HERO if app}
    shapes = ','.join(s for s, key, app in HERO)
    return f'''<main>
<section class="hero" aria-label="{e('hero_aria')}">
  <div class="sculpt"><canvas id="sculpture" data-shapes="{shapes}" data-captions="{data(caps)}" data-tints="{data(tints)}" data-each="{HERO_EACH}" aria-hidden="true"></canvas><div class="sculpt-cap" id="sculpture-cap"></div></div>
  <div class="wrap">
    <div class="hero-copy">
      <span class="pill rv"><i></i>{t('hero_pill')}</span>
      <h1 class="rv" style="--d:.08s">{t('hero_h1')} <span class="h1-name" lang="en"><b>Vatani</b> <span>Tech</span></span></h1>
      <p class="lead rv" style="--d:.16s">{t('hero_lead')}</p>
      <div class="actions rv" style="--d:.24s">
        <a class="btn solid" href="#apps">{t('hero_cta1')} <span class="arr">→</span></a>
        <a class="btn" href="#contact">{t('hero_cta2')}</a>
      </div>
    </div>
  </div>
  <div class="scroll-hint" aria-hidden="true">{t('scroll')}</div>
</section>

<div class="stats">
  <div class="wrap">
{''.join(stat(k, n, key) for k, (n, key) in enumerate(STATS))}  </div>
</div>
{band(t('band_home'))}

<section class="block" id="apps">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">01 /</span> {t('apps_label')}</p>
        <h2>{t('apps_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t('apps_p')}</p>
    </div>

    <div class="showcase">
    <div class="tabs" role="tablist" aria-label="{e('nav_apps')}" aria-orientation="vertical">
{''.join(app_tab(s) for s in ORDER)}    </div>

    <div class="panels">
{''.join(pg_panel() if s == 'petrogram' else soon_panel(SOON_BY[s]) for s in ORDER)}
    <div class="showcase-foot">
      <span>{t('made')}</span>
      <div class="pager">
        <button type="button" id="prev" aria-label="{e('prev_app')}">←</button>
        <span id="count">01 / {len(ORDER):02d}</span>
        <button type="button" id="next" aria-label="{e('next_app')}">→</button>
      </div>
    </div>
    </div>
    </div>
{ad_home()}
  </div>
</section>

<section class="block" id="principles">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">02 /</span> {t('nav_how')}</p>
        <h2>{t('how_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t('how_p')}</p>
    </div>
    <div class="grid4">
      <div class="card glow rv"><div class="ico">{I_OFFLINE}</div><h3>{t('p1_h')}</h3><p>{t('p1_p')}</p></div>
      <div class="card glow rv" style="--d:.08s"><div class="ico">{I_FOCUS}</div><h3>{t('p2_h')}</h3><p>{t('p2_p')}</p></div>
      <div class="card glow rv" style="--d:.16s"><div class="ico">{I_CHECK}</div><h3>{t('p3_h')}</h3><p>{t('p3_p')}</p></div>
      <div class="card glow rv" style="--d:.24s"><div class="ico">{I_SHIELD}</div><h3>{t('p4_h')}</h3><p>{t('p4_p')}</p></div>
    </div>
  </div>
</section>

<section class="block" id="contact" style="padding-top:40px">
  <div class="wrap">
    <div class="contact-card rv">
      <p class="label"><span class="n">03 /</span> {t('nav_contact')}</p>
      <h2>{t('contact_h2')}</h2>
      <p>{t('contact_p')}</p>
      <a class="mail" href="mailto:support@vatanitech.com">support@vatanitech.com <span class="arr">→</span></a>
      <div class="actions contact-biz"><a class="btn biz-btn" href="{u(AD_PATH)}">{t('ad_foot')} <span class="arr">→</span></a></div>
    </div>
  </div>
</section>
</main>'''


# ------------------------------------------------------------- PetroGram
def petro():
    shots = ['2_learn', '3_upstream', '1_home', '5_maps', '4_quiz']
    # .webp since 25 December 2026: 200 KB for the five instead of 490 KB, with
    # no difference to see (the .jpg files they were made from stay beside them).
    fan = '\n'.join(phone(f'pg-{n}.webp', a, i - 2) for i, (n, a) in enumerate(zip(shots, t('shots'))))
    return f'''<main>
<section class="app-hero">
  <div class="sculpt"><canvas id="sculpture" data-shapes="drop" aria-hidden="true"></canvas></div>
  <div class="wrap">
    <div class="hero-copy">
      <span class="pill rv"><i></i>{t('pg_pill').format(num('petrogram'))}</span>
      <div class="top rv" style="--d:.08s">
        <img class="app-icon" width="256" height="256" src="{app_icon('petrogram')}" alt="{e('icon_alt')}">
        <h1 lang="en">Petro<em class="s">Gram</em></h1>
      </div>
      <p class="lead rv" style="--d:.16s">{t('pg_lead')}</p>
      <div class="actions rv" style="--d:.24s">
        {dl_button('petrogram', True)}
        <a class="btn solid" href="mailto:support@vatanitech.com?subject={quote(t('next_subject') + ': PetroGram')}">{t('next_cta')} <span class="arr">→</span></a>
      </div>
      <p class="store-note rv" style="--d:.3s">{t('store_note')}</p>
    </div>
  </div>
</section>
{band(t('band_pg'))}

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">{t('feat_n')}</span> {t('feat_label')}</p>
        <h2>{t('feat_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t('feat_p')}</p>
    </div>
    <div class="bento">
      {t_map('w8')}
      {t_conv('', .08)}
      {t_flash('')}
      {t_quiz('', .08)}
      {t_offline('', .16)}
      {t_market('w7')}
      {t_talk('w5', .08)}
      {pg_lang('w5')}
      {t_more('w7', .08)}
    </div>
    {hydro_card()}
    {article_card('petrogram')}
  </div>
</section>

<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">{t('scr_n')}</span> {t('scr_label')}</p>
        <h2>{t('scr_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t('scr_p')}</p>
    </div>
    <div class="fan rv" role="group" aria-label="{e('scr_aria')}">
{fan}
    </div>
  </div>
</section>

{dl_section('petrogram', 'PetroGram', app_icon('petrogram'), e('icon_alt'), '', tn('gr_soon_p', 'PetroGram'),
            f"mailto:support@vatanitech.com?subject={quote(t('next_subject') + ': PetroGram')}")}

<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="grid3">
      <div class="card glow rv"><span class="label">{t('sup_label')}</span><h3>{t('sup_h')}</h3><p>{t('sup_p')}</p></div>
      <div class="card glow rv" style="--d:.08s"><span class="label">{t('prv_label')}</span><h3>{t('privacy')}</h3><p>{t('prv_p')} <a href="{u('/petrogram/privacy/')}">{t('read_it')}</a></p></div>
      <div class="card glow rv" style="--d:.16s"><span class="label">{t('trm_label')}</span><h3>{t('terms')}</h3><p>{t('trm_p')} <a href="{u('/petrogram/terms/')}">{t('read_them')}</a></p></div>
    </div>
  </div>
</section>
</main>'''


# --------------------------------------------------------- OreGram's page
# The page of an app that is still being made: like PetroGram's, but with
# no store buttons. The hero shows a cluster of crystals and the turning
# Earth of its maps. Its screens (since 24 December 2026) are five of the
# store pictures of its own repository (store/screenshots, 1080 x 1920, here
# assets/img/ore-*.webp at 540 x 960): make them again when the app's look
# changes. The slogans are English on the English page and rhyming translations on the others (owner, 26 Nov 2026).
# slug: the app (one of PAGES); its number ("App 02") is its place on the home page.
def geo(slug):
    _, name, k, glow = SOON_BY[slug][:4]
    n = num(slug)
    icon = app_icon(slug)
    alt = e('icon_alt_of').format(name)
    ore, _, dig = tn('gr_slogans', name)   # the second one heads the features (gr_feat_h2)
    mail = f'mailto:support@vatanitech.com?subject={quote(t("next_subject") + ": " + name)}'
    # The features as living tiles, like PetroGram's page, with mining examples.
    vset(slug)
    tiles = [t_map('w8', 0, MINES), t_conv('', .08), t_flash(''), t_quiz('', .08, ORE_QUIZ),
             t_offline('', .16), t_market('w7', 0, t('gr_market_chips')), t_talk('w5', .08), t_lang('w5'), t_more('w7', .08)]
    V.clear()
    cards = '\n      '.join(tiles)
    views = ['2_learn', '3_mining', '1_home', '5_maps', '4_quiz']
    fan = '\n'.join(phone(f'ore-{v}.webp', a, i - 2, (540, 960), ' wide') for i, (v, a) in enumerate(zip(views, t('gr_shots'))))
    return f'''<main>
<section class="app-hero">
  <div class="sculpt"><canvas id="sculpture" data-shapes="crystal,globe" aria-hidden="true"></canvas></div>
  <div class="wrap">
    <div class="hero-copy">
      <span class="pill rv"><i></i>{tn('gr_pill', name).format(n)}</span>
      <div class="top rv" style="--d:.08s">
        <img class="app-icon" width="256" height="256" src="{icon}" alt="{alt}" style="--glow:rgba({glow},.95)">
        <h1 lang="en">{PAGES[slug]}</h1>
      </div>
      <p class="slogan rv" style="--d:.12s"><em class="s">{ore}</em></p>
      <p class="lead rv" style="--d:.16s">{tn('gr_page_lead', name)}</p>
      <div class="actions rv" style="--d:.24s">
        {dl_button(slug, True)}
        <a class="btn solid" href="{mail}">{t('next_cta')} <span class="arr">→</span></a>
      </div>
      <p class="store-note rv" style="--d:.3s">{en_names(tn('gr_ads_note', name))}</p>
    </div>
  </div>
</section>
{band(tn('gr_band', name))}

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">{t('feat_n')}</span> {t('feat_label')}</p>
        <h2>{tn('gr_feat_h2', name)}</h2>
      </div>
      <p class="rv" style="--d:.1s">{tn('gr_feat_p', name)}</p>
    </div>
    <div class="bento">
      {cards}
    </div>{article_card(slug)}
  </div>
</section>

<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">{t('scr_n')}</span> {t('scr_label')}</p>
        <h2>{t('scr_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t('gr_scr_p')}</p>
    </div>
    <div class="fan short rv" role="group" aria-label="{e('scr_aria')}">
{fan}
    </div>
  </div>
</section>

{dl_section(slug, name, icon, alt, f' style="--glow:rgba({glow},.9)"', tn('gr_soon_p', name), mail, dig)}

<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="grid3">
      <div class="card glow rv"><span class="label">{t('sup_label')}</span><h3>{t('sup_h')}</h3><p>{t('sup_p')}</p></div>
      <div class="card glow rv" style="--d:.08s"><span class="label">{t('prv_label')}</span><h3>{t('privacy')}</h3><p>{t('prv_p')} <a href="{u(f'/{slug}/privacy/')}">{t('read_it')}</a><br><a href="{u(f'/{slug}/delete-account/')}">{t('delete-account')} →</a></p></div>
      <div class="card glow rv" style="--d:.16s"><span class="label">{t('trm_label')}</span><h3>{t('terms')}</h3><p>{t('trm_p')} <a href="{u(f'/{slug}/terms/')}">{t('read_them')}</a></p></div>
    </div>
  </div>
</section>
</main>'''


# ----------------- MarineGram, Quran Guardians, Azphalt and Agah pages
# The page of an app that is still being made (SOLO): hero, band, living
# tiles, the "coming soon" box and the links to its privacy policy and terms. Its
# texts are the rows "<key>_..." of site_texts.py (key: "mg", "hz", "ap" or
# "ag"). Azphalt and Agah (24 December 2026) are programs for Windows:
# their note and "coming soon" text say so (rows "<key>_note" and
# pc_soon_p). Azphalt's page also shows pictures taken in the
# game (SHOTS).
SHOTS = {
    # the files are assets/img/<name>.webp (1280 x 720), their captions the row ap_shots
    'azphalt': ['azphalt-flame-towers', 'azphalt-neftchilar', 'azphalt-rain-night', 'azphalt-lahij'],
}


def shots(slug, k):
    """The pictures of an app's page, two to a row (one on a phone), each
    with its caption. They load only when they come near the screen."""
    if slug not in SHOTS:
        return ''
    figs = '\n'.join(
        f'      <figure class="shot rv" style="--d:{i % 2 * .08:.2f}s"><img src="{own(f"/assets/img/{f}.webp")}" alt="{html.escape(c)}" '
        f'width="1280" height="720" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>'
        for i, (f, c) in enumerate(zip(SHOTS[slug], t(k + '_shots'))))
    return f'''
<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">{t('scr_n')}</span> {t(k + '_scr_label')}</p>
        <h2>{t(k + '_scr_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t(k + '_scr_p')}</p>
    </div>
    <div class="shots">
{figs}
    </div>
    <p class="credits rv">{t(k + '_credits')}</p>
  </div>
</section>
'''


def solo(slug):
    _, name, k, glow = SOON_BY[slug][:4]
    icon, alt = app_icon(slug), e('icon_alt_of').format(name)
    mail = f'mailto:support@vatanitech.com?subject={quote(t("next_subject") + ": " + name)}'
    # A program for Windows says so, and that it cannot be downloaded yet; an
    # app for phones, that it is not in the stores yet.
    note = t(k + '_note') if k + '_note' in TX else t('gr_note')
    soon_p = t('pc_soon_p').format(name) if slug in RUNS_ON else tn('gr_soon_p', name)
    vset(slug)
    if slug == 'marinegram':
        tiles = [t_map('w8', 0, PORTS), t_flash('', .08), t_ship('w7'), t_prop('w5', .08), t_hull('w5'), t_offline('w7', .08),
                 t_more('w12', 0, 900)]   # its career and tools
    elif slug == 'azphalt':
        tiles = [t_drive('w7'), t_sky('w5', .08, 'ap_sky_aria', 'ap_sky_chips', 'cap_sky', 'ap_h2', 'ap_p2'), t_more('w5')]
        # one more: the career (jobs, garage, police)
        V.update(more_items='ap_jobs', more_cap='cap_career', more_h='ap_h4', more_p='ap_p4')
        tiles.append(t_more('w7', .08))
    elif slug == 'agah':
        tiles = [t_answer('w7'), t_refuse('w5', .08), t_lang('w5', 0, *AGAH_LANGS), t_offline('w7', .08), t_more('w12', 0, 900)]
    # The four below: the tiles of their panels on the home page, laid out
    # for a page (rows of 7 + 5).
    elif slug == 'bible-guardians':
        tiles = [t_lang('w7', 0, *BIBLE_LANGS), t_plan('w5', .08), t_offline('w5'), t_more('w7', .08)]
    elif slug == 'domino-freedom':
        tiles = [t_domino('w7', 0, t('cap_light'), t('df_h3'), t('df_p3')), t_offline('w5', .08),
                 t_table('w5', 0, t('cap_players'), t('df_h2'), t('df_p2')), t_more('w7', .08)]
    elif slug == 'oghuz-legends':
        tiles = [t_duel('w7'), t_flash('w5', .08), t_more('w12', 0, 900)]
    elif slug == 'torah-guardians':
        tiles = [t_hebrew('w7'), t_sky('w5', .08, 'tg_day_aria', 'tg_day_chips', 'cap_day', 'tg_day_h', 'tg_day_p', 2),
                 t_offline('w5'), t_sched('w7', .08)]
    elif slug != 'quran-guardians':
        raise SystemExit(f'build stopped: no tiles for the page of {slug}')
    else:
        tiles = [t_verse('w7'), t_hide('w5', .08), t_sched('w7'), t_lang('w5', .08, *HAFIZ_LANGS),
                 t_offline('w5'), t_more('w7', .08)]
        # one more wide tile: what else the app has (recitations, tafsir, hadiths, the Prayer tab)
        V.update(more_items='hz_more_items', more_cap='more_cap', more_h='hz_more_h', more_p='hz_more_p')
        tiles.append(t_more('w12', 0, 900))
    V.clear()
    cards = '\n      '.join(tiles)
    cards3 = f'''
<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="grid3">
      <div class="card glow rv"><span class="label">{t('sup_label')}</span><h3>{t('sup_h')}</h3><p>{t('sup3_p')}</p></div>
      <div class="card glow rv" style="--d:.08s"><span class="label">{t('prv_label')}</span><h3>{t('privacy')}</h3><p>{t('prv_p')} <a href="{u(f'/{slug}/privacy/')}">{t('read_it')}</a></p></div>
      <div class="card glow rv" style="--d:.16s"><span class="label">{t('trm_label')}</span><h3>{t('terms')}</h3><p>{t('trm_p')} <a href="{u(f'/{slug}/terms/')}">{t('read_them')}</a></p></div>
    </div>{ad_card(slug)}
  </div>
</section>
'''
    return f'''<main>
<section class="app-hero">
  <div class="sculpt"><canvas id="sculpture" data-shapes="{SOLO[slug][1]}" aria-hidden="true"></canvas></div>
  <div class="wrap">
    <div class="hero-copy">
      <span class="pill rv"><i></i>{t(k + '_pill').format(num(slug))}</span>
      <div class="top rv" style="--d:.08s">
        <img class="app-icon" width="256" height="256" src="{icon}" alt="{alt}" style="--glow:rgba({glow},.95)">
        <h1 lang="en">{SOLO[slug][0]}</h1>
      </div>
      <p class="slogan rv" style="--d:.12s"><em class="s">{t(k + '_sub')}</em></p>
      <p class="lead rv" style="--d:.16s">{t(k + '_lead')}</p>
      <div class="actions rv" style="--d:.24s">
        {dl_button(slug, True)}
        <a class="btn solid" href="{mail}">{t('next_cta')} <span class="arr">→</span></a>{ad_hero(slug)}
      </div>
      <p class="store-note rv" style="--d:.3s">{en_names(note)}</p>
    </div>
  </div>
</section>
{band(t(k + '_band'))}

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <div class="rv">
        <p class="label"><span class="n">{t('feat_n')}</span> {t('feat_label')}</p>
        <h2>{t(k + '_feat_h2')}</h2>
      </div>
      <p class="rv" style="--d:.1s">{t(k + '_feat_p')}</p>
    </div>
    <div class="bento">
      {cards}
    </div>{article_card(slug)}
  </div>
</section>
{shots(slug, k)}
{dl_section(slug, name, icon, alt, f' style="--glow:rgba({glow},.9)"', soon_p, mail)}
{cards3}</main>'''


def ad_hero(slug):
    """In the hero of MarineGram's page, beside "Keep me posted": a big
    button for businesses to AD_PATH, so that a company finds it at once
    (owner, 21 December 2026: first a small link under the note, then a
    big button at the top). The same button stands in MarineGram's panel on
    the home page (soon_panel(), 23 December 2026)."""
    if slug != 'marinegram':
        return ''
    return f'\n        <a class="btn biz-btn" href="{u(AD_PATH)}"><span>{en_names(t("ad_card_h"))}</span> <span class="arr">→</span></a>'


def ad_home():
    """On the home page, under the list of apps: one wide card for businesses
    with a button to AD_PATH (owner, 23 December 2026: the Advertise button
    in several places). It stands outside the panels, so it shows whichever
    app is open."""
    return (f'    <div class="card glow rv biz-card biz-home"><div><span class="label">{t("ad_label")}</span>'
            f'<h3>{t("ad_card_h")}</h3><p>{t("ad_card_p")}</p></div>'
            f'<a class="btn biz-btn" href="{u(AD_PATH)}">{t("ad_foot")} <span class="arr">→</span></a></div>')


def ad_card(slug):
    """On MarineGram's page, under its three cards: one wide card that leads
    to the page for businesses (AD_PATH)."""
    if slug != 'marinegram':
        return ''
    return (f'\n    <div class="card glow rv biz-card"><span class="label">{t("ad_label")}</span>'
            f'<h3>{t("ad_card_h")}</h3><p>{t("ad_card_p")} <a href="{u(AD_PATH)}">{t("ad_see")}</a></p></div>')


# The page for businesses that want to reach seafarers in MarineGram
# (/marinegram/advertise/, 21 December 2026): who it is for, the price, the
# checks every post goes through, the rules, the steps and how to pay. Its
# texts are the rows "ad_..." of site_texts.py. A plain text page, like the
# privacy policies: nothing on it moves. Payment is by bank transfer only for
# now (no card button and no payment code: card payment comes later), and
# the bank details are in _tools/bank_details.txt, which the owner fills in
# (bank_block(); the build says so while it is empty).
AD_PATH = '/marinegram/advertise/'
# The lines of bank_details.txt ("Label: value") and the row of each label
# on the page, in the order of the page.
BANK_FIELDS = {
    'Beneficiary name': 'bk_holder', 'Account number (IBAN)': 'bk_iban', 'Currency': 'bk_currency',
    'Bank': 'bk_bank', 'Bank address': 'bk_address', 'Bank SWIFT': 'bk_swift', 'TIN': 'bk_tin',
    'Correspondent bank': 'bk_corr', 'Correspondent bank address': 'bk_corr_address',
    'Correspondent bank SWIFT': 'bk_corr_swift', 'Correspondent account': 'bk_corr_account',
}


def bank_details():
    """{label: value} of the lines of bank_details.txt that have a value.
    The build stops on a line it does not know, so that a mistyped label
    never leaves a value off the page unnoticed."""
    found = {}
    for n, line in enumerate(rd(T / 'bank_details.txt').split('\n'), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, sep, value = line.partition(':')
        if not sep or label.strip() not in BANK_FIELDS:
            raise SystemExit(f'build stopped: line {n} of _tools/bank_details.txt is not one of its labels: {line!r}')
        if value.strip():
            found[label.strip()] = ' '.join(value.split())
    return found


def bank_block():
    """The bank details on the page: one row per value, or, while the file
    has none, the placeholder (row ad_bank)."""
    found = bank_details()
    if not found:
        return f'<div class="biz-bank">{t("ad_bank")}</div>'
    rows = ''.join(f'\n  <div class="cert-row"><dt>{t(BANK_FIELDS[k])}</dt><dd class="biz-val">{html.escape(v)}</dd></div>'
                   for k, v in sorted(found.items(), key=lambda kv: list(BANK_FIELDS).index(kv[0])))
    return f'<dl class="cert-card biz-bank-card">{rows}\n</dl>'


def advertise():
    mail = f'mailto:support@vatanitech.com?subject={quote(t("ad_subject"))}'
    li = lambda key: '\n'.join(f'  <li>{x}</li>' for x in t(key))
    return f'''<main class="doc biz">
<p class="label"><span class="n" lang="en">MarineGram /</span> {t('ad_label')}</p>
<h1>{t('ad_h1')}</h1>
<p class="biz-lead">{t('ad_lead')}</p>
<p class="biz-soon">{t('ad_soon')}</p>
<div class="biz-price">
  <p class="biz-sum"><b>$30</b> <span>{t('ad_per')}</span></p>
  <p>{t('ad_days')}</p>
  <p class="meta">{t('ad_launch')} {t('ad_other')}</p>
  <a class="btn solid" href="{mail}">{t('ad_cta')} <span class="arr">→</span></a>
</div>
<h2>{t('ad_who_h')}</h2>
<ul>
{li('ad_who')}
</ul>
<h2>{t('ad_check_h')}</h2>
<p>{t('ad_check_p')}</p>
<ul>
{li('ad_check')}
</ul>
<h2>{t('ad_rules_h')}</h2>
<ul>
{li('ad_rules')}
</ul>
<h2>{t('ad_partners_h')}</h2>
<p>{t('ad_partners_p')}</p>
<h2>{t('ad_steps_h')}</h2>
<ol class="biz-steps">
{li('ad_steps')}
</ol>
<h2>{t('ad_pay_h')}</h2>
<p>{t('ad_pay_p')}</p>
{bank_block()}
<p class="meta">{t('ad_card')}</p>
<p><a class="btn solid" href="{mail}">{t('ad_cta')} <span class="arr">→</span></a></p>
</main>'''


# The privacy policy or the terms of use of an app in SOLO (kind: "privacy"
# or "terms"): every language the text has on the English page (the site's
# three; a policy: the app's own languages too), one on the others, like PetroGram's. The terms of use
# are in solo_texts.py, solo_texts_pc.py and solo_texts_four.py (SOLO_DOCS);
# the privacy policy is read from the repository of the policies (policy_secs()). SOLO_DOCS also
# keeps the texts of Petro-Rulers and Geo-Rulers, no longer published (6 and
# 23 December 2026): neither app is on the site.
exec(rd(T / 'solo_texts.py'))               # defines SOLO_DOCS
exec(rd(T / 'solo_texts_more.py'))          # adds Petro-Rulers' other four languages, and Geo-Rulers
exec(rd(T / 'solo_texts_pc.py'))            # adds the two programs for Windows, Agah and Azphalt
exec(rd(T / 'solo_texts_four.py'))          # adds Bible Guardians, Domino Freedom, Oghuz Legends, Torah Guardians


def solo_doc(slug, kind):
    # The privacy policy comes from the repository of the policies
    # (policy_secs()); the terms of use are written here (SOLO_DOCS).
    ready = policy_secs(slug) if kind == 'privacy' else None
    texts = ready or SOLO_DOCS[slug][kind]
    langs = [l for l in POLICY_LANGS if l in texts]    # in the order of the language menu
    assert langs[:len(LANGS)] == list(LANGS) and len(langs) == len(texts), ('solo_doc', slug, kind, list(texts))

    def section(l):
        if ready:
            return ready[l]
        parts, items = [], []
        def flush():
            if items:
                parts.append('<ul>\n' + '\n'.join(f'<li>{x}</li>' for x in items) + '\n</ul>')
                items.clear()
        for line in texts[l].split('\n'):
            x = html.escape(line[2:] if line[:2] in ('# ', '@ ', '- ') else line[3:] if line.startswith('## ') else line, quote=False)
            x = x.replace('{MAIL}', MAILTO)
            if line.startswith('- '):
                items.append(x)
                continue
            flush()
            parts.append(f'<h1>{x}</h1>' if line.startswith('# ') else f'<h2>{x}</h2>' if line.startswith('## ')
                         else f'<p class="meta">{x}</p>' if line.startswith('@ ') else f'<p>{x}</p>')
        flush()
        return f'<section id="{l}" {lang_attrs(l)}>\n' + '\n'.join(parts) + '\n</section>'

    def link(l):
        if L == 'en':
            return f'<a href="#{l}">'
        if l == L:
            return f'<a href="#{l}" aria-current="true">'
        if l in PRE:
            return f'<a href="{PRE[l]}/{slug}/{kind}/">'
        return f'<a href="/{slug}/{kind}/#{l}">'   # a language that is only on the English page
    nav = (f'<nav class="langs" aria-label="{e("doc_langs")}">'
           + ''.join(link(l) + POLICY_LANGS[l] + '</a>' for l in langs) + '</nav>')
    return f'''<main class="doc">
<p class="label"><span class="n">{NAME[slug]} /</span> {t(kind)}</p>
{nav}
{chr(10).join(section(l) for l in (langs if L == 'en' else [L]))}
</main>'''


# ------------------------------------------------------ privacy and terms
# The terms of use and the page for deleting an account of PetroGram and
# OreGram exist in seven languages. The English page shows
# all seven, one after the other (the app links to it); the Azerbaijani and
# Russian pages show their own language and link to the others.
DOC_LANGS = {'en': 'English', 'az': 'Azərbaycanca', 'ru': 'Русский', 'ar': 'العربية',
             'es': 'Español', 'fr': 'Français', 'zh': '简体中文'}
# A privacy policy is in every language its app offers (owner, 25 December
# 2026), so there are more: each app's code for the language, as in APP_LANGS,
# and the language's own name, in the order of the menu of a policy page.
POLICY_LANGS = {**DOC_LANGS, 'pt': 'Português', 'tr': 'Türkçe', 'id': 'Bahasa Indonesia', 'ms': 'Bahasa Melayu',
                'de': 'Deutsch', 'it': 'Italiano', 'nl': 'Nederlands', 'nb': 'Norsk bokmål', 'pl': 'Polski',
                'fil': 'Filipino', 'fa': 'فارسی', 'ur': 'اردو', 'hi': 'हिन्दी', 'he': 'עברית', 'yi': 'ייִדיש',
                'ja': '日本語', 'ko': '한국어', 'zhHant': '繁體中文'}
RTL_LANGS = ('ar', 'fa', 'ur', 'he', 'yi')      # written from right to left


def lang_attrs(l):
    """The attributes of a section in the language l."""
    hl = {'zh': 'zh-Hans', 'zhHant': 'zh-Hant'}.get(l, l)
    return f'lang="{hl}"' + (' dir="rtl"' if l in RTL_LANGS else '')


# ------------------------------------------- the apps' privacy policies
# Every app's privacy policy is written in one place (owner, 24 December
# 2026): the repository "privacy-policies", <app>/privacy.<language>.md, one
# file for each language. The build reads them from its folder and writes no
# word of a policy itself: to change a policy, change its file there, build,
# and commit both repositories. The folder is looked for in
# ~/Developer/privacy-policies, ~/Projects/privacy-policies and
# ~/privacy-policies; another place can be given for one run in the
# environment variable POLICIES_REPO.
def policies_folder():
    places = [Path.home() / 'Developer' / 'privacy-policies', Path.home() / 'Projects' / 'privacy-policies',
              Path.home() / 'privacy-policies']
    if os.environ.get('POLICIES_REPO'):
        places = [Path(os.environ['POLICIES_REPO']).expanduser()]
    return next((p for p in places if (p / 'petrogram' / 'privacy.en.md').is_file()), None)


POLICIES = policies_folder()
if not POLICIES:
    raise SystemExit('build stopped: privacy-policies folder not found (the repository of the apps\' privacy '
                     'policies); clone it to ~/Projects/privacy-policies or name its place in POLICIES_REPO')


def policy_stop(where, why):
    # (the lines quoted in a message are written with ascii(): a console
    # that is not UTF-8 can show any message)
    raise SystemExit(f'build stopped: {where}: {why}')


def policy_inline(s, where):
    """One paragraph, heading or list item of a policy file as HTML. The file
    is plain text: every "<" and "&" is written out as text, so nothing in a
    file can become markup. Known forms only: **strong**, [text](https://...
    or mailto:...), <name@host> and <span dir="ltr">...</span> (a run from
    left to right inside Arabic)."""
    x = html.escape(s, quote=False)
    x = x.replace('&lt;span dir="ltr"&gt;', '<span dir="ltr">').replace('&lt;/span&gt;', '</span>')
    if x.count('<span dir="ltr">') != x.count('</span>'):
        policy_stop(where, f'a <span dir="ltr"> without its </span>, or the other way round: {ascii(s[:70])}')
    x = re.sub(r'&lt;([\w.+-]+@[\w-]+(?:\.[\w-]+)+)&gt;', r'<a href="mailto:\1">\1</a>', x)
    x = re.sub(r'\[([^\]\n]+)\]\(((?:https://|mailto:)[^)\s"<>]+)\)', r'<a href="\2">\1</a>', x)
    x = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', x)
    if '](' in x or '**' in x:
        policy_stop(where, f'a link that is not https:// or mailto:, or a ** without its pair: {ascii(s[:70])}')
    return x


def policy_html(text, where):
    """A policy file (the small part of Markdown that the files use) as the
    HTML of one <section>: "# " the title, "## " a heading, "- " a list
    item, a paragraph whose lines are each *in stars* the small grey lines
    (date, developer), anything else a paragraph; an empty line ends a
    paragraph or a list, two spaces at the end of a line break the line.
    Notes between <!-- and --> are for the people who edit the file and are
    left out."""
    # A policy gives the support address, never a private one (the build
    # refused one in PetroGram's policy before, too).
    if 'gmail' in text.lower():
        policy_stop(where, 'a Gmail address or the word "gmail": a policy gives support@vatanitech.com only')
    parts, para, items = [], [], []

    def flush():
        if items:
            parts.append('<ul>\n' + '\n'.join(f'<li>{policy_inline(x, where)}</li>' for x in items) + '\n</ul>')
            items.clear()
        if para:
            small = all(re.fullmatch(r'\*[^*]+\*', x.strip()) for x in para)
            lines = [x.strip()[1:-1] if small else x for x in para]
            body = ''
            for i, x in enumerate(lines):
                body += policy_inline(x.strip(), where)
                if i < len(lines) - 1:
                    body += '<br>\n' if small or x.endswith('  ') else ' '
            parts.append(f'<p class="meta">{body}</p>' if small else f'<p>{body}</p>')
            para.clear()

    for line in re.sub(r'<!--.*?-->', '', text.replace('\r\n', '\n'), flags=re.S).split('\n'):
        if not line.strip():
            flush()
        elif line.startswith('#'):
            flush()
            m = re.fullmatch(r'(##?) (\S.*)', line.rstrip())
            if not m:
                policy_stop(where, f'a heading that is not "# " or "## ": {ascii(line[:70])}')
            tag = 'h1' if m.group(1) == '#' else 'h2'
            parts.append(f'<{tag}>{policy_inline(m.group(2), where)}</{tag}>')
        elif line.startswith('- '):
            if para:
                flush()
            items.append(line[2:].strip())
        elif items and line.startswith('  '):
            items[-1] += ' ' + line.strip()       # a list item that goes on in the next line
        else:
            if items:
                flush()
            para.append(line.rstrip('\n'))
    flush()
    if sum(p.startswith('<h1>') for p in parts) != 1 or not parts[0].startswith('<h1>'):
        policy_stop(where, 'a policy starts with its title ("# "), and has one')
    return '\n'.join(parts)


def policy_secs(slug):
    """The privacy policy of an app: language -> its <section>, in the order
    of the language menu. The site's three languages must be there, and every
    language the app offers (APP_LANGS); others may be."""
    secs = {}
    for l in POLICY_LANGS:
        f = POLICIES / slug / f'privacy.{l}.md'
        if f.is_file():
            secs[l] = f'<section id="{l}" {lang_attrs(l)}>\n{policy_html(rd(f), f"{slug}/{f.name}")}\n</section>'
    other = sorted(f.name for f in (POLICIES / slug).glob('privacy.*') if f.name[8:-3] not in secs or f.suffix != '.md')
    if list(secs)[:len(LANGS)] != list(LANGS) or other:
        policy_stop(slug, f'its policy needs privacy.en.md, privacy.az.md and privacy.ru.md; found {sorted(secs)}'
                    + (f' and files the build does not know: {other}' if other else ''))
    missing = [f'privacy.{l}.md' for l in APP_LANGS.get(slug, []) if l not in secs]
    if missing:
        policy_stop(slug, f'the app offers languages that its policy does not have: {missing} is missing')
    return secs


def langnav(slug, app='petrogram', langs=tuple(DOC_LANGS)):
    def link(l):
        if L == 'en':
            return f'<a href="#{l}">'
        if l == L:
            return f'<a href="#{l}" aria-current="true">'
        if l in PRE and l != 'en':
            return f'<a href="{PRE[l]}/{app}/{slug}/">'
        return f'<a href="/{app}/{slug}/#{l}">'
    return (f'<nav class="langs" aria-label="{e("doc_langs")}">'
            + ''.join(link(l) + POLICY_LANGS[l] + '</a>' for l in langs) + '</nav>')


def doc(slug, sections, app='petrogram', name='PetroGram', label=None):
    """A long text page: all languages in English, one language elsewhere.
    app and name: the app's folder on the site and the name people see;
    label: the row of the small heading, if not the page's own (slug)."""
    shown = list(sections.values()) if L == 'en' else [sections[L]]
    sep = '\n' if slug == 'terms' else '\n\n'
    return f'''<main class="doc">
<p class="label"><span class="n">{name} /</span> {t(label or slug)}</p>
{langnav(slug, app, [l for l in POLICY_LANGS if l in sections])}
{sep.join(shown)}
</main>'''


def terms(name='PetroGram', changes=None):
    """The terms of use (language -> HTML). For another app: its name in place
    of PetroGram, then changes, a list of (old text, new text) per language."""
    secs = {}
    for l, m in json.loads(rd(T / 'terms.json')).items():
        m = {k: v.replace('PetroGram', name) for k, v in m.items()}
        if name != 'PetroGram':
            m = {k: name_grammar(v, l, name) for k, v in m.items()}
        for x, y in (changes or {}).get(l, []):
            hit = [k for k, v in m.items() if x in v]
            assert len(hit) == 1 and m[hit[0]].count(x) == 1, ('terms', name, l, x[:60])
            m[hit[0]] = m[hit[0]].replace(x, y)
        rtl = ' dir="rtl"' if l == 'ar' else ''
        hl = ' lang="zh-Hans"' if l == 'zh' else f' lang="{l}"'
        items = []
        for i in range(1, 13):
            if f'tm_{i}' not in m:
                break
            items.append(f'<h2>{i}. {html.escape(m[f"tm_{i}_t"])}</h2>\n<p>{html.escape(m[f"tm_{i}"])}</p>')
        secs[l] = f'''<section id="{l}"{hl}{rtl}>
<h1>{name} – {html.escape(m["tm_title"])}</h1>
<p>{html.escape(m["tm_intro"])}</p>
{chr(10).join(items)}
<p class="meta">{html.escape(m["tm_date"])}</p>
</section>'''
    return secs


terms_secs = terms()

# The website's own privacy notice (/privacy/, in the three languages), from
# site_privacy_texts.py: it says what the site loads and from where, so it
# changes with page() and csp() (README.md).
exec(rd(T / 'site_privacy_texts.py'))  # defines SITE_PRIVACY and its rows of TX


def site_privacy():
    """The page of the website's privacy notice in the language being built.
    Lines as in solo_texts.py ("# " heading, "## " section, "@ " date line,
    "- " list item); [text](address) is a link, an address of this site gets
    the language's prefix; {APPS} lists the apps' own privacy policies."""
    apps = [(s, 'PetroGram' if s == 'petrogram' else NAME[s]) for s in ORDER]
    lines = []
    for line in SITE_PRIVACY[L].strip().split('\n'):
        lines += [f'- [{n}](/{s}/privacy/)' for s, n in apps] if line == '{APPS}' else [line]

    def link(m):
        href = m.group(2) if m.group(2).startswith('https://') else u(m.group(2))
        return f'<a href="{href}">{m.group(1)}</a>'
    parts, items = [], []
    for line in lines:
        x = html.escape(line[2:] if line[:2] in ('# ', '@ ', '- ') else line[3:] if line.startswith('## ') else line, quote=False)
        x = re.sub(r'\[([^\]]+)\]\(([^)\s"]+)\)', link, x).replace('{MAIL}', MAILTO)
        if line.startswith('- '):
            items.append(f'<li>{x}</li>')
            continue
        if items:
            parts.append('<ul>\n' + '\n'.join(items) + '\n</ul>')
            items = []
        parts.append(f'<h1>{x}</h1>' if line.startswith('# ') else f'<h2>{x}</h2>' if line.startswith('## ')
                     else f'<p class="meta">{x}</p>' if line.startswith('@ ') else f'<p>{x}</p>')
    if items:
        parts.append('<ul>\n' + '\n'.join(items) + '\n</ul>')
    return f'''<main class="doc">
<p class="label"><span class="n" lang="en">Vatani Tech /</span> {t('sitepriv')}</p>
<section id="{L}" lang="{L}">
{chr(10).join(parts)}
</section>
</main>'''


# PetroGram's privacy policy, as its files in the repository of the policies
# say it (until 24 December 2026 it was put together here from an older page,
# lists of changes and the docs of the app's folder).
privacy_secs = policy_secs('petrogram')

exec(rd(T / 'delete_texts.py'))   # defines delete_secs(), no_account_secs() and their rows of TX

# OreGram (PAGES): its privacy policy from its own files (policy_secs()); its
# terms of use are PetroGram's with the differences listed in
# georulers_texts.py.
exec(rd(T / 'georulers_texts.py'))  # defines name_grammar(), geo_adapt(), GEO_DELETE, GEO_TERMS
NAME = {a[0]: a[1] for a in SOON}
geo_privacy_secs, geo_terms_secs = {}, {}
for _slug in PAGES:
    geo_privacy_secs[_slug] = policy_secs(_slug)
    geo_terms_secs[_slug] = terms(NAME[_slug], GEO_TERMS)


def geo_delete_secs(slug):
    # PetroGram's date (DEL_DAY in delete_texts.py) becomes the page's own (GEO_DELETE).
    return {l: geo_adapt(sec, GEO_DELETE.get(l, []), l, DEL_DAY, NAME[slug], DEL_DAY)
            for l, sec in delete_secs(slug).items()}


def notfound():
    return f'''<main class="doc" style="text-align:center;padding:160px 24px">
<p class="label">404</p>
<h1>{t('nf_h1')}</h1>
<p><a href="{u('/')}">{t('nf_go')}</a></p>
</main>'''


# Two apps left the site before they were released: Petro-Rulers, the oil and
# gas tool app (its tools became part of PetroGram's paid Pro tab), on
# 6 December 2026, and Geo-Rulers, the one for geology (no longer planned,
# owner), on 23 December 2026. Their old addresses keep working: each is a
# small page, closed to search engines, that says so and moves on by itself
# after MOVED_WAIT seconds (with a link for at once) to the page, privacy
# policy or terms of use of the app for the same field, in the same language.
# Not in the sitemap.
# old address: (new address, the app that left, the start of its rows, the row of the link)
MOVED = {
    '/petro-rulers/': ('/petrogram/', 'Petro-Rulers', 'moved', 'moved_go'),
    '/petro-rulers/privacy/': ('/petrogram/privacy/', 'Petro-Rulers', 'moved', 'moved_go_privacy'),
    '/petro-rulers/terms/': ('/petrogram/terms/', 'Petro-Rulers', 'moved', 'moved_go_terms'),
    '/geo-rulers/': ('/oregram/', 'Geo-Rulers', 'movedg', 'movedg_go'),
    '/geo-rulers/privacy/': ('/oregram/privacy/', 'Geo-Rulers', 'movedg', 'movedg_go_privacy'),
    '/geo-rulers/terms/': ('/oregram/terms/', 'Geo-Rulers', 'movedg', 'movedg_go_terms'),
    '/geo-rulers/delete-account/': ('/oregram/', 'Geo-Rulers', 'movedg', 'movedg_go'),
}
MOVED_WAIT = 5


def moved_page(target, left, k, go):
    return f'''<main class="doc" style="text-align:center;padding:160px 24px">
<p class="label" lang="en">{left}</p>
<h1>{t(k + '_h1')}</h1>
<p>{t(k + '_p')}</p>
<p><a href="{u(target)}">{t(go)}</a></p>
</main>'''


def certificate():
    """The page that shows one certificate of completion. The visitor's
    browser looks it up (assets/certificate.js) by the number in the
    address, /certificate/?id=pg-..., through PetroGram's server function
    certificateLookup (CERT_LOOKUP_ORIGIN; since December 2026).
    One block shows at a time: loading, none (no such certificate, or a
    malformed number), off (the check cannot be made now: too many lookups,
    a server or network error, or the page is inside another site's frame)
    and ok. The server's answer has no time of the last change, so the card
    has no "last updated" row since December 2026."""
    row = lambda key, cls: f'<div class="cert-row"><dt>{t(key)}</dt><dd class="{cls}"></dd></div>'
    return f'''<main class="doc cert" data-noid="{e('cert_noid')}" data-none="{e('cert_none')}" data-error="{e('cert_error')}" data-framed="{e('cert_framed')}" data-months="{e('cert_months')}" data-dateform="{e('cert_dateform')}">
<p class="label"><span class="n" lang="en">Vatani Tech /</span> {t('cert_label')}</p>
<div class="cert-state" data-state="loading">
  <p class="cert-wait">{t('cert_loading')}</p>
  <noscript><p>{t('cert_noscript')}</p></noscript>
</div>
<div class="cert-state" data-state="none" hidden>
  <h1>{t('cert_h_none')}</h1>
  <p class="cert-why"></p>
</div>
<div class="cert-state" data-state="off" hidden>
  <h1>{t('cert_h_off')}</h1>
  <p class="cert-why"></p>
</div>
<div class="cert-state" data-state="ok" hidden>
  <h1>{t('cert_h_ok')}</h1>
  <p class="cert-valid"><span aria-hidden="true">✓</span> {t('cert_valid')}</p>
  <dl class="cert-card">
    <div class="cert-row cert-who"><dt>{t('cert_awarded')}</dt><dd class="c-name"></dd></div>
    {row('cert_for', 'c-course')}
    {row('cert_result', 'c-result')}
    {row('cert_date', 'c-date')}
    {row('cert_number', 'c-id')}
    <div class="cert-row"><dt>{t('cert_issuer')}</dt><dd>Vatani Tech · <a class="c-app" href="{u('/petrogram/')}"></a></dd></div>
  </dl>
  <h2>{t('cert_about_h')}</h2>
  <ul>
    <li>{t('cert_about_1')}</li>
    <li>{t('cert_about_2')}</li>
    <li>{t('cert_about_3')}</li>
    <li>{t('cert_about_4')}</li>
  </ul>
</div>
</main>'''


# ------------------------------------------------------ a small calculator
# The hydrostatic pressure of a column of fluid (opened by the owner on
# 25 December 2026). PetroGram's page leads to it (hydro_card()).
HYDRO = '/petrogram/hydrostatic-pressure/'
HYDRO_SOURCES = {
    'iadc': ('https://iadc.org/wp-content/uploads/2025/04/WSP-FormulaSheet_FieldUnits_rev4.pdf', 'IADC WellSharp, Formula Sheet, Field Units, revision 4, 2025'),
    'slb': ('https://glossary.slb.com/terms/h/hydrostatic_pressure', 'SLB Energy Glossary, “hydrostatic pressure”'),
    'nist': ('https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8', 'NIST Special Publication 811, Appendix B.8'),
}


def hydro():
    """The page of the calculator. The sums are in assets/hydrostatic.js,
    which shows the box (without scripts the formula and the example still
    serve). The fields are plain text fields, not type="number": a browser
    set to Azerbaijani or Russian would take a comma there without a word.
    There is no <form>, so nothing can be sent."""
    def field(name, codes):
        label = t('hp_' + name)
        options = ''.join(f'<option value="{c}">{x}</option>' for c, x in zip(codes, t('hp_units_' + name)))
        return f'''  <div class="calc-field">
    <label for="hp-{name}">{label}</label>
    <div class="calc-in"><input id="hp-{name}" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" maxlength="24" aria-describedby="hp-{name}-note hp-dot">
    <select id="hp-{name}-unit" aria-label="{html.escape(t('hp_unit_of').format(label))}">{options}</select></div>
    <p class="calc-note" id="hp-{name}-note" role="status"></p>
  </div>'''
    r = lambda k, unit: f'<span><b data-r="{k}"></b> {unit}</span>'
    links = {k: f'<a href="{a}" lang="en">{name}</a>' for k, (a, name) in HYDRO_SOURCES.items()}
    mpa = 'МПа' if L == 'ru' else 'MPa'
    kpam = 'кПа/м' if L == 'ru' else 'kPa/m'
    bar = 'бар' if L == 'ru' else 'bar'
    kg, m, pa = ('кг/м³', 'м', 'Па') if L == 'ru' else ('kq/m³' if L == 'az' else 'kg/m³', 'm', 'Pa')
    return f'''<main class="doc calc-page">
<p class="label"><a class="n" lang="en" href="{u('/petrogram/')}">PetroGram</a> <span class="n">/</span> {t('hp_label')}</p>
<h1>{t('hp_h1')}</h1>
<p class="biz-lead">{t('hp_lead')}</p>
<noscript><p class="calc-check">{t('hp_noscript')}</p></noscript>
<div class="calc" role="group" aria-label="{html.escape(t('hp_label'))}" data-say="{data(t('hp_say'))}" hidden>
{field('density', ('kgm3', 'gcm3', 'ppg'))}
{field('depth', ('m', 'ft'))}
  <p class="meta" id="hp-dot">{t('hp_dot')}</p>
  <div class="calc-res" role="status">
    <p class="calc-hint">{t('hp_hint')}</p>
    <dl class="calc-out" hidden>
      <div class="calc-main"><dt>{t('hp_r_h')}</dt><dd>{r('psi', 'psi')} {r('bar', bar)} {r('mpa', mpa)}</dd></div>
      <div><dt>{t('hp_r_grad')}</dt><dd>{r('psift', 'psi/ft')} {r('kpam', kpam)}</dd></div>
      <div><dt>{t('hp_r_field')}</dt><dd>{r('field', 'psi')}</dd></div>
    </dl>
  </div>
</div>
<p class="calc-check">{t('hp_check')}</p>
<h2>{t('hp_f_h')}</h2>
<p class="calc-formula">P = ρ × g × TVD</p>
<p>{t('hp_f_p')}</p>
<p class="calc-formula">P (psi) = 0.052 × ρ (lb/gal) × TVD (ft)</p>
<p>{t('hp_f_p2')}</p>
<h2>{t('hp_u_h')}</h2>
<ul>
  <li>1 lb/gal (ppg) = 119.8264 {kg}</li>
  <li>1 ft = 0.3048 {m}</li>
  <li>1 psi = 6894.757 {pa}</li>
  <li>1 {bar} = 100000 {pa}</li>
</ul>
<h2>{t('hp_e_h')}</h2>
<p>{t('hp_e_p')}</p>
<h2>{t('hp_n_h')}</h2>
<ul>
{chr(10).join(f'  <li>{x}</li>' for x in t('hp_n'))}
</ul>
<h2>{t('hp_s_h')}</h2>
<ul>
{chr(10).join(f'  <li>{x.format(**links)}</li>' for x in t('hp_s'))}
</ul>
<p class="meta">{t('hp_own')}</p>
</main>'''


def hydro_card():
    """On PetroGram's page, under what the app does: the calculator that
    works on the website itself."""
    return (f'<div class="card glow rv biz-card"><span class="label">{t("hp_card_l")}</span>'
            f'<h3>{t("hp_card_h")}</h3><p>{t("hp_card_p")} <a href="{u(HYDRO)}">{t("hp_card_go")}</a></p></div>')


# ---------------------------------------------------------- the articles
# One question a page, answered in its first sentence, with its sources
# (owner, 25 December 2026). The texts are in article_texts.py; the app's own
# page leads to its article (article_card()).
exec(rd(T / 'article_texts.py'))   # defines ARTICLES and their rows of TX
for _app, (_path, _key, _day, _src) in ARTICLES.items():
    assert len({tuple(k for k, _ in b) for b in TX[_key + '_body']}) == 1, ('an article differs between the languages', _key)


def article(app):
    path, k, day, sources = ARTICLES[app]
    name = 'PetroGram' if app == 'petrogram' else NAME[app]
    links = {s: f'<a href="{a}" lang="en">{text}</a>' for s, (a, text) in sources.items()}
    links['calc'] = f'<a href="{u(HYDRO)}">{t("a_calc")}</a>'
    out = []
    for kind, x in t(k + '_body'):
        if kind == 'ul':
            out.append('<ul>\n' + '\n'.join(f'  <li>{i.format(**links)}</li>' for i in x) + '\n</ul>')
        else:
            out.append({'h': '<h2>{}</h2>', 'p': '<p>{}</p>', 'f': '<p class="calc-formula">{}</p>'}[kind].format(x.format(**links)))
    text = '\n'.join(out)
    assert all(a in text for a, _ in sources.values()), ('a source is not named in the article', k)
    return f'''<main class="doc calc-page">
<p class="label"><a class="n" lang="en" href="{u(f'/{app}/')}">{name}</a> <span class="n">/</span> {t('art_label')}</p>
<h1>{t(k + '_h1')}</h1>
<p class="biz-lead">{t(k + '_lead')}</p>
{text}
<p class="meta"><time datetime="{day}">{t('art_date')}</time></p>
</main>'''


def article_card(app):
    """On the app's own page, under what the app does: the question, and the
    way to its answer."""
    if app not in ARTICLES:
        return ''
    path, k, _, _ = ARTICLES[app]
    return (f'<div class="card glow rv biz-card"><span class="label">{t("art_card_l")}</span>'
            f'<h3>{t(k + "_card")}</h3><p><a href="{u(path)}">{t("art_card_go")}</a></p></div>')


# ----------------------------------------------- write every page, 3 times
# site.js comes first (the scripts run in this order), so that the page
# answers clicks before the hero's points are built.
# The list of pages for search engines, each with its other languages
# (the menu marks the page that is open among them, site_menu()).
PATHS = ['/', '/petrogram/', '/petrogram/privacy/', '/petrogram/terms/', '/petrogram/delete-account/', '/privacy/']
PATHS += list(LISTS.values())
PATHS += [f'/{s}/{x}' for s in PAGES for x in ('', 'privacy/', 'terms/', 'delete-account/')]
PATHS += [f'/{s}/{x}' for s in SOLO for x in ('', 'privacy/', 'terms/')]
PATHS += [AD_PATH]
PATHS += [HYDRO]
PATHS += [a[0] for a in ARTICLES.values()]


JS = ['/assets/site.js']
for L in LANGS:
    out = OUT / PRE[L].lstrip('/')
    wr(out / 'index.html', page('home', home(), '/', JS + ['/assets/land.js', '/assets/hero.js']))
    wr(out / 'privacy/index.html', page('sitepriv', site_privacy(), '/privacy/', JS))
    wr(out / 'policies/index.html', page('pols', app_list('privacy'), LISTS['privacy'], JS))
    wr(out / 'terms/index.html', page('trms', app_list('terms'), LISTS['terms'], JS))
    wr(out / 'petrogram/index.html', page('pg', app_page(petro), '/petrogram/', JS + ['/assets/hero.js']))
    wr(out / 'petrogram/terms/index.html', page('terms', doc('terms', terms_secs), '/petrogram/terms/', JS))
    wr(out / 'petrogram/privacy/index.html', page('privacy', doc('privacy', privacy_secs), '/petrogram/privacy/', JS))
    wr(out / 'petrogram/delete-account/index.html',
       page('delete', doc('delete-account', delete_secs()), '/petrogram/delete-account/', JS))
    # OreGram: its page, and its privacy policy, delete page and terms of use.
    for slug in PAGES:
        name = NAME[slug]
        wr(out / slug / 'index.html', page('gr', app_page(geo, slug), f'/{slug}/', JS + ['/assets/land.js', '/assets/hero.js'], name=name, app=slug))
        wr(out / slug / 'privacy/index.html',
           page('privacy', doc('privacy', geo_privacy_secs[slug], slug, name), f'/{slug}/privacy/', JS, name=name, app=slug))
        wr(out / slug / 'delete-account/index.html',
           page('delete', doc('delete-account', geo_delete_secs(slug), slug, name), f'/{slug}/delete-account/', JS, name=name, app=slug))
        wr(out / slug / 'terms/index.html',
           page('terms', doc('terms', geo_terms_secs[slug], slug, name), f'/{slug}/terms/', JS, name=name, app=slug))
    # Agah, Azphalt, MarineGram and Quran Guardians: each one's page, privacy
    # policy and terms of use.
    for slug in SOLO:
        wr(out / slug / 'privacy/index.html', page('privacy', solo_doc(slug, 'privacy'), f'/{slug}/privacy/', JS, name=NAME[slug], app=slug))
        wr(out / slug / 'terms/index.html', page('terms', solo_doc(slug, 'terms'), f'/{slug}/terms/', JS, name=NAME[slug], app=slug))
        wr(out / slug / 'index.html',
           page(SOON_BY[slug][2], app_page(solo, slug), f'/{slug}/', JS + (['/assets/land.js'] if 'globe' in SOLO[slug][1] else []) + ['/assets/hero.js'], app=slug))
    # MarineGram's page for businesses (advertise()).
    wr(out / AD_PATH.strip('/') / 'index.html', page('ad', advertise(), AD_PATH, JS, app='marinegram'))
    # The calculator (hydro()).
    wr(out / HYDRO.strip('/') / 'index.html', page('hp', hydro(), HYDRO, JS + ['/assets/hydrostatic.js']))
    # The articles (article()).
    for _app, (_path, _key, _, _) in ARTICLES.items():
        wr(out / _path.strip('/') / 'index.html', page(_key, article(_app), _path, JS, app=None if _app == 'petrogram' else _app))
    # The old addresses of the apps that left (MOVED).
    for old_path, (target, left, k, go) in MOVED.items():
        wr(out / old_path.strip('/') / 'index.html', page(k, moved_page(target, left, k, go), old_path, JS, moved=target))
    wr(out / '404.html', page('nf', notfound(), '/404.html', JS, found=False))
    # A certificate shows a person's name: search engines stay out, and the
    # page is not in the sitemap.
    wr(out / 'certificate/index.html',
       page('cert', certificate(), '/certificate/', JS + ['/assets/certificate.js'])
       .replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1))

# When each page of the sitemap last changed (<lastmod>, 6 December 2026).
# LASTMOD keeps, for every address, a fingerprint of what a reader of the
# page sees (content_of()) and the day it last changed. A build that finds
# another fingerprint gives that page today's date; a page as before keeps
# its day, so building again changes nothing. Changes a reader does not see
# (the <head>: the policy, og: tags, structured data; or the fingerprint of
# a new site.css) do not count. The first days came from the git history
# (the last commit that changed what a reader sees). Never edit it by hand.
LASTMOD = T / 'lastmod.json'


def content_of(text):
    """What a reader of a built page sees: its title, its description and its
    <body>, without the fingerprints of the site's own files ("?v=1a2b3c4d",
    own()). Its SHA-1."""
    title = re.search(r'<title>(.*?)</title>', text, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', text)
    body = text[text.find('<body'):]
    # The menu is on every page and is not what a page says: a new line in it
    # does not make a policy "changed today".
    body = re.sub(r'\s*<nav class="menu-box".*?</nav><!-- menu -->', '', body, flags=re.S)
    seen = '\n'.join([title.group(1) if title else '', desc.group(1) if desc else '',
                      re.sub(r'\?v=[0-9a-f]{8}', '', body)])
    return hashlib.sha1(seen.encode('utf-8')).hexdigest()


def last_changed():
    """{address: day} for every page of the sitemap, and LASTMOD brought up to date."""
    import datetime
    today = datetime.date.today().isoformat()
    try:
        known = json.loads(rd(LASTMOD))
    except (OSError, ValueError):
        known = {}   # no file or a damaged one: every page counts as changed today
    days, keep = {}, {}
    for p in PATHS:
        for l in LANGS:
            addr = PRE[l] + p
            seen = content_of(rd(OUT / addr.strip('/') / 'index.html'))
            old = known.get(addr)
            ok = isinstance(old, list) and len(old) == 2 and old[0] == seen and re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(old[1]))
            # a day after today (the computer's clock was ahead) never stays
            keep[addr] = [seen, min(old[1], today) if ok else today]
            days[addr] = keep[addr][1]
    text = json.dumps(keep, indent=1, sort_keys=True) + '\n'
    if not LASTMOD.exists() or rd(LASTMOD) != text:
        wr(LASTMOD, text)
    return days


DAYS = last_changed()
rows = ''.join(
    f'  <url><loc>{SITE}{PRE[l]}{p}</loc><lastmod>{DAYS[PRE[l] + p]}</lastmod>'
    + ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{PRE[x]}{p}"/>' for x in LANGS)
    + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{p}"/>'
    + '</url>\n' for p in PATHS for l in LANGS)
wr(OUT / 'sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
   '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
   + rows + '</urlset>\n')
print('built', ', '.join(LANGS))
if not bank_details():
    print(f'note: {AD_PATH} still shows the placeholder for the bank details (fill in _tools/bank_details.txt)')
