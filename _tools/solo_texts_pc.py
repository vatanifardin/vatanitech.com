# Privacy policies and terms of use of the two programs for Windows, Agah and
# Azphalt (24 December 2026), in the site's three languages: /<app>/privacy/
# and /<app>/terms/. Added to SOLO_DOCS of solo_texts.py (same plain lines:
# "# " the title, "@ " a small grey line, "## " a heading, "- " a list item,
# anything else a paragraph; {MAIL} is the support address).
#
# Each sentence says what the program does as its repository stood on
# 24 December 2026. When a program changes what it stores or sends, change
# its text here, change the date, and rebuild.
#   - Agah (repository "agah", version 0.2.4): no account, ads, statistics,
#     crash reports or update check. Its only use of the internet is
#     fetch() in core/worker.mjs: the download of a language model
#     (core/models.mjs: Gemma 4 E2B and E4B from huggingface.co), started by
#     the Download button only. The window is refused every internet address
#     (main.mjs). Everything is kept in Electron's userData folder
#     (core/store.mjs, core/worker.mjs): docs/ (a copy of each PDF, its text
#     and index), history.json (the last 300 questions, with the marks),
#     settings.json, log.txt (no question text), models/. Nothing is
#     encrypted. Uninstalling leaves that folder (build/installer.nsi). The
#     button names in quotation marks are the program's own (ui/strings.js):
#     change them here when they change there. The terms say what its README
#     says under "Known limits": no engineer has checked its tests; three of
#     the sample documents were written for testing.
SOLO_DOCS['agah'] = {
  'privacy': {
    'en': '''# Agah Privacy Policy
@ Effective date: 24 December 2026
@ Developer: Vatani Tech (Fardin Vatani), Baku, Azerbaijan
## 1. Summary
Agah is a program for Windows PC that answers questions from your own PDF documents. It is still being made and is not released yet. Agah collects no personal data: it has no account, no ads, no usage statistics, no crash reports and no update check. Your documents, your questions and the answers stay on your computer: the search and the language model run on the computer itself, and nothing is sent to us or to anyone else. The program uses the internet for one thing only: to download a language model when you press “Download” (section 3).
## 2. Information stored on your computer
Agah keeps the following on your computer:
- a copy of every PDF you add, the text read from it (for a scanned page, the text read from its picture) and the index it searches in;
- your last 300 questions and their answers, with the quoted lines, the names and pages of the documents and your “Correct / Wrong” marks;
- its settings: the language, the language model you chose and, if you loaded a model from a file, where that file is;
- a log of its work: times, the name of the model, how long each question took, whether an answer was found, and error messages. The log does not hold the text of your questions; an error message can contain the name or location of a file;
- the language models you download, and the technical files of its window (such as a cache).
These are in Agah's own data folder in your Windows user profile (AppData); a language model can also be in a “models” folder beside the program. The program does not encrypt them: whoever can open your Windows account can read them. None of it is sent anywhere.
“Remove” beside a document deletes its copy, its text and its index; questions already answered from it stay in the history until you press “Delete question history” in Settings. “Save as CSV” writes the questions and answers to a file in a place you choose; that file is then yours to keep or delete. Uninstalling removes the program only: your documents, the history, the log and the models stay in the data folder until you delete that folder yourself.
Your documents may contain personal data of other people. Agah only reads them on your computer; you stay responsible for them.
## 3. Internet use
Agah works without the internet. Its window cannot open any internet address. Reading the PDFs, reading scanned pages, searching and writing the answer all happen on your computer.
The one exception is the language model, which must be on the computer before the first question. When you press “Download” in the program, and only then, it downloads the model you chose (Gemma 4 E2B, about 3 GB, or Gemma 4 E4B, about 5 GB) from Hugging Face (huggingface.co), a website for AI models. The program adds no account, no identifier and nothing about you or your documents to the request. As with any download, the servers of Hugging Face and of the delivery network it uses receive your computer's IP address and handle it under Hugging Face's own privacy policy. The program checks the downloaded file and deletes it if it arrived damaged. You can do without the download: “Load a model from a file (USB)” takes a model file you already have.
## 4. Third-party services
Agah sends no data to any third party. Only the download of a model reaches Hugging Face (section 3). The Gemma models were made by Google, but they run on your computer: Google receives nothing from the program.
## 5. Children
The program does not collect personal data from anyone, including children.
## 6. Changes
The program is in development. If a later version adds features that use the internet, such as an update check, crash reports or statistics, this policy will be updated before that version is published. The date at the top shows the latest version.
## 7. Contact
Vatani Tech (Fardin Vatani), Baku, Azerbaijan. Email: {MAIL}''',
    'az': '''# Agah Məxfilik Siyasəti
@ Qüvvəyə minmə tarixi: 24 dekabr 2026
@ Tərtibatçı: Vatani Tech (Fardin Vatani), Bakı, Azərbaycan
## 1. Xülasə
Agah Windows kompüteri üçün proqramdır: suallarınıza öz PDF sənədlərinizdən cavab verir. Proqram hələ hazırlanır və buraxılmayıb. Agah heç bir şəxsi məlumat toplamır: onda hesab, reklam, istifadə statistikası, xəta hesabatları və yeniləmə yoxlaması yoxdur. Sənədləriniz, suallarınız və cavablar kompüterinizdə qalır: axtarış və dil modeli kompüterin özündə işləyir, nə bizə, nə də başqasına heç nə göndərilmir. Proqram internetdən yalnız bir iş üçün istifadə edir: “Yüklə” düyməsini basdıqda dil modelini yükləmək üçün (bölmə 3).
## 2. Kompüterinizdə saxlanılan məlumat
Agah kompüterinizdə bunları saxlayır:
- əlavə etdiyiniz hər PDF-in surətini, ondan oxunan mətni (skan olunmuş səhifədə şəkildən oxunan mətni) və axtarış üçün indeksi;
- son 300 sualınızı və onların cavablarını: sitat gətirilən sətirlər, sənədlərin adları və səhifələri və “Düzdür / Səhvdir” qeydlərinizlə birlikdə;
- ayarlarını: dili, seçdiyiniz dil modelini və modeli fayldan yükləmisinizsə, həmin faylın yerini;
- iş jurnalını: vaxtlar, modelin adı, hər sualın nə qədər çəkdiyi, cavabın tapılıb-tapılmadığı və xəta mesajları. Jurnalda suallarınızın mətni olmur; xəta mesajında faylın adı və ya yeri ola bilər;
- yüklədiyiniz dil modellərini və pəncərəsinin texniki fayllarını (məsələn, keş).
Bunlar Windows istifadəçi profilinizdə (AppData) Agah-ın öz məlumat qovluğundadır; dil modeli proqramın yanındakı “models” qovluğunda da ola bilər. Proqram onları şifrələmir: Windows hesabınızı aça bilən hər kəs onları oxuya bilər. Bunların heç biri heç yerə göndərilmir.
Sənədin yanındakı “Sil” düyməsi onun surətini, mətnini və indeksini silir; ondan artıq cavablandırılmış suallar Ayarlarda “Suallar tarixçəsini sil” düyməsini basana qədər tarixçədə qalır. “CSV kimi saxla” sualları və cavabları seçdiyiniz yerdə fayla yazır; sonra o faylı saxlamaq və ya silmək sizin işinizdir. Proqramı sildikdə yalnız proqramın özü silinir: sənədləriniz, tarixçə, jurnal və modellər məlumat qovluğunda qalır və siz o qovluğu özünüz silənə qədər orada olur.
Sənədlərinizdə başqa şəxslərin şəxsi məlumatları ola bilər. Agah onları yalnız kompüterinizdə oxuyur; onlara görə məsuliyyət sizdə qalır.
## 3. İnternetdən istifadə
Agah internetsiz işləyir. Pəncərəsi heç bir internet ünvanını aça bilmir. PDF-lərin oxunması, skan olunmuş səhifələrin oxunması, axtarış və cavabın yazılması kompüterinizdə baş verir.
Yeganə istisna dil modelidir: o, ilk sualdan əvvəl kompüterdə olmalıdır. Proqramda “Yüklə” düyməsini basdıqda, yalnız onda, proqram seçdiyiniz modeli (Gemma 4 E2B, təxminən 3 GB, və ya Gemma 4 E4B, təxminən 5 GB) Hugging Face-dən (huggingface.co), süni intellekt modelləri saytından yükləyir. Proqram sorğuya hesab, identifikator və sizin, yaxud sənədləriniz haqqında heç nə əlavə etmir. Hər yükləmədə olduğu kimi, Hugging Face-in və onun istifadə etdiyi çatdırılma şəbəkəsinin serverləri kompüterinizin IP ünvanını alır və onu Hugging Face-in öz məxfilik siyasətinə uyğun emal edir. Proqram yüklənmiş faylı yoxlayır və fayl zədəli gəlibsə, onu silir. Yükləmədən də keçinmək olar: “Modeli fayldan yüklə (USB)” sizdə artıq olan model faylını götürür.
## 4. Üçüncü tərəf xidmətləri
Agah heç bir üçüncü tərəfə məlumat göndərmir. Hugging Face-ə yalnız modelin yüklənməsi çatır (bölmə 3). Gemma modellərini Google yaradıb, amma onlar sizin kompüterinizdə işləyir: Google proqramdan heç nə almır.
## 5. Uşaqlar
Proqram heç kimdən, o cümlədən uşaqlardan şəxsi məlumat toplamır.
## 6. Dəyişikliklər
Proqram hazırlanma mərhələsindədir. Sonrakı versiyaya internetdən istifadə edən funksiyalar (məsələn, yeniləmə yoxlaması, xəta hesabatları və ya statistika) əlavə olunarsa, bu siyasət həmin versiya dərc edilməzdən əvvəl yenilənəcək. Yuxarıdakı tarix son versiyanı göstərir.
## 7. Əlaqə
Vatani Tech (Fardin Vatani), Bakı, Azərbaycan. E-poçt: {MAIL}''',
    'ru': '''# Политика конфиденциальности Agah
@ Дата вступления в силу: 24 декабря 2026 г.
@ Разработчик: Vatani Tech (Fardin Vatani), Баку, Азербайджан
## 1. Кратко
Agah — программа для ПК с Windows, которая отвечает на вопросы по вашим собственным PDF-документам. Она ещё создаётся и пока не выпущена. Agah не собирает персональные данные: в ней нет аккаунта, рекламы, статистики использования, отчётов о сбоях и проверки обновлений. Ваши документы, вопросы и ответы остаются на вашем компьютере: поиск и языковая модель работают на самом компьютере, и ничего не отправляется ни нам, ни кому-либо ещё. Интернет используется только для одного: чтобы скачать языковую модель, когда вы нажимаете «Скачать» (раздел 3).
## 2. Данные, которые хранятся на вашем компьютере
Agah хранит на вашем компьютере:
- копию каждого добавленного PDF, прочитанный из него текст (для отсканированной страницы — текст, прочитанный с её изображения) и индекс для поиска;
- ваши последние 300 вопросов и ответы на них: с процитированными строками, названиями и страницами документов и вашими отметками «Верно / Неверно»;
- свои настройки: язык, выбранную языковую модель и, если вы загрузили модель из файла, расположение этого файла;
- журнал работы: время, название модели, сколько занял каждый вопрос, найден ли ответ, и сообщения об ошибках. Текста ваших вопросов в журнале нет; в сообщении об ошибке может быть имя или расположение файла;
- скачанные вами языковые модели и технические файлы своего окна (например, кэш).
Всё это лежит в собственной папке данных Agah в вашем профиле пользователя Windows (AppData); языковая модель может также находиться в папке «models» рядом с программой. Программа их не шифрует: прочитать их может любой, кто может войти в вашу учётную запись Windows. Ничто из этого никуда не отправляется.
Кнопка «Удалить» рядом с документом удаляет его копию, текст и индекс; вопросы, на которые уже был дан ответ по этому документу, остаются в истории, пока вы не нажмёте «Удалить историю вопросов» в настройках. «Сохранить как CSV» записывает вопросы и ответы в файл в выбранном вами месте; дальше хранить или удалить этот файл решаете вы. Удаление программы удаляет только саму программу: ваши документы, история, журнал и модели остаются в папке данных, пока вы сами не удалите эту папку.
В ваших документах могут быть персональные данные других людей. Agah только читает их на вашем компьютере; ответственность за них остаётся на вас.
## 3. Использование интернета
Agah работает без интернета. Её окно не может открыть ни один интернет-адрес. Чтение PDF, чтение отсканированных страниц, поиск и составление ответа происходят на вашем компьютере.
Единственное исключение — языковая модель: она должна быть на компьютере до первого вопроса. Когда вы нажимаете в программе «Скачать», и только тогда, программа скачивает выбранную модель (Gemma 4 E2B, около 3 ГБ, или Gemma 4 E4B, около 5 ГБ) с Hugging Face (huggingface.co), сайта моделей искусственного интеллекта. Программа не добавляет к запросу ни аккаунта, ни идентификатора, ни чего-либо о вас или ваших документах. Как и при любой загрузке, серверы Hugging Face и сети доставки, которой он пользуется, получают IP-адрес вашего компьютера и обрабатывают его по собственной политике конфиденциальности Hugging Face. Программа проверяет скачанный файл и удаляет его, если он пришёл повреждённым. Можно обойтись и без загрузки: «Загрузить модель из файла (USB)» берёт файл модели, который у вас уже есть.
## 4. Сторонние сервисы
Agah не отправляет данные третьим лицам. До Hugging Face доходит только загрузка модели (раздел 3). Модели Gemma созданы Google, но работают на вашем компьютере: Google ничего не получает от программы.
## 5. Дети
Программа не собирает персональные данные ни у кого, включая детей.
## 6. Изменения
Программа находится в разработке. Если в следующей версии появятся функции, использующие интернет (например, проверка обновлений, отчёты о сбоях или статистика), эта политика будет обновлена до публикации такой версии. Дата вверху показывает последнюю версию.
## 7. Контакты
Vatani Tech (Fardin Vatani), Баку, Азербайджан. Электронная почта: {MAIL}''',
  },
  'terms': {
    'en': '''# Agah – Terms of use
By using Agah you agree to these terms. They are short and written in plain language.
## 1. Check the source page
Agah finds passages in your own documents, quotes them and shows the page they stand on. It helps you find and read; it does not replace the document. Its answers are made by software, including a language model, and can be wrong or incomplete. “Not found in the documents” does not prove that the documents say nothing about the question. Text read from a scanned page can contain reading mistakes, above all in numbers, and a translated answer can be imprecise. Before you act on an answer, read the source page yourself. For work where a mistake can harm people, equipment or the environment, the original document, your company's procedures and the instructions of the person responsible come first, never Agah alone. You use the answers at your own risk.
## 2. Still being made
Agah is in development and has not been released. The tests of its answers have not been checked by an engineer, and the program has not been tried on every kind of computer and document.
## 3. No warranty
The program is provided “as is”, without any warranty. To the extent the law allows, the developer is not liable for any loss or damage resulting from its use.
## 4. Your documents and the samples
You choose the documents and are responsible for having the right to use them. The sample documents that come with the program are there for trying it out. Three of them (marked “NUMUNE” or “SAMPLE”) were written for testing and are not real manuals; the others are copies that may be out of date. Do not work from any of them.
## 5. Content and licences
The program belongs to the developer. It contains software, data and typefaces of other authors, used under their own licences; “Licences” in Settings lists them. The Gemma language models were made by Google and are offered under the Apache License 2.0. Model names belong to their owners, who do not endorse Agah.
## 6. Changes and contact
These terms may change with new versions of the program. Questions: write to {MAIL}. Privacy: see the privacy policy.
@ Last updated: 24 December 2026''',
    'az': '''# Agah – İstifadə şərtləri
Agah-dan istifadə etməklə bu şərtlərlə razılaşırsınız. Onlar qısadır və sadə dillə yazılıb.
## 1. Mənbə səhifəni yoxlayın
Agah öz sənədlərinizdə uyğun yerləri tapır, onlardan sitat gətirir və yazıldıqları səhifəni göstərir. O, tapmağa və oxumağa kömək edir; sənədi əvəz etmir. Cavablarını proqram təminatı, o cümlədən dil modeli hazırlayır və onlar səhv və ya natamam ola bilər. “Sənədlərdə tapılmadı” cavabı sənədlərdə bu sual barədə heç nə olmadığını sübut etmir. Skan olunmuş səhifədən oxunan mətndə oxu səhvləri, xüsusən rəqəmlərdə, ola bilər; tərcümə olunmuş cavab qeyri-dəqiq ola bilər. Cavaba əsasən hərəkət etməzdən əvvəl mənbə səhifəni özünüz oxuyun. Səhvin insanlara, avadanlığa və ya ətraf mühitə zərər vura biləcəyi işlərdə əsas olan sənədin əsli, şirkətinizin qaydaları və məsul şəxsin göstərişləridir, heç vaxt təkcə Agah deyil. Cavablardan öz riskinizlə istifadə edirsiniz.
## 2. Hələ hazırlanır
Agah hazırlanma mərhələsindədir və buraxılmayıb. Cavablarının sınaqlarını mühəndis yoxlamayıb, proqram isə hər növ kompüterdə və sənəddə sınanmayıb.
## 3. Zəmanət yoxdur
Proqram heç bir zəmanət olmadan “olduğu kimi” təqdim olunur. Qanunun icazə verdiyi həddə tərtibatçı onun istifadəsindən yaranan heç bir itki və ya ziyana görə məsuliyyət daşımır.
## 4. Sənədləriniz və nümunələr
Sənədləri siz seçirsiniz və onlardan istifadə hüququnuzun olmasına görə məsuliyyət daşıyırsınız. Proqramla gələn nümunə sənədlər onu sınamaq üçündür. Onlardan üçü (“NUMUNE” və ya “SAMPLE” ilə işarələnib) sınaq üçün yazılıb və əsl təlimat deyil; qalanları köhnəlmiş ola bilən surətlərdir. Onların heç birinə əsasən iş görməyin.
## 5. Məzmun və lisenziyalar
Proqram tərtibatçıya məxsusdur. Onda başqa müəlliflərin proqram təminatı, məlumatları və şriftləri var; onlar öz lisenziyaları ilə istifadə olunur və Ayarlardakı “Lisenziyalar” onları sadalayır. Gemma dil modellərini Google yaradıb və onlar Apache License 2.0 ilə təqdim olunur. Modellərin adları öz sahiblərinə məxsusdur; onlar Agah-ı dəstəkləmir.
## 6. Dəyişikliklər və əlaqə
Bu şərtlər proqramın yeni versiyaları ilə dəyişə bilər. Suallar üçün {MAIL} ünvanına yazın. Məxfilik: “Məxfilik siyasəti”nə baxın.
@ Son yenilənmə: 24 dekabr 2026''',
    'ru': '''# Agah – Условия использования
Используя Agah, вы соглашаетесь с этими условиями. Они короткие и написаны простым языком.
## 1. Проверяйте страницу источника
Agah находит нужные места в ваших собственных документах, цитирует их и показывает страницу, на которой они стоят. Она помогает найти и прочитать, но не заменяет документ. Её ответы составляет программное обеспечение, в том числе языковая модель, и они могут быть ошибочными или неполными. Ответ «Не найдено в документах» не доказывает, что в документах об этом ничего нет. В тексте, прочитанном с отсканированной страницы, возможны ошибки распознавания, прежде всего в числах, а переведённый ответ может быть неточным. Прежде чем действовать по ответу, прочитайте страницу источника сами. В работах, где ошибка может навредить людям, оборудованию или окружающей среде, главными остаются оригинал документа, процедуры вашей компании и указания ответственного лица, и никогда не один только Agah. Вы используете ответы на свой риск.
## 2. Ещё создаётся
Agah находится в разработке и пока не выпущена. Проверки её ответов не проверял инженер, и программа не испытана на всех видах компьютеров и документов.
## 3. Без гарантий
Программа предоставляется «как есть», без каких-либо гарантий. В пределах, допускаемых законом, разработчик не несёт ответственности за любые убытки или ущерб от её использования.
## 4. Ваши документы и примеры
Документы выбираете вы, и вы отвечаете за то, что имеете право ими пользоваться. Примеры документов, которые идут с программой, нужны, чтобы её попробовать. Три из них (с пометкой «NUMUNE» или «SAMPLE») написаны для проверки и не являются настоящими руководствами; остальные — копии, которые могут быть устаревшими. Не работайте ни по одному из них.
## 5. Содержимое и лицензии
Программа принадлежит разработчику. В ней есть программное обеспечение, данные и шрифты других авторов, которые используются по их собственным лицензиям; их перечисляют «Лицензии» в настройках. Языковые модели Gemma созданы Google и предлагаются по лицензии Apache License 2.0. Названия моделей принадлежат их владельцам; они не поддерживают и не рекомендуют Agah.
## 6. Изменения и связь
Эти условия могут меняться с новыми версиями программы. Вопросы: пишите на {MAIL}. Конфиденциальность: см. «Политику конфиденциальности».
@ Последнее обновление: 24 декабря 2026 г.''',
  },
}

