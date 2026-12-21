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

## When the apps are published

- [ ] MarineGram's page says "seven languages"; the app has 12. Change
      `mg_lead`, `mg_desc`, `mg_p2`, `mg_band` and MarineGram's languages
      in `APP_LANGS` (`_tools/build.py`); then
      `_tools/test/test_petrogram_languages.py` passes again.
