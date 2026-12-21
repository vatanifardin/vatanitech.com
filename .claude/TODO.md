# To-do: vatanitech.com

The owner's list for the website (21 December 2026). This folder is not
published on vatanitech.com, but the repository is public on GitHub: keep
private details out of this file.

## Advertise on MarineGram (/marinegram/advertise/)

- [ ] Bank details: the owner pastes the USD account's values from the
      bank's "Account requisites" PDF into `_tools/bank_details.txt`; then
      build, check and publish (with the owner's yes).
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

## When the apps are published

- [ ] MarineGram's page says "seven languages"; the app has 12. Change
      `mg_lead`, `mg_desc`, `mg_p2`, `mg_band` and MarineGram's languages
      in `APP_LANGS` (`_tools/build.py`); then
      `_tools/test/test_petrogram_languages.py` passes again.
