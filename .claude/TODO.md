# To-do: vatanitech.com

The owner's list for the website (21 December 2026). This folder is not
published on vatanitech.com, but the repository is public on GitHub: keep
private details out of this file.

## Advertise on MarineGram (/marinegram/advertise/)

- [x] Bank details: the USD account's values are in
      `_tools/bank_details.txt` (checked against the bank's PDF) and live
      on the page since 21 December 2026.
- [ ] Card payment on the website: open a Stripe or PayPal account in
      Vatani Tech's name, make a $30 "job post" payment link, then add a
      "Pay by card" button to the page (a link only, no payment code).
- [ ] In-app payment (work in the MarineGram app, not here): the same $30
      price as on the website, and the app never mentions paying on the
      website (Apple and Google rules outside the US). The owner creates
      the $30 product in Google Play Console and App Store Connect.
- [ ] When in-app payment is live, change two texts of the page in all
      three languages: "The $30 must be paid by the company itself, not by
      a private person" (row `ad_check`) and "bank transfer only for now"
      (row `ad_pay_p`); the page can then say the post can be paid in the
      app.

## Offers in the MarineGram app

- [x] `marinegram/offers.json` is live (empty), and MarineGram's privacy
      policy describes its download (21 December 2026).
- [ ] Add an offer to `marinegram/offers.json` (rules in `README.md`) only
      after its company has passed the checks and paid.

## The list of apps (owner, 23 December 2026)

- [x] An Advertise button in the menu of every page.
- [x] The Advertise button in more places: the footer of every page, and on
      the home page a card under the apps, MarineGram's panel and Contact.
- [x] Bible Guardians, Torah Guardians, Oghuz Legends and Azphalt added;
      Geo-Rulers removed (Petro-Rulers left on 6 December 2026); the other
      apps' texts brought up to date.
- [x] Azphalt is on the site with its real icon (owner's decision,
      23 December 2026).
- [ ] Azphalt: settle the game's final name; if it changes, change it here too.
- [x] Domino Global: removed from the site (owner, 24 December 2026: there
      is only Domino Freedom).

## Site refresh (owner, 24 December 2026)

Done on the branch `site-refresh-agah-azphalt`:

- [x] Agah added: a panel on the home page and a page of its own (`/agah/`).
      It stands last in the list (`ORDER` in `_tools/build.py`).
- [x] Azphalt has a page of its own (`/azphalt/`) with four pictures from
      the game and the names of its map data.
- [x] The Advertise button did not show on computers with an ad blocker
      (class names `ad-btn`, `ad-card`); the names are `biz-...` now.
- [x] OreGram: sixteen languages, as the app has; five screens of the app on
      its page.
- [x] Audit of all pages: phone layout of long app names, contrast of the
      small grey text, underlined links inside text, skip link, heading
      levels, what a shared link shows, font preload.
- [x] The apps stand in the order of the alphabet (Agah first, Torah
      Guardians last); the moving pictures of the hero follow, after the
      logo, the Earth and PetroGram's oil drop.
- [x] Every app's panel has the same two buttons: "Discover" (its own
      page) and "Technical support". Bible Guardians, Domino Freedom, Oghuz
      Legends and Torah Guardians got a page for that; none of the four has
      a privacy policy or terms on the site yet.
- [x] Publish the branch (merge into `main`): done on 24 December 2026.
- [x] Agah and Azphalt: a privacy policy and terms of use each, in the
      three languages (terms: `_tools/solo_texts_pc.py`), written from what
      each program's code does on 24 December 2026. Change the text and its
      date when a program changes what it stores or sends.
