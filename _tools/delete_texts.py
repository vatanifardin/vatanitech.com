# The page "Delete your PetroGram account" (22 November 2026), in the seven
# languages of the app: /petrogram/delete-account/. Google Play asks for a
# public page where a person can ask to delete their account: it names the
# app and the developer, shows the steps and says what is deleted and kept.
#
# build.py runs this file after site_texts.py. It gives:
#   - three rows of TX (the page's label, title and description; English,
#     Azerbaijani, Russian, like the rows of site_texts.py);
#   - DEL: the text of the page, one block per language;
#   - delete_secs(): the page's sections as HTML, for doc() in build.py;
#   - NOACC and no_account_secs(), with three more rows of TX: the page
#     /geo-rulers/delete-account/, which only says that Geo-Rulers has no
#     account (29 November 2026; the address stays, the store forms name it).
#
# Names of buttons and pages are the app's own (lib/strings_*.dart, lib/zh/).
# Periods (30 days, 90 days) must stay the same as in the privacy policy and
# in what the owner really does. {MAIL} becomes the email link with the
# subject filled in, {PRIVACY} the address of the privacy policy.
# By email (Way 2), anyone can write a false sender's address: so we write
# back to the account's address and delete only once the person has
# confirmed from it (29 November 2026); the 30 days count from that answer.
# "Write back" means a new email to the address the account has in Firebase
# (Authentication → Users), not Reply: a forged request can carry its own
# Reply-To. The answer must pass SPF, DKIM and DMARC for that address's
# domain (Gmail: Show original). The owner's steps are section 6 of
# docs/ACCOUNT_SETUP.md in the PetroGram and OreGram repositories: keep them
# saying the same.
# Way 1 (in the app): another phone or tablet still signed in to the same
# account can upload its copy again after the delete (its sign-in stays valid
# for up to an hour), so the page asks to sign out there first (app_note,
# 29 November 2026).

DEL_SUBJECT = 'Delete my PetroGram account'     # the same in every language
DEL_MAIL = (f'<a href="mailto:support@vatanitech.com?subject={quote(DEL_SUBJECT)}">'
            'support@vatanitech.com</a>')
DEL_ASK = '<a href="mailto:support@vatanitech.com">support@vatanitech.com</a>'

TX.update({
'delete-account': ('Delete your account', 'Hesabın silinməsi', 'Удаление аккаунта'),
'delete_title': ('Delete your PetroGram account · Vatani Tech',
                 'PetroGram hesabının silinməsi · Vatani Tech',
                 'Удаление аккаунта PetroGram · Vatani Tech'),
'delete_desc': ('How to delete your account in the PetroGram app by Vatani Tech, and which data is deleted or kept. In seven languages.',
                'Vatani Tech-in PetroGram tətbiqində hesabı necə silmək olar, hansı məlumat silinir və hansı qalır.',
                'Как удалить аккаунт в приложении PetroGram от Vatani Tech, какие данные удаляются и какие остаются.'),
})
TX.update({    # Geo-Rulers' page: it has no account (NOACC below)
'noacc': ('Deleting your data', 'Məlumatlarınızın silinməsi', 'Удаление данных'),
'noacc_title': ('Geo-Rulers has no account · Vatani Tech',
                'Geo-Rulers-da hesab yoxdur · Vatani Tech',
                'В Geo-Rulers нет аккаунта · Vatani Tech'),
'noacc_desc': ('Geo-Rulers by Vatani Tech has no account. How to delete what the app keeps on your phone. In seven languages.',
               'Vatani Tech-in Geo-Rulers tətbiqində hesab yoxdur. Tətbiqin telefonunuzda saxladığı məlumatı necə silmək olar.',
               'В приложении Geo-Rulers от Vatani Tech нет аккаунта. Как удалить то, что приложение хранит на телефоне.'),
})
for _k in ('delete-account', 'delete_title', 'delete_desc', 'noacc', 'noacc_title', 'noacc_desc'):
    assert len(TX[_k]) == len(LANGS) and all(TX[_k]), ('a text is missing in delete_texts.py', _k)

DEL_DAY = 29    # November 2026: the date in "meta" of every block of NOACC (DEL has its own, PETRO_DATE in georulers_texts.py)

