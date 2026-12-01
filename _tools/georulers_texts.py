# OreGram (26 November 2026): its privacy policy, page for deleting an
# account and terms of use, /oregram/privacy/, /oregram/delete-account/ and
# /oregram/terms/. (Until 29 November 2026 Geo-Rulers had the same pages,
# hence the name of this file and of its rows GEO_...; Geo-Rulers is now the
# tool app, with texts of its own in solo_texts_more.py and no account.)
#
# OreGram is a sister app of PetroGram with the same code and the same
# kinds of outside services (it is the reference app that Geo-Rulers was).
# So its pages are PetroGram's pages with:
#   - the name of the app and the date;
#   - sections 6b to 6g read from the app's own folder
#     (docs/ACCOUNT_SETUP.md part 3 and docs/PRIVACY_ADDITIONS.md);
#   - the differences listed here, in all seven languages. They are written
#     with the name Geo-Rulers, which becomes OreGram.
#
# What differs from PetroGram's policy, and why:
#   - what the app is about (geology and mining, not oil and gas): sections 1, 9;
#   - prices: no EIA. The app downloads one small file of monthly metal and
#     mineral prices from this website (GitHub Pages) about once a week:
#     sections 1, 3 and 8;
#   - no App Check (29 November 2026): PetroGram's item of section 3 and
#     service of section 8 are taken out (below GEO_PRIV).
# Since 25 November 2026 PetroGram's policy itself names the update check
# (Firebase Remote Config) and says in section 2 when the data on the phone
# is sent, so those texts are no longer changed here.
#
# build.py runs this file after delete_texts.py. Every pair below is
# (PetroGram's text with the name already changed, the mining app's text);
# the build stops if a text is not found exactly once, so a change in
# PetroGram's policy cannot silently break this one.

GEO_DAY = 29               # November 2026: the date of OreGram's privacy policy (its delete page has PetroGram's, DEL_DAY)

# How each language writes a date of November 2026.
GEO_DATE = {
    'en': '{} November 2026', 'az': '{} noyabr 2026', 'ru': '{} ноября 2026 г.',
    'ar': '{} نوفمبر 2026', 'es': '{} de noviembre de 2026', 'fr': '{} novembre 2026',
    'zh': '2026 年 11 月 {} 日',
}


def name_grammar(text, l, name):
    """What changes around a name that starts with a vowel (OreGram):
    French writes "d’OreGram", not "de OreGram"; English "an", not "a"."""
    if name[0] not in 'AEIOU':
        return text
    if l == 'fr':
        text = text.replace(f'de {name}', f'd’{name}')
    if l == 'en':
        text = text.replace(f' a {name}', f' an {name}').replace(f'A {name}', f'An {name}')
    return text


def geo_adapt(sec, pairs, l, day, name, to=GEO_DAY):
    """PetroGram's section in language l, turned into the mining app's: its
    name, the date (day is the day of November on PetroGram's page, to the
    day on the app's page) and the pairs (written with the name Geo-Rulers,
    which becomes the app's name). Azerbaijani endings stay as they are:
    PetroGram-ı, -dan suit OreGram too."""
    assert 'PetroGram' in sec, l
    sec = name_grammar(sec.replace('PetroGram', name), l, name)
    pairs = [(x.replace('Geo-Rulers', name), y.replace('Geo-Rulers', name)) for x, y in pairs]
    for x, y in [(GEO_DATE[l].format(day), GEO_DATE[l].format(to))] + pairs:
        assert sec.count(x) == 1, ('georulers_texts.py', l, x[:60], sec.count(x))
        sec = sec.replace(x, y)
    return sec


# The page for deleting an account needs only the name and the date.
GEO_DELETE = {}

