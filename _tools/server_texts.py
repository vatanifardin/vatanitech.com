# PetroGram's server (7 December 2026). Since version 1.3.0 parts of the app
# work through PetroGram's own server code (Google Cloud Functions for
# Firebase), described in section 6j of the app's docs/PRIVACY_ADDITIONS.md.
# The summary and sections 3, 8 and 10 of the policy (privacy_texts.py) were
# written before it, and section 3 said that the app asks the EIA itself. The
# pairs below make them say both: what the older app does and what 1.3.0
# does. They are PetroGram's only: build.py applies them to PetroGram's policy
# after policy(), so OreGram (no server) never gets them, and only when the
# app's docs have a section 6j in every language.
#
# The policy now has a date of its own, PG_PRIV_DATE (the day it was
# published); OreGram keeps PRIV_DAY (georulers_texts.py, GEO_DAY).
#
# Each pair is (a text found exactly once in that language's policy, the
# text that replaces it); the build stops if one is not found.

PG_PRIV_DATE = {
    'en': '7 December 2026', 'az': '7 dekabr 2026', 'ru': '7 декабря 2026 г.',
    'ar': '7 ديسمبر 2026', 'es': '7 de diciembre de 2026', 'fr': '7 décembre 2026',
    'zh': '2026 年 12 月 7 日',
}
PG_OLD_DATE = {
    'en': f'{PRIV_DAY} November 2026', 'az': f'{PRIV_DAY} noyabr 2026', 'ru': f'{PRIV_DAY} ноября 2026 г.',
    'ar': f'{PRIV_DAY} نوفمبر 2026', 'es': f'{PRIV_DAY} de noviembre de 2026', 'fr': f'{PRIV_DAY} novembre 2026',
    'zh': f'2026 年 11 月 {PRIV_DAY} 日',
}


def _last_item(l):
    """The last item that privacy_texts.py adds to section 3 ("Messages to us")."""
    return PRIV[l]['bullet3'].rsplit('\n    ', 1)[1]