#   - Azphalt (repository "Azphalt", an Unreal Engine game; not released,
#     no version number yet): no account, sign-in, ads, purchases,
#     statistics or crash reports, and no code that uses the internet; the
#     engine's crash reporter is left out (IncludeCrashReporter=False in
#     Config/DefaultGame.ini). The map is stored with the game. It saves the
#     drive, the career and the settings, each with one earlier copy, in its
#     own folder in the user's profile, beside the technical files of Unreal
#     Engine. The policy says what the game's own "Privacy policy" page says
#     (its menu is in English, so "Privacy policy" and "New game" stay in
#     English in every language): change the two together. The terms name
#     the owners of the map data as the Azphalt page does (ap_credits in
#     site_texts.py; Docs/DataAndIP.md of the game), and say what its
#     README says: distances and timetables are for play, not navigation.
#     Azphalt is a working title.
SOLO_DOCS['azphalt'] = {
  'privacy': {
    'en': '''# Azphalt Privacy Policy
@ Effective date: 24 December 2026
@ Developer: Vatani Tech (Fardin Vatani), Baku, Azerbaijan
## 1. Summary
Azphalt is an open-world driving game for Windows PC, set on the roads of Azerbaijan. It is still being made and is not released yet; Azphalt is its working title. The game collects no personal data: it has no account, no sign-in, no ads, no purchases, no usage statistics and no crash reports. It does not use the internet: there is no online play, and its map is stored with the game. Everything it saves stays on your computer.
## 2. Information stored on your computer
The game saves the following on your computer:
- your drive: where the car is, the car and its damage, the distance driven, the streets you have explored, and the game's day, clock and weather;
- your career: money, jobs done, how many times the police caught you or you got away, penalty points, medals, and the cars you own with their upgrades, paint and wear;
- your settings: speedometer, sound, picture, traffic, police, headlights and window.
The game never asks for your name or for any other text. It writes these files every minute, when you pause and when you leave, and keeps one earlier copy of each. Unreal Engine, on which the game is built, keeps technical files in the same place: picture settings, a cache that makes the picture load faster and, in some builds, a log that helps to find faults.
All of this is in the game's own folder in your Windows user profile (AppData); the “Privacy policy” page in the game's menu shows the exact folder. None of it is sent anywhere. “New game” replaces the stored drive or career. To remove everything, close the game and delete that folder. The folder is apart from the game's own files, so deleting the game does not delete it.
## 3. Internet use and devices
The game does not use the internet. It has no online play, no leaderboards, no cloud saves and no update check, and it opens no web pages. The map of the whole country comes with the game: nothing is downloaded while you play.
The game is played with the keyboard, the mouse or a gamepad. It does not use the microphone, the camera or your location: the map shows Azerbaijan, but the game does not know where you are.
## 4. Third-party services
The game sends no data to any third party. It is built with Unreal Engine of Epic Games; the engine's crash reporter is left out of the game, and the game sends nothing to Epic Games.
## 5. Children
The game does not collect personal data from anyone, including children.
## 6. Changes
The game is in development. If a later version adds features that use the internet, such as online play, purchases, an account, crash reports or statistics, this policy will be updated before that version is published. The date at the top shows the latest version.
## 7. Contact
Vatani Tech (Fardin Vatani), Baku, Azerbaijan. Email: {MAIL}''',
    'az': '''# Azphalt Məxfilik Siyasəti
@ Qüvvəyə minmə tarixi: 24 dekabr 2026
@ Tərtibatçı: Vatani Tech (Fardin Vatani), Bakı, Azərbaycan
## 1. Xülasə
Azphalt Windows kompüteri üçün açıq dünyalı sürücülük oyunudur; hadisələr Azərbaycanın yollarında baş verir. Oyun hələ hazırlanır və buraxılmayıb; Azphalt onun işçi adıdır. Oyun heç bir şəxsi məlumat toplamır: onda hesab, giriş, reklam, alış, istifadə statistikası və xəta hesabatları yoxdur. O, internetdən istifadə etmir: onlayn oyun yoxdur, xəritəsi isə oyunla birlikdə saxlanılır. Saxladığı hər şey kompüterinizdə qalır.
## 2. Kompüterinizdə saxlanılan məlumat
Oyun kompüterinizdə bunları saxlayır:
- sürüşünüzü: maşının yerini, maşını və onun zədələrini, qət edilən məsafəni, kəşf etdiyiniz küçələri, oyunun gününü, saatını və havasını;
- karyeranızı: pulu, görülən işləri, polisin sizi neçə dəfə tutduğunu və neçə dəfə qaçdığınızı, cərimə ballarını, medalları və sahib olduğunuz maşınları: təkmilləşdirmələri, rəngi və köhnəlməsi ilə;
- ayarlarınızı: spidometr, səs, təsvir, nəqliyyat axını, polis, faralar və pəncərə.
Oyun heç vaxt adınızı və ya başqa mətn soruşmur. Bu faylları hər dəqiqə, fasilə verdikdə və oyundan çıxdıqda yazır və hər birinin bir əvvəlki surətini saxlayır. Oyunun qurulduğu Unreal Engine də eyni yerdə texniki fayllar saxlayır: təsvir ayarları, təsvirin daha tez yüklənməsi üçün keş və bəzi yığmalarda nasazlıqları tapmağa kömək edən jurnal.
Bunların hamısı Windows istifadəçi profilinizdə (AppData) oyunun öz qovluğundadır; dəqiq qovluğu oyunun menyusundakı “Privacy policy” səhifəsi göstərir. Bunların heç biri heç yerə göndərilmir. “New game” saxlanmış sürüşü və ya karyeranı əvəz edir. Hər şeyi silmək üçün oyunu bağlayın və həmin qovluğu silin. Bu qovluq oyunun öz fayllarından ayrıdır, ona görə oyunu sildikdə o silinmir.
## 3. İnternetdən istifadə və cihazlar
Oyun internetdən istifadə etmir. Onda onlayn oyun, liderlər cədvəli, bulud yaddaşı və yeniləmə yoxlaması yoxdur və o, heç bir veb-səhifə açmır. Bütün ölkənin xəritəsi oyunla birlikdə gəlir: oynayarkən heç nə yüklənmir.
Oyun klaviatura, siçan və ya geympadla oynanılır. O, mikrofondan, kameradan və yerinizdən istifadə etmir: xəritə Azərbaycanı göstərir, amma oyun sizin harada olduğunuzu bilmir.
## 4. Üçüncü tərəf xidmətləri
Oyun heç bir üçüncü tərəfə məlumat göndərmir. O, Epic Games şirkətinin Unreal Engine mühərriki ilə qurulub; mühərrikin xəta hesabatı proqramı oyuna daxil edilməyib və oyun Epic Games-ə heç nə göndərmir.
## 5. Uşaqlar
Oyun heç kimdən, o cümlədən uşaqlardan şəxsi məlumat toplamır.
## 6. Dəyişikliklər
Oyun hazırlanma mərhələsindədir. Sonrakı versiyaya internetdən istifadə edən funksiyalar (məsələn, onlayn oyun, alışlar, hesab, xəta hesabatları və ya statistika) əlavə olunarsa, bu siyasət həmin versiya dərc edilməzdən əvvəl yenilənəcək. Yuxarıdakı tarix son versiyanı göstərir.
## 7. Əlaqə
Vatani Tech (Fardin Vatani), Bakı, Azərbaycan. E-poçt: {MAIL}''',
    'ru': '''# Политика конфиденциальности Azphalt
@ Дата вступления в силу: 24 декабря 2026 г.
@ Разработчик: Vatani Tech (Fardin Vatani), Баку, Азербайджан
## 1. Кратко
Azphalt — игра о вождении в открытом мире для ПК с Windows; действие происходит на дорогах Азербайджана. Она ещё создаётся и пока не выпущена; Azphalt — её рабочее название. Игра не собирает персональные данные: в ней нет аккаунта, входа, рекламы, покупок, статистики использования и отчётов о сбоях. Она не использует интернет: онлайн-игры нет, а карта хранится вместе с игрой. Всё, что она сохраняет, остаётся на вашем компьютере.
## 2. Данные, которые хранятся на вашем компьютере
Игра сохраняет на вашем компьютере:
- вашу поездку: где находится машина, машину и её повреждения, пройденное расстояние, улицы, которые вы открыли, день, время и погоду в игре;
- вашу карьеру: деньги, выполненные задания, сколько раз полиция вас поймала и сколько раз вы ушли, штрафные баллы, медали и ваши машины с их улучшениями, окраской и износом;
- ваши настройки: спидометр, звук, изображение, движение, полиция, фары и окно.
Игра никогда не спрашивает ваше имя или какой-либо другой текст. Она записывает эти файлы каждую минуту, при паузе и при выходе, и хранит одну предыдущую копию каждого. Unreal Engine, на котором построена игра, хранит там же технические файлы: настройки изображения, кэш, который ускоряет загрузку изображения, и, в некоторых сборках, журнал, помогающий находить неисправности.
Всё это лежит в собственной папке игры в вашем профиле пользователя Windows (AppData); точную папку показывает страница «Privacy policy» в меню игры. Ничто из этого никуда не отправляется. «New game» заменяет сохранённую поездку или карьеру. Чтобы удалить всё, закройте игру и удалите эту папку. Она находится отдельно от файлов самой игры, поэтому при удалении игры не удаляется.
## 3. Использование интернета и устройства
Игра не использует интернет. В ней нет онлайн-игры, таблиц лидеров, облачных сохранений и проверки обновлений, и она не открывает веб-страницы. Карта всей страны идёт вместе с игрой: во время игры ничего не скачивается.
В игру играют с клавиатуры, мышью или с геймпадом. Она не использует микрофон, камеру и ваше местоположение: карта показывает Азербайджан, но игра не знает, где вы находитесь.
## 4. Сторонние сервисы
Игра не отправляет данные третьим лицам. Она построена на Unreal Engine компании Epic Games; программа отчётов о сбоях этого движка в игру не включена, и игра ничего не отправляет Epic Games.
## 5. Дети
Игра не собирает персональные данные ни у кого, включая детей.
## 6. Изменения
Игра находится в разработке. Если в следующей версии появятся функции, использующие интернет (например, онлайн-игра, покупки, аккаунт, отчёты о сбоях или статистика), эта политика будет обновлена до публикации такой версии. Дата вверху показывает последнюю версию.
## 7. Контакты
Vatani Tech (Fardin Vatani), Баку, Азербайджан. Электронная почта: {MAIL}''',
  },
  'terms': {
    'en': '''# Azphalt – Terms of use
By playing Azphalt you agree to these terms. They are short and written in plain language.
## 1. A game, not a map
Azphalt is a game. Its roads, names, distances, signs, speed limits, bus lines and timetables are made from open map data and from estimates, for play only, and can differ from the real ones. Never use the game for navigation or to plan a real journey. The fines and penalty points in the game follow the game's own reading of the rules and are not legal information. The game does not teach driving: on a real road, follow the traffic rules and do not copy what you do in the game.
## 2. What is real and what is invented
The towns, the streets and some landmarks are real, and the map carries the names of real buildings and places, businesses among them, as they stand in OpenStreetMap. These names belong to their owners; that they appear in the game does not mean that the owners take part in it or approve it. Most building fronts and house numbers, the filling stations, the cars and their names, and the people are invented; the shop signs along the streets name kinds of shops, not real businesses. Nobody is modelled after a real person. Number plates are random, and any match with a real car is chance.
The game shows traffic, police chases and damaged cars; there are no weapons, and nobody is hurt. It has no official age rating yet. Money in the game is earned only by playing: it cannot be bought and has no value outside the game.
## 3. Still being made
Azphalt is in development and has not been released. Azphalt is a working title, and the name may change. The game has been tried on few computers so far.
## 4. No warranty
The game is provided “as is”, without any warranty. To the extent the law allows, the developer is not liable for any loss or damage resulting from its use.
## 5. Content and licences
The game belongs to the developer. It is built with Unreal Engine of Epic Games and contains some content of Epic Games, which may be used only inside the game: do not take content out of the game to use or share it on its own. Unreal is a trademark or registered trademark of Epic Games, Inc. in the United States of America and elsewhere.
The map is made from open data, each used under its own open licence: roads, names, water and mapped buildings © OpenStreetMap contributors (Open Database License 1.0); building outlines from Microsoft Global ML Building Footprints; land cover © ESA WorldCover project 2021, contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium (CC BY 4.0); heights from Terrain Tiles, from sources that include NASA SRTM.
You may share screenshots and videos of your play for personal, non-commercial use.
## 6. Changes and contact
These terms may change with new versions of the game. Questions: write to {MAIL}. Privacy: see the privacy policy.
@ Last updated: 24 December 2026''',
    'az': '''# Azphalt – İstifadə şərtləri
Azphalt oynamaqla bu şərtlərlə razılaşırsınız. Onlar qısadır və sadə dillə yazılıb.
## 1. Oyundur, xəritə deyil
Azphalt oyundur. Yolları, adları, məsafələri, nişanları, sürət hədləri, avtobus xətləri və cədvəlləri açıq xəritə məlumatlarından və təxminlərdən, yalnız oyun üçün hazırlanıb və həqiqi olanlardan fərqlənə bilər. Oyundan heç vaxt naviqasiya üçün və ya həqiqi səfəri planlaşdırmaq üçün istifadə etməyin. Oyundakı cərimələr və cərimə balları qaydaların oyunun öz yozumuna əsaslanır və hüquqi məlumat deyil. Oyun maşın sürməyi öyrətmir: həqiqi yolda yol hərəkəti qaydalarına əməl edin və oyunda etdiklərinizi təkrarlamayın.
## 2. Nə həqiqidir, nə uydurulub
Şəhərlər, küçələr və bəzi tanınmış tikililər həqiqidir; xəritədə həqiqi binaların və yerlərin, o cümlədən müəssisələrin adları OpenStreetMap-da olduğu kimi göstərilir. Bu adlar öz sahiblərinə məxsusdur; onların oyunda görünməsi sahiblərin oyunda iştirak etdiyi və ya onu bəyəndiyi demək deyil. Binaların fasadlarının və ev nömrələrinin çoxu, yanacaqdoldurma məntəqələri, maşınlar və onların adları, insanlar uydurulub; küçələrdəki mağaza lövhələri həqiqi müəssisələri deyil, mağaza növlərini bildirir. Heç kim həqiqi insana bənzədilməyib. Dövlət nömrə nişanları təsadüfidir və həqiqi maşınla hər hansı uyğunluq təsadüfdür.
Oyunda nəqliyyat axını, polis təqibləri və zədələnmiş maşınlar göstərilir; silah yoxdur və heç kim xəsarət almır. Oyunun hələ rəsmi yaş reytinqi yoxdur. Oyundakı pul yalnız oynamaqla qazanılır: onu almaq olmur və oyundan kənarda dəyəri yoxdur.
## 3. Hələ hazırlanır
Azphalt hazırlanma mərhələsindədir və buraxılmayıb. Azphalt işçi addır və dəyişə bilər. Oyun hələlik az sayda kompüterdə sınanıb.
## 4. Zəmanət yoxdur
Oyun heç bir zəmanət olmadan “olduğu kimi” təqdim olunur. Qanunun icazə verdiyi həddə tərtibatçı onun istifadəsindən yaranan heç bir itki və ya ziyana görə məsuliyyət daşımır.
## 5. Məzmun və lisenziyalar
Oyun tərtibatçıya məxsusdur. O, Epic Games şirkətinin Unreal Engine mühərriki ilə qurulub və Epic Games-in bəzi məzmununu ehtiva edir; bu məzmundan yalnız oyunun içində istifadə etmək olar: oyunun məzmununu ondan çıxarıb ayrıca istifadə etməyin və paylaşmayın. Unreal Epic Games, Inc. şirkətinin Amerika Birləşmiş Ştatlarında və başqa ölkələrdə ticarət nişanı və ya qeydiyyatdan keçmiş ticarət nişanıdır.
Xəritə açıq məlumatlardan hazırlanıb və hər biri öz açıq lisenziyası ilə istifadə olunur: yollar, adlar, su və xəritəyə salınmış binalar © OpenStreetMap contributors (Open Database License 1.0); binaların konturları Microsoft Global ML Building Footprints toplusundan; torpaq örtüyü © ESA WorldCover project 2021, contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium (CC BY 4.0); hündürlüklər Terrain Tiles toplusundan, mənbələri arasında NASA SRTM var.
Oyununuzun ekran görüntülərini və videolarını şəxsi, qeyri-kommersiya məqsədilə paylaşa bilərsiniz.
## 6. Dəyişikliklər və əlaqə
Bu şərtlər oyunun yeni versiyaları ilə dəyişə bilər. Suallar üçün {MAIL} ünvanına yazın. Məxfilik: “Məxfilik siyasəti”nə baxın.
@ Son yenilənmə: 24 dekabr 2026''',
    'ru': '''# Azphalt – Условия использования
Играя в Azphalt, вы соглашаетесь с этими условиями. Они короткие и написаны простым языком.
## 1. Игра, а не карта
Azphalt — игра. Её дороги, названия, расстояния, знаки, ограничения скорости, автобусные маршруты и расписания составлены по открытым картографическим данным и по оценкам, только для игры, и могут отличаться от настоящих. Никогда не используйте игру для навигации или чтобы спланировать настоящую поездку. Штрафы и штрафные баллы в игре основаны на собственном прочтении правил игрой и не являются юридической информацией. Игра не учит вождению: на настоящей дороге соблюдайте правила дорожного движения и не повторяйте того, что делаете в игре.
## 2. Что настоящее и что придумано
Города, улицы и некоторые достопримечательности настоящие; на карте есть названия настоящих зданий и мест, в том числе предприятий, в том виде, в каком они записаны в OpenStreetMap. Эти названия принадлежат их владельцам; то, что они видны в игре, не означает, что владельцы участвуют в ней или одобряют её. Большинство фасадов и номеров домов, заправочные станции, машины и их названия, люди придуманы; вывески магазинов на улицах называют виды магазинов, а не настоящие предприятия. Никто не списан с настоящего человека. Номерные знаки случайны, и любое совпадение с настоящей машиной — случайность.
В игре показаны дорожное движение, полицейские погони и повреждённые машины; оружия нет, и никто не страдает. У игры пока нет официального возрастного рейтинга. Деньги в игре зарабатываются только игрой: их нельзя купить, и вне игры они ничего не стоят.
## 3. Ещё создаётся
Azphalt находится в разработке и пока не выпущена. Azphalt — рабочее название, и оно может измениться. Игра пока испытана на немногих компьютерах.
## 4. Без гарантий
Игра предоставляется «как есть», без каких-либо гарантий. В пределах, допускаемых законом, разработчик не несёт ответственности за любые убытки или ущерб от её использования.
## 5. Содержимое и лицензии
Игра принадлежит разработчику. Она построена на Unreal Engine компании Epic Games и содержит некоторые материалы Epic Games, которые можно использовать только внутри игры: не извлекайте содержимое из игры, чтобы использовать или распространять его отдельно. Unreal является товарным знаком или зарегистрированным товарным знаком Epic Games, Inc. в Соединённых Штатах Америки и других странах.
Карта создана на основе открытых данных, каждые из которых используются по собственной открытой лицензии: дороги, названия, вода и нанесённые на карту здания © OpenStreetMap contributors (Open Database License 1.0); контуры зданий из набора Microsoft Global ML Building Footprints; земной покров © ESA WorldCover project 2021, contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium (CC BY 4.0); высоты из набора Terrain Tiles, среди источников которого NASA SRTM.
Вы можете делиться скриншотами и видео своей игры для личного некоммерческого использования.
## 6. Изменения и связь
Эти условия могут меняться с новыми версиями игры. Вопросы: пишите на {MAIL}. Конфиденциальность: см. «Политику конфиденциальности».
@ Последнее обновление: 24 декабря 2026 г.''',
  },
}
