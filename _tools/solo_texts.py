# Terms of use of Petro-Rulers, MarineGram and Quran Guardians (27 November
# 2026), in the site's three languages: /<app>/terms/. Written for these apps
# as they are (they are not copies of PetroGram's texts).
#
# The privacy policies of MarineGram and Quran Guardians were here too until
# 24 December 2026. Every app's privacy policy is now in the repository
# "privacy-policies" (<app>/privacy.<language>.md), and the build reads it
# from there (build.py: policy_secs). The notes below say what each app
# stores and sends: they are the facts those policies rest on.
#
# Petro-Rulers left the site on 6 December 2026 (its
# tools are now in PetroGram Pro, and its old addresses lead to PetroGram's
# pages: MOVED in build.py): its policy and terms here are no longer
# published, but they stay, because Geo-Rulers' are made from them
# (solo_texts_more.py).
#   - Petro-Rulers, the tool app: no account; ads, the "Remove ads" purchase,
#     crash reports, statistics (nothing goes to PostHog before a "yes") and
#     messages as in PetroGram; kept on the phone: the ruler calibration, the
#     draft of the message being written (one per form, with the email
#     address if given; deleted once the message is sent or saved for later)
#     and the messages still waiting to be sent (at most 20, the oldest
#     deleted first; no time limit, because the phone's clock may be wrong:
#     lib/direct_message.dart); photos stay on the phone, and the app deletes
#     its copy once a photo has been examined. No update check yet: the app
#     starts Firebase, and with it the Remote Config check of
#     lib/force_update.dart, only once its lib/firebase_options.dart holds
#     the app's own Firebase project. That file is still empty, so the policy
#     names no check (29 November 2026); read the note above the English
#     policy before it is filled in.
#     Its terms are the app's own words (lib/strings_services.dart and
#     lib/zh/zh_services.dart of the Petro-Rulers repository): change them
#     together. Its policy and terms in Arabic, Spanish, French and Chinese,
#     and Geo-Rulers' (the same app, for rocks and minerals), are in
#     solo_texts_more.py.
#   - MarineGram: no account and no personal data. Its only internet use
#     (since 21 December 2026, the Offers part of Jobs, on the app's branch
#     feature/offers) is downloading the public list marinegram/offers.json
#     from this site (GitHub Pages), when Jobs -> Offers is opened (at most
#     every 6 hours) or pulled down; nothing about the user is sent. The
#     extra CV designs are a one-time purchase through the stores. The terms
#     name both, and forbid copying, since 25 December 2026. Offers,
#     "Email the company" and "Report" open the phone's browser or email
#     app. The AR button of the 3D view (Android only) opens Google's AR
#     viewer, which uses the camera.
#   - Quran Guardians (first called Hafiz; key and folder "quran-guardians"
#     since 28 November 2026): no ads, no account, no data. Recitations are downloaded (AlQuran
#     Cloud); the city name for prayer times comes from the phone's own map
#     service, asked with the position rounded to 0.01 degree (lib/place.dart,
#     29 November 2026); optional gifts go through the stores; the microphone is used
#     for the person's own recordings, kept on the phone. Downloaded
#     recitations and recordings are kept out of the Google and iCloud
#     backups (android/app/src/main/res/xml, ios/Runner/AppDelegate.swift);
#     moving to a new phone can still copy them. Its policy must
#     agree with the app's own "privacy" and "privacyLocation" texts
#     (lib/strings.dart of the quran-guardians repository).
# When an app changes what it stores or sends, change its policy in the
# repository of the policies (text and date) and its terms here if they say
# it too, and rebuild. The other languages of the apps (Turkish, Persian,
# Arabic, Urdu, Indonesian for Quran Guardians) are not written yet.
#
# A text is plain lines: "# " the title, "@ " a small grey line, "## " a
# heading, "- " a list item, anything else a paragraph. {MAIL} is the
# support address. build.py (solo_doc) turns them into pages.
SOLO_DOCS = {
'petro-rulers': {
  'privacy': {
    # Section 8 ("Updates") says that the app asks no server whether an
    # update is needed. That is true only while lib/firebase_options.dart of
    # the Petro-Rulers and Geo-Rulers repositories is empty. Once it holds an
    # app's own Firebase project, that app starts Firebase by itself and asks
    # Remote Config at every start (lib/force_update.dart). Before such a
    # build ships, sections 1, 8 and 10 of that app's policy must describe
    # the check as PetroGram's policy does ("Update check": what the request
    # carries, the IP address Google's servers receive, and that it cannot be
    # turned off), in all seven languages (here and in solo_texts_more.py),
    # with a new date. Geo-Rulers' policy is made from these texts.
    'en': r'''# Petro-Rulers Privacy Policy
@ Effective date: 29 November 2026
@ Developer: Vatani Tech (Fardin Vatani), Baku, Azerbaijan
## 1. Summary
Petro-Rulers is a tool app for oil and gas sites, for Android and iPhone: a ruler, a protractor and a camera scanner that suggests the name of a valve or a piece of equipment. It has no account. The photos you take or choose are examined on your phone and are not sent anywhere (section 3). Anonymous crash reports (Sentry) and usage statistics (PostHog) help us fix and improve the app; they contain no name, email, photo or anything you type, and you can turn them off in Settings → Privacy (sections 6 and 7). Google AdMob shows banner ads to users who have not bought "Remove ads"; AdMob may collect device data for those ads, with your consent where the law requires it, and on iPhone Apple's advertising identifier is used only if you allow tracking (section 4). Google Play (Android) and the App Store (iPhone) handle the optional one-time "Remove ads" purchase (section 5).
## 2. Information stored on your device
The app saves the following in your phone's local storage:
- your settings: language, light or dark theme and your privacy choices;
- the ruler calibration, if you calibrate the ruler: measurements of your screen that let the ruler show true lengths;
- whether you bought "Remove ads", so the app stays ad-free offline;
- your ad consent choice, stored by Google's consent tool (section 4);
- the draft of the message you are writing to us in "Report a problem" or "Contact" (section 9), with your email address if you added one, so that it is not lost when you leave the form or the app is closed; it is deleted once the message is sent or saved to be sent later;
- messages to us that could not be sent yet (section 9), for example without a connection: at most 20 (when there are more, the oldest are deleted first), each with its text, your email address if you added one, and the other details sent with a message. Each one waits until it is sent.
This information stays on your device, except a waiting message, which is sent as soon as there is a connection. It is removed when you clear the app's data or uninstall the app. If backup is turned on for your phone, Android or iOS may include the app's saved data in your own Google or iCloud backup; we cannot see or access that backup.
## 3. Camera and photos
The app uses the camera only when you take a photo to identify a valve or a piece of equipment, and opens a photo from your gallery only when you choose one. The photo is examined by a model inside the app, on your phone. The app keeps its copy of the photo only until it has been examined and then deletes it, and it does not save photos in your gallery. The photo is not sent to us or to anyone else. The ruler and the protractor work on the phone itself and send nothing.
## 4. Advertising (Google AdMob)
Users who have not bought "Remove ads" see banner ads provided by Google AdMob (Google LLC, or Google Ireland Limited in the EEA, the UK and Switzerland). To show, measure and protect ads against fraud, the AdMob software in the app may collect and send to Google:
- device identifiers, such as the Android advertising ID or, on iPhone, Apple's advertising identifier (IDFA) if you allow tracking;
- the IP address and the approximate location derived from it;
- device and app information, such as the model, operating system, language and app version;
- ad interactions, such as ads viewed and tapped, and diagnostic data.
In the European Economic Area, the United Kingdom and Switzerland, the app shows Google's consent form before any ad is loaded. You can choose whether Google may use your data for personalised ads, and you can change your choice at any time in the app's Settings. Where consent is not given, Google may still show non-personalised or limited ads. On iPhone, the app also shows Apple's "Allow tracking?" message; if you choose "Ask App Not to Track", Apple's advertising identifier is not shared with Google.
Google processes this data under its own policies (policies.google.com/privacy). We do not receive this data about you; AdMob gives us only totals, such as the number of ads shown and earnings. Your photos are never shared with AdMob.
## 5. The "Remove ads" purchase (Google Play and App Store)
"Remove ads" is an optional one-time purchase. On Android it is made through Google Play billing, on iPhone through Apple's App Store. Google or Apple processes the payment under its own terms and privacy policy. We never receive your card or payment details: Google gives us a record of each order (such as the order number, date, product, price and country), and Apple gives us only sales reports. The app stores on your phone only whether ads are removed, and checks with Google Play or the App Store whether the purchase is still valid.
## 6. Crash reports
If the app crashes or meets a serious error, a technical report is sent to Sentry (Functional Software, Inc., EU data region): what went wrong and where in the app's code, the app version, the phone model and system version, with a random number for this installation. It contains no name, email, photo, IP address or location. Reports are kept for 90 days and used only to fix problems. You can turn them off in Settings → Privacy.
## 7. Anonymous usage statistics
If you allow statistics, the app counts which pages are opened and the language the app is set to, and sends these counts to PostHog (PostHog Inc., EU Cloud) under a random number for this installation. PostHog's software in the app adds technical details of the phone to each count: the device maker and model, the system version, the screen size, the language and time zone set on the phone, the mobile network operator, the type of connection (Wi-Fi, mobile data or Bluetooth), the app version, whether the app runs on an emulator, whether it was installed from an app store and, on iPhone, whether it is a test version from TestFlight. It also counts when the app is installed, updated, opened and put in the background. The app never sends names, emails, photos or anything you type. From the internet address (IP address) of the connection PostHog works out an approximate region (country and city, not your exact position); the address itself is not stored. We use the counts only to improve the app. Statistics are off until you allow them, and nothing is sent to PostHog before that: the app asks once, and you can change your choice at any time in Settings → Privacy.
## 8. Updates
The app does not ask any server whether an update is needed. New versions of the app come through Google Play or the App Store.
## 9. Messages you send from the app
In "Report a problem" and "Contact" you can write a message to us inside the app. When you press Send, your text, your email address if you choose to add one, the app version, the phone model and system version, the app's language and the name of the screen you were on are sent to Sentry (Functional Software, Inc., EU data region), where we read them. No photo, screenshot, location or IP address is stored. We use the message only to answer you and to fix or improve the app, and it is kept for up to 90 days. Nothing is sent unless you press Send. Without a connection, the message waits on your phone and is sent when the connection is back (section 2).
## 10. Third-party services
The app uses these services, each under its own privacy policy: Google AdMob (ads), Google Play and the App Store (the purchase), Sentry (crash reports and your messages) and PostHog (statistics, only if you allow them). We do not sell your data.
## 11. Children
The app is made for professionals and students and is not directed at children under 13. We do not knowingly collect personal data from children.
## 12. Your rights
The app has no account, so we hold no profile of you. You can turn off crash reports and statistics in Settings → Privacy and change your ad choices in the app's Settings. Depending on where you live (for example under the GDPR), you may have the right to access, correct or delete personal data about you, to object to its use, and to complain to your data protection authority. To use these rights, write to us.
## 13. Changes
We may update this policy when the app changes. The date at the top shows the latest version.
## 14. Contact
Vatani Tech (Fardin Vatani), Baku, Azerbaijan. Email: {MAIL}''',
    'az': r'''# Petro-Rulers Məxfilik Siyasəti
@ Qüvvəyə minmə tarixi: 29 noyabr 2026
@ Tərtibatçı: Vatani Tech (Fardin Vatani), Bakı, Azərbaycan
## 1. Xülasə
Petro-Rulers neft-qaz sahələri üçün Android və iPhone alət tətbiqidir: xətkeş, bucaqölçən və siyirtmənin və ya avadanlığın adını təklif edən kamera skaneri. Tətbiqdə hesab yoxdur. Çəkdiyiniz və ya seçdiyiniz şəkillər telefonunuzda təhlil olunur və heç yerə göndərilmir (bölmə 3). Anonim xəta hesabatları (Sentry) və istifadə statistikası (PostHog) tətbiqi düzəltməyə və yaxşılaşdırmağa kömək edir; onlarda ad, e-poçt, şəkil və ya yazdığınız heç nə olmur və onları Ayarlar → Məxfilik bölməsində söndürə bilərsiniz (bölmə 6 və 7). “Reklamı sil” almayan istifadəçilərə Google AdMob banner reklamları göstərir; AdMob bu reklamlar üçün cihaz məlumatlarını toplaya bilər (qanun tələb etdiyi yerdə razılığınızla), iPhone-da isə Apple-ın reklam identifikatoru yalnız izləməyə icazə verdiyiniz halda istifadə olunur (bölmə 4). İstəyə bağlı birdəfəlik “Reklamı sil” alışını Google Play (Android) və App Store (iPhone) həyata keçirir (bölmə 5).
## 2. Cihazınızda saxlanılan məlumat
Tətbiq telefonunuzun yerli yaddaşında bunları saxlayır:
- ayarlarınız: dil, açıq və ya tünd rejim və məxfilik seçimləriniz;
- xətkeşi kalibrləmisinizsə, onun kalibrləməsi: xətkeşin uzunluqları düzgün göstərməsi üçün ekranınızın ölçüləri;
- “Reklamı sil” alıb-almadığınız (tətbiq oflayn da reklamsız qalsın deyə);
- reklam razılığı seçiminiz: onu Google-un razılıq aləti saxlayır (bölmə 4);
- “Problemi bildir” və ya “Əlaqə” bölməsində bizə yazdığınız mesajın qaralaması (bölmə 9), əlavə etmisinizsə e-poçt ünvanınızla birlikdə: formadan çıxdıqda və ya tətbiq bağlandıqda itməsin deyə saxlanılır və mesaj göndərilən və ya sonra göndərilmək üçün saxlanılan kimi silinir;
- bizə yazdığınız, lakin hələ göndərilə bilməyən mesajlar (bölmə 9), məsələn, bağlantı olmadıqda: ən çoxu 20 mesaj (daha çox olduqda əvvəlcə ən köhnələri silinir), hər biri mətni, əlavə etmisinizsə e-poçt ünvanınız və mesajla göndərilən digər məlumatlarla. Hər mesaj göndərilənə qədər gözləyir.
Bu məlumat cihazınızda qalır; yalnız gözləyən mesaj bağlantı yaranan kimi göndərilir. Tətbiqin məlumatlarını təmizlədikdə və ya tətbiqi sildikdə o da silinir. Telefonunuzda ehtiyat nüsxə yandırılıbsa, Android və ya iOS tətbiqin saxladığı məlumatı sizin öz Google və ya iCloud ehtiyat nüsxənizə daxil edə bilər; biz o nüsxəni görə və ona daxil ola bilmirik.
## 3. Kamera və şəkillər
Tətbiq kameradan yalnız siz siyirtməni və ya avadanlığı tanımaq üçün şəkil çəkəndə istifadə edir, qalereyadan isə yalnız özünüz seçdiyiniz şəkli açır. Şəkli tətbiqin içindəki model telefonunuzda təhlil edir. Tətbiq şəklin öz nüsxəsini yalnız təhlil bitənə qədər saxlayır, sonra onu silir; şəkilləri qalereyanıza yazmır. Şəkil nə bizə, nə də başqa birinə göndərilir. Xətkeş və bucaqölçən telefonun özündə işləyir və heç nə göndərmir.
## 4. Reklam (Google AdMob)
“Reklamı sil” almayan istifadəçilər Google AdMob-un (Google LLC, AİZ, Böyük Britaniya və İsveçrədə isə Google Ireland Limited) təqdim etdiyi banner reklamlarını görürlər. Reklamları göstərmək, ölçmək və saxtakarlıqdan qorumaq üçün tətbiqdəki AdMob proqramı aşağıdakıları toplaya və Google-a göndərə bilər:
- cihaz identifikatorları, məsələn, Android reklam identifikatoru və ya iPhone-da, izləməyə icazə versəniz, Apple-ın reklam identifikatoru (IDFA);
- IP ünvanı və ondan müəyyən edilən təxmini yer;
- cihaz və tətbiq haqqında məlumat, məsələn, model, əməliyyat sistemi, dil və tətbiqin versiyası;
- reklamlarla qarşılıqlı əlaqə (baxılan və toxunulan reklamlar) və diaqnostika məlumatı.
Avropa İqtisadi Zonasında, Böyük Britaniyada və İsveçrədə tətbiq hər hansı reklam yüklənməzdən əvvəl Google-un razılıq formasını göstərir. Google-un məlumatlarınızdan fərdiləşdirilmiş reklam üçün istifadə edib-etməyəcəyini özünüz seçirsiniz və seçiminizi istənilən vaxt tətbiqin Ayarlar bölməsində dəyişə bilərsiniz. Razılıq verilmədikdə Google yenə də fərdiləşdirilməmiş və ya məhdud reklamlar göstərə bilər. iPhone-da tətbiq həmçinin Apple-ın “İzləməyə icazə verilsin?” mesajını göstərir; “Tətbiqdən izləməməyi xahiş et” seçsəniz, Apple-ın reklam identifikatoru Google ilə paylaşılmır.
Google bu məlumatı öz siyasətlərinə uyğun emal edir (policies.google.com/privacy). Sizin haqqınızda bu məlumatı biz almırıq; AdMob bizə yalnız ümumi rəqəmləri verir, məsələn, göstərilən reklamların sayı və gəlir. Şəkilləriniz heç vaxt AdMob ilə paylaşılmır.
## 5. “Reklamı sil” alışı (Google Play və App Store)
“Reklamı sil” istəyə bağlı birdəfəlik alışdır. Android-də o, Google Play ödəniş sistemi, iPhone-da isə Apple-ın App Store-u vasitəsilə edilir. Ödənişi Google və ya Apple öz şərtlərinə və məxfilik siyasətinə uyğun emal edir. Kart və ya ödəniş məlumatlarınızı biz heç vaxt almırıq: Google bizə hər sifarişin qeydini verir (məsələn, sifarişin nömrəsi, tarix, məhsul, qiymət və ölkə), Apple isə yalnız satış hesabatlarını. Tətbiq telefonunuzda yalnız reklamların silinib-silinmədiyini saxlayır və alışın hələ də etibarlı olduğunu Google Play və ya App Store-dan yoxlayır.
## 6. Xəta hesabatları
Tətbiq dayandıqda və ya ciddi xəta baş verdikdə Sentry-yə (Functional Software, Inc., AB məlumat regionu) texniki hesabat göndərilir: nəyin səhv getdiyi və tətbiq kodunun harasında, tətbiqin versiyası, telefonun modeli və sistemin versiyası, eləcə də bu quraşdırma üçün təsadüfi nömrə. Hesabatda ad, e-poçt, şəkil, IP ünvanı və ya məkan olmur. Hesabatlar 90 gün saxlanılır və yalnız problemləri düzəltmək üçün istifadə olunur. Onları Ayarlar → Məxfilik bölməsində söndürə bilərsiniz.
## 7. Anonim istifadə statistikası
Statistikaya icazə versəniz, tətbiq hansı səhifələrin açıldığını və tətbiqin dilini sayır və bu sayları bu quraşdırma üçün təsadüfi nömrə ilə PostHog-a (PostHog Inc., EU Cloud) göndərir. Tətbiqdəki PostHog proqramı hər saya telefon haqqında texniki məlumat əlavə edir: cihazın istehsalçısı və modeli, sistemin versiyası, ekranın ölçüsü, telefonda qurulmuş dil və saat qurşağı, mobil operator, bağlantı növü (Wi-Fi, mobil internet və ya Bluetooth), tətbiqin versiyası, tətbiqin emulyatorda işləyib-işləmədiyi, onun tətbiq mağazasından quraşdırılıb-quraşdırılmadığı və iPhone-da TestFlight test versiyası olub-olmadığı. O, həmçinin tətbiqin quraşdırılmasını, yenilənməsini, açılmasını və arxa plana keçməsini sayır. Adlar, e-poçtlar, şəkillər və ya yazdıqlarınız heç vaxt göndərilmir. PostHog bağlantının internet ünvanından (IP ünvanı) təxmini regionu (ölkə və şəhər, dəqiq yeriniz yox) müəyyən edir; ünvanın özü saxlanılmır. Bu saylardan yalnız tətbiqi yaxşılaşdırmaq üçün istifadə edirik. Statistika siz icazə verənə qədər söndürülmüş olur və o vaxta qədər PostHog-a heç nə göndərilmir: tətbiq bir dəfə soruşur, seçiminizi istənilən vaxt Ayarlar → Məxfilik bölməsində dəyişə bilərsiniz.
## 8. Yeniləmələr
Tətbiq yeniləmənin lazım olub-olmadığını heç bir serverdən soruşmur. Tətbiqin yeni versiyaları Google Play və ya App Store vasitəsilə gəlir.
## 9. Tətbiqdən göndərdiyiniz mesajlar
“Problemi bildir” və “Əlaqə” bölmələrində bizə tətbiqin daxilində mesaj yaza bilərsiniz. “Göndər” düyməsinə basdıqda mətniniz, istəsəniz əlavə etdiyiniz e-poçt ünvanınız, tətbiqin versiyası, telefonun modeli və sistemin versiyası, tətbiqin dili və olduğunuz ekranın adı Sentry-yə (Functional Software, Inc., AB məlumat regionu) göndərilir və biz onları orada oxuyuruq. Şəkil, ekran görüntüsü, məkan və ya IP ünvanı saxlanılmır. Mesajdan yalnız sizə cavab vermək və tətbiqi düzəltmək və ya yaxşılaşdırmaq üçün istifadə edirik; o, ən çoxu 90 gün saxlanılır. “Göndər” düyməsinə basmasanız, heç nə göndərilmir. Bağlantı olmadıqda mesaj telefonunuzda gözləyir və bağlantı bərpa olunanda göndərilir (bölmə 2).
## 10. Üçüncü tərəf xidmətləri
Tətbiq bu xidmətlərdən istifadə edir, hər birinin öz məxfilik siyasəti var: Google AdMob (reklam), Google Play və App Store (alış), Sentry (xəta hesabatları və mesajlarınız) və PostHog (statistika, yalnız icazə versəniz). Məlumatlarınızı satmırıq.
## 11. Uşaqlar
Tətbiq mütəxəssislər və tələbələr üçün hazırlanıb və 13 yaşdan kiçik uşaqlar üçün nəzərdə tutulmayıb. Uşaqlardan bilərəkdən şəxsi məlumat toplamırıq.
## 12. Hüquqlarınız
Tətbiqdə hesab yoxdur, buna görə sizin haqqınızda profil saxlamırıq. Xəta hesabatlarını və statistikanı Ayarlar → Məxfilik bölməsində söndürə, reklam seçimlərinizi isə tətbiqin Ayarlar bölməsində dəyişə bilərsiniz. Yaşadığınız yerdən asılı olaraq (məsələn, GDPR-ə əsasən) haqqınızdakı şəxsi məlumata baxmaq, onu düzəltmək və ya sildirmək, istifadəsinə etiraz etmək və məlumatların qorunması üzrə orqana şikayət etmək hüququnuz ola bilər. Bu hüquqlardan istifadə etmək üçün bizə yazın.
## 13. Dəyişikliklər
Tətbiq dəyişdikdə bu siyasəti yeniləyə bilərik. Yuxarıdakı tarix son versiyanı göstərir.
## 14. Əlaqə
Vatani Tech (Fardin Vatani), Bakı, Azərbaycan. E-poçt: {MAIL}''',
    'ru': r'''# Политика конфиденциальности Petro-Rulers
@ Дата вступления в силу: 29 ноября 2026 г.
@ Разработчик: Vatani Tech (Fardin Vatani), Баку, Азербайджан
## 1. Кратко
Petro-Rulers — приложение-инструмент для нефтегазовых объектов, для Android и iPhone: линейка, транспортир и сканер с камерой, который подсказывает название арматуры или оборудования. В приложении нет аккаунта. Фотографии, которые вы делаете или выбираете, анализируются на вашем телефоне и никуда не отправляются (раздел 3). Анонимные отчёты о сбоях (Sentry) и статистика использования (PostHog) помогают нам исправлять и улучшать приложение; в них нет имени, электронной почты, фотографий и того, что вы вводите, и их можно отключить в разделе Настройки → Конфиденциальность (разделы 6 и 7). Тем, кто не купил «Убрать рекламу», Google AdMob показывает баннерную рекламу; для этой рекламы AdMob может собирать данные об устройстве (с вашего согласия там, где этого требует закон), а на iPhone рекламный идентификатор Apple используется, только если вы разрешили отслеживание (раздел 4). Необязательную разовую покупку «Убрать рекламу» проводят Google Play (Android) и App Store (iPhone) (раздел 5).
## 2. Данные, которые хранятся на вашем устройстве
Приложение сохраняет в локальной памяти телефона:
- ваши настройки: язык, светлую или тёмную тему и выбор параметров конфиденциальности;
- калибровку линейки, если вы её откалибровали: размеры вашего экрана, чтобы линейка показывала верную длину;
- купили ли вы «Убрать рекламу», чтобы приложение оставалось без рекламы и офлайн;
- ваш выбор согласия на рекламу: его хранит инструмент согласия Google (раздел 4);
- черновик сообщения, которое вы пишете нам в разделе «Сообщить о проблеме» или «Связаться» (раздел 9), с адресом электронной почты, если вы его указали: он сохраняется, чтобы текст не пропал, когда вы выходите из формы или приложение закрывается, и удаляется, как только сообщение отправлено или сохранено для отправки позже;
- сообщения нам, которые ещё не удалось отправить (раздел 9), например без соединения: не больше 20 (если их больше, сначала удаляются самые старые), каждое с текстом, адресом электронной почты (если вы его указали) и другими сведениями, которые отправляются с сообщением. Каждое ждёт, пока не будет отправлено.
Эти данные остаются на вашем устройстве; только ожидающее сообщение отправляется, как только появится соединение. Они удаляются, когда вы очищаете данные приложения или удаляете приложение. Если на телефоне включено резервное копирование, Android или iOS могут включить сохранённые данные приложения в вашу собственную резервную копию Google или iCloud; у нас нет доступа к этой копии.
## 3. Камера и фотографии
Приложение использует камеру, только когда вы делаете снимок, чтобы определить арматуру или оборудование, и открывает фотографию из галереи, только когда вы сами её выбираете. Фотографию анализирует модель внутри приложения, на вашем телефоне. Приложение хранит свою копию фотографии только до конца анализа, а затем удаляет её; в галерею оно фотографии не сохраняет. Фотография не отправляется ни нам, ни кому-либо ещё. Линейка и транспортир работают на самом телефоне и ничего не отправляют.
## 4. Реклама (Google AdMob)
Те, кто не купил «Убрать рекламу», видят баннерную рекламу, которую предоставляет Google AdMob (Google LLC, а в ЕЭЗ, Великобритании и Швейцарии — Google Ireland Limited). Чтобы показывать рекламу, измерять её и защищать от мошенничества, программа AdMob в приложении может собирать и отправлять в Google:
- идентификаторы устройства, например рекламный идентификатор Android или, на iPhone, рекламный идентификатор Apple (IDFA), если вы разрешили отслеживание;
- IP-адрес и определяемое по нему примерное местоположение;
- сведения об устройстве и приложении, например модель, операционную систему, язык и версию приложения;
- действия с рекламой (просмотры и нажатия) и диагностические данные.
В Европейской экономической зоне, Великобритании и Швейцарии приложение показывает форму согласия Google до загрузки любой рекламы. Вы решаете, может ли Google использовать ваши данные для персонализированной рекламы, и можете изменить выбор в любое время в настройках приложения. Без согласия Google всё равно может показывать неперсонализированную или ограниченную рекламу. На iPhone приложение также показывает сообщение Apple «Разрешить отслеживание?»; если вы выберете «Попросить не отслеживать», рекламный идентификатор Apple не передаётся Google.
Google обрабатывает эти данные по собственным правилам (policies.google.com/privacy). Мы не получаем эти данные о вас; AdMob сообщает нам только итоговые цифры, например число показов и доход. Ваши фотографии никогда не передаются AdMob.
## 5. Покупка «Убрать рекламу» (Google Play и App Store)
«Убрать рекламу» — необязательная разовая покупка. На Android она совершается через платёжную систему Google Play, на iPhone — через App Store компании Apple. Платёж обрабатывает Google или Apple на своих условиях и по своей политике конфиденциальности. Мы никогда не получаем данные вашей карты или платежа: Google передаёт нам запись о каждом заказе (например, номер заказа, дату, товар, цену и страну), а Apple — только отчёты о продажах. Приложение хранит на телефоне только отметку о том, убрана ли реклама, и проверяет в Google Play или App Store, действительна ли покупка.
## 6. Отчёты о сбоях
Если приложение аварийно закрывается или встречает серьёзную ошибку, технический отчёт отправляется в Sentry (Functional Software, Inc., регион хранения данных ЕС): что произошло и в каком месте кода, версия приложения, модель телефона и версия системы, а также случайный номер этой установки. В нём нет имени, электронной почты, фотографий, IP-адреса или местоположения. Отчёты хранятся 90 дней и используются только для исправления ошибок. Их можно отключить в разделе Настройки → Конфиденциальность.
## 7. Анонимная статистика использования
Если вы разрешите статистику, приложение считает, какие страницы открываются, и язык приложения и отправляет эти данные в PostHog (PostHog Inc., EU Cloud) под случайным номером этой установки. Программа PostHog в приложении добавляет к каждой записи технические сведения о телефоне: производителя и модель устройства, версию системы, размер экрана, язык и часовой пояс, заданные на телефоне, оператора мобильной связи, тип подключения (Wi-Fi, мобильный интернет или Bluetooth), версию приложения, то, работает ли приложение на эмуляторе и установлено ли оно из магазина приложений, а на iPhone — является ли оно тестовой версией из TestFlight. Она также отмечает установку, обновление и открытие приложения и его переход в фоновый режим. Приложение никогда не отправляет имена, адреса почты, фотографии или то, что вы вводите. По интернет-адресу (IP-адресу) соединения PostHog определяет примерный регион (страну и город, не точное местоположение); сам адрес не сохраняется. Мы используем эти данные только для улучшения приложения. Статистика выключена, пока вы её не разрешите, и до этого в PostHog ничего не отправляется: приложение спрашивает один раз, а изменить выбор можно в любое время в разделе Настройки → Конфиденциальность.
## 8. Обновления
Приложение не спрашивает ни у какого сервера, нужно ли обновление. Новые версии приложения приходят через Google Play или App Store.
## 9. Сообщения, которые вы отправляете из приложения
В разделах «Сообщить о проблеме» и «Связаться» можно написать нам прямо в приложении. Когда вы нажимаете «Отправить», ваш текст, адрес электронной почты (если вы решили его указать), версия приложения, модель телефона и версия системы, язык приложения и название экрана, на котором вы были, отправляются в Sentry (Functional Software, Inc., регион хранения данных ЕС), где мы их читаем. Фотографии, снимки экрана, местоположение и IP-адрес не сохраняются. Мы используем сообщение только для того, чтобы ответить вам и исправить или улучшить приложение; оно хранится не дольше 90 дней. Ничего не отправляется, пока вы не нажмёте «Отправить». Без соединения сообщение ждёт на телефоне и отправляется, когда соединение появится (раздел 2).
## 10. Сторонние сервисы
Приложение использует следующие сервисы, у каждого своя политика конфиденциальности: Google AdMob (реклама), Google Play и App Store (покупка), Sentry (отчёты о сбоях и ваши сообщения) и PostHog (статистика, только с вашего разрешения). Мы не продаём ваши данные.
## 11. Дети
Приложение создано для специалистов и студентов и не предназначено для детей младше 13 лет. Мы сознательно не собираем персональные данные детей.
## 12. Ваши права
В приложении нет аккаунта, поэтому мы не храним ваш профиль. Отчёты о сбоях и статистику можно отключить в разделе Настройки → Конфиденциальность, а выбор в отношении рекламы изменить в настройках приложения. В зависимости от того, где вы живёте (например, по GDPR), у вас может быть право получить доступ к персональным данным о вас, исправить или удалить их, возразить против их использования и подать жалобу в орган по защите данных. Чтобы воспользоваться этими правами, напишите нам.
## 13. Изменения
Мы можем обновлять эту политику, когда меняется приложение. Дата вверху показывает последнюю версию.
## 14. Контакты
Vatani Tech (Fardin Vatani), Баку, Азербайджан. Электронная почта: {MAIL}''',
  },
  'terms': {
    'en': r'''# Petro-Rulers – Terms of use
By using Petro-Rulers you agree to these terms. They are short and written in plain language.
## 1. Approximate results
Petro-Rulers measures with your phone’s screen and sensors and suggests names from photos. Results are approximate and the camera can be wrong. Never use them instead of proper instruments, a qualified engineer, official standards or your company’s procedures. You use the results at your own risk.
## 2. No warranty
The app is provided “as is”, without any warranty. To the extent the law allows, the developer is not liable for any loss or damage resulting from its use.
## 3. Purchases and ads
The app is free and shows ads. “Remove ads” is a one-time purchase handled by Google Play or the App Store under their terms; restore it with “Restore purchases”.
## 4. Content
Texts, drawings and data in the app belong to the developer or their owners. You may share screenshots and results for personal, non-commercial use.
## 5. Changes and contact
These terms may change with new versions of the app. Questions: use “Contact” in the app. Privacy: see the privacy policy.
@ Last updated: 27 November 2026''',
    'az': r'''# Petro-Rulers – İstifadə şərtləri
Petro-Rulers-dan istifadə etməklə bu şərtlərlə razılaşırsınız. Onlar qısadır və sadə dillə yazılıb.
## 1. Təxmini nəticələr
Petro-Rulers telefonunuzun ekranı və sensorları ilə ölçür və şəkillərə görə adlar təklif edir. Nəticələr təxminidir və kamera səhv edə bilər. Onları heç vaxt düzgün cihazların, ixtisaslı mühəndisin, rəsmi standartların və ya şirkətinizin qaydalarının əvəzinə istifadə etməyin. Nəticələrdən öz riskinizlə istifadə edirsiniz.
## 2. Zəmanət yoxdur
Tətbiq heç bir zəmanət olmadan “olduğu kimi” təqdim olunur. Qanunun icazə verdiyi həddə tərtibatçı onun istifadəsindən yaranan heç bir itki və ya ziyana görə məsuliyyət daşımır.
## 3. Alışlar və reklam
Tətbiq pulsuzdur və reklam göstərir. “Reklamı sil” Google Play və ya App Store tərəfindən onların şərtlərinə əsasən həyata keçirilən birdəfəlik alışdır; onu “Alışı bərpa et” ilə bərpa edin.
## 4. Məzmun
Tətbiqdəki mətnlər, rəsmlər və məlumatlar tərtibatçıya və ya onların sahiblərinə məxsusdur. Ekran görüntülərini və nəticələri şəxsi, qeyri-kommersiya məqsədilə paylaşa bilərsiniz.
## 5. Dəyişikliklər və əlaqə
Bu şərtlər tətbiqin yeni versiyaları ilə dəyişə bilər. Suallar üçün: tətbiqdə “Əlaqə” bölməsindən istifadə edin. Məxfilik: “Məxfilik siyasəti”nə baxın.
@ Son yenilənmə: 27 noyabr 2026''',
    'ru': r'''# Petro-Rulers – Условия использования
Пользуясь Petro-Rulers, вы соглашаетесь с этими условиями. Они короткие и написаны простым языком.
## 1. Приблизительные результаты
Petro-Rulers измеряет с помощью экрана и датчиков телефона и предлагает названия по фотографиям. Результаты приблизительны, и камера может ошибаться. Никогда не используйте их вместо настоящих приборов, квалифицированного инженера, официальных стандартов или процедур вашей компании. Вы используете результаты на свой риск.
## 2. Без гарантий
Приложение предоставляется «как есть», без каких-либо гарантий. В пределах, допускаемых законом, разработчик не несёт ответственности за любые убытки или ущерб от его использования.
## 3. Покупки и реклама
Приложение бесплатное и показывает рекламу. «Убрать рекламу» — разовая покупка через Google Play или App Store на их условиях; восстановить её можно кнопкой «Восстановить покупку».
## 4. Содержимое
Тексты, рисунки и данные в приложении принадлежат разработчику или их владельцам. Вы можете делиться скриншотами и результатами для личного некоммерческого использования.
## 5. Изменения и связь
Эти условия могут меняться с новыми версиями приложения. Вопросы: используйте «Связаться» в приложении. Конфиденциальность: см. «Политику конфиденциальности».
@ Последнее обновление: 27 ноября 2026 г.''',
  },
},
'marinegram': {
  'terms': {
    'en': r'''# MarineGram – Terms of use
By using MarineGram you agree to these terms. They are short and written in plain language.
## 1. For learning only
MarineGram is a reference and learning tool. Its map, glossary, descriptions of ships and ship systems, figures and 3D models are given in good faith but may contain mistakes. Never use them for navigation, and never instead of official charts and publications, international rules (SOLAS, COLREG, MARPOL, STCW), the maker's manuals, your ship's safety management system, your company's procedures or the orders of the master and officers. You use the information at your own risk.
## 2. No warranty
The app is provided “as is”, without any warranty. To the extent the law allows, the developer is not liable for any loss or damage resulting from its use.
## 3. Content
Texts, drawings and data in the app belong to the developer or their owners. The map is made with Natural Earth data, which is in the public domain. Some 3D models were made by other authors and are used under the Creative Commons Attribution 4.0 licence; each is credited in the app, under the model. You may share screenshots for personal, non-commercial use.
## 4. Purchases and offers
The extra designs for the PDF CV are a one-time purchase through Google Play or the App Store. The store takes the payment, and refunds follow the store's own rules. The rest of the app is free. Job posts, partner offers, courses and port services in the app are paid listings of other companies, marked "Sponsored". We check each one before it is shown, but the company alone is responsible for what it offers, and any agreement is between you and that company. Never pay anyone for a job. If a listing looks wrong, tap "Report".
## 5. Our content
The texts, translations, drawings, our own 3D models and the way the data is put together belong to Vatani Tech. You may use them in the app for yourself and quote short parts with our name. You may not copy, republish, sell or collect them in bulk by hand or with software (scraping), or use them to build another app, website or data set, without our written permission. Some parts belong to others or are free for everyone, and their own licences apply: map data from Natural Earth, ports from the World Port Index and Wikidata, some 3D models by the artists named in the app, and open-source software.
## 6. Changes and contact
These terms may change with new versions of the app. Questions: write to {MAIL}. Privacy: see the privacy policy.
@ Last updated: 25 December 2026''',
    'az': r'''# MarineGram – İstifadə şərtləri
MarineGram-dan istifadə etməklə bu şərtlərlə razılaşırsınız. Onlar qısadır və sadə dillə yazılıb.
## 1. Yalnız öyrənmək üçün
MarineGram məlumat və öyrənmə vasitəsidir. Xəritəsi, lüğəti, gəmilərin və gəmi sistemlərinin təsvirləri, rəqəmləri və 3D modelləri vicdanla hazırlanıb, lakin səhvlər ola bilər. Onlardan heç vaxt naviqasiya üçün, eləcə də rəsmi xəritələrin və nəşrlərin, beynəlxalq qaydaların (SOLAS, COLREG, MARPOL, STCW), istehsalçının təlimatlarının, gəminizin təhlükəsizliyin idarə edilməsi sisteminin, şirkətinizin qaydalarının və ya kapitanın və zabitlərin əmrlərinin əvəzinə istifadə etməyin. Məlumatdan öz riskinizlə istifadə edirsiniz.
## 2. Zəmanət yoxdur
Tətbiq heç bir zəmanət olmadan “olduğu kimi” təqdim olunur. Qanunun icazə verdiyi həddə tərtibatçı onun istifadəsindən yaranan heç bir itki və ya ziyana görə məsuliyyət daşımır.
## 3. Məzmun
Tətbiqdəki mətnlər, rəsmlər və məlumatlar tərtibatçıya və ya onların sahiblərinə məxsusdur. Xəritə ictimai mülkiyyətdə olan Natural Earth məlumatları ilə hazırlanıb. Bəzi 3D modelləri başqa müəlliflər hazırlayıb və onlar Creative Commons Attribution 4.0 lisenziyası ilə istifadə olunur; hər birinin müəllifi tətbiqdə, modelin altında göstərilir. Ekran görüntülərini şəxsi, qeyri-kommersiya məqsədilə paylaşa bilərsiniz.
## 4. Alışlar və təkliflər
PDF CV üçün əlavə dizaynlar Google Play və ya App Store vasitəsilə birdəfəlik alışdır. Ödənişi mağaza qəbul edir, pulun qaytarılması mağazanın öz qaydaları ilə aparılır. Tətbiqin qalan hissəsi pulsuzdur. Tətbiqdəki iş elanları, tərəfdaş təklifləri, kurslar və liman xidmətləri başqa şirkətlərin ödənişli elanlarıdır və "Sponsorlu" kimi işarələnir. Hər birini göstərməzdən əvvəl yoxlayırıq, lakin təklifinə görə yalnız şirkətin özü məsuliyyət daşıyır və hər hansı razılaşma sizinlə həmin şirkət arasındadır. İş üçün heç kimə pul ödəməyin. Elan şübhəli görünürsə, "Şikayət et" düyməsinə toxunun.
## 5. Məzmunumuz
Mətnlər, tərcümələr, çertyojlar, öz 3D modellərimiz və məlumatların tərtibatı Vatani Tech-ə məxsusdur. Onlardan tətbiqdə özünüz üçün istifadə edə və adımızı göstərməklə qısa hissələri sitat gətirə bilərsiniz. Yazılı icazəmiz olmadan onları kopyalamaq, yenidən dərc etmək, satmaq, əl ilə və ya proqramla kütləvi toplamaq (scraping) və ya başqa tətbiq, sayt və ya məlumat bazası yaratmaq üçün istifadə etmək olmaz. Bəzi hissələr başqalarına məxsusdur və ya hamı üçün sərbəstdir, onlara öz lisenziyaları aiddir: Natural Earth xəritə məlumatı, World Port Index və Wikidata limanları, tətbiqdə adı göstərilən müəlliflərin bəzi 3D modelləri və açıq mənbəli proqramlar.
## 6. Dəyişikliklər və əlaqə
Bu şərtlər tətbiqin yeni versiyaları ilə dəyişə bilər. Suallar üçün {MAIL} ünvanına yazın. Məxfilik: “Məxfilik siyasəti”nə baxın.
@ Son yenilənmə: 25 dekabr 2026''',
    'ru': r'''# MarineGram – Условия использования
Используя MarineGram, вы соглашаетесь с этими условиями. Они короткие и написаны простым языком.
## 1. Только для обучения
MarineGram — справочный и учебный инструмент. Его карта, глоссарий, описания судов и судовых систем, цифры и 3D-модели подготовлены добросовестно, но могут содержать ошибки. Никогда не используйте их для навигации, а также вместо официальных карт и изданий, международных правил (SOLAS, COLREG, MARPOL, STCW), руководств изготовителя, системы управления безопасностью вашего судна, процедур вашей компании или распоряжений капитана и офицеров. Вы используете информацию на свой риск.
## 2. Без гарантий
Приложение предоставляется «как есть», без каких-либо гарантий. В пределах, допускаемых законом, разработчик не несёт ответственности за любые убытки или ущерб от его использования.
## 3. Содержимое
Тексты, рисунки и данные в приложении принадлежат разработчику или их владельцам. Карта создана на основе данных Natural Earth, находящихся в общественном достоянии. Некоторые 3D-модели созданы другими авторами и используются по лицензии Creative Commons Attribution 4.0; автор каждой указан в приложении под моделью. Вы можете делиться скриншотами для личного некоммерческого использования.
## 4. Покупки и предложения
Дополнительные варианты оформления резюме в PDF — разовая покупка через Google Play или App Store. Оплату принимает магазин, возврат денег идёт по правилам магазина. Остальное в приложении бесплатно. Вакансии, предложения партнёров, курсы и портовые услуги в приложении — платные объявления других компаний с пометкой «Реклама». Мы проверяем каждое перед показом, но за своё предложение отвечает только сама компания, и любой договор заключается между вами и ею. Никогда не платите за работу. Если объявление кажется подозрительным, нажмите «Пожаловаться».
## 5. Наше содержание
Тексты, переводы, рисунки, наши собственные 3D-модели и подборка данных принадлежат Vatani Tech. Вы можете пользоваться ими в приложении для себя и цитировать короткие части с указанием нашего имени. Без нашего письменного разрешения нельзя копировать их, публиковать заново, продавать, массово собирать вручную или программами (скрейпинг) и использовать для создания другого приложения, сайта или базы данных. Некоторые части принадлежат другим или свободны для всех, и для них действуют их собственные лицензии: данные карты Natural Earth, порты из World Port Index и Wikidata, некоторые 3D-модели авторов, названных в приложении, и программы с открытым кодом.
## 6. Изменения и связь
Эти условия могут меняться с новыми версиями приложения. Вопросы: пишите на {MAIL}. Конфиденциальность: см. «Политику конфиденциальности».
@ Последнее обновление: 25 декабря 2026 г.''',
  },
},
'quran-guardians': {
  'terms': {
    'en': r'''# Quran Guardians – Terms of use
By using Quran Guardians you agree to these terms. They are short and written in plain language.
## 1. The text, the translations and the other sources
The Arabic text is the Uthmani text of the Tanzil Project (tanzil.net), unchanged. The translations of the meaning and the short tafsir (Al-Mukhtasar, by the Tafsir Center for Quranic Studies) come from QuranEnc.com, unchanged. The hadiths and their explanations come from HadeethEnc.com. The recitations come from AlQuran Cloud. The tajweed colours are based on the quran-tajweed data (Creative Commons Attribution 4.0). They belong to their owners and are used under their terms; the full list of sources is in the app's Settings. A translation gives the meaning of the Quran in another language; it is not the Quran itself. We handle these texts with care; if you notice a mistake, please write to us.
## 2. A help for learning and worship
The memorising tools and the review schedule help you learn and revise. They do not replace a teacher. Prayer times, the direction of the Qibla and the Islamic calendar are calculated on your phone and may differ a little from those of your mosque or of the authority in your country: when in doubt, follow them. The zakat calculator gives an estimate only; ask a scholar about your own case.
## 3. Free, with no ads
The app is free and has no ads. Every feature is free and nothing has to be bought. If you wish, you can support the app with a one-time gift, handled by the App Store or Google Play under their terms. A gift unlocks nothing; it is a gift to the makers of the app, not zakat or charity.
## 4. No warranty
The app is provided “as is”, without any warranty. To the extent the law allows, the developer is not liable for any loss or damage resulting from its use.
## 5. Changes and contact
These terms may change with new versions of the app. Questions: write to {MAIL}. Privacy: see the privacy policy.
@ Last updated: 28 November 2026''',
    'az': r'''# Quran Guardians – İstifadə şərtləri
Quran Guardians tətbiqindən istifadə etməklə bu şərtlərlə razılaşırsınız. Onlar qısadır və sadə dillə yazılıb.
## 1. Mətn, tərcümələr və digər mənbələr
Ərəbcə mətn Tanzil layihəsinin (tanzil.net) Osmani mətnidir, dəyişdirilməyib. Mənaların tərcümələri və qısa təfsir (Al-Mukhtasar, Tafsir Center for Quranic Studies) QuranEnc.com saytından götürülüb, dəyişdirilməyib. Hədislər və onların izahları HadeethEnc.com saytından götürülüb. Tilavətlər AlQuran Cloud-dan gəlir. Təcvid rəngləri quran-tajweed məlumatlarına əsaslanır (Creative Commons Attribution 4.0). Onlar öz sahiblərinə məxsusdur və onların şərtlərinə uyğun istifadə olunur; mənbələrin tam siyahısı tətbiqin Ayarlar bölməsindədir. Tərcümə Quranın mənasını başqa dildə çatdırır; o, Quranın özü deyil. Bu mətnlərə diqqətlə yanaşırıq; səhv görsəniz, xahiş edirik, bizə yazın.
## 2. Öyrənməyə və ibadətə kömək
Əzbərləmə alətləri və təkrar cədvəli öyrənməyə və təkrarlamağa kömək edir. Onlar müəllimi əvəz etmir. Namaz vaxtları, Qiblə istiqaməti və İslam təqvimi telefonunuzda hesablanır və məscidinizin və ya ölkənizdəki rəsmi qurumun göstəricilərindən bir qədər fərqlənə bilər: şübhə olduqda onlara əsaslanın. Zəkat kalkulyatoru yalnız təxmini hesab verir; öz vəziyyətiniz barədə alimdən soruşun.
## 3. Pulsuz və reklamsız
Tətbiq pulsuzdur və onda reklam yoxdur. Bütün imkanlar pulsuzdur, heç nə almaq lazım deyil. İstəsəniz, tətbiqə birdəfəlik hədiyyə ilə dəstək ola bilərsiniz; onu App Store və ya Google Play öz şərtlərinə əsasən həyata keçirir. Hədiyyə heç nəyi açmır; bu, tətbiqi hazırlayanlara hədiyyədir, zəkat və ya sədəqə deyil.
## 4. Zəmanət yoxdur
Tətbiq heç bir zəmanət olmadan “olduğu kimi” təqdim olunur. Qanunun icazə verdiyi həddə tərtibatçı onun istifadəsindən yaranan heç bir itki və ya ziyana görə məsuliyyət daşımır.
## 5. Dəyişikliklər və əlaqə
Bu şərtlər tətbiqin yeni versiyaları ilə dəyişə bilər. Suallar üçün {MAIL} ünvanına yazın. Məxfilik: “Məxfilik siyasəti”nə baxın.
@ Son yenilənmə: 28 noyabr 2026''',
    'ru': r'''# Quran Guardians – Условия использования
Используя Quran Guardians, вы соглашаетесь с этими условиями. Они короткие и написаны простым языком.
## 1. Текст, переводы и другие источники
Арабский текст — османский текст проекта Tanzil (tanzil.net), без изменений. Переводы смыслов и краткий тафсир (Al-Mukhtasar, Tafsir Center for Quranic Studies) взяты с сайта QuranEnc.com, без изменений. Хадисы и их разъяснения взяты с сайта HadeethEnc.com. Чтения предоставляет AlQuran Cloud. Цвета таджвида основаны на данных quran-tajweed (Creative Commons Attribution 4.0). Они принадлежат своим владельцам и используются на их условиях; полный список источников есть в настройках приложения. Перевод передаёт смысл Корана на другом языке; это не сам Коран. Мы бережно относимся к этим текстам; если вы заметите ошибку, пожалуйста, напишите нам.
## 2. Помощь в обучении и поклонении
Инструменты заучивания и расписание повторений помогают учить и повторять. Они не заменяют учителя. Время намаза, направление киблы и исламский календарь рассчитываются на вашем телефоне и могут немного отличаться от данных вашей мечети или официального органа вашей страны: в случае сомнений следуйте им. Калькулятор закята даёт только приблизительный расчёт; о своём случае спросите учёного.
## 3. Бесплатно и без рекламы
Приложение бесплатное, и в нём нет рекламы. Все возможности бесплатны, ничего покупать не нужно. При желании вы можете поддержать приложение разовым подарком; его проводит App Store или Google Play на своих условиях. Подарок ничего не открывает; это подарок создателям приложения, а не закят и не милостыня.
## 4. Без гарантий
Приложение предоставляется «как есть», без каких-либо гарантий. В пределах, допускаемых законом, разработчик не несёт ответственности за любые убытки или ущерб от его использования.
## 5. Изменения и связь
Эти условия могут меняться с новыми версиями приложения. Вопросы: пишите на {MAIL}. Конфиденциальность: см. «Политику конфиденциальности».
@ Последнее обновление: 28 ноября 2026 г.''',
  },
},
}