PG_SERVER = {
'en': [
    # the summary
    ('you can turn them off in Settings → Privacy (sections 6c, 6d). ',
     'you can turn them off in Settings → Privacy (sections 6c, 6d). Since version 1.3.0, market prices, purchase checks, the scoreboard and the certificate exam go through our own server (Google Cloud Functions for Firebase, in the European Union), which the app reaches with an anonymous user number, or with your account for the scoreboard and the exam; from that version on, the scoreboard name is chosen by the app, not typed by you (section 6j). '),
    # section 3
    ('published at eia.gov.</li>',
     'published at eia.gov. Since version 1.3.0 the app no longer contacts the EIA: it asks our server, which fetches the prices and sends nothing about you to the EIA (section 6j).</li>'),
    ('and whether you own it (section 5).</li>',
     'and whether you own it (section 5). Since version 1.3.0, after you buy or restore a purchase, the app also sends the store\'s proof of purchase to our server, which checks it with Apple or Google (section 6j).</li>'),
    (_last_item('en'),
     _last_item('en') + '\n    <li><strong>Our server.</strong> Since version 1.3.0, market prices, purchase checks, the scoreboard and the certificate exam work through our own server code, which the app reaches with an anonymous user number (prices, purchase checks) or with your account (scoreboard, exam) (section 6j).</li>'),
    # section 8
    ('public price data (section 3);</li>',
     'public price data (section 3; since version 1.3.0 fetched by our server, section 6j);</li>'),
    ('<li>PostHog (PostHog Inc., EU Cloud): anonymous usage statistics (section 6d).</li>',
     '<li>PostHog (PostHog Inc., EU Cloud): anonymous usage statistics (section 6d);</li>\n    <li>Google Cloud Functions for Firebase (Google LLC, European Union – Belgium), with Firebase Authentication for the anonymous user number: our server, since version 1.3.0 (section 6j).</li>'),
    # section 10
    (', and crash reports and statistics under a random number (sections 6c, 6d).',
     ', crash reports and statistics under a random number (sections 6c, 6d), and, since version 1.3.0, what our server keeps: purchase checks, ranked runs, exam attempts and usage counters (section 6j).'),
],
'az': [
    ('onları Ayarlar → Məxfilik bölməsində söndürə bilərsiniz (6c, 6d bəndləri). ',
     'onları Ayarlar → Məxfilik bölməsində söndürə bilərsiniz (6c, 6d bəndləri). 1.3.0 versiyasından etibarən bazar qiymətləri, alışların yoxlanması, reytinq və sertifikat imtahanı bizim öz serverimiz (Avropa İttifaqında Google Cloud Functions for Firebase) vasitəsilə işləyir; tətbiq ona anonim istifadəçi nömrəsi ilə (reytinq və imtahan üçün isə hesabınızla) qoşulur; həmin versiyadan reytinqdə göstərilən adı siz yazmırsınız, onu tətbiq seçir (6j bəndi). '),
    ('öz məxfilik siyasətinə uyğun idarə edir.</li>',
     'öz məxfilik siyasətinə uyğun idarə edir. 1.3.0 versiyasından etibarən tətbiq EIA-ya özü müraciət etmir: qiymətləri serverimizdən istəyir, server onları EIA-dan alır və EIA-ya sizin haqqınızda heç nə göndərmir (6j bəndi).</li>'),
    ('onun sizdə olub-olmadığını soruşur (5-ci bənd).</li>',
     'onun sizdə olub-olmadığını soruşur (5-ci bənd). 1.3.0 versiyasından etibarən alış etdikdən və ya alışı bərpa etdikdən sonra tətbiq mağazanın alış sübutunu serverimizə də göndərir, server onu Apple və ya Google ilə yoxlayır (6j bəndi).</li>'),
    (_last_item('az'),
     _last_item('az') + '\n    <li><strong>Serverimiz.</strong> 1.3.0 versiyasından etibarən bazar qiymətləri, alışların yoxlanması, reytinq və sertifikat imtahanı bizim öz server kodumuz vasitəsilə işləyir; tətbiq ona anonim istifadəçi nömrəsi (qiymətlər, alışların yoxlanması) və ya hesabınızla (reytinq, imtahan) qoşulur (6j bəndi).</li>'),
    ('açıq qiymət məlumatları (3-cü bənd);</li>',
     'açıq qiymət məlumatları (3-cü bənd; 1.3.0 versiyasından etibarən onları serverimiz alır, 6j bəndi);</li>'),
    ('<li>PostHog (PostHog Inc., EU Cloud): anonim istifadə statistikası (6d bəndi).</li>',
     '<li>PostHog (PostHog Inc., EU Cloud): anonim istifadə statistikası (6d bəndi);</li>\n    <li>Google Cloud Functions for Firebase (Google LLC, Avropa İttifaqı – Belçika), anonim istifadəçi nömrəsi üçün Firebase Authentication ilə: 1.3.0 versiyasından etibarən serverimiz (6j bəndi).</li>'),
    (', həmçinin təsadüfi nömrə ilə göndərilən xəta hesabatları və statistika (6c, 6d bəndləri).',
     ', təsadüfi nömrə ilə göndərilən xəta hesabatları və statistika (6c, 6d bəndləri), həmçinin 1.3.0 versiyasından etibarən serverimizin saxladıqları: alışların yoxlanması, reytinq cəhdləri, imtahan cəhdləri və istifadə sayğacları (6j bəndi).'),
],
'ru': [
    ('их можно отключить в разделе Настройки → Конфиденциальность (разделы 6c, 6d). ',
     'их можно отключить в разделе Настройки → Конфиденциальность (разделы 6c, 6d). Начиная с версии 1.3.0 рыночные цены, проверка покупок, рейтинг и экзамен на сертификат работают через наш собственный сервер (Google Cloud Functions for Firebase в Евросоюзе), к которому приложение обращается под анонимным номером пользователя (для рейтинга и экзамена — через ваш аккаунт); с этой версии имя в рейтинге выбирает приложение, а не вы (раздел 6j). '),
    ('опубликованной на eia.gov.</li>',
     'опубликованной на eia.gov. Начиная с версии 1.3.0 приложение само не обращается к EIA: оно запрашивает цены у нашего сервера, который получает их от EIA и ничего не передаёт EIA о вас (раздел 6j).</li>'),
    ('есть ли у вас эта покупка (раздел 5).</li>',
     'есть ли у вас эта покупка (раздел 5). Начиная с версии 1.3.0 после покупки или её восстановления приложение также отправляет подтверждение покупки из магазина на наш сервер, который проверяет его у Apple или Google (раздел 6j).</li>'),
    (_last_item('ru'),
     _last_item('ru') + '\n    <li><strong>Наш сервер.</strong> Начиная с версии 1.3.0 рыночные цены, проверка покупок, рейтинг и экзамен на сертификат работают через код нашего собственного сервера; приложение обращается к нему под анонимным номером пользователя (цены, проверка покупок) или через ваш аккаунт (рейтинг, экзамен) (раздел 6j).</li>'),
    ('общедоступные данные о ценах (раздел 3);</li>',
     'общедоступные данные о ценах (раздел 3; начиная с версии 1.3.0 их получает наш сервер, раздел 6j);</li>'),
    ('<li>PostHog (PostHog Inc., EU Cloud): анонимная статистика использования (раздел 6d).</li>',
     '<li>PostHog (PostHog Inc., EU Cloud): анонимная статистика использования (раздел 6d);</li>\n    <li>Google Cloud Functions for Firebase (Google LLC, Евросоюз – Бельгия), вместе с Firebase Authentication для анонимного номера пользователя: наш сервер (с версии 1.3.0; раздел 6j).</li>'),
    (', а также отчёты о сбоях и статистика под случайным номером (разделы 6c, 6d).',
     ', отчёты о сбоях и статистика под случайным номером (разделы 6c, 6d), а также, начиная с версии 1.3.0, то, что хранит наш сервер: проверки покупок, рейтинговые попытки, попытки сдачи экзамена и счётчики использования (раздел 6j).'),
],
'ar': [
    ('ويمكنك إيقافها من الإعدادات ← الخصوصية (البندان 6ج و6د). ',
     'ويمكنك إيقافها من الإعدادات ← الخصوصية (البندان 6ج و6د). ومنذ الإصدار 1.3.0 تمرّ أسعار السوق والتحقق من المشتريات ولوحة المتصدرين وامتحان الشهادة عبر خادمنا الخاص (Google Cloud Functions for Firebase في الاتحاد الأوروبي)، ويتصل به التطبيق برقم مستخدم مجهول (وبحسابك للوحة المتصدرين وامتحان الشهادة)، ومنذ ذلك الإصدار يختار التطبيق الاسم الذي يظهر لك في لوحة المتصدرين بدلًا من أن تكتبه (البند 6ي). '),
    ('المنشورة على eia.gov.</li>',
     'المنشورة على eia.gov. ومنذ الإصدار 1.3.0 لا يتصل التطبيق بـ EIA بنفسه، بل يطلب الأسعار من خادمنا الذي يجلبها من EIA ولا يرسل إليها أي شيء عنك (البند 6ي).</li>'),
    ('وما إذا كنت تملكه (البند 5).</li>',
     'وما إذا كنت تملكه (البند 5). ومنذ الإصدار 1.3.0، بعد الشراء أو استعادته، يرسل التطبيق أيضًا إثبات الشراء من المتجر إلى خادمنا الذي يتحقق منه لدى Apple أو Google (البند 6ي).</li>'),
    (_last_item('ar'),
     _last_item('ar') + '\n    <li><strong>خادمنا.</strong> منذ الإصدار 1.3.0 تعمل أسعار السوق والتحقق من المشتريات ولوحة المتصدرين وامتحان الشهادة عبر شيفرة خادمنا الخاص، ويتصل به التطبيق برقم مستخدم مجهول (للأسعار والتحقق من المشتريات) أو بحسابك (للوحة المتصدرين وامتحان الشهادة) (البند 6ي).</li>'),
    ('بيانات أسعار عامة (البند 3)؛</li>',
     'بيانات أسعار عامة (البند 3؛ ومنذ الإصدار 1.3.0 يجلبها خادمنا، البند 6ي)؛</li>'),
    ('<li>PostHog (من PostHog Inc.، EU Cloud): إحصاءات استخدام مجهولة الهوية (البند 6د).</li>',
     '<li>PostHog (من PostHog Inc.، EU Cloud): إحصاءات استخدام مجهولة الهوية (البند 6د)؛</li>\n    <li>Google Cloud Functions for Firebase (من Google LLC، الاتحاد الأوروبي – بلجيكا)، مع Firebase Authentication لرقم المستخدم المجهول: خادمنا منذ الإصدار 1.3.0 (البند 6ي).</li>'),
    ('، وتقارير الأعطال والإحصاءات تحت رقم عشوائي (البندان 6ج و6د).',
     '، وتقارير الأعطال والإحصاءات تحت رقم عشوائي (البندان 6ج و6د)، ومنذ الإصدار 1.3.0 ما يحتفظ به خادمنا: عمليات التحقق من المشتريات والمحاولات المصنّفة ومحاولات امتحان الشهادة وعدّادات الاستخدام (البند 6ي).'),
],
'es': [
    ('y puedes desactivarlos en Ajustes → Privacidad (secciones 6c, 6d). ',
     'y puedes desactivarlos en Ajustes → Privacidad (secciones 6c, 6d). Desde la versión 1.3.0, los precios del mercado, la comprobación de compras, la clasificación y el examen del certificado pasan por nuestro propio servidor (Google Cloud Functions for Firebase, en la Unión Europea), al que la app se conecta con un número de usuario anónimo (o con tu cuenta, para la clasificación y el examen); desde esa versión, el nombre que aparece en la clasificación lo elige la app (sección 6j). '),
    ('publicada en eia.gov.</li>',
     'publicada en eia.gov. Desde la versión 1.3.0 la aplicación ya no contacta con la EIA: pide los precios a nuestro servidor, que los obtiene de la EIA sin enviarle nada sobre ti (sección 6j).</li>'),
    ('y si ya lo tienes (sección 5).</li>',
     'y si ya lo tienes (sección 5). Desde la versión 1.3.0, después de comprar o restaurar una compra, la aplicación también envía el comprobante de compra de la tienda a nuestro servidor, que lo verifica con Apple o Google (sección 6j).</li>'),
    (_last_item('es'),
     _last_item('es') + '\n    <li><strong>Nuestro servidor.</strong> Desde la versión 1.3.0, los precios del mercado, la comprobación de compras, la clasificación y el examen del certificado funcionan a través del código de nuestro propio servidor, al que la app se conecta con un número de usuario anónimo (precios, comprobación de compras) o con tu cuenta (clasificación, examen) (sección 6j).</li>'),
    ('datos públicos de precios (sección 3);</li>',
     'datos públicos de precios (sección 3; desde la versión 1.3.0 los obtiene nuestro servidor, sección 6j);</li>'),
    ('<li>PostHog (PostHog Inc., EU Cloud): estadísticas de uso anónimas (sección 6d).</li>',
     '<li>PostHog (PostHog Inc., EU Cloud): estadísticas de uso anónimas (sección 6d);</li>\n    <li>Google Cloud Functions for Firebase (Google LLC, Unión Europea – Bélgica), con Firebase Authentication para el número de usuario anónimo: nuestro servidor desde la versión 1.3.0 (sección 6j).</li>'),
    (' y los informes de fallos y las estadísticas con un número aleatorio (secciones 6c, 6d).',
     ', los informes de fallos y las estadísticas con un número aleatorio (secciones 6c, 6d) y, desde la versión 1.3.0, lo que guarda nuestro servidor: comprobaciones de compras, partidas clasificatorias, intentos de examen y contadores de uso (sección 6j).'),
],
'fr': [
    ('et vous pouvez les désactiver dans Paramètres → Confidentialité (sections 6c, 6d). ',
     'et vous pouvez les désactiver dans Paramètres → Confidentialité (sections 6c, 6d). Depuis la version 1.3.0, les prix du marché, la vérification des achats, le classement et l’examen du certificat passent par notre propre serveur (Google Cloud Functions for Firebase, dans l’Union européenne), auquel l’app se connecte avec un numéro d’utilisateur anonyme (ou avec votre compte, pour le classement et l’examen) ; depuis cette version, le nom affiché au classement est choisi par l’app (section 6j). '),
    ('publiée sur eia.gov.</li>',
     'publiée sur eia.gov. Depuis la version 1.3.0, l’application ne contacte plus l’EIA elle-même : elle demande les prix à notre serveur, qui les obtient de l’EIA sans lui envoyer quoi que ce soit vous concernant (section 6j).</li>'),
    ('et si vous l’avez déjà (section 5).</li>',
     'et si vous l’avez déjà (section 5). Depuis la version 1.3.0, après un achat ou la restauration d’un achat, l’application envoie aussi la preuve d’achat du store à notre serveur, qui la vérifie auprès d’Apple ou de Google (section 6j).</li>'),
    (_last_item('fr'),
     _last_item('fr') + '\n    <li><strong>Notre serveur.</strong> Depuis la version 1.3.0, les prix du marché, la vérification des achats, le classement et l’examen du certificat passent par le code de notre propre serveur, auquel l’app se connecte avec un numéro d’utilisateur anonyme (prix, vérification des achats) ou avec votre compte (classement, examen) (section 6j).</li>'),
    ('données de prix publiques (section 3) ;</li>',
     'données de prix publiques (section 3 ; depuis la version 1.3.0, obtenues par notre serveur, section 6j) ;</li>'),
    ('<li>PostHog (PostHog Inc., EU Cloud) : statistiques d’utilisation anonymes (section 6d).</li>',
     '<li>PostHog (PostHog Inc., EU Cloud) : statistiques d’utilisation anonymes (section 6d) ;</li>\n    <li>Google Cloud Functions for Firebase (Google LLC, Union européenne – Belgique), avec Firebase Authentication pour le numéro d’utilisateur anonyme : notre serveur depuis la version 1.3.0 (section 6j).</li>'),
    (', ainsi que les rapports de plantage et les statistiques sous un numéro aléatoire (sections 6c, 6d).',
     ', les rapports de plantage et les statistiques sous un numéro aléatoire (sections 6c, 6d), ainsi que, depuis la version 1.3.0, ce que conserve notre serveur : vérifications d’achats, parties classées, tentatives d’examen et compteurs d’utilisation (section 6j).'),
],
'zh': [
    ('您可以在“设置 → 隐私”中关闭它们（见第 6c、6d 节）。',
     '您可以在“设置 → 隐私”中关闭它们（见第 6c、6d 节）。从 1.3.0 版起，市场价格、购买核验、排行榜和证书考试通过我们自己的服务器（位于欧盟的 Google Cloud Functions for Firebase）进行，应用以一个匿名用户编号（排行榜和证书考试则用您的账号）连接该服务器；从该版本起，排行榜上的名称由应用选定，而非由您输入（见第 6j 节）。'),
    ('依据其在 eia.gov 上公布的隐私政策处理该地址。</li>',
     '依据其在 eia.gov 上公布的隐私政策处理该地址。从 1.3.0 版起，应用不再自己连接 EIA，而是向我们的服务器请求价格；服务器从 EIA 获取价格，不会向 EIA 发送任何关于您的信息（见第 6j 节）。</li>'),
    ('以及您是否已拥有它（见第 5 节）。</li>',
     '以及您是否已拥有它（见第 5 节）。从 1.3.0 版起，在您购买或恢复购买后，应用还会把商店的购买凭证发送到我们的服务器，由服务器向 Apple 或 Google 核实（见第 6j 节）。</li>'),
    ('我们在那里阅读（见第 6g 节）。</li>',
     '我们在那里阅读（见第 6g 节）。</li>\n    <li><strong>我们的服务器。</strong>从 1.3.0 版起，市场价格、购买核验、排行榜和证书考试通过我们自己的服务器代码运行；应用以匿名用户编号（价格、购买核验）或您的账号（排行榜、考试）连接该服务器（见第 6j 节）。</li>'),
    ('公开价格数据（见第 3 节）；</li>',
     '公开价格数据（见第 3 节；从 1.3.0 版起由我们的服务器获取，见第 6j 节）；</li>'),
    ('<li>PostHog（PostHog Inc.，EU Cloud）：匿名使用统计（见第 6d 节）。</li>',
     '<li>PostHog（PostHog Inc.，EU Cloud）：匿名使用统计（见第 6d 节）；</li>\n    <li>Google Cloud Functions for Firebase（Google LLC，欧盟 – 比利时），以及用于匿名用户编号的 Firebase Authentication：我们的服务器（从 1.3.0 版起，见第 6j 节）。</li>'),
    ('，以及以随机编号发送的崩溃报告和统计（见第 6c、6d 节）。',
     '、以随机编号发送的崩溃报告和统计（见第 6c、6d 节），以及从 1.3.0 版起我们的服务器保存的数据：购买核验、排名测验、证书考试记录和使用计数器（见第 6j 节）。'),
],
}
for _l in PG_SERVER:
    PG_SERVER[_l].insert(0, (PG_OLD_DATE[_l], PG_PRIV_DATE[_l]))
assert list(PG_SERVER) == list(DOC_LANGS), 'server_texts.py: one list per language, in the order of DOC_LANGS'
assert all(len(v) == len(PG_SERVER['en']) for v in PG_SERVER.values()), 'server_texts.py: the same changes in every language'
