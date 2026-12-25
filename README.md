# vatanitech.com

The Vatani Tech website. Plain HTML, CSS and a little JavaScript: no
framework, nothing to install.

The site is in three languages. English is the top of the site, Azerbaijani
is the same pages under `/az/` and Russian under `/ru/`. The language menu
in the header (and the links in the footer) lead to the same page in the
other languages. Beside those footer links, every page says "Proudly made
in Azerbaijan" (row `foot_made` in `_tools/site_texts.py`; owner,
6 December 2026). In the header of every page, the "Advertise" button
(owner, 23 December 2026) leads to `marinegram/advertise/` in the same
language. Where there is room for one button only (up to 820px wide),
Contact makes way for it: Contact is also the hero's second button and in
the footer (`.nav-contact` in `assets/site.css`; checked by
`_tools/test/test_advertise_button.py`). The button's and the cards' class
names start with `biz-`, never with `ad-`: until 24 December 2026 they were
`ad-btn` and `ad-card`, two names that the ad blockers' lists hide
(EasyList, AdGuard), so on a computer with an ad blocker the button was not
there at all, while phones showed it. The same test now refuses any class
name of that kind (`ad-...`, `ads`, `banner`, `sponsor...`, `promo...`).
Every page starts with a link that skips to its content (row `skip`; it
shows only with the keyboard's focus on it). The footer of every page has an
"Advertise" link too, and the home page three more buttons (owner,
23 December 2026: in several places): on a wide card under the list of apps
(`ad_home()` in `_tools/build.py`), in MarineGram's panel (`ad_hero()`) and
under the email address in Contact.

- `index.html`: home. The hero is a cloud of light points that forms the
  logo, a turning Earth (real coastlines from PetroGram's own map), an
  oil drop and then a shape for each of the other apps, in the app's own
  colour (since 28 November 2026): crystals (OreGram), a line of falling
  dominoes (Domino Freedom), an anchor (MarineGram) and a shield with a crescent
  and a star, as on its icon (Quran Guardians, since 29 November 2026;
  before, the arch and book of its first logo); since 23 December 2026 also
  an open book under a cross (Bible Guardians), one under a six-pointed star
  (Torah Guardians), two sabres crossed on a shield (Oghuz Legends) and the
  Flame Towers of Baku with a road (Azphalt); since 24 December 2026 an eye
  round a bright pupil, as on its icon (Agah). Domino Global's ring of
  dominoes round the world left with the app on 24 December 2026.
  The list, with the captions, is `HERO` in `_tools/build.py`; the shapes
  are in `assets/hero.js` (the ring of dominoes and
  the two books are drawn a little smaller there, `SIZE`, so that they stay on
  the screen). Each picture takes 5 seconds in all, its forming included
  (`HERO_EACH`, the page's `data-each`; owner, 29 November 2026): 2.6
  seconds to form (`MORPH` in `assets/hero.js`), then 2.4 seconds still. The
  app pages with two pictures keep each picture's own time (`hold` in
  `assets/hero.js`). In a caption the app's name keeps its English spelling in
  every language (Azerbaijani capitals would write "DOMİNO").
  Under the hero, a band of four numbers about all the apps together
  (`STATS` in `_tools/build.py`, since 28 November 2026): the apps, the
  languages across them (25 since 24 December 2026, with OreGram's Korean and
  Traditional Chinese; 23 from 23 December, with four new apps and
  MarineGram's twelve languages; 17 from 8 December 2026, when PetroGram went
  to sixteen languages; 14 from 7 December, when it went from seven to
  thirteen; 11 before), the glossary terms (2,247: PetroGram 517
  since 6 December 2026, OreGram 600, MarineGram 1,130) and the platforms
  (3: Android, iPhone and, for Azphalt, Windows, since 23 December 2026;
  2 before; until 29 November 2026 this was OreGram's map
  points, changed by the owner for a fact true of all the apps).
  The number of apps follows `ORDER` by itself, and so does the number of
  languages since 8 December 2026: every app's languages are listed in
  `APP_LANGS` in `_tools/build.py` (as each app's own code lists them), and
  the band counts each language once. PetroGram's own are `PG_LANGS`, the site's one list of
  them (code, chip, the word "knowledge", and a name row `lname_<code>` in
  `_tools/site_texts.py`): its languages tile, on the home page and on its
  page, is made from it. The glossary terms were counted twice in the apps'
  own repositories on 28 November 2026 (PetroGram's again on 6 December
  2026): change them when the apps change.
  `_tools/test/test_petrogram_languages.py` reads PetroGram's languages
  from the app itself (`languageMenuOrder` in its `lib/strings.dart`) and
  fails when the site no longer matches: when the app gets a language, add
  it to `PG_LANGS` with its name row, and change the number word in
  `pg_lang_h`, `pg_desc` and `pg_lead` and in the test's `NUMBER_WORDS`.
  The same test checks the other apps' lists against each app folder that
  is on the computer. The Russian labels have three forms, as for
  1, 3 and 5 (`язык|языка|языков` in `_tools/site_texts.py`); `plural()`
  picks one by the last digits (21 язык, 23 языка, but 11 to 14 языков).
  Then the app showcase, principles, contact.
  The showcase lists every app, in the app's own colour (since
  28 November 2026). From 1100px wide it is a column on the left with each
  app's number, icon and name, which stays in view beside the app's panel
  when the window is tall enough for the whole column. Narrower, it is a
  grid of the apps' icons and names above the panel (one app to a row
  under 320px). It never scrolls sideways (the row of tabs it replaced
  did, and hid some apps). Picking an app brings its panel up to just under
  the header when the panel's top is above the screen or less than 160px of
  it would show (on a phone the panel is under the grid); the arrow keys,
  Home and End move through the list. Without scripts, or if `site.js`
  fails to load, every panel is shown, one under the other in the list's
  order, and the list and the pager (which would do nothing) are not. A
  slow connection never shows them all: the closed panels stay hidden
  until every script has had its turn (the page's first script, in
  `page()` of `_tools/build.py`). The list has one tab per app
  (`ORDER` in `_tools/build.py`), in the order of the alphabet since
  24 December 2026 (before: the order the owner chose on 26 November 2026,
  later apps at the end). The apps, as they came: PetroGram, OreGram,
  Domino Freedom, MarineGram, Quran Guardians (first called
  Hafiz, renamed on 28 November 2026; its folder `/quran-guardians/` and key
  `quran-guardians` since the same day, its text rows `hz_...` keep the old
  name), and since 23 December 2026 (owner) Bible Guardians (rows
  `bb_...`), Torah Guardians (`tg_...`), Oghuz Legends (`og_...`) and
  Azphalt (`ap_...`), and since 24 December 2026 (owner) Agah (`ag_...`), an
  offline assistant for Windows that answers from the user's own PDF manuals
  (facts from its repository's README, version 0.2.4: never say how often it
  is right, its tests were not checked by an engineer). Domino Global left
  the site on 24 December 2026 (owner: there is only Domino Freedom).
  Azphalt and Agah have a page of their own (`azphalt/`, `agah/`: `solo()`,
  since 24 December 2026) and, since the same day (owner), a privacy policy
  and terms of use each (the terms in `_tools/solo_texts_pc.py`, the policy
  in the repository of the policies, see "The apps' privacy policies" below;
  both written from what each program's code does: read the notes at the top
  of that file, and change the texts and the date when a program changes
  what it stores or sends. Agah goes online
  for one thing, the download of a language model on the user's click;
  Azphalt for nothing, and its policy says what the game's own "Privacy
  policy" page says). The terms of use of Bible Guardians, Domino Freedom,
  Oghuz Legends and Torah Guardians are in `_tools/solo_texts_four.py`
  (owner, 24 December 2026): the notes at its top name the fact in each
  app's repository that every text rests on, and what must be rewritten
  before something is sold, switched on or reviewed. A new app needs its
  terms there and its policy in the other repository, or the build stops.
  Since 24 December 2026
  (owner) every app's panel ends with the same two buttons: "Discover", which
  opens the app's own page, and "Technical support", an email to support
  with the app's name in its subject (`support()`; MarineGram's panel has
  Advertise as a third). So Bible Guardians, Domino Freedom, Oghuz Legends
  and Torah Guardians got a page that day too (`solo()`, the tiles of their
  panels), and the build stops for an app with no page.
  The apps stand in the order of the alphabet since the same day (owner):
  Agah is App 01 and PetroGram App 08; a new app goes to its place by name,
  and the build stops if `ORDER` is not sorted. Azphalt's page
  shows four pictures taken in the game (`SHOTS`; `assets/img/azphalt-*.webp`,
  1280 x 720, from the game repository's `Saved/Photos` and `Saved/After`)
  and names the owners of its map data under them (row `ap_credits`). Its
  numbers (82,000 km of road, 2 million buildings, 109 towns: row `ap_p1`)
  are those of the game repository's `Docs/Country.md` on 24 December 2026.
  Their facts come from the apps' own repositories on 22 December 2026:
  change them when the apps change. The first
  tab (Agah's, since the alphabetical order) is open at the start; an app's number ("App 02") is its
  place in that list. Two measuring apps left the site before they were
  released: Petro-Rulers on 6 December 2026 (its tools became part of
  PetroGram's paid Pro tab) and Geo-Rulers on 23 December 2026 (owner: no
  longer planned); their old addresses lead on (`petro-rulers/` and
  `geo-rulers/` below). Azphalt is a game for Windows (`RUNS_ON` in
  `_tools/build.py` puts that on its panel); its map data must stay named
  there (row `ap_p1`: OpenStreetMap and Microsoft). Torah Guardians' panel
  shows Psalm 119:105 letter for letter as in the app (`TG_VERSE`: never
  change it) with the source and licence of the Hebrew text under it; never
  write that the app has the whole Talmud in English. Its text also says,
  as the app's terms do, that nearly all of the English Talmud is an AI
  translation not yet reviewed by scholars (`tg_p1`, owner, 25 December
  2026): it stays until that is no longer so. Every tab shows moving tiles in the app's own
  colour, like PetroGram's (`panel_tiles` in `_tools/build.py`; the
  colours are `ACCENT`, each app's examples are `VSET`, shared with the
  app's page). The two domino games have their own drawings: a chain of
  dominoes being laid and four players taking turns. Domino Freedom's
  texts say that games with friends online are on the way: the app has
  them, hidden, with no server yet (28 November 2026), and its table tile
  says "Players" (`cap_players`), not "Together", for the same reason.
  Change `df_lead`, `df_p2` and that caption in `_tools/site_texts.py` and
  `_tools/build.py` when they are switched on.
  The apps still being made are the `SOON` list in `_tools/build.py`.
  Icons and logo come from the PetroGram repository's `branding/` folder
  (PetroGram's icon since 26 November 2026: a hexagon with an oil drop and
  a gas flame); the OreGram icon (`assets/img/oregram-icon.png`, 256 × 256) from the
  OreGram repository's `branding/apps/oregram/icon-1024.png`; the
  MarineGram icon (`assets/img/marinegram-icon.png`, 256 × 256) from
  `branding/icon.png` of its repository; the Quran Guardians icon
  (`assets/img/quran-guardians-icon.png`, 256 × 256) from
  `branding/quran_guardians_icon.png` of the quran-guardians repository
  (made again on 29 November 2026 from its icon with the crescent and the
  star; the site still had the one before, with the word حافظ). When an
  app's icon changes, make its 256 × 256 copy here again. The pages link
  every icon with a fingerprint (`app_icon()` in `_tools/build.py`), so a
  new one shows at once. (`assets/img/petro-rulers-icon.png` and
  `geo-rulers-icon.png` are no longer shown since 6 and 23 December 2026;
  they stay, so that no file is deleted.) The icons of 23 December 2026:
  Bible Guardians from `docs/store/icon/app-store-1024.png` of its
  repository, Torah Guardians from `docs/brand/icon/store_1024.png`, Oghuz
  Legends from `game/Assets/Game/App/Icon/app-icon.png`. Azphalt's is
  the owner's picture of 23 December 2026 (its see-through corners filled,
  as the site rounds every icon itself).
- `certificate/`: the page that shows one certificate of completion (28
  November 2026). The PetroGram app links to it as
  `/certificate/?id=pg-...` (two letters, a dash and 20 small hex
  characters; also from a person's LinkedIn profile).
  `assets/certificate.js` looks that one certificate up in the visitor's
  browser through PetroGram's own server (since December 2026; prepared
  on the branch `certificate-lookup`, published when PetroGram's server
  functions are live): `GET https://europe-west1-petrogram-9bc6a.cloudfunctions.net/certificateLookup?id=<number>`,
  a Firebase Cloud Function of project `petrogram-9bc6a` (its code is
  `functions/` in the PetroGram repository). Only a number of the form
  `pg-` and 20 small hex characters is ever sent; the request carries no
  cookies. The function answers 200 with the public fields only (`app`,
  `cert`, `name`, `percent` and `issued`, an ISO date), 404 for no such
  certificate, 400 for a malformed number and 429 when one IP address
  asks too often (it counts lookups per address, kept only as a hash).
  Before, the page read the record straight from the app's database (the
  Firestore REST API); that stopped because App Check, which PetroGram's
  database will require, blocks browsers. The page shows the name,
  result, date and number. Since PetroGram's security release the
  certificate exam is taken online in the app and marked by PetroGram's
  server (not on the phone), and the server issues the number and its
  date; the page says so and that it shows what the server holds for that
  number (rows `cert_valid` and `cert_about_1`, December 2026; until
  then they said the holder put the record online and Vatani Tech did not
  check the result, and before 29 November 2026 "in our records"). The
  function's answer has no time of the last change, so the card has no
  "Last updated" row since December 2026 (rows `cert_updated` and
  `cert_closed` went with the database read). Dates are the UTC
  day, followed by "(UTC)", the same for every visitor, written with the
  page's own month names (`cert_months`, `cert_dateform`: Chrome has none
  for Azerbaijani). Besides the card, the page has three states: "No
  certificate found" (answer 404 or 400, a broken number, or an answer
  without those fields or of another app); "The check is not available"
  with "try again" (`cert_error`) after 429, any other answer, an answer
  that is not JSON or a network error, and, with its own text, inside
  another site's frame (then nothing is looked up); and, without
  JavaScript, a line that says the page needs it. The language links keep
  the number (and nothing else of the address). The function gives one
  certificate by its number and never a list. The page is closed to
  search engines and is not in the sitemap. A new app with certificates
  gets a row in `APPS` at the top of that script (with its own `lookup`
  address, and that origin in `connect-src`). Never move this page:
  its address is built into the app and saved on LinkedIn profiles.
  Checks: `node --test _tools/test/certificate_page.test.mjs` (the script)
  and `_tools/test/test_certificate_page_markup.py` (the built page; it
  builds the site in a temporary copy).
