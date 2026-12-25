# OreGram (26 November 2026): its page for deleting an account and its terms
# of use, /oregram/delete-account/ and /oregram/terms/. (Until 29 November
# 2026 Geo-Rulers had the same pages, hence the name of this file and of its
# rows GEO_...; Geo-Rulers is now the tool app, with texts of its own in
# solo_texts_more.py and no account.)
#
# OreGram is a sister app of PetroGram with the same code and the same
# kinds of outside services (it is the reference app that Geo-Rulers was).
# So these two pages are PetroGram's pages with the name of the app, the
# date and the differences listed here, in all seven languages. They are
# written with the name Geo-Rulers, which becomes OreGram.
#
# Its privacy policy was made the same way until 24 December 2026. Since
# then it is a text of its own, in the repository "privacy-policies"
# (oregram/privacy.<language>.md): a change in PetroGram's policy no longer
# reaches OreGram's by itself, so look at both when the two apps change the
# same thing.
#
# build.py runs this file after delete_texts.py. Every pair below is
# (PetroGram's text with the name already changed, the mining app's text);
# the build stops if a text is not found exactly once.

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


def geo_adapt(sec, pairs, l, day, name, to):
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


# The page for deleting an account: the name, a date of its own, and one item
# less under "What is not deleted": OreGram has had no crash reports and no
# usage statistics since 19 December 2026 (test/no_tracking_test.dart of the app).
GEO_DELETE_DATE = {
    'en': '24 December 2026', 'az': '24 dekabr 2026', 'ru': '24 декабря 2026 г.', 'ar': '24 ديسمبر 2026',
    'es': '24 de diciembre de 2026', 'fr': '24 décembre 2026', 'zh': '2026 年 12 月 24 日',
}
GEO_DELETE = {_l: [(f"    <li>{_d['keep_items'][2]}</li>\n", ''), (GEO_DATE[_l].format(DEL_DAY), GEO_DELETE_DATE[_l])]
              for _l, _d in DEL.items()}
# Pro (24 December 2026): the purchases that deleting the account leaves alone.
for _l, _pair in {
    'en': ('The "Remove ads" purchase.</strong> It belongs to your Google Play or App Store account, not to your OreGram account. Deleting the account does not change it.',
           'The "Remove ads" and "Pro" purchases.</strong> They belong to your Google Play or App Store account, not to your OreGram account. Deleting the account does not change them.'),
    'az': ('«Reklamı sil» alışı.</strong> O, OreGram hesabınıza yox, Google Play və ya App Store hesabınıza aiddir. Hesabın silinməsi onu dəyişmir.',
           '«Reklamı sil» və «Pro» alışları.</strong> Onlar OreGram hesabınıza yox, Google Play və ya App Store hesabınıza aiddir. Hesabın silinməsi onları dəyişmir.'),
    'ru': ('Покупка «Убрать рекламу».</strong> Она относится к вашему аккаунту Google Play или App Store, а не к аккаунту OreGram. Удаление аккаунта её не затрагивает.',
           'Покупки «Убрать рекламу» и «Pro».</strong> Они относятся к вашему аккаунту Google Play или App Store, а не к аккаунту OreGram. Удаление аккаунта их не затрагивает.'),
    'ar': ('شراء «إزالة الإعلانات».</strong> يتبع حسابك في Google Play أو App Store، وليس حسابك في OreGram. حذف الحساب لا يغيّره.',
           'شراء «إزالة الإعلانات» و«Pro».</strong> تتبع هاتان العمليتان حسابك في Google Play أو App Store، وليس حسابك في OreGram. حذف الحساب لا يغيّرهما.'),
    'es': ('La compra «Quitar anuncios».</strong> Pertenece a tu cuenta de Google Play o del App Store, no a tu cuenta de OreGram. Eliminar la cuenta no la cambia.',
           'Las compras «Quitar anuncios» y «Pro».</strong> Pertenecen a tu cuenta de Google Play o del App Store, no a tu cuenta de OreGram. Eliminar la cuenta no las cambia.'),
    'fr': ('L’achat « Supprimer les pubs ».</strong> Il est lié à votre compte Google Play ou App Store, pas à votre compte OreGram. Supprimer le compte ne le change pas.',
           'Les achats « Supprimer les pubs » et « Pro ».</strong> Ils sont liés à votre compte Google Play ou App Store, pas à votre compte OreGram. Supprimer le compte ne les change pas.'),
    'zh': ('“去除广告”购买。</strong>它属于您的 Google Play 或 App Store 账户，而不属于您的 OreGram 账号。删除账号不会影响它。',
           '“去除广告”和“Pro”购买。</strong>它们属于您的 Google Play 或 App Store 账户，而不属于您的 OreGram 账号。删除账号不会影响它们。'),
}.items():
    GEO_DELETE[_l].append(_pair)


