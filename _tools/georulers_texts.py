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


def geo_adapt(sec, pairs, l, name):
    """PetroGram's section in language l, turned into the mining app's: its
    name and the pairs (written with the name Geo-Rulers, which becomes the
    app's name; the date is one of them). Azerbaijani endings stay as they are:
    PetroGram-ı, -dan suit OreGram too."""
    assert 'PetroGram' in sec, l
    sec = name_grammar(sec.replace('PetroGram', name), l, name)
    pairs = [(x.replace('Geo-Rulers', name), y.replace('Geo-Rulers', name)) for x, y in pairs]
    for x, y in pairs:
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
# The date of PetroGram's page for deleting an account and of its terms.
PETRO_DATE = {
    'en': '25 December 2026',
    'az': '25 dekabr 2026',
    'ru': '25 декабря 2026 г.',
    'ar': '25 ديسمبر 2026',
    'es': '25 de diciembre de 2026',
    'fr': '25 décembre 2026',
    'zh': '2026 年 12 月 25 日',
}
# Rows of PetroGram's page that OreGram's page says in its own words: its app
# still has typed scoreboard names, reports of a name and the blue check mark
# (PetroGram's app has none of them since version 1.3.0, and its page changed on
# 25 December 2026), and it sells "Remove ads" and "Pro" (24 December 2026).
# step: the first step of Way 1; lines: the scoreboard; bought: the purchases that
# deleting the account leaves alone; report: reports of a name.
GEO_DEL_ROWS = {
'en': dict(
  step='Open Geo-Rulers and go to <strong>Settings → Account and check mark</strong>.',
  lines='<strong>Your lines on the online scoreboard:</strong> the name you chose and your results.',
  bought='<strong>The "Remove ads" and "Pro" purchases.</strong> They belong to your Google Play or App Store account, not to your Geo-Rulers account. Deleting the account does not change them.',
  report='<strong>Reports of a name.</strong> A report of a scoreboard name, sent by you or about your name, stays. It holds only random user numbers, no name and no email.',
),
'az': dict(
  step='Geo-Rulers-ı açın və <strong>Ayarlar → Hesab və təsdiq nişanı</strong> bölməsinə keçin.',
  lines='<strong>Onlayn reytinq cədvəlindəki sətirləriniz:</strong> seçdiyiniz ad və nəticələriniz.',
  bought='<strong>«Reklamı sil» və «Pro» alışları.</strong> Onlar Geo-Rulers hesabınıza yox, Google Play və ya App Store hesabınıza aiddir. Hesabın silinməsi onları dəyişmir.',
  report='<strong>Ad barədə şikayətlər.</strong> Reytinqdəki ad barədə sizin göndərdiyiniz və ya sizin adınız barədə göndərilən şikayət qalır. Onda yalnız təsadüfi istifadəçi nömrələri olur, ad və ya e-poçt olmur.',
),
'ru': dict(
  step='Откройте Geo-Rulers и перейдите в <strong>Настройки → Аккаунт и галочка</strong>.',
  lines='<strong>Ваши строки в онлайн-таблице лидеров:</strong> выбранное вами имя и ваши результаты.',
  bought='<strong>Покупки «Убрать рекламу» и «Pro».</strong> Они относятся к вашему аккаунту Google Play или App Store, а не к аккаунту Geo-Rulers. Удаление аккаунта их не затрагивает.',
  report='<strong>Жалобы на имя.</strong> Жалоба на имя в таблице лидеров, отправленная вами или на ваше имя, остаётся. В ней только случайные номера пользователей, без имени и почты.',
),
'ar': dict(
  step='افتح Geo-Rulers وانتقل إلى <strong>الإعدادات ← الحساب وعلامة التوثيق</strong>.',
  lines='<strong>أسطرك في لوحة المتصدرين على الإنترنت:</strong> الاسم الذي اخترته ونتائجك.',
  bought='<strong>شراء «إزالة الإعلانات» و«Pro».</strong> تتبع هاتان العمليتان حسابك في Google Play أو App Store، وليس حسابك في Geo-Rulers. حذف الحساب لا يغيّرهما.',
  report='<strong>البلاغات عن الأسماء.</strong> يبقى أي بلاغ عن اسم في لوحة المتصدرين، سواء أرسلته أنت أو أُرسل عن اسمك. لا يحتوي إلا على أرقام مستخدمين عشوائية، بلا اسم ولا بريد إلكتروني.',
),
'es': dict(
  step='Abre Geo-Rulers y ve a <strong>Ajustes → Cuenta e insignia</strong>.',
  lines='<strong>Tus líneas en la clasificación en línea:</strong> el nombre que elegiste y tus resultados.',
  bought='<strong>Las compras «Quitar anuncios» y «Pro».</strong> Pertenecen a tu cuenta de Google Play o del App Store, no a tu cuenta de Geo-Rulers. Eliminar la cuenta no las cambia.',
  report='<strong>Las denuncias de nombres.</strong> Una denuncia de un nombre de la clasificación, enviada por ti o sobre tu nombre, se mantiene. Solo contiene números de usuario aleatorios, sin nombre ni correo.',
),
'fr': dict(
  step='Ouvrez Geo-Rulers et allez dans <strong>Paramètres → Compte et badge</strong>.',
  lines='<strong>Vos lignes au classement en ligne :</strong> le nom que vous avez choisi et vos résultats.',
  bought='<strong>Les achats « Supprimer les pubs » et « Pro ».</strong> Ils sont liés à votre compte Google Play ou App Store, pas à votre compte Geo-Rulers. Supprimer le compte ne les change pas.',
  report='<strong>Les signalements de noms.</strong> Un signalement d’un nom du classement, envoyé par vous ou à propos de votre nom, reste. Il ne contient que des numéros d’utilisateur aléatoires, sans nom ni e-mail.',
),
'zh': dict(
  step='打开 Geo-Rulers，进入<strong>设置 → 账号与认证标记</strong>。',
  lines='<strong>您在在线排行榜上的记录：</strong>您选择的名字和您的成绩。',
  bought='<strong>“去除广告”和“Pro”购买。</strong>它们属于您的 Google Play 或 App Store 账户，而不属于您的 Geo-Rulers 账号。删除账号不会影响它们。',
  report='<strong>对名字的举报。</strong>对排行榜上某个名字的举报（由您发送的，或针对您的名字的）会保留。其中只有随机用户编号，没有姓名或电子邮件。',
),
}
GEO_DELETE = {}
for _l, _d in DEL.items():
    _o = GEO_DEL_ROWS[_l]
    GEO_DELETE[_l] = [(PETRO_DATE[_l], GEO_DELETE_DATE[_l]), (f"    <li>{_d['keep_items'][2]}</li>\n", '')] + [
        (_new.replace('PetroGram', 'Geo-Rulers'), _o[_k]) for _new, _k in (
            (_d['app_steps'][0], 'step'), (_d['del_items'][1], 'lines'), (_d['keep_items'][1], 'bought'), (_d['keep_items'][3], 'report'))]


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

