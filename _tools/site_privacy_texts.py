# The privacy notice of the website itself (/privacy/, /az/privacy/,
# /ru/privacy/; 29 November 2026), in the site's three languages, and its
# rows of TX (title, description, and the label that the page and every
# footer show). Read by build.py, which renders it with site_privacy().
#
# It must say what the pages load from other places, so it changes with
# page() and csp() in build.py: a new outside host (a font, a script, a
# request) is named here too, and its date is changed. Each outside service
# has a section of its own, so one can be added or deleted alone (the
# section "Fonts (Google Fonts)" was deleted on 30 November 2026, when the
# fonts moved to this site). The sections have no numbers for that reason.
#
# Lines: "# " heading, "@ " date line, "## " section, "- " list item,
# [text](address) a link (an address of this site gets the language's
# prefix), {APPS} the list of the apps' own privacy policies, {MAIL} the
# studio's address.

TX.update({
'sitepriv': ('Website privacy', 'Saytın məxfiliyi', 'Конфиденциальность сайта'),
'sitepriv_title': ('Website privacy · Vatani Tech', 'Saytın məxfiliyi · Vatani Tech',
                   'Конфиденциальность сайта · Vatani Tech'),
'sitepriv_desc': ('What the Vatani Tech website does with your data: no cookies, no analytics, no ads.',
                  'Vatani Tech saytı məlumatlarınızla nə edir: kuki, analitika və reklam yoxdur.',
                  'Что сайт Vatani Tech делает с вашими данными: без cookie, аналитики и рекламы.'),
})
for _k in ('sitepriv', 'sitepriv_title', 'sitepriv_desc'):
    assert len(TX[_k]) == len(LANGS) and all(TX[_k]), ('a text is missing in site_privacy_texts.py', _k)

GITHUB_PRIVACY = 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'