# The terms of use: PetroGram's terms (terms.json) with the name changed and
# what the OreGram app says differently, in its lib/strings_services.dart
# and lib/zh/zh_services.dart: section 1 names mining standards (ISO, JORC,
# NI 43-101), section 3 (market data) names its sources, section 5 names the
# "Pro" purchase (GEO_TM_5), and the date is 24 December 2026. (These were the terms of the reference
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
    'en': '25 December 2026',
    'az': '25 dekabr 2026',
    'ru': '25 декабря 2026 г.',
    'ar': '25 ديسمبر 2026',
    'es': '25 de diciembre de 2026',
    'fr': '25 décembre 2026',
    'zh': '2026 年 12 月 25 日',
}
PETRO_TM_4 = {
    'en': "The account and the scoreboard are optional. Joining the scoreboard needs Sign in with Apple or Google. Scoreboard names are given by the app (an oil and gas word and a number), so nobody can write their own text there. You can leave the scoreboard and delete your account at any time in the app.",
    'az': "Hesab və reytinq cədvəli istəyə bağlıdır. Reytinqə qoşulmaq üçün Apple və ya Google ilə daxil olmaq lazımdır. Reytinqdəki adları tətbiq verir (neft-qaz sözü və rəqəm), ona görə orada heç kim öz mətnini yaza bilməz. İstənilən vaxt reytinqdən çıxa və hesabınızı tətbiqdə silə bilərsiniz.",
    'ru': "Аккаунт и таблица лидеров необязательны. Для участия в рейтинге нужен вход через Apple или Google. Имена в рейтинге выдаёт приложение (нефтегазовое слово и число), поэтому никто не может написать там свой текст. Вы можете в любой момент выйти из рейтинга и удалить аккаунт в приложении.",
    'ar': "الحساب ولوحة المتصدرين اختياريان. يتطلب الانضمام إلى لوحة المتصدرين تسجيل الدخول عبر Apple أو Google. يمنح التطبيق الأسماء في لوحة المتصدرين (كلمة من عالم النفط والغاز ورقمًا)، فلا يمكن لأحد كتابة نص خاص به هناك. يمكنك مغادرة لوحة المتصدرين وحذف حسابك في أي وقت من داخل التطبيق.",
    'es': "La cuenta y la clasificación son opcionales. Para unirte a la clasificación, inicia sesión con Apple o Google. Los nombres de la clasificación los da la app (una palabra del petróleo y el gas y un número), así que nadie puede escribir allí su propio texto. Puedes salir de la clasificación y eliminar tu cuenta en cualquier momento desde la app.",
    'fr': "Le compte et le classement sont facultatifs. Rejoindre le classement nécessite de se connecter avec Apple ou Google. Les noms du classement sont donnés par l’app (un mot du pétrole et du gaz et un nombre) : personne ne peut y écrire son propre texte. Vous pouvez quitter le classement et supprimer votre compte à tout moment dans l’app.",
    'zh': "账号和排行榜都是可选的。加入排行榜需要通过 Apple 或 Google 登录。排行榜上的名字由应用给出（一个油气词语加一个数字），因此任何人都无法在那里写入自己的文字。你可以随时退出排行榜，也可以随时在应用中删除账号。",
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

# Section 5 of the app's terms (tm_5) names "Pro" beside "Remove ads" since
# 24 December 2026. The app and this page change together, word for word.
GEO_TM_6 = {
    'en': "Texts, drawings and data in the app belong to the developer or their owners. You may share screenshots and results for personal, non-commercial use.",
    'az': "Tətbiqdəki mətnlər, rəsmlər və məlumatlar tərtibatçıya və ya onların sahiblərinə məxsusdur. Ekran görüntülərini və nəticələri şəxsi, qeyri-kommersiya məqsədilə paylaşa bilərsiniz.",
    'ru': "Тексты, рисунки и данные в приложении принадлежат разработчику или их владельцам. Вы можете делиться скриншотами и результатами для личного некоммерческого использования.",
    'ar': "النصوص والرسومات والبيانات في التطبيق ملك للمطوّر أو لأصحابها. يمكنك مشاركة لقطات الشاشة والنتائج للاستخدام الشخصي غير التجاري.",
    'es': "Los textos, dibujos y datos de la app pertenecen al desarrollador o a sus propietarios. Puedes compartir capturas de pantalla y resultados para uso personal y no comercial.",
    'fr': "Les textes, dessins et données de l’app appartiennent au développeur ou à leurs propriétaires. Vous pouvez partager des captures d’écran et des résultats pour un usage personnel et non commercial.",
    'zh': "应用中的文字、图示和数据归开发者或其各自所有者所有。你可以出于个人、非商业用途分享截图和结果。",
}
GEO_TM_5 = {
    'en': 'The app is free and shows ads. “Remove ads” and “Pro” are one-time purchases handled by Google Play or the App Store under their terms. “Pro” opens the Pro tools and also removes the ads; if you already own “Remove ads”, you can buy “Pro” at a lower price. Restore your purchases with “Restore purchase”.',
    'az': 'Tətbiq pulsuzdur və reklam göstərir. “Reklamı sil” və “Pro” Google Play və ya App Store tərəfindən onların şərtlərinə əsasən həyata keçirilən birdəfəlik alışlardır. “Pro” Pro alətlərini açır və reklamı da silir; “Reklamı sil” artıq sizdədirsə, “Pro”nu daha aşağı qiymətə ala bilərsiniz. Alışlarınızı “Alışı bərpa et” ilə bərpa edin.',
    'ru': 'Приложение бесплатное и показывает рекламу. «Убрать рекламу» и «Pro» — разовые покупки через Google Play или App Store на их условиях. «Pro» открывает инструменты Pro и тоже убирает рекламу; если у вас уже есть «Убрать рекламу», «Pro» можно купить дешевле. Восстановить покупки можно кнопкой «Восстановить покупку».',
    'ar': 'التطبيق مجاني ويعرض إعلانات. «إزالة الإعلانات» و«Pro» عمليتا شراء لمرة واحدة تتمان عبر Google Play أو App Store وفق شروطهما. يفتح «Pro» أدوات Pro ويزيل الإعلانات أيضًا؛ وإذا كنت تملك «إزالة الإعلانات» فيمكنك شراء «Pro» بسعر أقل. ويمكنك استعادة مشترياتك عبر «استعادة الشراء».',
    'es': 'La app es gratuita y muestra anuncios. «Quitar anuncios» y «Pro» son compras únicas gestionadas por Google Play o la App Store según sus condiciones. «Pro» abre las herramientas Pro y también quita los anuncios; si ya tienes «Quitar anuncios», puedes comprar «Pro» a un precio más bajo. Recupera tus compras con «Restaurar compra».',
    'fr': 'L’app est gratuite et affiche des publicités. « Supprimer les pubs » et « Pro » sont des achats uniques gérés par Google Play ou l’App Store selon leurs conditions. « Pro » ouvre les outils Pro et supprime aussi les pubs ; si vous possédez déjà « Supprimer les pubs », vous pouvez acheter « Pro » à un prix plus bas. Récupérez vos achats avec « Restaurer l’achat ».',
    'zh': '本应用免费并显示广告。“去除广告”和“Pro”是一次性购买，由 Google Play 或 App Store 按其条款处理。“Pro”开放 Pro 工具，同时也会去除广告；如果你已拥有“去除广告”，可以用较低的价格购买“Pro”。可通过“恢复购买”恢复已购项目。',
}
_petro_terms = json.loads(rd(T / 'terms.json'))
for _l, _std in [('en', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('az', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('ru', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('ar', ('(API، ISO، IWCF…)', '(ISO، JORC، NI 43-101…)')),
                 ('es', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('fr', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('zh', ('（API、ISO、IWCF…）', '（ISO、JORC、NI 43-101…）'))]:
    # section 1: the standards; the date (PetroGram's terms are of 25 December,
    # PETRO_TERMS_DATE; OreGram's of 24 December, like its delete page)
    GEO_TERMS[_l] += [_std, (PETRO_TERMS_DATE[_l], GEO_DELETE_DATE[_l])]
    # section 4: OreGram's app keeps the wording PetroGram had until 1 December
    GEO_TERMS[_l].append((PETRO_TM_4[_l], GEO_TM_4[_l]))
    # section 5: the "Pro" purchase
    GEO_TERMS[_l].append((_petro_terms[_l]['tm_5'].replace('PetroGram', 'OreGram'), GEO_TM_5[_l]))
    # section 6: PetroGram's forbids copying in bulk since 25 December 2026;
    # OreGram's app still has the shorter text
    GEO_TERMS[_l].append((_petro_terms[_l]['tm_6'], GEO_TM_6[_l]))
# The app writes "company’s" with a curly apostrophe.
GEO_TERMS['en'].append(("your company's procedures", 'your company’s procedures'))