- [x] One place for every app's privacy policy (owner, 24 December 2026):
      the repository `privacy-policies`, `<app>/privacy.<language>.md`. The
      build reads the six published policies from it and no longer keeps
      any policy text, nor reads the app folders (README, "The apps' privacy
      policies"). To change a policy: its file there, build here, commit
      and push both.
- [x] Bible Guardians, Domino Freedom, Oghuz Legends and Torah Guardians:
      their privacy policies are on the site (owner, 24 December 2026: "they
      must be published"), dated that day, so all ten apps have one and the
      website's own notice is right to say so.
- [x] The same four apps have terms of use, in the three languages
      (`_tools/solo_texts_four.py`; owner, 24 December 2026).
- [ ] Rewrite those terms when their facts change (the notes at the top of
      that file): Oghuz Legends before anything is sold (refund wording from a
      lawyer), and its page inside the game with them; Torah Guardians when a
      rabbi or scholars have reviewed the times and the AI translation.
- [x] Domino Freedom's terms already cover crystals, ads, playing with friends
      and the account, from the approved design of the shop (owner,
      24 December 2026).
- [ ] Domino Freedom's privacy policy says that the app has no ads and sells
      nothing for real money: true today. Rewrite it before crystals or ads
      are switched on (what the stores, Google's ads and the server receive),
      from the code as it is built then.
- [x] The site is in step with PetroGram and OreGram as they were in the
      evening of 24 December 2026. Both policies name Google Play Services for
      AR (ARCore) in sections 6i and 8, in seven languages, dated that day.
      OreGram's policy also says that the app has no crash reports or
      statistics (they left it on 19 December), and has the new section 6i; its
      page for deleting an account no longer names them. OreGram shows 16
      languages; the home page counts 25 in all the apps.
- [x] OreGram's policy names both purchases, "Remove ads" and Pro (`pro`,
      `pro_upgrade` in `lib/entitlement.dart`), and says what the phone keeps
      about them (owner, 24 December 2026).
- [x] OreGram's terms of use (section 5) and its page for deleting an account
      name Pro beside "Remove ads" (owner, 24 December 2026). The app's own
      terms (`tm_5` in `lib/strings_services.dart` and the language folders)
      say the same. Both were pushed on 25 December 2026; people see the new
      terms in the app after its next release.
- [ ] Have a native speaker read the Azerbaijani and Russian terms of the four
      apps, and a lawyer the refund part of Domino Freedom's.
- [ ] Have native speakers read the new texts about Pro: OreGram's policy
      (sections 1 to 5, 8 and 10) and delete page in six languages, and
      section 5 of its terms in fifteen (the app's).
- [ ] Before each of the four is released, settle the points listed for each app in the README of the repository of the policies
      (Domino Freedom's policy describes play with friends and an account
      that are not switched on yet; Oghuz Legends: Unity's `submitAnalytics`
      setting was switched off on 24 December 2026, and a network capture of
      a release build is still to be made). Oghuz Legends' and Domino
      Freedom's policies follow the apps as they stood that day (the age
      question; App Check for rooms): when an app changes, its policy first.
- [ ] PetroGram's app folder still keeps a copy of sections 6b to 6j of its
      policy (`docs/ACCOUNT_SETUP.md` part 3, `docs/PRIVACY_ADDITIONS.md`),
      from when the build read them there. Decide: keep the copy in step by
      hand (a test tells when it differs), or replace it with a line that
      points to the repository of the policies. The same for OreGram's docs;
      its `CLAUDE.md` ("External services") also still says that the website
      makes OreGram's policy from PetroGram's and from those docs, which
      ended on 24 December 2026.
- [ ] Azphalt's page says 82,000 km of road, 2 million buildings and 109
      towns, the numbers of the game's `Docs/Country.md`: confirm them when
      the whole map has been driven.
- [ ] Left from the audit, for the owner to decide: a "pause motion"
      button.
- [x] Longer page titles for the app pages (owner's task of 25 December
      2026), with structured data; PetroGram's five screens in lighter files.
      The icons of Oghuz Legends and Azphalt stay as they are: a lighter
      file changed their colours to the eye.
- [x] The footer's "Privacy policy" and "Terms of use" on the home page and
      the other pages that are not an app's led to PetroGram's only: they
      lead to lists of all the apps now (`/policies/`, `/terms/`; owner,
      24 December 2026).

## Improvements of 25 December 2026

- [x] Published on 25 December 2026, before the readers' corrections
      (owner's decision): put those in when they come.
- [x] The hydrostatic pressure calculator
      (`/petrogram/hydrostatic-pressure/`) is open: no longer a draft, in the
      sitemap, with a card on PetroGram's page (owner, 25 December 2026).
- [ ] Have native speakers read the new Azerbaijani and Russian texts: the
      titles and descriptions of the ten apps, the notice and first
      paragraph of the Advertise page, OreGram's note, the calculator, and
      the sentence about the AI translation on Torah Guardians.
- [x] A menu with three lines on every page: every app with its page,
      download, calculator and article, and Advertise (owner, 25 December
      2026). Each app's page says where the app will be: Azphalt on Steam,
      the apps for phones in the App Store and on Google Play.
- [ ] Agah: where will it be downloaded (this site, the Microsoft Store,
      somewhere else)? Until then its page says "Windows, coming soon".
- [ ] Native speakers: also read the menu's words and the download part.
- [x] Three articles, one each for PetroGram, OreGram and MarineGram
      (owner, 25 December 2026; `_tools/article_texts.py`).
- [x] An article for Quran Guardians: ten sunnahs for every day (owner,
      25 December 2026).
- [ ] A scholar: check the Quran Guardians article; then take out the
      sentence that says it has not been checked.
- [ ] Native speakers: also read the four articles and the calculator's card.
- [ ] When JORC publishes a new edition of its code, bring OreGram's article
      up to date.
- [x] The Advertise page says where MarineGram shows paid content: in its
      Offers part and, for a port listing, also on the port's card on the
      map (owner, 25 December 2026; so the app does it today).
- [x] Torah Guardians' page and its panel on the home page say that nearly
      all of the English Talmud is an AI translation that scholars have not
      reviewed yet (owner's decision). Take it off when that changes.
- [x] MarineGram's privacy policy and terms of use brought up to date with
      the app (owner, 25 December 2026): sensors, reminders, backups,
      purchases, paid offers, and a section against copying.
- [x] The Advertise page says when the 30 days start and that the $30 is
      returned if a post is not shown (owner, 25 December 2026).
- [ ] MarineGram: a lawyer reads the terms once, above all section 5, "Our
      content"; native speakers read the new Azerbaijani and Russian texts.
- [x] Every app's privacy policy in every language the app offers (owner,
      25 December 2026): 45 new files in `privacy-policies`, 83 in all;
      PetroGram and OreGram 16 languages each, MarineGram 12, Bible Guardians
      and Torah Guardians 9, Quran Guardians 8, Oghuz Legends 4, the others 3.
      The build stops when a language is missing.
- [x] Policies corrected where they said something old or left something out
      (owner's yes, 25 December 2026): PetroGram (scoreboard names, purchases,
      check mark; also its terms and its page for deleting an account),
      Quran Guardians (Qibla compass), OreGram, MarineGram. Old and new
      sentences: `proposals/2026-12-25-wording.md` in `privacy-policies`.
- [ ] PetroGram's app: sections 5 and 6 of its own terms are still the old
      ones (only "Remove ads"; nothing about copying in bulk); put the
      website's text there, with the date.
- [ ] OreGram: before its certificate server is switched on, publish the
      wording that is ready for it (5b in the same file), and add the four
      specialist certificates to the policy, the terms and the delete page.
- [ ] Have native speakers read the 45 new translations of the policies
      (written by Claude; the README of `privacy-policies` lists them).
- [ ] Decide whether the terms of use and the pages for deleting an account
      should also be in every language of the app (now seven for PetroGram and
      OreGram, three for the others).

## Left from the session of 25 December 2026

The owner makes a full audit next and starts new sessions from it.

- [ ] Readers: `.claude/readers/vatanitech-texts-to-check.docx` has 227 texts
      in English, Azerbaijani and Russian, as they were online that day
      (titles and descriptions, Advertise page, calculator, articles, changed
      sentences of the policies, menu and download part). Send it; when it
      comes back, compare it with this copy, put the corrections into the
      source texts by their numbers (A1 to F27), and take that part of the
      native speakers' points above off the list.
- [ ] A lawyer: first the legal bases (section 10) and "the English text
      applies" (section 11) of PetroGram's policy, then the other policies
      and the terms.
- [ ] Small points in the policies, seen and not changed: PetroGram in
      Azerbaijani gives the example name "Buruq 4821" (section 6j), the app
      would show "Buruq qülləsi 4821"; OreGram in Azerbaijani, section 4,
      "Nə «Reklamı sil», nə də «Pro» almış ... reklam görür" can be read the
      wrong way round (section 1 has the clear wording); PetroGram's terms in
      English say “Restore purchases”, the app's button says "Restore
      purchase".

## When the apps are published

- [ ] The steps for that day are in `README.md`, "The day an app is
      released".
- [x] MarineGram's page says twelve languages, as the app has
      (23 December 2026).