- `policies/`, `terms/` (and the same under `/az/` and `/ru/`): the lists
  of every app's privacy policy and terms of use (`app_list()`, `LISTS` in
  `_tools/build.py`; 24 December 2026). The footer of every page that is not
  an app's (home, website privacy, certificate, "not found", the old
  addresses) leads to them; an app's pages lead to that app's own.
  Checked by
  `_tools/test/test_policy_and_terms_lists.py`.
- `petrogram/`: the PetroGram page, its privacy policy (the app's 16
  languages on one page) and terms of use (7 languages on one page; the app
  links to these).
- `geo-rulers/`, `geo-rulers/privacy/`, `geo-rulers/terms/`,
  `geo-rulers/delete-account/` (and the same under `/az/` and `/ru/`):
  Geo-Rulers' old addresses, since 23 December 2026 small pages like
  Petro-Rulers' (below) that lead to OreGram's (rows `movedg_...`).
  `geo-rulers/data/prices.json` stays where it is (below).
- OreGram's page is built like PetroGram's (since
  27 November 2026): a hero of light points (`data-shapes` in `geo()`:
  crystals and the Earth) and a grid of living tiles, PetroGram's with
  mining examples (rows `gr_...`; the table `V` in `_tools/build.py` swaps
  the texts). The slogans "Ore what?", "Mine your business." and "Dig it."
  are English on the English page and rhyming translations on the others.
  Since 24 December 2026 the page shows five screens of the app
  (`assets/img/ore-*.webp`, 540 x 960, from the app repository's
  `store/screenshots`; make them again when the app's look changes) and
  says sixteen languages, as the app's menu offers since that day (`ORE_CODES`
  in `_tools/build.py`; rows `lang_h`, `lang_p`, `gr_lead`, `gr_desc`,
  `gr_page_lead`; `_tools/test/test_petrogram_languages.py` compares the
  list with the app).
  Each app's pages wear its own accent colour instead of the
  studio's teal: `ACCENT` in `_tools/build.py` sets `--acc` and `--acc2`
  on the page, and `assets/site.css` takes every accent from those two.