GEO_PRIV = {
'en': [
  # 1. what the app is
  ('a reference and learning app for the oil and gas industry,', 'a reference and learning app for geology and mining,'),
  # 1. prices: a file from our own website, not the EIA
  ('The Market page downloads public price data from the U.S. Energy Information Administration (EIA).', 'The Market page downloads one small file of public price data from our own website.'),
  # 3. prices
  ('<li><strong>Market prices.</strong> When you open the Market page, the app downloads public price data from the EIA at api.eia.gov. The request contains only the list of prices requested and the app\'s access key. It contains no personal data and nothing you have typed. As with any internet connection, the EIA\'s servers receive your device\'s IP address; the EIA handles it under its own privacy policy, published at eia.gov.</li>',
   '<li><strong>Market prices.</strong> The prices on the Market page are monthly averages of metal and mineral prices; a copy is built into the app. When you open the Market page, about once a week the app downloads a newer copy of this one small file from our own website, which is hosted by GitHub Pages (GitHub, Inc.). The request contains no access key, no personal data and nothing you have typed. As with any internet connection, the servers of the host, GitHub, receive your device\'s IP address; GitHub handles it under its own privacy statement, published at docs.github.com.</li>'),
  # 8. the list of services
  ('<li>U.S. Energy Information Administration (EIA): public price data (section 3);</li>', '<li>GitHub Pages (GitHub, Inc.): hosting of our website, from which the price file is downloaded (section 3);</li>'),
  # 9. who the app is for
  ('professionals and students of the oil and gas industry,', 'professionals and students of geology and mining,'),
],
'az': [
  ('Geo-Rulers neft-qaz sənayesi üçün Android və iPhone-da işləyən', 'Geo-Rulers geologiya və dağ-mədən işi üçün Android və iPhone-da işləyən'),
  ('«Bazar» səhifəsi ABŞ Energetika İnformasiya İdarəsindən (EIA) açıq qiymət məlumatlarını yükləyir.', '«Bazar» səhifəsi açıq qiymət məlumatları olan kiçik bir faylı öz saytımızdan yükləyir.'),
  ('<li><strong>Bazar qiymətləri.</strong> «Bazar» səhifəsini açdıqda tətbiq EIA-dan (api.eia.gov) açıq qiymət məlumatlarını yükləyir. Sorğuda yalnız tələb olunan qiymətlərin siyahısı və tətbiqin giriş açarı olur; şəxsi məlumat və yazdığınız heç nə yoxdur. Hər internet bağlantısında olduğu kimi, EIA serverləri cihazınızın IP ünvanını görür; EIA onu eia.gov saytında dərc olunmuş öz məxfilik siyasətinə uyğun idarə edir.</li>',
   '<li><strong>Bazar qiymətləri.</strong> «Bazar» səhifəsindəki qiymətlər metalların və mineralların aylıq orta qiymətləridir; onların bir nüsxəsi tətbiqin içindədir. «Bazar» səhifəsini açdıqda tətbiq təxminən həftədə bir dəfə bu kiçik faylın daha yeni nüsxəsini GitHub Pages-də (GitHub, Inc.) yerləşən öz saytımızdan yükləyir. Sorğuda giriş açarı, şəxsi məlumat və yazdığınız heç nə yoxdur. Hər internet bağlantısında olduğu kimi, saytı yerləşdirən GitHub-ın serverləri cihazınızın IP ünvanını görür; GitHub onu docs.github.com saytında dərc olunmuş öz məxfilik bəyanatına uyğun idarə edir.</li>'),
  ('<li>ABŞ Energetika İnformasiya İdarəsi (EIA): açıq qiymət məlumatları (3-cü bənd);</li>', '<li>GitHub Pages (GitHub, Inc.): qiymət faylının yükləndiyi saytımızın yerləşdirilməsi (3-cü bənd);</li>'),
  ('Tətbiq neft-qaz sənayesinin mütəxəssisləri və tələbələri üçündür,', 'Tətbiq geologiya və dağ-mədən işi üzrə mütəxəssislər və tələbələr üçündür,'),
],
'ru': [
  ('справочное и обучающее приложение для нефтегазовой отрасли для Android и iPhone.', 'справочное и обучающее приложение по геологии и горному делу для Android и iPhone.'),
  ('Страница «Рынок» загружает общедоступные данные о ценах Управления энергетической информации США (EIA).', 'Страница «Рынок» загружает один небольшой файл с общедоступными данными о ценах с нашего собственного сайта.'),
  ('<li><strong>Рыночные цены.</strong> Когда вы открываете страницу «Рынок», приложение загружает общедоступные данные о ценах EIA с api.eia.gov. Запрос содержит только список запрашиваемых цен и ключ доступа приложения — никаких персональных данных и ничего из того, что вы ввели. Как и при любом подключении к интернету, серверы EIA получают IP-адрес вашего устройства; EIA обрабатывает его согласно своей политике конфиденциальности, опубликованной на eia.gov.</li>',
   '<li><strong>Рыночные цены.</strong> Цены на странице «Рынок» — это среднемесячные цены на металлы и минеральное сырьё; их копия встроена в приложение. Когда вы открываете страницу «Рынок», приложение примерно раз в неделю загружает более новую копию этого небольшого файла с нашего собственного сайта, размещённого на GitHub Pages (GitHub, Inc.). Запрос не содержит ни ключа доступа, ни персональных данных, ни чего-либо из того, что вы ввели. Как и при любом подключении к интернету, серверы GitHub, на которых размещён сайт, получают IP-адрес вашего устройства; GitHub обрабатывает его согласно своему заявлению о конфиденциальности, опубликованному на docs.github.com.</li>'),
  ('<li>Управление энергетической информации США (EIA): общедоступные данные о ценах (раздел 3);</li>', '<li>GitHub Pages (GitHub, Inc.): размещение нашего сайта, с которого загружается файл с ценами (раздел 3);</li>'),
  ('для специалистов и студентов нефтегазовой отрасли и не рассчитано', 'для специалистов и студентов в области геологии и горного дела и не рассчитано'),
],
'ar': [
  ('تطبيق مرجعي وتعليمي لصناعة النفط والغاز على Android وiPhone.', 'تطبيق مرجعي وتعليمي في الجيولوجيا والتعدين على Android وiPhone.'),
  ('وتنزّل صفحة السوق بيانات أسعار عامة من إدارة معلومات الطاقة الأمريكية (EIA).', 'وتنزّل صفحة السوق ملفًا صغيرًا واحدًا لبيانات أسعار عامة من موقعنا الخاص.'),
  ('<li><strong>أسعار السوق.</strong> عند فتح صفحة «السوق» يحمّل التطبيق بيانات أسعار عامة من EIA عبر api.eia.gov. يحتوي الطلب فقط على قائمة الأسعار المطلوبة ومفتاح الوصول الخاص بالتطبيق، ولا يحتوي على أي بيانات شخصية أو أي شيء كتبته. وكما في أي اتصال بالإنترنت، تتلقى خوادم EIA عنوان IP لجهازك، وتتعامل معه وفق سياسة الخصوصية الخاصة بها المنشورة على eia.gov.</li>',
   '<li><strong>أسعار السوق.</strong> الأسعار في صفحة «السوق» هي متوسطات شهرية لأسعار المعادن والخامات المعدنية، وتوجد نسخة منها داخل التطبيق. عند فتح صفحة «السوق» ينزّل التطبيق مرة في الأسبوع تقريبًا نسخة أحدث من هذا الملف الصغير من موقعنا الخاص المستضاف على GitHub Pages (من GitHub, Inc.). لا يحتوي الطلب على مفتاح وصول ولا على أي بيانات شخصية أو أي شيء كتبته. وكما في أي اتصال بالإنترنت، تتلقى خوادم GitHub التي تستضيف الموقع عنوان IP لجهازك، وتتعامل معه GitHub وفق بيان الخصوصية الخاص بها المنشور على docs.github.com.</li>'),
  ('<li>إدارة معلومات الطاقة الأمريكية (EIA): بيانات أسعار عامة (البند 3)؛</li>', '<li>GitHub Pages (من GitHub, Inc.): استضافة موقعنا الذي يُنزَّل منه ملف الأسعار (البند 3)؛</li>'),
  ('التطبيق موجّه للمهنيين والطلاب في قطاع النفط والغاز،', 'التطبيق موجّه للمهنيين والطلاب في مجال الجيولوجيا والتعدين،'),
],
'es': [
  ('una aplicación de consulta y aprendizaje para la industria del petróleo y el gas, para Android y iPhone.', 'una aplicación de consulta y aprendizaje sobre geología y minería, para Android y iPhone.'),
  ('La página Mercado descarga datos públicos de precios de la Administración de Información Energética de EE. UU. (EIA).', 'La página Mercado descarga un pequeño archivo de datos públicos de precios desde nuestro propio sitio web.'),
  ('<li><strong>Precios de mercado.</strong> Cuando abres la página Mercado, la aplicación descarga datos públicos de precios de la EIA desde api.eia.gov. La solicitud solo contiene la lista de precios solicitados y la clave de acceso de la aplicación; no contiene datos personales ni nada de lo que hayas escrito. Como en cualquier conexión a internet, los servidores de la EIA reciben la dirección IP de tu dispositivo, que la EIA trata según su propia política de privacidad, publicada en eia.gov.</li>',
   '<li><strong>Precios de mercado.</strong> Los precios de la página Mercado son promedios mensuales de precios de metales y minerales; la aplicación incluye una copia. Cuando abres la página Mercado, aproximadamente una vez por semana la aplicación descarga una copia más reciente de este pequeño archivo desde nuestro propio sitio web, alojado en GitHub Pages (GitHub, Inc.). La solicitud no contiene ninguna clave de acceso, ni datos personales, ni nada de lo que hayas escrito. Como en cualquier conexión a internet, los servidores de GitHub, que aloja el sitio, reciben la dirección IP de tu dispositivo, que GitHub trata según su propia declaración de privacidad, publicada en docs.github.com.</li>'),
  ('<li>Administración de Información Energética de EE. UU. (EIA): datos públicos de precios (sección 3);</li>',
   '<li>GitHub Pages (GitHub, Inc.): alojamiento de nuestro sitio web, desde el que se descarga el archivo de precios (sección 3);</li>'),
  ('para profesionales y estudiantes de la industria del petróleo y el gas,', 'para profesionales y estudiantes de geología y minería,'),
],
'fr': [
  ('une application de référence et d’apprentissage pour l’industrie pétrolière et gazière, sur Android et iPhone.', 'une application de référence et d’apprentissage sur la géologie et les mines, sur Android et iPhone.'),
  ('La page Marché télécharge des données de prix publiques de l’Energy Information Administration des États-Unis (EIA).', 'La page Marché télécharge un petit fichier de données de prix publiques depuis notre propre site web.'),
  ('<li><strong>Prix du marché.</strong> Lorsque vous ouvrez la page Marché, l’application télécharge des données de prix publiques de l’EIA depuis api.eia.gov. La requête contient uniquement la liste des prix demandés et la clé d’accès de l’application ; elle ne contient aucune donnée personnelle ni rien de ce que vous avez saisi. Comme pour toute connexion internet, les serveurs de l’EIA reçoivent l’adresse IP de votre appareil, que l’EIA traite selon sa propre politique de confidentialité, publiée sur eia.gov.</li>',
   '<li><strong>Prix du marché.</strong> Les prix de la page Marché sont des moyennes mensuelles des prix des métaux et des minéraux ; une copie est intégrée à l’application. Lorsque vous ouvrez la page Marché, l’application télécharge environ une fois par semaine une copie plus récente de ce petit fichier depuis notre propre site web, hébergé par GitHub Pages (GitHub, Inc.). La requête ne contient ni clé d’accès, ni donnée personnelle, ni rien de ce que vous avez saisi. Comme pour toute connexion internet, les serveurs de GitHub, qui héberge le site, reçoivent l’adresse IP de votre appareil, que GitHub traite selon sa propre déclaration de confidentialité, publiée sur docs.github.com.</li>'),
  ('<li>Energy Information Administration des États-Unis (EIA) : données de prix publiques (section 3) ;</li>', '<li>GitHub Pages (GitHub, Inc.) : hébergement de notre site web, d’où le fichier de prix est téléchargé (section 3) ;</li>'),
  ('aux professionnels et aux étudiants de l’industrie pétrolière et gazière,', 'aux professionnels et aux étudiants de la géologie et des mines,'),
],
'zh': [
  ('是一款面向石油天然气行业的参考与学习应用，', '是一款面向地质与采矿领域的参考与学习应用，'),
  ('“市场”页面会从美国能源信息署（EIA）下载公开的价格数据。', '“市场”页面会从我们自己的网站下载一个包含公开价格数据的小文件。'),
  ('<li><strong>市场价格。</strong>当您打开“市场”页面时，应用会从 api.eia.gov 下载 EIA 的公开价格数据。请求中只包含所需的价格列表和应用的访问密钥，不含任何个人数据或您输入的内容。与任何网络连接一样，EIA 的服务器会收到您设备的 IP 地址；EIA 依据其在 eia.gov 上公布的隐私政策处理该地址。</li>',
   '<li><strong>市场价格。</strong>“市场”页面上的价格是金属和矿产品的月平均价格，应用内已附带一份。当您打开“市场”页面时，应用大约每周一次从我们自己的网站下载这个小文件的较新版本；该网站托管在 GitHub Pages（GitHub, Inc.）上。请求中不含访问密钥、任何个人数据或您输入的内容。与任何网络连接一样，托管网站的 GitHub 的服务器会收到您设备的 IP 地址；GitHub 依据其在 docs.github.com 上公布的隐私声明处理该地址。</li>'),
  ('<li>美国能源信息署（EIA）：公开价格数据（见第 3 节）；</li>', '<li>GitHub Pages（GitHub, Inc.）：托管我们的网站，价格文件从该网站下载（见第 3 节）；</li>'),
  ('本应用面向石油天然气行业的从业人员和学生，', '本应用面向地质与采矿领域的从业人员和学生，'),
],
}
# 29 November 2026: PetroGram's App Check (APP_CHECK in privacy_texts.py, an
# item of section 3 and a service of section 8) is taken out: OreGram has no
# App Check (no lib/app_check.dart). Delete these lines when it gets one.
for _l, _texts in APP_CHECK.items():
    GEO_PRIV[_l] += [('\n    ' + _x.replace('PetroGram', 'Geo-Rulers'), '') for _x in _texts]