DEL = {
'en': dict(
  h1='Delete your PetroGram account',
  meta='App: PetroGram · Developer: Vatani Tech<br>\n  Last updated: 25 December 2026',
  intro='An account in the PetroGram app is optional. If you created one, you can delete it at any time: in the app, or by email if you no longer have the app. A deleted account cannot be brought back.',
  h_app='Way 1: in the app',
  app_steps=[
    'Open PetroGram and go to <strong>Settings → Account</strong>.',
    'Tap <strong>Delete my account</strong> and confirm.',
  ],
  app_note='The account and the data listed below are deleted at once. If you are signed in to the same account on another phone or tablet, sign out there first (or uninstall the app there); otherwise that device can upload your data to the cloud again. For safety, the app may first ask you to sign out and sign in again, or to confirm with Apple if you signed in with Apple.',
  h_mail='Way 2: by email, without the app',
  mail_steps=[
    'Write to {MAIL} from the email address of your account.',
    'Use the subject "Delete my PetroGram account".',
    'We write back to the email address of your account and ask you to confirm. Answer that email: we delete the account only once you have confirmed from that address, so that nobody else can have it deleted.',
  ],
  mail_note='We delete the account within 30 days of your confirmation and let you know by email when it is done. Way 1, in the app, is quicker.',
  h_del='What is deleted',
  del_items=[
    '<strong>Your sign-in account:</strong> your email address and password. If you signed in with Google or Apple, also the link with Google or Apple, and the name and profile picture link that Google gives us at sign-in.',
    '<strong>Your scoreboard data:</strong> the name the app gave you, your lines on the boards and the records of your ranked quizzes.',
    '<strong>The synced copy of your app data in the cloud:</strong> your notes, favourites, flashcard progress, interview marks, quiz results, mistakes to review, badges, your other learning progress and some app settings.',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>Your public certificate page,</strong> if you put a certificate of completion online: the name on it, your result, the date and its number. A link to it, for example on LinkedIn, stops working; remove the entry from your LinkedIn profile yourself.',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>What our server keeps for your account:</strong> your certificate exam attempts and the records of its purchase checks.',
  h_keep='What is not deleted',
  keep_items=[
    '<strong>Data on your phone.</strong> Your notes, progress and settings stay in the app on your phone until you remove the app or clear its data. If your phone\'s own backup is turned on, it may hold a copy too; we cannot see it.',
    '<strong>Your purchases ("Remove ads", "Pro", specialist certificates).</strong> They belong to your Google Play or App Store account, not to your PetroGram account. Deleting the account does not change them.',
    '<strong>Crash reports and anonymous usage statistics.</strong> They are not tied to your account and contain no name or email. Crash reports are kept for 90 days. You can turn both off in Settings → Privacy.',
    '<strong>Usage counters.</strong> Small counters that limit how often each part of our server can be used stay for 30 days after their last use, so that deleting an account cannot reset the limits. They hold only numbers.',
    '<strong>Emails you sent us.</strong> They are not part of the account. If you want them deleted too, say so in your email.',
  ],
  h_part='Delete only your scoreboard data and keep the account',
  part='In the app, open the <strong>Scoreboard</strong>, open its menu and choose <strong>Leave the scoreboard</strong>. Your name and results are deleted from the scoreboard at once. Your account and your synced copy stay.',
  h_more='More information',
  more='The <a href="{PRIVACY}">PetroGram privacy policy</a> explains all the data the app uses. Questions: {ASK}.',
),
'az': dict(
  h1='PetroGram hesabınızın silinməsi',
  meta='Tətbiq: PetroGram · Tərtibatçı: Vatani Tech<br>\n  Son yenilənmə: 25 dekabr 2026',
  intro='PetroGram tətbiqində hesab könüllüdür. Hesab yaratmısınızsa, onu istənilən vaxt silə bilərsiniz: tətbiqdə və ya tətbiq artıq sizdə yoxdursa, e-poçtla. Silinmiş hesabı geri qaytarmaq olmur.',
  h_app='1-ci yol: tətbiqdə',
  app_steps=[
    'PetroGram-ı açın və <strong>Ayarlar → Hesab</strong> bölməsinə keçin.',
    '<strong>Hesabımı sil</strong> düyməsinə toxunun və təsdiqləyin.',
  ],
  app_note='Hesab və aşağıda sadalanan məlumat dərhal silinir. Eyni hesaba başqa telefonda və ya planşetdə də daxil olmusunuzsa, əvvəlcə orada hesabdan çıxın (və ya tətbiqi orada silin); əks halda həmin cihaz məlumatlarınızı yenidən buluda yükləyə bilər. Təhlükəsizlik üçün tətbiq əvvəlcə çıxıb yenidən daxil olmağınızı, Apple ilə daxil olmusunuzsa, Apple ilə təsdiqləməyinizi xahiş edə bilər.',
  h_mail='2-ci yol: e-poçtla, tətbiq olmadan',
  mail_steps=[
    'Hesabınızın e-poçt ünvanından {MAIL} ünvanına yazın.',
    'Məktubun mövzusuna «Delete my PetroGram account» yazın.',
    'Biz hesabınızın e-poçt ünvanına cavab yazıb təsdiq istəyirik. O məktuba cavab verin: hesabı yalnız siz həmin ünvandan təsdiqlədikdən sonra silirik ki, onu başqası sildirə bilməsin.',
  ],
  mail_note='Hesabı təsdiqinizdən sonra 30 gün ərzində silirik və iş bitəndə sizə e-poçtla xəbər veririk. 1-ci yol, tətbiqdə, daha tezdir.',
  h_del='Nə silinir',
  del_items=[
    '<strong>Daxil olma hesabınız:</strong> e-poçt ünvanınız və parolunuz. Google və ya Apple ilə daxil olmusunuzsa, Google və ya Apple ilə əlaqə, həmçinin Google-un daxil olarkən bizə verdiyi ad və profil şəklinin keçidi də silinir.',
    '<strong>Reytinq məlumatınız:</strong> tətbiqin sizə verdiyi ad, cədvəllərdəki sətirləriniz və reytinq testlərinizin qeydləri.',
    '<strong>Tətbiq məlumatınızın buluddakı sinxron nüsxəsi:</strong> qeydləriniz, seçilmişlər, kartoçka irəliləyişiniz, müsahibə qeydləri, test nəticələri, təkrar ediləcək səhvlər, nişanlar, digər öyrənmə irəliləyişiniz və bəzi tətbiq ayarları.',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>Açıq sertifikat səhifəniz,</strong> əgər bitirmə sertifikatını onlayn yerləşdirmisinizsə: oradakı ad, nəticəniz, tarix və nömrə. Ona aparan keçid, məsələn LinkedIn-də, işləməyəcək; LinkedIn profilinizdəki qeydi özünüz silin.',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>Serverimizin hesabınız üçün saxladıqları:</strong> sertifikat imtahanı cəhdləriniz və alış yoxlamalarının qeydləri.',
  h_keep='Nə silinmir',
  keep_items=[
    '<strong>Telefonunuzdakı məlumat.</strong> Qeydləriniz, irəliləyişiniz və ayarlarınız tətbiqi silənə və ya onun məlumatını təmizləyənə qədər telefonunuzdakı tətbiqdə qalır. Telefonun öz ehtiyat nüsxəsi aktivdirsə, orada da nüsxə ola bilər; biz onu görə bilmirik.',
    '<strong>Alışlarınız («Reklamı sil», «Pro», ixtisas sertifikatları).</strong> Onlar PetroGram hesabınıza yox, Google Play və ya App Store hesabınıza aiddir. Hesabın silinməsi onları dəyişmir.',
    '<strong>Xəta hesabatları və anonim istifadə statistikası.</strong> Onlar hesabınızla əlaqələndirilmir və onlarda ad və ya e-poçt olmur. Xəta hesabatları 90 gün saxlanılır. Hər ikisini Ayarlar → Məxfilik bölməsində söndürə bilərsiniz.',
    '<strong>İstifadə sayğacları.</strong> Serverimizin hər hissəsindən nə qədər tez-tez istifadə oluna biləcəyini məhdudlaşdıran kiçik sayğaclar son istifadədən sonra 30 gün qalır ki, hesabı silməklə məhdudiyyətləri sıfırlamaq mümkün olmasın. Onlarda yalnız rəqəmlər olur.',
    '<strong>Bizə göndərdiyiniz məktublar.</strong> Onlar hesabın bir hissəsi deyil. Onların da silinməsini istəyirsinizsə, bunu məktubunuzda yazın.',
  ],
  h_part='Yalnız reytinq məlumatını silmək və hesabı saxlamaq',
  part='Tətbiqdə <strong>Reytinq cədvəli</strong> səhifəsini açın, onun menyusunu açın və <strong>Reytinqdən çıx</strong> seçin. Adınız və nəticələriniz reytinqdən dərhal silinir. Hesabınız və sinxron nüsxəniz qalır.',
  h_more='Ətraflı məlumat',
  more='<a href="{PRIVACY}">PetroGram məxfilik siyasəti</a> tətbiqin istifadə etdiyi bütün məlumatı izah edir. Suallar üçün: {ASK}.',
),
'ru': dict(
  h1='Удаление аккаунта PetroGram',
  meta='Приложение: PetroGram · Разработчик: Vatani Tech<br>\n  Обновлено: 25 декабря 2026 г.',
  intro='Аккаунт в приложении PetroGram не обязателен. Если вы его создали, его можно удалить в любой момент: в приложении или по почте, если приложения у вас уже нет. Удалённый аккаунт нельзя восстановить.',
  h_app='Способ 1: в приложении',
  app_steps=[
    'Откройте PetroGram и перейдите в <strong>Настройки → Аккаунт</strong>.',
    'Нажмите <strong>Удалить аккаунт</strong> и подтвердите.',
  ],
  app_note='Аккаунт и перечисленные ниже данные удаляются сразу. Если вы вошли в тот же аккаунт на другом телефоне или планшете, сначала выйдите из него там (или удалите там приложение); иначе это устройство может снова загрузить ваши данные в облако. Для безопасности приложение может сначала попросить выйти и войти снова, а если вы входили через Apple, подтвердить удаление через Apple.',
  h_mail='Способ 2: по почте, без приложения',
  mail_steps=[
    'Напишите на {MAIL} с адреса электронной почты вашего аккаунта.',
    'Укажите тему письма «Delete my PetroGram account».',
    'Мы ответим на адрес электронной почты вашего аккаунта и попросим подтвердить удаление. Ответьте на это письмо: мы удаляем аккаунт только после вашего подтверждения с этого адреса, чтобы никто другой не мог его удалить.',
  ],
  mail_note='Мы удалим аккаунт в течение 30 дней после вашего подтверждения и сообщим по почте, когда это будет сделано. Способ 1, в приложении, быстрее.',
  h_del='Что удаляется',
  del_items=[
    '<strong>Аккаунт для входа:</strong> ваш адрес электронной почты и пароль. Если вы входили через Google или Apple, удаляется и связь с Google или Apple, а также имя и ссылка на фото профиля, которые Google передаёт нам при входе.',
    '<strong>Ваши данные в рейтинге:</strong> имя, которое дало вам приложение, ваши строки в таблицах и записи о ваших рейтинговых тестах.',
    '<strong>Синхронизированная копия данных приложения в облаке:</strong> заметки, избранное, прогресс по карточкам, отметки к собеседованию, результаты тестов, ошибки для повторения, значки, остальной учебный прогресс и некоторые настройки приложения.',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>Ваша публичная страница сертификата,</strong> если вы разместили сертификат о прохождении онлайн: имя на нём, результат, дата и номер. Ссылка на неё, например в LinkedIn, перестанет работать; запись в профиле LinkedIn удалите сами.',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>То, что наш сервер хранит для вашего аккаунта:</strong> ваши попытки сдачи экзамена на сертификат и записи о проверках покупок.',
  h_keep='Что не удаляется',
  keep_items=[
    '<strong>Данные на телефоне.</strong> Заметки, прогресс и настройки остаются в приложении на телефоне, пока вы не удалите приложение или не очистите его данные. Если включено резервное копирование телефона, копия может быть и там; мы её не видим.',
    '<strong>Ваши покупки («Убрать рекламу», «Pro», специальные сертификаты).</strong> Они относятся к вашему аккаунту Google Play или App Store, а не к аккаунту PetroGram. Удаление аккаунта их не затрагивает.',
    '<strong>Отчёты о сбоях и анонимная статистика использования.</strong> Они не связаны с вашим аккаунтом, в них нет имени и почты. Отчёты о сбоях хранятся 90 дней. И то и другое можно отключить в разделе Настройки → Конфиденциальность.',
    '<strong>Счётчики использования.</strong> Небольшие счётчики, которые ограничивают, как часто можно пользоваться каждой частью нашего сервера, хранятся 30 дней после последнего использования, чтобы удалением аккаунта нельзя было сбросить ограничения. В них только числа.',
    '<strong>Письма, которые вы нам отправили.</strong> Они не входят в аккаунт. Если хотите, чтобы мы удалили и их, напишите об этом в письме.',
  ],
  h_part='Удалить только данные рейтинга и сохранить аккаунт',
  part='В приложении откройте страницу <strong>Таблица лидеров</strong>, затем её меню и выберите <strong>Выйти из рейтинга</strong>. Ваше имя и результаты сразу удаляются из рейтинга. Аккаунт и синхронизированная копия остаются.',
  h_more='Подробнее',
  more='<a href="{PRIVACY}">Политика конфиденциальности PetroGram</a> описывает все данные, которые использует приложение. Вопросы: {ASK}.',
),
'ar': dict(
  h1='حذف حسابك في PetroGram',
  meta='التطبيق: PetroGram · المطوّر: Vatani Tech<br>\n  آخر تحديث: 25 ديسمبر 2026',
  intro='الحساب في تطبيق PetroGram اختياري. إذا أنشأت حسابًا، يمكنك حذفه في أي وقت: من داخل التطبيق، أو بالبريد الإلكتروني إذا لم يعد التطبيق لديك. لا يمكن استرجاع الحساب بعد حذفه.',
  h_app='الطريقة 1: من داخل التطبيق',
  app_steps=[
    'افتح PetroGram وانتقل إلى <strong>الإعدادات ← الحساب</strong>.',
    'اضغط <strong>احذف حسابي</strong> ثم أكّد.',
  ],
  app_note='يُحذف الحساب والبيانات المذكورة أدناه فورًا. إذا كنت مسجّل الدخول إلى الحساب نفسه على هاتف أو جهاز لوحي آخر، فسجّل الخروج هناك أولًا (أو احذف التطبيق منه)، وإلا فقد يرفع ذلك الجهاز بياناتك إلى السحابة من جديد. وللأمان قد يطلب منك التطبيق أولًا تسجيل الخروج ثم الدخول مجددًا، أو التأكيد عبر Apple إذا سجّلت الدخول باستخدام Apple.',
  h_mail='الطريقة 2: بالبريد الإلكتروني، بدون التطبيق',
  mail_steps=[
    'اكتب إلى {MAIL} من عنوان البريد الإلكتروني الخاص بحسابك.',
    'اكتب في موضوع الرسالة: «Delete my PetroGram account».',
    'نردّ على عنوان البريد الإلكتروني الخاص بحسابك ونطلب منك التأكيد. أجب عن تلك الرسالة: لا نحذف الحساب إلا بعد أن تؤكد من ذلك العنوان، حتى لا يستطيع أحد غيرك حذفه.',
  ],
  mail_note='نحذف الحساب خلال 30 يومًا من تأكيدك ونخبرك بالبريد الإلكتروني عند الانتهاء. الطريقة 1، من داخل التطبيق، أسرع.',
  h_del='ما الذي يُحذف',
  del_items=[
    '<strong>حساب تسجيل الدخول:</strong> عنوان بريدك الإلكتروني وكلمة مرورك. وإذا سجّلت الدخول باستخدام Google أو Apple، يُحذف أيضًا الربط مع Google أو Apple، وكذلك الاسم ورابط صورة الملف الشخصي اللذان تعطيهما لنا Google عند تسجيل الدخول.',
    '<strong>بياناتك في لوحة المتصدرين:</strong> الاسم الذي منحك إياه التطبيق، وأسطرك في اللوحات، وسجلات اختباراتك المصنّفة.',
    '<strong>النسخة المتزامنة من بيانات التطبيق في السحابة:</strong> ملاحظاتك والمفضلة وتقدّمك في البطاقات التعليمية وعلامات المقابلات ونتائج الاختبارات والأخطاء المطلوب مراجعتها والشارات وبقية تقدّمك في التعلّم وبعض إعدادات التطبيق.',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>صفحة شهادتك العامة،</strong> إذا وضعت شهادة الإتمام على الإنترنت: الاسم المكتوب عليها ونتيجتك والتاريخ ورقمها. يتوقف الرابط إليها، مثلًا على LinkedIn، عن العمل؛ احذف الإدخال من ملفك على LinkedIn بنفسك.',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>ما يحتفظ به خادمنا لحسابك:</strong> محاولاتك في امتحان الشهادة وسجلات التحقق من مشتريات الحساب.',
  h_keep='ما الذي لا يُحذف',
  keep_items=[
    '<strong>البيانات الموجودة على هاتفك.</strong> تبقى ملاحظاتك وتقدّمك وإعداداتك في التطبيق على هاتفك إلى أن تحذف التطبيق أو تمسح بياناته. وإذا كان النسخ الاحتياطي الخاص بهاتفك مفعّلًا، فقد توجد نسخة فيه أيضًا، ولا يمكننا رؤيتها.',
    '<strong>مشترياتك («إزالة الإعلانات» و«Pro» والشهادات التخصصية).</strong> تتبع حسابك في Google Play أو App Store، وليس حسابك في PetroGram. حذف الحساب لا يغيّرها.',
    '<strong>تقارير الأعطال وإحصاءات الاستخدام المجهولة.</strong> ليست مرتبطة بحسابك ولا تحتوي على اسم أو بريد إلكتروني. تُحفظ تقارير الأعطال مدة 90 يومًا. يمكنك إيقافهما من الإعدادات ← الخصوصية.',
    '<strong>عدّادات الاستخدام.</strong> تبقى عدّادات صغيرة، تحدّ من عدد مرات استخدام كل جزء من خادمنا، محفوظةً مدة 30 يومًا بعد آخر استخدام لها، كي لا يمكن تصفير الحدود بحذف الحساب. ولا تحتوي إلا على أرقام.',
    '<strong>الرسائل التي أرسلتها إلينا.</strong> ليست جزءًا من الحساب. إذا أردت حذفها أيضًا، فاذكر ذلك في رسالتك.',
  ],
  h_part='حذف بيانات لوحة المتصدرين فقط مع إبقاء الحساب',
  part='في التطبيق، افتح <strong>لوحة المتصدرين</strong>، ثم افتح قائمتها واختر <strong>مغادرة لوحة المتصدرين</strong>. يُحذف اسمك ونتائجك من اللوحة فورًا. ويبقى حسابك ونسختك المتزامنة.',
  h_more='لمزيد من المعلومات',
  more='توضّح <a href="{PRIVACY}">سياسة خصوصية PetroGram</a> كل البيانات التي يستخدمها التطبيق. للأسئلة: {ASK}.',
),
'es': dict(
  h1='Eliminar tu cuenta de PetroGram',
  meta='Aplicación: PetroGram · Desarrollador: Vatani Tech<br>\n  Última actualización: 25 de diciembre de 2026',
  intro='La cuenta en la app PetroGram es opcional. Si creaste una, puedes eliminarla en cualquier momento: en la app, o por correo si ya no tienes la app. Una cuenta eliminada no se puede recuperar.',
  h_app='Opción 1: en la app',
  app_steps=[
    'Abre PetroGram y ve a <strong>Ajustes → Cuenta</strong>.',
    'Pulsa <strong>Eliminar mi cuenta</strong> y confirma.',
  ],
  app_note='La cuenta y los datos indicados más abajo se eliminan al instante. Si tienes la sesión iniciada con la misma cuenta en otro teléfono o tableta, ciérrala antes allí (o desinstala allí la app); si no, ese dispositivo puede volver a subir tus datos a la nube. Por seguridad, la app puede pedirte antes que cierres sesión y vuelvas a entrar, o que confirmes con Apple si entraste con Apple.',
  h_mail='Opción 2: por correo, sin la app',
  mail_steps=[
    'Escribe a {MAIL} desde la dirección de correo de tu cuenta.',
    'Pon como asunto «Delete my PetroGram account».',
    'Te escribimos a la dirección de correo de tu cuenta y te pedimos que lo confirmes. Responde a ese correo: solo eliminamos la cuenta cuando lo hayas confirmado desde esa dirección, para que nadie más pueda hacer que la eliminemos.',
  ],
  mail_note='Eliminamos la cuenta en un plazo de 30 días desde tu confirmación y te avisamos por correo cuando esté hecho. La opción 1, en la app, es más rápida.',
  h_del='Qué se elimina',
  del_items=[
    '<strong>Tu cuenta de inicio de sesión:</strong> tu dirección de correo y tu contraseña. Si entraste con Google o Apple, también el vínculo con Google o Apple, y el nombre y el enlace a la foto de perfil que Google nos da al iniciar sesión.',
    '<strong>Tus datos de la clasificación:</strong> el nombre que te dio la app, tus líneas en las tablas y los registros de tus tests clasificatorios.',
    '<strong>La copia sincronizada de tus datos de la app en la nube:</strong> tus notas, tus favoritos, tu progreso en las tarjetas, tus marcas de entrevista, tus puntuaciones de tests, los errores por repasar, tus insignias, el resto de tu progreso de aprendizaje y algunos ajustes de la app.',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>Tu página pública del certificado,</strong> si pusiste un certificado de finalización en línea: el nombre que figura en él, tu resultado, la fecha y su número. El enlace a ella, por ejemplo en LinkedIn, deja de funcionar; quita tú mismo la entrada de tu perfil de LinkedIn.',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>Lo que nuestro servidor guarda para tu cuenta:</strong> tus intentos del examen del certificado y los registros de sus comprobaciones de compras.',
  h_keep='Qué no se elimina',
  keep_items=[
    '<strong>Los datos de tu teléfono.</strong> Tus notas, tu progreso y tus ajustes se quedan en la app de tu teléfono hasta que desinstales la app o borres sus datos. Si la copia de seguridad del propio teléfono está activada, puede haber una copia también allí; no podemos verla.',
    '<strong>Tus compras («Quitar anuncios», «Pro», certificados de especialidad).</strong> Pertenecen a tu cuenta de Google Play o del App Store, no a tu cuenta de PetroGram. Eliminar la cuenta no las cambia.',
    '<strong>Los informes de fallos y las estadísticas de uso anónimas.</strong> No están vinculados a tu cuenta y no contienen nombre ni correo. Los informes de fallos se conservan 90 días. Puedes desactivar ambos en Ajustes → Privacidad.',
    '<strong>Los contadores de uso.</strong> Unos pequeños contadores que limitan con qué frecuencia se puede usar cada parte de nuestro servidor se conservan 30 días después de su último uso, para que no se puedan reiniciar los límites eliminando una cuenta. Solo contienen números.',
    '<strong>Los correos que nos enviaste.</strong> No forman parte de la cuenta. Si quieres que también los borremos, dilo en tu correo.',
  ],
  h_part='Borrar solo tus datos de la clasificación y conservar la cuenta',
  part='En la app, abre la <strong>Clasificación</strong>, abre su menú y elige <strong>Salir de la clasificación</strong>. Tu nombre y tus resultados se borran de la clasificación al instante. Tu cuenta y tu copia sincronizada se mantienen.',
  h_more='Más información',
  more='La <a href="{PRIVACY}">política de privacidad de PetroGram</a> explica todos los datos que usa la app. Preguntas: {ASK}.',
),
'fr': dict(
  h1='Supprimer votre compte PetroGram',
  meta='Application : PetroGram · Développeur : Vatani Tech<br>\n  Dernière mise à jour : 25 décembre 2026',
  intro='Le compte dans l’app PetroGram est facultatif. Si vous en avez créé un, vous pouvez le supprimer à tout moment : dans l’app, ou par e-mail si vous n’avez plus l’app. Un compte supprimé ne peut pas être récupéré.',
  h_app='Méthode 1 : dans l’app',
  app_steps=[
    'Ouvrez PetroGram et allez dans <strong>Paramètres → Compte</strong>.',
    'Appuyez sur <strong>Supprimer mon compte</strong> et confirmez.',
  ],
  app_note='Le compte et les données indiquées plus bas sont supprimés immédiatement. Si vous êtes connecté au même compte sur un autre téléphone ou une tablette, déconnectez-vous d’abord sur cet appareil (ou désinstallez-y l’app) ; sinon, cet appareil peut renvoyer vos données dans le cloud. Par sécurité, l’app peut d’abord vous demander de vous déconnecter et de vous reconnecter, ou de confirmer avec Apple si vous vous êtes connecté avec Apple.',
  h_mail='Méthode 2 : par e-mail, sans l’app',
  mail_steps=[
    'Écrivez à {MAIL} depuis l’adresse e-mail de votre compte.',
    'Indiquez comme objet « Delete my PetroGram account ».',
    'Nous vous répondons à l’adresse e-mail de votre compte et vous demandons de confirmer. Répondez à cet e-mail : nous ne supprimons le compte qu’après votre confirmation depuis cette adresse, afin que personne d’autre ne puisse le faire supprimer.',
  ],
  mail_note='Nous supprimons le compte dans un délai de 30 jours après votre confirmation et vous prévenons par e-mail lorsque c’est fait. La méthode 1, dans l’app, est plus rapide.',
  h_del='Ce qui est supprimé',
  del_items=[
    '<strong>Votre compte de connexion :</strong> votre adresse e-mail et votre mot de passe. Si vous vous êtes connecté avec Google ou Apple, le lien avec Google ou Apple est supprimé aussi, ainsi que le nom et le lien vers la photo de profil que Google nous transmet à la connexion.',
    '<strong>Vos données du classement :</strong> le nom que l’app vous a donné, vos lignes dans les tableaux et les enregistrements de vos quiz classés.',
    '<strong>La copie synchronisée des données de l’app dans le cloud :</strong> vos notes, vos favoris, votre progression dans les cartes mémoire, vos marques d’entretien, vos scores aux quiz, les erreurs à revoir, vos badges, le reste de votre progression et quelques réglages de l’app.',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>Votre page publique de certificat,</strong> si vous avez mis un certificat de réussite en ligne : le nom qui y figure, votre résultat, la date et son numéro. Le lien vers cette page, par exemple sur LinkedIn, ne fonctionne plus ; retirez vous-même l’entrée de votre profil LinkedIn.',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>Ce que notre serveur garde pour votre compte :</strong> vos tentatives à l’examen du certificat et les enregistrements de ses vérifications d’achats.',
  h_keep='Ce qui n’est pas supprimé',
  keep_items=[
    '<strong>Les données sur votre téléphone.</strong> Vos notes, votre progression et vos réglages restent dans l’app sur votre téléphone jusqu’à ce que vous désinstalliez l’app ou effaciez ses données. Si la sauvegarde de votre téléphone est activée, une copie peut s’y trouver aussi ; nous ne pouvons pas la voir.',
    '<strong>Vos achats (« Supprimer les pubs », « Pro », certificats spécialisés).</strong> Ils sont liés à votre compte Google Play ou App Store, pas à votre compte PetroGram. Supprimer le compte ne les change pas.',
    '<strong>Les rapports de plantage et les statistiques d’utilisation anonymes.</strong> Ils ne sont pas liés à votre compte et ne contiennent ni nom ni e-mail. Les rapports de plantage sont conservés 90 jours. Vous pouvez désactiver les deux dans Paramètres → Confidentialité.',
    '<strong>Les compteurs d’utilisation.</strong> De petits compteurs qui limitent la fréquence d’utilisation de chaque partie de notre serveur sont conservés pendant 30 jours après leur dernière utilisation, afin qu’on ne puisse pas remettre les limites à zéro en supprimant un compte. Ils ne contiennent que des nombres.',
    '<strong>Les e-mails que vous nous avez envoyés.</strong> Ils ne font pas partie du compte. Si vous voulez qu’ils soient supprimés aussi, dites-le dans votre e-mail.',
  ],
  h_part='Supprimer seulement vos données du classement et garder le compte',
  part='Dans l’app, ouvrez le <strong>Classement</strong>, ouvrez son menu et choisissez <strong>Quitter le classement</strong>. Votre nom et vos résultats sont supprimés du classement immédiatement. Votre compte et votre copie synchronisée restent.',
  h_more='En savoir plus',
  more='La <a href="{PRIVACY}">politique de confidentialité de PetroGram</a> explique toutes les données utilisées par l’app. Questions : {ASK}.',
),
'zh': dict(
  h1='删除您的 PetroGram 账号',
  meta='应用：PetroGram · 开发者：Vatani Tech<br>\n  最后更新：2026 年 12 月 25 日',
  intro='PetroGram 应用中的账号是可选的。如果您创建了账号，可以随时删除：在应用内删除；如果您已经没有应用，也可以通过电子邮件申请。账号删除后无法恢复。',
  h_app='方法一：在应用内',
  app_steps=[
    '打开 PetroGram，进入<strong>设置 → 账号</strong>。',
    '点击<strong>删除我的账号</strong>并确认。',
  ],
  app_note='账号和下面列出的数据会立即删除。如果您在另一部手机或平板电脑上也登录了同一个账号，请先在那里退出登录（或在那里卸载应用）；否则该设备可能会把您的数据重新上传到云端。为安全起见，应用可能会先要求您退出登录后重新登录；如果您通过 Apple 登录，则会要求您通过 Apple 再次确认。',
  h_mail='方法二：通过电子邮件，无需应用',
  mail_steps=[
    '用您账号的电子邮件地址写信至 {MAIL}。',
    '邮件主题请写“Delete my PetroGram account”。',
    '我们会回信到您账号的电子邮件地址，请您确认。请回复那封邮件：只有在您从该地址确认后，我们才会删除账号，这样其他人就无法让我们删除您的账号。',
  ],
  mail_note='我们会在收到您的确认后 30 天内删除账号，完成后通过电子邮件通知您。方法一（在应用内）更快。',
  h_del='会删除的内容',
  del_items=[
    '<strong>您的登录账号：</strong>您的电子邮件地址和密码。如果您通过 Google 或 Apple 登录，还会删除与 Google 或 Apple 的关联，以及 Google 在登录时提供给我们的姓名和头像链接。',
    '<strong>您的排行榜数据：</strong>应用给您的名字、您在排行榜上的成绩条目以及您的排名测验记录。',
    '<strong>应用数据在云端的同步副本：</strong>您的笔记、收藏、抽认卡进度、面试标记、测验成绩、待复习的错题、徽章、其他学习进度以及部分应用设置。',
  ],
  # Shown only for the apps that have the certificate (delete_secs).
  del_cert='<strong>您的公开证书页面，</strong>如果您曾将结业证书放到网上：上面的姓名、您的成绩、日期和编号。指向它的链接（例如 LinkedIn 上的链接）将失效；请自行从 LinkedIn 个人资料中删除该条目。',
  # Shown only on PetroGram's page (its server; OreGram's is not switched on).
  del_server='<strong>我们的服务器为您的账号保存的数据：</strong>您的证书考试记录以及服务器核验购买的记录。',
  h_keep='不会删除的内容',
  keep_items=[
    '<strong>手机上的数据。</strong>您的笔记、学习进度和设置会保留在手机上的应用中，直到您卸载应用或清除其数据。如果您开启了手机自带的备份，备份中也可能有一份；我们无法查看。',
    '<strong>您的购买（“去除广告”、“Pro”、专业证书）。</strong>它们属于您的 Google Play 或 App Store 账户，而不属于您的 PetroGram 账号。删除账号不会影响它们。',
    '<strong>崩溃报告和匿名使用统计。</strong>它们与您的账号没有关联，不含姓名或电子邮件。崩溃报告保存 90 天。您可以在“设置 → 隐私”中关闭这两项。',
    '<strong>使用计数器。</strong>用来限制我们服务器各项功能使用频率的小计数器，会在最后一次使用后保留 30 天，这样就无法通过删除账号来重置限制。它们只包含数字。',
    '<strong>您发给我们的邮件。</strong>它们不属于账号的一部分。如果您希望一并删除，请在邮件中说明。',
  ],
  h_part='只删除排行榜数据，保留账号',
  part='在应用中打开<strong>排行榜</strong>，打开其菜单并选择<strong>退出排行榜</strong>。您的名字和成绩会立即从排行榜删除。您的账号和同步副本会保留。',
  h_more='更多信息',
  more='<a href="{PRIVACY}">PetroGram 隐私政策</a>说明了应用使用的全部数据。如有疑问，请联系 {ASK}。',
),
}
assert list(DEL) == list(DOC_LANGS), 'delete_texts.py: one block per language, in the order of DOC_LANGS'
for _l, _d in DEL.items():
    assert set(_d) == set(DEL['en']) and all(_d.values()), ('a text is missing in delete_texts.py', _l)
    assert all(len(_d[_k]) == len(DEL['en'][_k]) for _k in ('app_steps', 'mail_steps', 'del_items', 'keep_items')), _l


# The apps where a person can put a certificate of completion online.
CERT_APPS = ('petrogram', 'oregram')


def delete_secs(app='petrogram'):
    """The sections of the page (language -> HTML), for the site language
    being built. The link to the privacy policy leads to the same language:
    its own page in Azerbaijani and Russian, its part of the English page
    for the others. app: the app's folder on the site (build.py changes the
    name and the date for an app other than PetroGram)."""
    def items(rows):
        return '\n'.join(f'    <li>{r}</li>' for r in rows)

    out = {}
    for l, d in DEL.items():
        privacy = f'/{app}/privacy/#{l}' if L == 'en' else f'{PRE[L]}/{app}/privacy/'
        rtl = ' dir="rtl"' if l == 'ar' else ''
        hl = 'zh-Hans' if l == 'zh' else l
        sec = f'''<section id="{l}" lang="{hl}"{rtl}>
  <h1>{d['h1']}</h1>
  <p class="meta">{d['meta']}</p>
  <p>{d['intro']}</p>

  <h2>{d['h_app']}</h2>
  <ol>
{items(d['app_steps'])}
  </ol>
  <p>{d['app_note']}</p>

  <h2>{d['h_mail']}</h2>
  <ol>
{items(d['mail_steps'])}
  </ol>
  <p>{d['mail_note']}</p>

  <h2>{d['h_del']}</h2>
  <ul>
{items(d['del_items'] + ([d['del_cert']] if app in CERT_APPS else []) + ([d['del_server']] if app == 'petrogram' else []))}
  </ul>

  <h2>{d['h_keep']}</h2>
  <ul>
{items(d['keep_items'])}
  </ul>

  <h2>{d['h_part']}</h2>
  <p>{d['part']}</p>

  <h2>{d['h_more']}</h2>
  <p>{d['more']}</p>
</section>'''
        out[l] = sec.replace('{MAIL}', DEL_MAIL).replace('{ASK}', DEL_ASK).replace('{PRIVACY}', privacy)
    return out


# /geo-rulers/delete-account/: Geo-Rulers has no account, so the page only
# says so and tells how to delete what the app keeps on the phone (the list
# of section 2 of its privacy policy, solo_texts_more.py). {PRIVACY} is the
# address of that policy, {ASK} the email link.
NOACC = {
'en': dict(
  h1='Geo-Rulers has no account',
  meta='App: Geo-Rulers · Developer: Vatani Tech<br>\n  Last updated: 29 November 2026',
  intro='Geo-Rulers has no account and no sign-in, so there is no account to delete. We hold no profile of you.',
  phone='What the app keeps is saved on your phone: your settings, the ruler calibration, whether you bought "Remove ads", your ad consent choice, the draft of the message you are writing to us, messages to us not sent yet and any photo still in the app\'s own storage. To delete it, clear the app\'s data in your phone\'s settings or uninstall the app. The "Remove ads" purchase itself belongs to your Google Play or App Store account and stays.',
  more='The <a href="{PRIVACY}">Geo-Rulers privacy policy</a> explains the crash reports, the usage statistics and the messages you send from the app, and how long they are kept. You can turn off crash reports and statistics in Settings → Privacy. To have a message you sent deleted, or with any question, write to {ASK}.',
),
'az': dict(
  h1='Geo-Rulers-da hesab yoxdur',
  meta='Tətbiq: Geo-Rulers · Tərtibatçı: Vatani Tech<br>\n  Son yenilənmə: 29 noyabr 2026',
  intro='Geo-Rulers-da hesab yoxdur və hesaba daxil olmaq lazım deyil, ona görə də silinəcək hesab yoxdur. Biz sizin haqqınızda profil saxlamırıq.',
  phone='Tətbiqin saxladığı məlumat telefonunuzdadır: ayarlarınız, xətkeşin kalibrləməsi, “Reklamı sil” alıb-almadığınız, reklam razılığı seçiminiz, bizə yazdığınız mesajın qaralaması, bizə hələ göndərilməmiş mesajlar və tətbiqin öz yaddaşında qalmış şəkil, əgər varsa. Bunları silmək üçün telefonun ayarlarında tətbiqin məlumatlarını təmizləyin və ya tətbiqi silin. “Reklamı sil” alışının özü Google Play və ya App Store hesabınıza aiddir və qalır.',
  more='Xəta hesabatlarını, istifadə statistikasını, tətbiqdən göndərdiyiniz mesajları və onların nə qədər saxlandığını <a href="{PRIVACY}">Geo-Rulers məxfilik siyasəti</a> izah edir. Xəta hesabatlarını və statistikanı Ayarlar → Məxfilik bölməsində söndürə bilərsiniz. Göndərdiyiniz mesajın silinməsini istəyirsinizsə və ya sualınız varsa, {ASK} ünvanına yazın.',
),
'ru': dict(
  h1='В Geo-Rulers нет аккаунта',
  meta='Приложение: Geo-Rulers · Разработчик: Vatani Tech<br>\n  Последнее обновление: 29 ноября 2026 г.',
  intro='В Geo-Rulers нет ни аккаунта, ни входа, поэтому удалять аккаунт не нужно. Мы не храним ваш профиль.',
  phone='Всё, что хранит приложение, сохранено на вашем телефоне: настройки, калибровка линейки, купили ли вы «Убрать рекламу», ваш выбор согласия на рекламу, черновик сообщения, которое вы пишете нам, ещё не отправленные нам сообщения и фотография, если она ещё осталась в собственном хранилище приложения. Чтобы удалить всё это, очистите данные приложения в настройках телефона или удалите приложение. Сама покупка «Убрать рекламу» принадлежит вашему аккаунту Google Play или App Store и сохраняется.',
  more='Отчёты о сбоях, статистика использования и сообщения, которые вы отправляете из приложения, а также сроки их хранения описаны в <a href="{PRIVACY}">политике конфиденциальности Geo-Rulers</a>. Отчёты о сбоях и статистику можно отключить в разделе Настройки → Конфиденциальность. Чтобы мы удалили отправленное вами сообщение, или если у вас есть вопрос, напишите на {ASK}.',
),
'ar': dict(
  h1='لا يوجد حساب في Geo-Rulers',
  meta='التطبيق: Geo-Rulers · المطوّر: Vatani Tech<br>\n  آخر تحديث: 29 نوفمبر 2026',
  intro='لا يوجد في Geo-Rulers حساب ولا تسجيل دخول، لذلك لا يوجد حساب لحذفه. ولا نحتفظ بملف شخصي عنك.',
  phone='ما يحتفظ به التطبيق محفوظ على هاتفك: إعداداتك، ومعايرة المسطرة، وما إذا كنت قد اشتريت «إزالة الإعلانات»، واختيارك بشأن الموافقة على الإعلانات، ومسودة الرسالة التي تكتبها لنا، والرسائل الموجّهة إلينا التي لم تُرسل بعد، وأي صورة ما زالت في مساحة التخزين الخاصة بالتطبيق. لحذف ذلك، امسح بيانات التطبيق من إعدادات هاتفك أو ألغِ تثبيت التطبيق. أما شراء «إزالة الإعلانات» نفسه فيتبع حسابك في Google Play أو App Store ويبقى.',
  more='تشرح <a href="{PRIVACY}">سياسة الخصوصية لتطبيق Geo-Rulers</a> تقارير الأعطال وإحصاءات الاستخدام والرسائل التي ترسلها من التطبيق، ومدة الاحتفاظ بها. يمكنك إيقاف تقارير الأعطال والإحصاءات من الإعدادات ← الخصوصية. لحذف رسالة أرسلتها، أو لأي سؤال، راسلنا على {ASK}.',
),
'es': dict(
  h1='Geo-Rulers no tiene cuentas',
  meta='Aplicación: Geo-Rulers · Desarrollador: Vatani Tech<br>\n  Última actualización: 29 de noviembre de 2026',
  intro='Geo-Rulers no tiene cuentas de usuario ni inicio de sesión, así que no hay ninguna cuenta que eliminar. No guardamos ningún perfil tuyo.',
  phone='Lo que guarda la app está en tu teléfono: tus ajustes, la calibración de la regla, si compraste «Quitar anuncios», tu elección de consentimiento de anuncios, el borrador del mensaje que nos estás escribiendo, los mensajes para nosotros aún no enviados y cualquier foto que siga en el almacenamiento propio de la app. Para eliminarlo, borra los datos de la app en los ajustes del teléfono o desinstala la app. La compra de «Quitar anuncios» en sí pertenece a tu cuenta de Google Play o del App Store y se conserva.',
  more='La <a href="{PRIVACY}">política de privacidad de Geo-Rulers</a> explica los informes de fallos, las estadísticas de uso y los mensajes que envías desde la app, y cuánto tiempo se guardan. Puedes desactivar los informes de fallos y las estadísticas en Ajustes → Privacidad. Para que eliminemos un mensaje que enviaste, o para cualquier pregunta, escribe a {ASK}.',
),
'fr': dict(
  h1='Geo-Rulers n’a pas de compte',
  meta='Application : Geo-Rulers · Développeur : Vatani Tech<br>\n  Dernière mise à jour : 29 novembre 2026',
  intro='Geo-Rulers n’utilise aucun compte ni aucune connexion : il n’y a donc aucun compte à supprimer. Nous ne détenons aucun profil vous concernant.',
  phone='Ce que l’app conserve est enregistré sur votre téléphone : vos réglages, l’étalonnage de la règle, si vous avez acheté « Supprimer les pubs », votre choix de consentement publicitaire, le brouillon du message que vous nous écrivez, les messages pour nous pas encore envoyés et toute photo restée dans le stockage propre de l’app. Pour les supprimer, effacez les données de l’app dans les réglages du téléphone ou désinstallez l’app. L’achat « Supprimer les pubs » lui-même appartient à votre compte Google Play ou App Store et est conservé.',
  more='La <a href="{PRIVACY}">politique de confidentialité de Geo-Rulers</a> explique les rapports de plantage, les statistiques d’utilisation et les messages que vous envoyez depuis l’app, ainsi que leur durée de conservation. Vous pouvez désactiver les rapports de plantage et les statistiques dans Paramètres → Confidentialité. Pour faire supprimer un message que vous avez envoyé, ou pour toute question, écrivez à {ASK}.',
),
'zh': dict(
  h1='Geo-Rulers 没有账号',
  meta='应用：Geo-Rulers · 开发者：Vatani Tech<br>\n  最后更新：2026 年 11 月 29 日',
  intro='Geo-Rulers 没有账号，也无需登录，因此没有需要删除的账号。我们不保存关于您的个人资料。',
  phone='应用保存的内容都在您的手机上：您的设置、尺子的校准、您是否已购买“去除广告”、您的广告同意选择、您正在给我们写的留言草稿、尚未发送给我们的留言，以及仍留在应用自身存储中的照片（如有）。要删除这些内容，请在手机设置中清除应用数据，或卸载应用。“去除广告”购买本身属于您的 Google Play 或 App Store 账户，会继续保留。',
  more='<a href="{PRIVACY}">Geo-Rulers 隐私政策</a>说明了崩溃报告、使用统计和您从应用发送的留言，以及它们的保存期限。您可以在“设置 → 隐私”中关闭崩溃报告和统计。如需删除您发送过的留言，或有任何疑问，请写信至 {ASK}。',
),
}
assert list(NOACC) == list(DOC_LANGS), 'delete_texts.py: one block of NOACC per language, in the order of DOC_LANGS'
for _l, _d in NOACC.items():
    assert set(_d) == set(NOACC['en']) and all(_d.values()), ('a text is missing in NOACC', _l)
    assert str(DEL_DAY) in _d['meta'], ('NOACC: the date is not DEL_DAY', _l)


def no_account_secs(app='geo-rulers'):
    """The sections of the page of an app without an account (language ->
    HTML), like delete_secs(): the link to the privacy policy leads to the
    same language."""
    out = {}
    for l, d in NOACC.items():
        privacy = f'/{app}/privacy/#{l}' if L == 'en' else f'{PRE[L]}/{app}/privacy/'
        rtl = ' dir="rtl"' if l == 'ar' else ''
        hl = 'zh-Hans' if l == 'zh' else l
        sec = f'''<section id="{l}" lang="{hl}"{rtl}>
  <h1>{d['h1']}</h1>
  <p class="meta">{d['meta']}</p>
  <p>{d['intro']}</p>
  <p>{d['phone']}</p>
  <p>{d['more']}</p>
</section>'''
        out[l] = sec.replace('{ASK}', DEL_ASK).replace('{PRIVACY}', privacy)
    return out