- `marinegram/`, `quran-guardians/`: one page each (27 November
  2026), built by `solo()` in `_tools/build.py` from the `SOLO` list: hero
  (shapes `anchor`, `shield` in `assets/hero.js`), band, living
  tiles and the "coming soon" box, in the app's accent colour. Each has its
  own privacy policy and terms of use (`/<app>/privacy/`, `/<app>/terms/`),
  written for that app in the site's three languages: the terms in
  `_tools/solo_texts.py`, the policy in the repository of the policies (see
  "The apps' privacy policies" below). Read the notes at the top of
  `_tools/solo_texts.py`: the policy of Quran Guardians follows the app's own privacy
  texts; since 28 November 2026 it also covers location, microphone and gifts. They have no account, so no page for deleting one. When an app
  changes what it stores or sends, change its policy there (text and date),
  and its terms here if they say it too.
  `_tools/solo_texts.py` and `_tools/solo_texts_more.py` still hold
  the policies and terms of Petro-Rulers and Geo-Rulers in seven languages,
  no longer published. The other apps' other languages are not written yet. MarineGram's page gives the app's own numbers as of 22 December 2026
  (1,130 terms, 36 ship types, 53 technical topics, a 3D model of every ship type, twelve languages, and the career tools): change them when the app changes. Quran Guardians' page shows the first
  verse of the Quran exactly as in the Tanzil text the app uses (`BASMALA`
  in `_tools/build.py`: never change it) with a link to tanzil.net.