SITE_PRIVACY = {
'en': f'''# Website privacy
@ Effective date: 6 December 2026
@ Vatani Tech (Fardin Vatani), Baku, Azerbaijan
This notice is about this website, vatanitech.com. Each of our apps has its own privacy policy (see "The apps" below).
## What the website does not do
The website sets no cookies and keeps nothing about you in your browser. It has no analytics, no advertising, no tracking and no forms, and it never asks you for personal data.
## Hosting (GitHub Pages)
The website is hosted by GitHub Pages (GitHub, Inc.). When you open a page, your browser connects to GitHub's servers, which receive your IP address and the usual details of a request, such as the address of the page, the time and the type of your browser. GitHub logs the IP addresses of visitors for security; see the [GitHub General Privacy Statement]({GITHUB_PRIVACY}). We do not receive these logs.
## Certificate check
The page /certificate/ shows a certificate of completion from the PetroGram app. Your browser asks PetroGram's server for that one certificate, by the number in the page's address: the server function certificateLookup at Google Firebase (Cloud Functions, in Google's europe-west1 region in Belgium; europe-west1-petrogram-9bc6a.cloudfunctions.net), so Google receives your IP address and that number. The server reads the certificate from the app's database (Cloud Firestore) and answers only what the page shows: the name, the result, the date and the number. To stop misuse, it counts the lookups from each IP address, and keeps the address only as a hash (a code that cannot be turned back into it). The page writes nothing. What a certificate holds and who can see it is explained in [PetroGram's privacy policy](/petrogram/privacy/) (section 6h).
## Email
The email addresses on the website are links that open your own email app; a click also copies the address, so that you can paste it if no email app opens. If you write to us, we receive your message and your email address and use them only to answer you.
## The apps
Each app has its own privacy policy, which says what the app stores and sends:
{{APPS}}
## Legal basis and your rights
We run the website on the basis of our legitimate interest in offering it and keeping it secure (Article 6(1)(f) GDPR). Depending on where you live (for example under the GDPR), you may have the right to access, correct or delete personal data about you, to object to its use, and to complain to your data protection authority. To use these rights, write to us.
## Changes
We update this notice when the website changes what it loads. The date at the top shows the latest version.
## Contact
Vatani Tech (Fardin Vatani), Baku, Azerbaijan. Email: {{MAIL}}''',
'az': f'''# Saytın məxfiliyi
@ Qüvvəyə minmə tarixi: 6 dekabr 2026
@ Vatani Tech (Fardin Vatani), Bakı, Azərbaycan
Bu bildiriş vatanitech.com saytının özü haqqındadır. Tətbiqlərimizin hər birinin öz məxfilik siyasəti var (aşağıda, “Tətbiqlər” bölməsinə baxın).
## Saytın etmədikləri
Sayt kuki (cookie) faylları yazmır və brauzerinizdə sizin haqqınızda heç nə saxlamır. Saytda analitika, reklam, izləmə və forma yoxdur, sayt sizdən heç vaxt şəxsi məlumat istəmir.
## Hostinq (GitHub Pages)
Sayt GitHub Pages-də (GitHub, Inc.) yerləşir. Səhifəni açanda brauzeriniz GitHub-ın serverlərinə qoşulur və onlar IP ünvanınızı və sorğunun adi məlumatlarını (səhifənin ünvanı, vaxt, brauzerinizin növü) alır. GitHub təhlükəsizlik üçün ziyarətçilərin IP ünvanlarını qeydə alır; [GitHub-ın ümumi məxfilik bəyanatına]({GITHUB_PRIVACY}) baxın. Bu qeydlər bizə verilmir.
## Sertifikatın yoxlanması
/certificate/ səhifəsi PetroGram tətbiqinin bitirmə sertifikatını göstərir. Brauzeriniz həmin bir sertifikatı səhifə ünvanındakı nömrəyə görə PetroGram-ın serverindən istəyir: Google Firebase-dəki certificateLookup server funksiyasından (Cloud Functions, Google-un Belçikadakı europe-west1 regionu; europe-west1-petrogram-9bc6a.cloudfunctions.net), buna görə Google IP ünvanınızı və bu nömrəni alır. Server sertifikatı tətbiqin bazasından (Cloud Firestore) oxuyur və yalnız səhifənin göstərdiklərini qaytarır: ad, nəticə, tarix və nömrə. Sui-istifadənin qarşısını almaq üçün server hər IP ünvanından gələn sorğuları sayır və ünvanı yalnız heş şəklində (geri çevrilə bilməyən kod kimi) saxlayır. Səhifə heç nə yazmır. Sertifikatda nə olduğu və onu kimin görə bildiyi [PetroGram-ın məxfilik siyasətində](/petrogram/privacy/) (bölmə 6h) izah olunur.
## E-poçt
Saytdakı e-poçt ünvanları öz e-poçt tətbiqinizi açan keçidlərdir; klik ünvanı həm də kopyalayır ki, e-poçt tətbiqi açılmasa, onu yapışdıra biləsiniz. Bizə yazsanız, mesajınızı və e-poçt ünvanınızı alırıq və onlardan yalnız sizə cavab vermək üçün istifadə edirik.
## Tətbiqlər
Hər tətbiqin öz məxfilik siyasəti var; orada tətbiqin nə saxladığı və nə göndərdiyi yazılıb:
{{APPS}}
## Hüquqi əsas və hüquqlarınız
Saytı onu təqdim etmək və təhlükəsiz saxlamaq üzrə qanuni marağımız əsasında işlədirik (GDPR, maddə 6(1)(f)). Yaşadığınız yerdən asılı olaraq (məsələn, GDPR-ə əsasən) haqqınızdakı şəxsi məlumata baxmaq, onu düzəltmək və ya sildirmək, istifadəsinə etiraz etmək və məlumatların qorunması üzrə orqana şikayət etmək hüququnuz ola bilər. Bu hüquqlardan istifadə etmək üçün bizə yazın.
## Dəyişikliklər
Sayt yüklədiklərini dəyişəndə bu bildirişi yeniləyirik. Yuxarıdakı tarix son versiyanı göstərir.
## Əlaqə
Vatani Tech (Fardin Vatani), Bakı, Azərbaycan. E-poçt: {{MAIL}}''',
'ru': f'''# Конфиденциальность сайта
@ Дата вступления в силу: 6 декабря 2026 г.
@ Vatani Tech (Fardin Vatani), Баку, Азербайджан
Это уведомление касается самого сайта vatanitech.com. У каждого нашего приложения своя политика конфиденциальности (см. ниже раздел «Приложения»).
## Чего сайт не делает
Сайт не устанавливает cookie и ничего не хранит о вас в браузере. На нём нет аналитики, рекламы, отслеживания и форм, и он никогда не просит у вас персональные данные.
## Хостинг (GitHub Pages)
Сайт размещён на GitHub Pages (GitHub, Inc.). Когда вы открываете страницу, браузер подключается к серверам GitHub, и они получают ваш IP-адрес и обычные сведения о запросе: адрес страницы, время и тип браузера. GitHub в целях безопасности записывает IP-адреса посетителей; см. [общее заявление GitHub о конфиденциальности]({GITHUB_PRIVACY}). Эти записи нам не передаются.
## Проверка сертификата
Страница /certificate/ показывает сертификат о прохождении из приложения PetroGram. Браузер запрашивает этот один сертификат по номеру в адресе страницы у сервера PetroGram: у серверной функции certificateLookup в Google Firebase (Cloud Functions, регион Google europe-west1 в Бельгии; europe-west1-petrogram-9bc6a.cloudfunctions.net), поэтому Google получает ваш IP-адрес и этот номер. Сервер читает сертификат из базы данных приложения (Cloud Firestore) и возвращает только то, что показывает страница: имя, результат, дату и номер. Чтобы предотвратить злоупотребления, сервер считает запросы с каждого IP-адреса и хранит адрес только в виде хеша (кода, по которому адрес нельзя восстановить). Страница ничего не записывает. Что содержит сертификат и кто может его видеть, объясняется в [политике конфиденциальности PetroGram](/petrogram/privacy/) (раздел 6h).
## Электронная почта
Адреса электронной почты на сайте — это ссылки, которые открывают ваше почтовое приложение; щелчок также копирует адрес, чтобы его можно было вставить, если почтовое приложение не откроется. Если вы нам пишете, мы получаем ваше сообщение и адрес почты и используем их только для ответа вам.
## Приложения
У каждого приложения своя политика конфиденциальности, где сказано, что приложение хранит и отправляет:
{{APPS}}
## Правовое основание и ваши права
Сайт работает на основании нашего законного интереса в том, чтобы предоставлять его и обеспечивать его безопасность (статья 6(1)(f) GDPR). В зависимости от того, где вы живёте (например, по GDPR), у вас может быть право получить доступ к персональным данным о вас, исправить или удалить их, возразить против их использования и подать жалобу в орган по защите данных. Чтобы воспользоваться этими правами, напишите нам.
## Изменения
Мы обновляем это уведомление, когда меняется то, что загружает сайт. Дата вверху показывает последнюю версию.
## Контакты
Vatani Tech (Fardin Vatani), Баку, Азербайджан. Электронная почта: {{MAIL}}''',
}
assert set(SITE_PRIVACY) == set(LANGS), 'site_privacy_texts.py: a language is missing'