assert list(GEO_PRIV) == list(DOC_LANGS), 'georulers_texts.py: one list per language, in the order of DOC_LANGS'
assert all(len(v) == len(GEO_PRIV['en']) for v in GEO_PRIV.values()), 'georulers_texts.py: the same changes in every language'


# The terms of use: PetroGram's terms (terms.json) with the name changed and
# what the OreGram app says differently, in its lib/strings_services.dart
# and lib/zh/zh_services.dart: section 1 names mining standards (ISO, JORC,
# NI 43-101), section 3 (market data) names its sources, and the date is
# 25 November 2026 (GEO_TERMS_DAY). (These were the terms of the reference
# app Geo-Rulers; the tool app Geo-Rulers has its own, solo_texts_more.py.)
# Every pair is (PetroGram's text, OreGram's text); the build stops if a
# text is not found exactly once.
GEO_TERMS = {
'en': [('Prices and rig counts come from public sources (U.S. EIA, Baker Hughes)',
        'Prices and counts of mines and quarries come from public sources (World Bank, USGS, EIA, MSHA)')],
'az': [('Qiymətlər və qazma qurğularının sayı açıq mənbələrdən (ABŞ EIA, Baker Hughes)',
        'Qiymətlər və mədən və karxanaların sayı açıq mənbələrdən (Dünya Bankı, USGS, EIA, MSHA)')],
'ru': [('Цены и число буровых установок берутся из открытых источников (EIA США, Baker Hughes)',
        'Цены и число шахт и карьеров берутся из открытых источников (Всемирный банк, USGS, EIA, MSHA)')],
'ar': [('تأتي الأسعار وأعداد الحفارات من مصادر عامة (EIA الأمريكية، Baker Hughes)',
        'تأتي الأسعار وأعداد المناجم والمحاجر من مصادر عامة (البنك الدولي، USGS، EIA، MSHA)')],
'es': [('Los precios y el número de equipos de perforación proceden de fuentes públicas (EIA de EE. UU., Baker Hughes)',
        'Los precios y el número de minas y canteras proceden de fuentes públicas (Banco Mundial, USGS, EIA, MSHA)')],
'fr': [('Les prix et le nombre d’appareils de forage proviennent de sources publiques (EIA américaine, Baker Hughes)',
        'Les prix et le nombre de mines et de carrières proviennent de sources publiques (Banque mondiale, USGS, EIA, MSHA)')],
'zh': [('价格和钻机数量来自公开来源（美国 EIA、Baker Hughes）',
        '价格以及矿山和采石场数量来自公开来源（世界银行、USGS、EIA、MSHA）')],
}
assert list(GEO_TERMS) == list(DOC_LANGS), 'georulers_texts.py: one list of terms changes per language, in the order of DOC_LANGS'

