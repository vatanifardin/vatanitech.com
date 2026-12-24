# Terms of use of the two programs for Windows, Agah and Azphalt (24 December
# 2026), in the site's three languages: /<app>/terms/. Added to SOLO_DOCS of
# solo_texts.py (same plain lines: "# " the title, "@ " a small grey line,
# "## " a heading, "- " a list item, anything else a paragraph; {MAIL} is the
# support address).
#
# Their privacy policies are in the repository "privacy-policies"
# (<app>/privacy.<language>.md); the build reads them from there (build.py:
# policy_secs). The notes below say what each program stores and sends, as
# its repository stood on 24 December 2026: they are the facts the policies
# and the terms rest on. When a program changes what it stores or sends,
# change its policy there (text and date), its terms here if they say it
# too, and rebuild.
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
#     change them in the policy and here when they change there. The terms say what its README
#     says under "Known limits": no engineer has checked its tests; three of
#     the sample documents were written for testing.
SOLO_DOCS['agah'] = {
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