- `marinegram/advertise/` (and the same under `/az/` and `/ru/`, in the
  sitemap): "Advertise on MarineGram", the page for businesses (owner,
  21 December 2026), built by `advertise()` in `_tools/build.py` from the
  rows `ad_...` of `_tools/site_texts.py`. Linked from MarineGram's page
  three times: a big button in the hero, beside "Keep me posted"
  (`ad_hero()`, so that a company sees it at once; owner, 21 December
  2026), a wide card under the three cards
  at the end (`ad_card()`), and "Advertise" in the footer, as on every
  page (`page()`); the home page's buttons are named at the top of this file. Who it is for, the price
  ($30 for a job post, shown 30 days from the day it is approved or the app
  is public, whichever is later; returned if the post is not shown: a launch
  price), the notice that the app is not released yet (row `ad_soon`: take
  it away, with the last sentence of `ad_desc`, on the day MarineGram is in
  the stores), the checks (company email domain, recruitment licence on the
  official list, a call back on the company's own number, paid by the
  company), the rules (seafarers never pay, MLC 2006 Regulation 1.4;
  "Never pay for a job" and Report on every post; no CVs collected), the
  partners not taken, the four steps and payment. Payment is bank transfer
  only for now: no card button and no payment code until a card provider
  account is opened in Vatani Tech's name. The bank details are the row
  in `_tools/bank_details.txt` (one line per value, "Label: value"; the
  owner fills it in from the bank's PDF): while it is empty, the page shows
  the placeholder of row `ad_bank`, and the build prints a note. A line
  with an unknown label stops the build. Everything in that file is
  public (the site and this public repository). Do not add legal claims beyond
  these texts.
- `petro-rulers/`, `petro-rulers/privacy/`, `petro-rulers/terms/` (and
  the same under `/az/` and `/ru/`): Petro-Rulers' old addresses (since
  6 December 2026; it had a page, policy and terms from 27 November). The
  app was never released and its tools are now in PetroGram's paid Pro
  tab, so each is a small page, closed to search engines and not in the
  sitemap, that says so in its language and moves on by itself after 5
  seconds (`MOVED_WAIT`), with a link for at once, to PetroGram's page,
  privacy policy or terms of use in the same language (`MOVED` and
  `moved_page()` in `_tools/build.py`, rows `moved_...` in
  `_tools/site_texts.py`). Checked by
  `_tools/test/test_petro_rulers_left_the_site.py`, with the home page
  without either app.
- `oregram/`: four pages for OreGram (26 November 2026): the app's page,
  privacy policy, terms of use and page for deleting an account, with its
  own name, icon (ore on gold) and colour (gold, `#B8860B`). The build makes
  them with `geo()` and the `PAGES` list in `_tools/build.py`: its terms
  and delete page are PetroGram's with the differences in
  `_tools/georulers_texts.py`; its privacy policy is a text of its own in
  the repository of the policies.
- `az/`, `ru/`: the same pages in Azerbaijani and Russian. Their privacy,
  terms and delete pages show that one language and link to the others
  (Arabic, Spanish, French and Chinese: their part of the English page).
- `assets/`: `site.css` (all styles), `site.js` (the list of apps, scroll
  effects and the small animated feature tiles), `hero.js`, `land.js`
  (globe points), images, and the fonts (`fonts.css` and `fonts/`, see
  "Fonts" below). Shared by all three languages. The pages link
  the style sheet and the scripts with a short fingerprint of what is in
  them (`site.css?v=1a2b3c4d`, `own()` in `_tools/build.py`), so that a
  browser never puts a new page together with an old copy it kept:
  rebuild after changing one of them.
  `assets/img/email-logo.png` (440 × 128, white background, made from
  `branding/vatani-tech/vatani-tech-logo.png` of the PetroGram repository)
  is the logo in the Gmail signature (28 November 2026): sent emails load
  it from this address, so never move or rename it.