# Section 4 of PetroGram's terms (tm_4) says since 25 December 2026 what its app
# says since version 1.3.0: the app gives the scoreboard names. OreGram's app
# still has typed names, so its page keeps its own section 4 (GEO_TM_4) and its
# own date.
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
GEO_TM_5 = {
    'en': 'The app is free and shows ads. “Remove ads” and “Pro” are one-time purchases handled by Google Play or the App Store under their terms. “Pro” opens the Pro tools and also removes the ads; if you already own “Remove ads”, you can buy “Pro” at a lower price. Restore your purchases with “Restore purchase”.',
    'az': 'Tətbiq pulsuzdur və reklam göstərir. “Reklamı sil” və “Pro” Google Play və ya App Store tərəfindən onların şərtlərinə əsasən həyata keçirilən birdəfəlik alışlardır. “Pro” Pro alətlərini açır və reklamı da silir; “Reklamı sil” artıq sizdədirsə, “Pro”nu daha aşağı qiymətə ala bilərsiniz. Alışlarınızı “Alışı bərpa et” ilə bərpa edin.',
    'ru': 'Приложение бесплатное и показывает рекламу. «Убрать рекламу» и «Pro» — разовые покупки через Google Play или App Store на их условиях. «Pro» открывает инструменты Pro и тоже убирает рекламу; если у вас уже есть «Убрать рекламу», «Pro» можно купить дешевле. Восстановить покупки можно кнопкой «Восстановить покупку».',
    'ar': 'التطبيق مجاني ويعرض إعلانات. «إزالة الإعلانات» و«Pro» عمليتا شراء لمرة واحدة تتمان عبر Google Play أو App Store وفق شروطهما. يفتح «Pro» أدوات Pro ويزيل الإعلانات أيضًا؛ وإذا كنت تملك «إزالة الإعلانات» فيمكنك شراء «Pro» بسعر أقل. ويمكنك استعادة مشترياتك عبر «استعادة الشراء».',
    'es': 'La app es gratuita y muestra anuncios. «Quitar anuncios» y «Pro» son compras únicas gestionadas por Google Play o la App Store según sus condiciones. «Pro» abre las herramientas Pro y también quita los anuncios; si ya tienes «Quitar anuncios», puedes comprar «Pro» a un precio más bajo. Recupera tus compras con «Restaurar compra».',
    'fr': 'L’app est gratuite et affiche des publicités. « Supprimer les pubs » et « Pro » sont des achats uniques gérés par Google Play ou l’App Store selon leurs conditions. « Pro » ouvre les outils Pro et supprime aussi les pubs ; si vous possédez déjà « Supprimer les pubs », vous pouvez acheter « Pro » à un prix plus bas. Récupérez vos achats avec « Restaurer l’achat ».',
    'zh': '本应用免费并显示广告。“去除广告”和“Pro”是一次性购买，由 Google Play 或 App Store 按其条款处理。“Pro”开放 Pro 工具，同时也会去除广告；如果你已拥有“去除广告”，可以用较低的价格购买“Pro”。可通过“恢复购买”恢复已购项目。',
}
# Section 6 (tm_6): PetroGram's forbids copying in bulk since 25 December 2026;
# OreGram's app still has the shorter text.
GEO_TM_6 = {
    'en': "Texts, drawings and data in the app belong to the developer or their owners. You may share screenshots and results for personal, non-commercial use.",
    'az': "Tətbiqdəki mətnlər, rəsmlər və məlumatlar tərtibatçıya və ya onların sahiblərinə məxsusdur. Ekran görüntülərini və nəticələri şəxsi, qeyri-kommersiya məqsədilə paylaşa bilərsiniz.",
    'ru': "Тексты, рисунки и данные в приложении принадлежат разработчику или их владельцам. Вы можете делиться скриншотами и результатами для личного некоммерческого использования.",
    'ar': "النصوص والرسومات والبيانات في التطبيق ملك للمطوّر أو لأصحابها. يمكنك مشاركة لقطات الشاشة والنتائج للاستخدام الشخصي غير التجاري.",
    'es': "Los textos, dibujos y datos de la app pertenecen al desarrollador o a sus propietarios. Puedes compartir capturas de pantalla y resultados para uso personal y no comercial.",
    'fr': "Les textes, dessins et données de l’app appartiennent au développeur ou à leurs propriétaires. Vous pouvez partager des captures d’écran et des résultats pour un usage personnel et non commercial.",
    'zh': "应用中的文字、图示和数据归开发者或其各自所有者所有。你可以出于个人、非商业用途分享截图和结果。",
}
_petro_terms = json.loads(rd(T / 'terms.json'))
for _l, _std in [('en', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('az', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('ru', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('ar', ('(API، ISO، IWCF…)', '(ISO، JORC، NI 43-101…)')),
                 ('es', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('fr', ('(API, ISO, IWCF…)', '(ISO, JORC, NI 43-101…)')),
                 ('zh', ('（API、ISO、IWCF…）', '（ISO、JORC、NI 43-101…）'))]:
    # section 1: the standards; the date (PETRO_DATE; OreGram's terms are of
    # 24 December, like its delete page)
    GEO_TERMS[_l] += [_std, (PETRO_DATE[_l], GEO_DELETE_DATE[_l])]
    # section 4: the scoreboard names
    GEO_TERMS[_l].append((_petro_terms[_l]['tm_4'], GEO_TM_4[_l]))
    # section 5: PetroGram also sells the specialist certificates
    GEO_TERMS[_l].append((_petro_terms[_l]['tm_5'].replace('PetroGram', 'OreGram'), GEO_TM_5[_l]))
    # section 6: copying in bulk
    GEO_TERMS[_l].append((_petro_terms[_l]['tm_6'], GEO_TM_6[_l]))
# The app writes "company’s" with a curly apostrophe.
GEO_TERMS['en'].append(("your company's procedures", 'your company’s procedures'))