# PetroGram's terms changed on 1 December 2026 (section 4: no tolerance for
# offensive names, reports reviewed within 24 hours; asked by Apple). OreGram's
# app has not changed, so its page keeps the old section 4 (GEO_TM_4) and its
# own date. When OreGram's app takes the new section 4, delete these.
PETRO_TERMS_DATE = {
    'en': '1 December 2026',
    'az': '1 dekabr 2026',
    'ru': '1 декабря 2026 г.',
    'ar': '1 ديسمبر 2026',
    'es': '1 de diciembre de 2026',
    'fr': '1er décembre 2026',
    'zh': '2026 年 12 月 1 日',
}
PETRO_TM_4 = {
    'en': 'The account and the scoreboard are optional. Choose a respectful name. There is no tolerance for offensive or abusive names: anyone can report them, we review reports within 24 hours, remove the name and can take the person off the scoreboard. The blue check mark only shows that a company email address was confirmed, not a job or a qualification. You can delete your account at any time in the app.',
    'az': 'Hesab və reytinq cədvəli istəyə bağlıdır. Hörmətli ad seçin. Təhqiredici və ya kobud adlara yol verilmir: hər kəs onlar barədə şikayət edə bilər, şikayətləri 24 saat ərzində yoxlayırıq, adı silirik və şəxsi reytinqdən çıxara bilərik. Mavi təsdiq nişanı yalnız şirkət e-poçt ünvanının təsdiq edildiyini göstərir, vəzifəni və ya ixtisası deyil. Hesabınızı istənilən vaxt tətbiqdə silə bilərsiniz.',
    'ru': 'Аккаунт и таблица лидеров необязательны. Выберите уважительное имя. Оскорбительные и грубые имена недопустимы: на них может пожаловаться любой, мы проверяем жалобы в течение 24 часов, удаляем имя и можем исключить автора из рейтинга. Синяя галочка лишь показывает, что корпоративный адрес почты подтверждён, а не должность или квалификацию. Вы можете удалить аккаунт в приложении в любой момент.',
    'ar': 'الحساب ولوحة المتصدرين اختياريان. اختر اسمًا لائقًا. لا تسامح مع الأسماء المسيئة أو البذيئة: يمكن لأي شخص الإبلاغ عنها، ونراجع البلاغات خلال 24 ساعة، ونحذف الاسم ويمكننا إزالة صاحبه من لوحة المتصدرين. علامة التوثيق الزرقاء تعني فقط أن عنوان بريد الشركة قد تم تأكيده، وليست دليلًا على وظيفة أو مؤهل. يمكنك حذف حسابك في أي وقت من داخل التطبيق.',
    'es': 'La cuenta y la clasificación son opcionales. Elige un nombre respetuoso. No se tolera ningún nombre ofensivo o abusivo: cualquiera puede denunciarlo, revisamos las denuncias en 24 horas, eliminamos el nombre y podemos retirar a la persona de la clasificación. La insignia azul solo indica que se confirmó un correo de empresa, no un puesto ni una cualificación. Puedes eliminar tu cuenta en cualquier momento desde la app.',
    'fr': 'Le compte et le classement sont facultatifs. Choisissez un nom respectueux. Aucun nom offensant ou injurieux n’est toléré : chacun peut le signaler, nous examinons les signalements sous 24 heures, supprimons le nom et pouvons retirer la personne du classement. Le badge bleu indique seulement qu’une adresse e-mail d’entreprise a été confirmée, pas un poste ni une qualification. Vous pouvez supprimer votre compte à tout moment dans l’app.',
    'zh': '账号和排行榜都是可选的。请选择一个得体的名字。我们对冒犯性或侮辱性的名字零容忍：任何人都可以举报，我们会在 24 小时内处理举报、删除该名字，并可将该用户移出排行榜。蓝色认证标记只表示公司邮箱已验证，不代表职位或资质。你可以随时在应用中删除账号。',
}
GEO_TM_4 = {
    'en': 'The account and the scoreboard are optional. Choose a respectful name; offensive names can be reported and removed. The blue check mark only shows that a company email address was confirmed, not a job or a qualification. You can delete your account at any time in the app.',
    'az': 'Hesab və reytinq cədvəli istəyə bağlıdır. Hörmətli ad seçin; təhqiredici adlar barədə şikayət edilə və onlar silinə bilər. Mavi təsdiq nişanı yalnız şirkət e-poçt ünvanının təsdiq edildiyini göstərir, vəzifəni və ya ixtisası deyil. Hesabınızı istənilən vaxt tətbiqdə silə bilərsiniz.',
    'ru': 'Аккаунт и таблица лидеров необязательны. Выберите уважительное имя: на оскорбительные имена можно пожаловаться, и они будут удалены. Синяя галочка лишь показывает, что корпоративный адрес почты подтверждён, а не должность или квалификацию. Вы можете удалить аккаунт в приложении в любой момент.',
    'ar': 'الحساب ولوحة المتصدرين اختياريان. اختر اسمًا لائقًا؛ إذ يمكن الإبلاغ عن الأسماء المسيئة وحذفها. علامة التوثيق الزرقاء تعني فقط أن عنوان بريد الشركة قد تم تأكيده، وليست دليلًا على وظيفة أو مؤهل. يمكنك حذف حسابك في أي وقت من داخل التطبيق.',
    'es': 'La cuenta y la clasificación son opcionales. Elige un nombre respetuoso; los nombres ofensivos pueden denunciarse y eliminarse. La insignia azul solo indica que se confirmó un correo de empresa, no un puesto ni una cualificación. Puedes eliminar tu cuenta en cualquier momento desde la app.',
    'fr': 'Le compte et le classement sont facultatifs. Choisissez un nom respectueux ; les noms offensants peuvent être signalés et supprimés. Le badge bleu indique seulement qu’une adresse e-mail d’entreprise a été confirmée, pas un poste ni une qualification. Vous pouvez supprimer votre compte à tout moment dans l’app.',
    'zh': '账号和排行榜都是可选的。请选择一个得体的名字；冒犯性的名字可被举报并删除。蓝色认证标记只表示公司邮箱已验证，不代表职位或资质。你可以随时在应用中删除账号。',
}

GEO_TERMS_DAY = 25   # November 2026: the date of the app's terms of use
for _l, _std in [('en', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('az', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('ru', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('ar', ('(API، ISO، IWCF…)', '(ISO، JORC، NI 43-101…)')),
                 ('es', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('fr', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('zh', ('（API、ISO、IWCF…）', '（ISO、JORC、NI 43-101…）'))]:
    # section 1: the standards; the date (PetroGram's terms are of 1 December,
    # PETRO_TERMS_DATE; OreGram's stay of 25 November)
    GEO_TERMS[_l] += [_std, (PETRO_TERMS_DATE[_l], GEO_DATE[_l].format(GEO_TERMS_DAY))]
    # section 4: OreGram's app keeps the wording PetroGram had until 1 December
    GEO_TERMS[_l].append((PETRO_TM_4[_l], GEO_TM_4[_l]))
# The app writes "company’s" with a curly apostrophe.
GEO_TERMS['en'].append(("your company's procedures", 'your company’s procedures'))