- `_tools/`: the scripts that write the pages. Not published (GitHub Pages
  skips folders that start with "_").
  - `python3 -I _tools/build.py` rebuilds every page in every language, and
    `sitemap.xml`. Never edit the built pages by hand.
  - `_tools/site_texts.py`: every text of the site, one row per text:
    English, Azerbaijani, Russian. To change or add a text, edit it there
    and rebuild. The build stops if a language is missing.
  - `_tools/georulers_texts.py`: what the delete page and terms of use of
    OreGram say differently from PetroGram's (name, date, what the app is
    about), in seven languages (since 24 December 2026 also no crash reports or
    statistics on the delete page; since 25 December 2026 also the scoreboard
    names, which people type in OreGram and which the app gives in PetroGram). Everything else in those two pages is
    PetroGram's text, so a change to PetroGram's terms or delete page
    reaches OreGram too; the build stops if a text to be replaced is no
    longer found. Its terms must say what the app's own terms say
    (`lib/strings_services.dart` and `lib/zh/zh_services.dart` in the
    OreGram repository): change them together. (Until 24 December 2026
    OreGram's privacy policy was made the same way; it is now its own text,
    see "The apps' privacy policies" below.)
  - `python3 -I _tools/make_land.py` rebuilds the globe and map dots.
  - Search engines (6 December 2026, so that Google knows "Vatani Tech" as
    a name instead of changing it to "Watani Tech"): the home page of each
    language carries schema.org JSON-LD for the studio (Organization) and the
    site (WebSite), `brand_data()` in `_tools/build.py` (the logo is
    `assets/img/icon-512.png`; the studio's own profiles go in
    `ORG_SAME_AS`, the founder's in `FOUNDER_SAME_AS`); every page names the
    site in `og:site_name`; the home page's heading ends with the name
    "Vatani Tech".
  - Each app's page (25 December 2026) has a title and a description that
    say what the app is and for whom (rows `<key>_title` and `<key>_desc`;
    a title at most 65 characters, a description at most 170) and carries
    JSON-LD of its own (`app_data()`): MobileApplication, SoftwareApplication
    (Agah) or VideoGame, "In development", with no rating, price or download
    link, because none exists yet. Google shows its special result for apps
    only with a price and a rating, so its test calls these pages valid but
    not eligible: that is right until the release.
  - English names inside Azerbaijani capitals: the style sheet writes some
    small texts in capital letters, and in Azerbaijani the capital of "i" is
    "İ". `en_names()` marks our names, Android, iPhone and Windows as
    English there; a new name goes into `EN_NAMES`.
  - `sitemap.xml` gives every address a `<lastmod>`: the day what a reader
    sees on the page (title, description, body) last changed. The build
    keeps a fingerprint and day per address in `_tools/lastmod.json`
    (commit it with the pages; never edit it by hand). A change only to the
    `<head>` or to `site.css` does not move the day.
- `CNAME`: the custom domain for GitHub Pages. **Never delete or change
  `CNAME`, switch Pages off, or delete, rename or make private this
  repository while the domain's DNS records still point at GitHub:
  change or remove the DNS records first.**
- `marinegram/offers.json` (https://vatanitech.com/marinegram/offers.json):
  the list of offers (job posts and partners) that the MarineGram app
  downloads in Jobs → Offers, at most every 6 hours (21 December 2026).
  Written by hand, not by the build (which never touches it). With no
  offers it is exactly
  `{"app":"MarineGram","kind":"offers","v":1,"offers":[]}`.
  One offer looks like this:
  `{"id":"acme-2026-12","type":"job","title":"Chief Officer, bulk carrier","company":"Acme Crewing","text":"…","url":"https://acme.example/jobs","email":"jobs＠acme.example","licence":"DMW-123","from":"2026-12-21","until":"2027-01-19"}`
  (`＠` stands for `@` here). Rules the app enforces:
  - `id`: lowercase letters, digits and dashes, at most 40;
  - `type`: `job`, `partner`, `training` or `port`;
  - `title` at most 120 characters, `company` 80, `text` 1000, `licence` 60;
  - `url` must be https; an offer needs a `url` or an `email`;
  - dates are YYYY-MM-DD; a job runs at most 31 days from `from` to `until`;
  - at most 200 offers, and the file at most 512 KB.
  An offer with any bad field is skipped; a file with a wrong `app`,
  `kind` or `v` is ignored entirely (phones keep their last list). Add an
  offer only once its company has passed the checks of
  `/marinegram/advertise/`. MarineGram's privacy policy describes this
  download (`marinegram/privacy.*.md` in the repository of the policies):
  change both if the app's use of the
  file changes.
- `geo-rulers/data/prices.json` and `oregram/data/prices.json`: the
  monthly metal and mineral prices that the Geo-Rulers and OreGram apps
  read (World Bank "Pink Sheet" data, CC BY 4.0, adapted; monthly
  averages, not live prices). The two files are always the same. **A robot
  rewrites them once a month**: the GitHub Actions workflow
  `.github/workflows/geo-rulers-prices.yml` runs on the 6th and the 16th,
  downloads the current World Bank file, runs
  `_tools/geo-rulers/build_prices.py`, checks the result once more,
  copies it to `oregram/data/prices.json` and commits both files if they
  changed. Nobody has to do anything. Because the robot commits to `main`,
  **always `git pull` before changing the site**. To run it by hand: on
  GitHub, Actions → "Geo-Rulers monthly prices" → Run workflow. If a run
  fails, GitHub sends an email and the old file stays (see "When the price
  robot fails" below). The master copy of the script is this one,
  `_tools/geo-rulers/build_prices.py` (with its tests,
  `test_build_prices.py`); the OreGram repository keeps an identical copy
  in `tool/prices/` (only the app's name differs in three lines): change
  it here, then copy it there. (Geo-Rulers no longer has `tool/prices/`.)
  Never edit `prices.json` by hand, and do not move it: each app has its
  address built in.

### The apps' privacy policies

Every app's privacy policy is written in one place (owner, 24 December
2026): the repository `privacy-policies` (github.com/vatanifardin,
private), one file for each app and language, `<app>/privacy.<language>.md`
(`petrogram/privacy.en.md`, `agah/privacy.ru.md` ...). The build reads those
files and writes the pages `/<app>/privacy/` from them (`policy_secs()` in
`_tools/build.py`); this repository holds no sentence of a policy. So:

- To change a policy, change its file there (the text, and its date), run
  the build here, look at the page, and commit and push both repositories.
  Until the build has run and this repository is pushed, the website still
  shows the old text.
- The folder must be on the computer and up to date (`git pull`), in
  `~/Developer/privacy-policies`, `~/Projects/privacy-policies` or
  `~/privacy-policies`. To read another folder for one run, name it in
  `POLICIES_REPO`: `POLICIES_REPO=/path/to/privacy-policies python3 -I
  _tools/build.py`. Without the folder the build stops and writes nothing.
- A file is plain text with a little Markdown: `# ` the title, `## ` a
  heading, `- ` a list item, `*a line in stars*` the small grey lines under
  the title, `**strong**`, `[text](https://...)`, `<name@host>`; an empty
  line ends a paragraph. Everything else is shown as it is written, so
  nothing in a file can become markup, and the build stops at a heading or a
  link it does not know. The README of that repository says the same.
- A policy is on the site in every language its app offers (owner,
  25 December 2026: "whatever language is used, the privacy policy should be
  there"), and in the site's three (English, Azerbaijani, Russian) in any
  case: 83 files. More languages than the app has are fine; fewer stop the
  build, which compares the files with `APP_LANGS`. So when an app gets a
  language, its policy gets it too. The names and the order of the menu are
  `POLICY_LANGS` in `_tools/build.py`; the languages written from right to
  left are `RTL_LANGS`. The English page shows every language, one after the
  other, each with its own address (`/petrogram/privacy/#tr`); `/az/` and
  `/ru/` show their own and link to the others. Terms of use and the pages
  for deleting an account are in fewer languages (seven for PetroGram and
  OreGram, three for the others).
- All ten apps' policies are on the site (owner, 24 December 2026). Those of
  Bible Guardians, Domino Freedom, Oghuz Legends and Torah Guardians were
  drafts until that day; the README of that repository lists what is still
  to settle for each before its app is released.
- Terms of use and the pages for deleting an account are still written
  here (`_tools/terms.json`, `_tools/solo_texts.py`,
  `_tools/solo_texts_pc.py`, `_tools/solo_texts_four.py`,
  `_tools/delete_texts.py`,
  `_tools/georulers_texts.py`), and so is the website's own notice
  (`_tools/site_privacy_texts.py`).
- Until 24 December 2026 the build put PetroGram's policy together from an
  older page, lists of changes and the docs of the app's folder
  (`docs/ACCOUNT_SETUP.md` part 3, `docs/PRIVACY_ADDITIONS.md`), and made
  OreGram's from PetroGram's. Those files are gone from `_tools/`, and the
  build no longer reads the app folders. PetroGram's docs still keep a copy
  of sections 6b to 6j: when the policy changes, make them say the same
  (`_tools/test/test_policies_come_from_the_repository.py` tells when they
  differ). OreGram's policy no longer follows PetroGram's by itself: when
  both apps change the same thing, change both policies.

The PC has no
Python of its own; the one inside the Android SDK works:
`%LOCALAPPDATA%\Android\Sdk\ndk\<version>\toolchains\llvm\prebuilt\windows-x86_64\python3\python.exe -I _tools\build.py`.
`python3 -I _tools/test/test_app_policies.py` builds the site in a
temporary copy and checks what the apps' policies, terms and delete pages
must say (it is skipped without the folder of the policies): run it after
changing a policy file, before publishing.

Preview: `python3 -m http.server 8765` in this folder, then open
http://localhost:8765 (and `/az/`, `/ru/`).

## The hydrostatic pressure calculator

`/petrogram/hydrostatic-pressure/` (and under `/az/`, `/ru/`), 25 December
2026: the pressure of a column of fluid from its density and the true
vertical depth. The owner opened it the same day: it is in the sitemap, and
a card on PetroGram's page leads to it (`hydro_card()`). The page is
`hydro()` in `_tools/build.py`, its texts are the rows `hp_...`, the sums
`assets/hydrostatic.js`. It sends and keeps nothing.
Numbers are typed with a dot; a comma, typed or pasted, is turned away with
a message, and no result shows while the number is in doubt ("12,5" would
otherwise become 125).

## The menu and the download part

Every page has a button with three lines at the end of its header (owner,
25 December 2026): the map of the whole site. `site_menu()` in
`_tools/build.py` writes it from the lists of apps, articles and pages, so a
new page of an app appears there by itself; a new page of another kind goes
into `extras()` or `site_menu()` (a test compares the menu with the
sitemap). The certificate page is not in it: it opens from a certificate's
own link. On a phone the Advertise button is in the menu and not in the header.

Every app's page has a part `#download` with a box for each store. The
stores are in `STORES` in `_tools/build.py`: `None` means "coming soon", and
the address of the app's page in a store turns the box, the buttons and the
menu into real links.

## The articles

Four pages (25 December 2026), each a question that the readers of an app
ask, answered in its first sentence, with a source for every fact:
`/petrogram/why-0-052/`, `/oregram/mineral-resource-and-ore-reserve/`,
`/marinegram/hours-of-rest/` and `/quran-guardians/daily-sunnahs/`, in the
three languages. The texts are in
`_tools/article_texts.py`, the page is `article()` in `_tools/build.py`, and
a card on the app's own page leads to it (`article_card()`). Change a fact
only with its source open, in all three languages, with the date.
**The JORC Code is being revised:** when a new edition is in force, the
OreGram article must follow it. The Quran Guardians article links every
sunnah to its hadith on HadeethEnc.com, the collection of the app; no scholar
has checked it yet, and it says so.

## The day an app is released

On the day an app is really in the App Store or on Google Play (not before),
in this order:

1. The policy and the terms: read them against the app as it is released,
   and give them that day's date if they change (the policy in
   `privacy-policies`, the terms here). "It is still being made" and "not
   released yet" go.
2. The app's page: put the store's address in `STORES` (`_tools/build.py`),
   and "coming soon" becomes a real link there, in the menu and on the home
   page (then `_tools/test/test_site_menu.py` must know the app is out); the
   note under the buttons
   (rows `store_note`, `gr_ads_note`, `gr_note`, `<key>_note`) and the
   "is being built and tested now" box (rows `gr_soon_p`, `pc_soon_p`) go or
   change.
3. The home page: the chip "In development" or "Coming soon" on the app's
   panel.
4. The descriptions (rows `<key>_desc`) end with "In development." or
   "Coming soon.": take it away.
5. The structured data (`app_data()`): take `creativeWorkStatus` away for
   that app; add `installUrl` (the store's address) and `offers` (the price
   0 for a free app). A rating only when the store shows a real one.
   `_tools/test/test_brand_for_search_engines.py` refuses these today:
   change the test with it.
6. MarineGram only: the notice on the Advertise page (`ad_soon`, the end of
   `ad_desc`, "once the app is out" in `ad_card_p`), and its test.
7. An app with accounts needs a page for deleting an account before the
   store takes it: PetroGram and OreGram have one, Domino Freedom not yet.
8. `app-ads.txt`: only if the app shows ads and the ad company gives a new
   line. The store's own form asks for the address of the policy, the
   support email and what data the app collects: the same as the policy says.
9. Build, run all the tests, look at the page in three languages, publish,
   then open the store link on a phone.

## When the price robot fails

The price robot (`.github/workflows/geo-rulers-prices.yml`) has two jobs.
"build" downloads the World Bank file and builds `prices.json` with a token
that can only read; "publish" checks the new file again (no spreadsheet is
read there), copies it to both places, commits and pushes. Only the push
and the request to GitHub Pages get the token that can write. The actions
it uses are pinned to a commit (`@<40 characters> # v4`), and
`.github/dependabot.yml` opens a pull request once a month when a newer
version exists: read it, then merge it or close it.

`build_prices.py` refuses a file, and nothing is published, when:

- the link on the World Bank page, or a redirect of the download, leads
  anywhere but an https address on worldbank.org (then the last known
  address is used, or the run stops);
- a price is 0 after rounding to 2 decimals, or above 1,000,000 (the
  highest monthly average ever is 55,385, tin);
- a unit is empty, longer than 24 characters, or has control or
  direction marks;
- the newest month has not ended yet (the World Bank's averages are of
  finished months);
- months already published change too much: for any series, the typical
  (median) change is more than 10%, one month changes more than two-fold,
  or more than three months change by more than a quarter or lose their
  price;
- a new month is more than three times, or less than a third of, the
  month before it (the last published month included);
- a series disappears, starts later or ends earlier, a unit changes, the
  newest month is older than the published one or more than 6 months
  newer;
- the file breaks a rule of the apps' own reader (`check_app_rules`,
  the same rules as `parsePriceFile` in OreGram's `lib/market_data.dart`:
  keep the two in step).

If a run fails, nothing is published and the apps keep the last good
prices: there is no hurry. The run's page on GitHub (Actions → the failed
run) shows a table of the newest price of every series, published → new,
and the reason the file was refused. Ask a Claude session to read that run
log and explain it before doing anything. A real revision of past months by
the World Bank (checked by hand against the World Bank's own file and
notes) can be let through once: Actions → "Geo-Rulers monthly prices" →
Run workflow, tick "accept_revised_history". That skips only the
comparison of the months already published; every other rule still
applies. A published file dated in a month that has not ended (it can only
come from a hand edit) is replaced by the next good file, with a warning.

Tests (Python 3 only, no network, from this folder):

- `python3 -I -B _tools/geo-rulers/test_build_prices.py`: the price
  script (the robot runs it before every build).
- `python3 -I -B _tools/test/test_price_workflow_is_locked_down.py`: the
  workflow keeps its pins, its read-only build job and no token on disk.
- `python3 -I -B _tools/test/test_no_private_details.py`: no private
  e-mail address in the repository and no home folder in the scripts.
- `python3 -I -B _tools/test/test_pages_have_csp.py` and
  `_tools/test/test_site_privacy_page.py`: these build
  the site in a temporary folder (the folder of the apps' privacy policies
  must be there, as for `build.py`) and check every page.
- `_tools/test/test_certificate_page_markup.py` and
  `_tools/test/test_app_policies.py` build the site the same way (see
  `certificate/` and "The apps' privacy policies" above).
- `python3 -I -B _tools/test/test_policies_come_from_the_repository.py`
  builds it the same way, with changed copies of the policy files: a
  sentence added to a file is on that app's page and nowhere else; the pages
  in this repository are what the build writes from the files as they are;
  markup in a file is shown as text; a link that is not `https://` or
  `mailto:`, an unknown heading, a missing language or a missing folder
  stops the build; no sentence of a policy is in `_tools/`; PetroGram's
  parts 6b to 6j are in order in every language and say what the app's docs
  say.
- `python3 -I -B _tools/test/test_petro_rulers_left_the_site.py` builds
  it the same way: the list of apps without Petro-Rulers and Geo-Rulers,
  PetroGram App 01, the numbers band, and the old addresses of the two apps
  that left (see `petro-rulers/` and `geo-rulers/` above).
- `python3 -I -B _tools/test/test_advertise_button.py`: the Advertise
  button in the header and the footer of every built page, the three more
  on the home page, and no class name that an ad blocker hides.
- `python3 -I -B _tools/test/test_agah_and_azphalt_pages.py`: Domino Global
  is on no page; Agah's and Azphalt's pages exist in three languages; no
  link inside the site leads to a page that is not there; every page starts
  with the skip link and says what a shared link shows (`og:...`); no
  heading level is skipped on an app's page; every moving picture a page
  names exists in `assets/hero.js`.
- `python3 -I -B _tools/test/test_brand_for_search_engines.py` builds it
  the same way: the JSON-LD of the home pages and of the apps' pages, the
  apps' titles and descriptions, `og:site_name` on every page,
  the name in the home page's heading, the links to PetroGram's page and the
  sitemap's days.
- `python3 -I -B _tools/test/test_petrogram_languages.py` builds it the
  same way and checks PetroGram's languages against the app (see the band
  of numbers above).

