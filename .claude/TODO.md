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
- [x] OreGram: ten languages, as the app has; five screens of the app on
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
      three languages (`_tools/solo_texts_pc.py`), written from what each
      program's code does on 24 December 2026. Change the text and its date
      when a program changes what it stores or sends.
- [ ] Bible Guardians, Domino Freedom, Oghuz Legends and Torah Guardians:
      write a privacy policy and terms of use before any of them is
      released (then take the app out of `NO_DOCS`).
- [ ] Azphalt's page says 82,000 km of road, 2 million buildings and 109
      towns, the numbers of the game's `Docs/Country.md`: confirm them when
      the whole map has been driven.
- [ ] Left from the audit, for the owner to decide: a "pause motion"
      button; longer page titles for the app pages (they are the bare app
      name now); the footer's "Privacy policy" on the home page leads to
      PetroGram's without saying so; lighter files for the icons of Oghuz
      Legends and Azphalt and for PetroGram's five screens.

## When the apps are published

- [x] MarineGram's page says twelve languages, as the app has
      (23 December 2026).