- `node --test _tools/test/hydrostatic_calculator.test.mjs`: the sums of the
  hydrostatic pressure calculator against thirteen worked examples, and what
  it accepts; `python3 -I -B _tools/test/test_calculator_page.py`: the
  page is in the sitemap, PetroGram's page leads to it, and it sends nothing.

- `python3 -I -B _tools/test/test_site_menu.py`: the menu of every page has
  every page of the sitemap; no store link before an app is released.
- `python3 -I -B _tools/test/test_articles.py`: the articles have their
  sources, the same numbers in every language, and a link from their app.

- All of `_tools/test/` at once:
  `python3 -I -B -m unittest discover -s _tools/test -p "test_*.py"`
  (about two minutes; `certificate_page.test.mjs` runs with Node.js, see
  `certificate/` above).

## Content-Security-Policy and the website's privacy notice

GitHub Pages cannot send security headers, so every page carries its rules
for the browser in a `<meta http-equiv="Content-Security-Policy">` right
after `<meta charset>`, plus a Referrer-Policy (`csp()` and `page()` in
`_tools/build.py`). Scripts run only from this site and from the page's
own inline scripts, which the build names by their SHA-256; only
`/certificate/` may send requests (connect-src) to another site, and only
to PetroGram's server functions (`CERT_LOOKUP_ORIGIN`,
`https://europe-west1-petrogram-9bc6a.cloudfunctions.net`, since December
2026; before, firestore.googleapis.com); fonts come only from this site (font-src
'self', since 30 November 2026). **Any new inline script, or any new outside
host (a font, a script, an image, a request), must be added in
`page()`/`csp()`**, or the browser blocks it;
`_tools/test/test_pages_have_csp.py` fails until it is.
HSTS, frame-ancestors and nosniff cannot be set from a page: they need a
proxy in front of GitHub Pages (owner's choice).

`/privacy/` (with `/az/privacy/` and `/ru/privacy/`, linked from every
footer and listed in the sitemap) is the privacy notice of the website
itself. Its text is `_tools/site_privacy_texts.py`. Keep it in step with
what the site loads: a new outside host gets a section there in all three
languages and a new date (`_tools/test/test_site_privacy_page.py` checks
that every host the pages may use is named).

## Fonts

The four fonts (Inter 400–700, Instrument Serif italic for English,
Playfair Display italic for Azerbaijani and Russian, JetBrains Mono 500)
are served from this site since 30 November 2026, so no visitor's browser
contacts Google (a German court fined a site for sending visitors' IP
addresses to Google Fonts). `assets/fonts.css` holds their `@font-face`
rules, one per font and alphabet, with Google's `unicode-range`, so a
browser downloads only the files a page needs; the `.woff2` files and each
font's licence (SIL Open Font License, `OFL-*.txt`, which must stay next to
the files) are in `assets/fonts/`. `fonts()` in `_tools/build.py` links the
style sheet with its fingerprint, and `csp()` allows fonts only from here;
`_tools/test/test_pages_have_csp.py` fails if a page names Google's font
servers again or a font file or licence is missing.

They were made once, on the Mac: Google's style sheet for the same fonts
(`https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@1&family=Playfair+Display:ital@1&family=JetBrains+Mono:wght@500&display=swap`,
asked with a current Chrome's User-Agent so that it answers with `.woff2`
files), each file in it downloaded and renamed
`<font>-<style>-<alphabet>.woff2`, its address in the rules changed to
`/assets/fonts/...`, and the licences taken from
`github.com/google/fonts` (`ofl/<font>/OFL.txt`). A new font or weight is
added the same way; then rebuild. Do not link Google Fonts again: the
website's privacy notice no longer names it.
