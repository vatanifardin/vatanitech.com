# More texts for the pages that solo_doc() in build.py makes (29 November
# 2026). build.py runs this file right after solo_texts.py:
#   - Petro-Rulers' privacy policy and terms of use in the app's other four
#     languages: Arabic, Spanish, French and Chinese. No longer published
#     since 6 December 2026 (Petro-Rulers left the site), but kept: Geo-Rulers'
#     texts below are made from them. They say what the English text
#     says (solo_texts.py): change them together. The terms are the app's own
#     words (lib/strings_services.dart and lib/zh/zh_services.dart of the
#     Petro-Rulers repository); the policy uses the words of PetroGram's
#     policy in these languages wherever it names the same service. Section
#     8 says there is no update check: read the note above the English
#     policy in solo_texts.py before an app's lib/firebase_options.dart is
#     filled in.
#   - Geo-Rulers' privacy policy and terms of use (/geo-rulers/privacy/,
#     /geo-rulers/terms/), in the same seven languages. Geo-Rulers is the same
#     tool app as Petro-Rulers, with the same code and the same services, for
#     geology and mining: its scanner names rocks and minerals. So its texts
#     are Petro-Rulers' with the name changed and the differences listed
#     below (GR_PRIV, GR_TERMS). The build stops if a text to be replaced is
#     not found exactly once, or if a word of the oil and gas app is left
#     (GR_NOT), so a change to Petro-Rulers' texts cannot silently give
#     Geo-Rulers a wrong one. Its terms must say what the Geo-Rulers app's
#     own terms say (its lib/strings_services.dart and lib/zh/zh_services.dart).
#     Geo-Rulers has no account: /geo-rulers/delete-account/ only says so
#     (delete_texts.py).
#
# The format is the one of solo_texts.py: "# " the title, "@ " a small grey
# line, "## " a heading, "- " a list item, anything else a paragraph; {MAIL}
# is the support address.

MORE_LANGS = ('ar', 'es', 'fr', 'zh')   # after en, az, ru: the order of the language menu

SOLO_DOCS['petro-rulers']['privacy'].update({
    'ar': r'''# سياسة الخصوصية لتطبيق Petro-Rulers
@ تاريخ السريان: 29 نوفمبر 2026
@ المطوّر: Vatani Tech (Fardin Vatani)، باكو، أذربيجان
## 1. ملخص
Petro-Rulers تطبيق أدوات لمواقع النفط والغاز على Android وiPhone: مسطرة ومنقلة وماسح بالكاميرا يقترح اسم الصمام أو قطعة المعدات. لا يوجد فيه حساب. تُفحص الصور التي تلتقطها أو تختارها على هاتفك ولا تُرسل إلى أي مكان (البند 3). وتساعدنا تقارير الأعطال المجهولة (Sentry) وإحصاءات الاستخدام (PostHog) على إصلاح التطبيق وتحسينه؛ فهي لا تحتوي على اسم أو بريد إلكتروني أو صورة أو أي شيء تكتبه، ويمكنك إيقافها من الإعدادات ← الخصوصية (البندان 6 و7). تعرض Google AdMob إعلانات شريطية للمستخدمين الذين لم يشتروا «إزالة الإعلانات»، وقد تجمع AdMob بيانات الجهاز لهذه الإعلانات بموافقتك حيث يشترط القانون ذلك، وعلى iPhone لا يُستخدم المعرّف الإعلاني من Apple إلا إذا سمحت بالتتبع (البند 4). ويتولى Google Play (Android) وApp Store (iPhone) عملية الشراء الاختيارية لمرة واحدة «إزالة الإعلانات» (البند 5).
## 2. المعلومات المخزّنة على جهازك
يحفظ التطبيق ما يلي في الذاكرة المحلية لهاتفك:
- إعداداتك: اللغة، والوضع الفاتح أو الداكن، واختياراتك بشأن الخصوصية؛
- معايرة المسطرة، إذا عايرتها: قياسات شاشتك التي تجعل المسطرة تعرض الأطوال الحقيقية؛
- ما إذا كنت قد اشتريت «إزالة الإعلانات»، ليبقى التطبيق بلا إعلانات دون اتصال؛
- اختيارك بشأن الموافقة على الإعلانات، الذي تحفظه أداة الموافقة من Google (البند 4)؛
- مسودة الرسالة التي تكتبها لنا في «الإبلاغ عن مشكلة» أو «تواصل معنا» (البند 9)، مع عنوان بريدك الإلكتروني إن أضفته: تُحفظ كي لا تضيع عند مغادرة النموذج أو إغلاق التطبيق، وتُحذف بمجرد إرسال الرسالة أو حفظها لإرسالها لاحقًا؛
- الرسائل الموجّهة إلينا التي لم يتسنَّ إرسالها بعد (البند 9)، مثلًا عند انقطاع الاتصال: 20 رسالة على الأكثر (وإذا زاد عددها تُحذف الأقدم أولًا)، كلٌّ منها بنصّها وعنوان بريدك الإلكتروني إن أضفته والبيانات الأخرى التي تُرسل مع الرسالة. تنتظر كل رسالة إلى أن تُرسل.
تبقى هذه المعلومات على جهازك، باستثناء الرسالة المنتظرة التي تُرسل فور توفر الاتصال. وتُحذف عند مسح بيانات التطبيق أو إلغاء تثبيته. إذا كان النسخ الاحتياطي مفعّلًا على هاتفك، فقد يضمّن Android أو iOS بيانات التطبيق المحفوظة في نسختك الاحتياطية الخاصة على Google أو iCloud، ولا يمكننا رؤية هذه النسخة أو الوصول إليها.
## 3. الكاميرا والصور
لا يستخدم التطبيق الكاميرا إلا عندما تلتقط صورة للتعرّف على صمام أو قطعة معدات، ولا يفتح صورة من معرض الصور إلا عندما تختارها بنفسك. يفحص الصورةَ نموذجٌ داخل التطبيق، على هاتفك. ولا يحتفظ التطبيق بنسخته من الصورة إلا إلى أن ينتهي فحصها، ثم يحذفها، ولا يحفظ الصور في معرض الصور. لا تُرسل الصورة إلينا ولا إلى أي جهة أخرى. تعمل المسطرة والمنقلة على الهاتف نفسه ولا ترسلان شيئًا.
## 4. الإعلانات (Google AdMob)
يرى المستخدمون الذين لم يشتروا «إزالة الإعلانات» إعلانات شريطية تقدّمها Google AdMob (شركة Google LLC، أو Google Ireland Limited في المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا). ولعرض الإعلانات وقياسها وحمايتها من الاحتيال، قد يجمع برنامج AdMob داخل التطبيق ويرسل إلى Google:
- معرّفات الجهاز، مثل المعرّف الإعلاني في Android، أو على iPhone المعرّف الإعلاني من Apple (IDFA) إذا سمحت بالتتبع؛
- عنوان IP والموقع التقريبي المستنتج منه؛
- معلومات الجهاز والتطبيق، مثل الطراز ونظام التشغيل واللغة وإصدار التطبيق؛
- التفاعل مع الإعلانات، مثل الإعلانات المعروضة والمضغوط عليها، وبيانات التشخيص.
في المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا، يعرض التطبيق نموذج الموافقة من Google قبل تحميل أي إعلان. يمكنك أن تختار ما إذا كان يحق لـ Google استخدام بياناتك لإعلانات مخصّصة، وأن تغيّر اختيارك في أي وقت من إعدادات التطبيق. وإذا لم تُمنح الموافقة، فقد تعرض Google إعلانات غير مخصّصة أو محدودة. وعلى iPhone يعرض التطبيق أيضًا رسالة Apple «السماح بالتتبع؟»؛ وإذا اخترت «طلب عدم التتبع من التطبيق»، فلا يُشارَك المعرّف الإعلاني من Apple مع Google.
تعالج Google هذه البيانات وفق سياساتها (policies.google.com/privacy). لا نتلقى نحن هذه البيانات عنك، إذ لا تعطينا AdMob سوى أرقام إجمالية، مثل عدد الإعلانات المعروضة والأرباح. ولا تُشارَك صورك مع AdMob أبدًا.
## 5. شراء «إزالة الإعلانات» (Google Play وApp Store)
«إزالة الإعلانات» عملية شراء اختيارية لمرة واحدة. على Android تتم عبر نظام الفوترة في Google Play، وعلى iPhone عبر App Store من Apple. تعالج Google أو Apple الدفع وفق شروطها وسياسة خصوصيتها. لا نتلقى أبدًا بيانات بطاقتك أو الدفع: تعطينا Google سجلًا لكل طلب (مثل رقم الطلب وتاريخه والمنتج والسعر والبلد)، ولا تعطينا Apple إلا تقارير المبيعات. ولا يحفظ التطبيق على هاتفك إلا ما إذا كانت الإعلانات قد أُزيلت، ويتحقق من Google Play أو App Store من أن الشراء لا يزال صالحًا.
## 6. تقارير الأعطال
إذا توقف التطبيق أو واجه خطأً جسيمًا، يُرسَل تقرير تقني إلى Sentry (من Functional Software, Inc.، منطقة بيانات الاتحاد الأوروبي): ما الذي حدث وأين في شيفرة التطبيق، وإصدار التطبيق، وطراز الهاتف، وإصدار النظام، مع رقم عشوائي خاص بهذا التثبيت. لا يحتوي التقرير على اسم أو بريد إلكتروني أو صورة أو عنوان IP أو الموقع. تُحفظ التقارير مدة 90 يومًا ولا تُستخدم إلا لإصلاح المشكلات. يمكنك إيقافها من الإعدادات ← الخصوصية.
## 7. إحصاءات استخدام مجهولة الهوية
إذا سمحت بالإحصاءات، يحسب التطبيق الصفحات التي تُفتح ولغة التطبيق، ويرسل هذه الأعداد إلى PostHog (من PostHog Inc.، EU Cloud) تحت رقم عشوائي خاص بهذا التثبيت. ويضيف برنامج PostHog داخل التطبيق إلى كل عدّ معلومات تقنية عن الهاتف: الشركة المصنّعة للجهاز وطرازه، وإصدار النظام، وحجم الشاشة، واللغة والمنطقة الزمنية المضبوطتين على الهاتف، ومشغّل شبكة الهاتف المحمول، ونوع الاتصال (Wi-Fi أو بيانات الهاتف المحمول أو Bluetooth)، وإصدار التطبيق، وما إذا كان التطبيق يعمل على محاكٍ، وما إذا كان قد ثُبِّت من متجر تطبيقات، وعلى iPhone ما إذا كان نسخة تجريبية من TestFlight. ويسجّل أيضًا تثبيت التطبيق وتحديثه وفتحه وانتقاله إلى الخلفية. لا يرسل التطبيق أبدًا الأسماء أو عناوين البريد أو الصور أو ما تكتبه. يستنتج PostHog من عنوان الإنترنت (عنوان IP) للاتصال منطقة تقريبية (البلد والمدينة، لا موقعك الدقيق)، ولا يُحفَظ العنوان نفسه. نستخدم هذه الأعداد فقط لتحسين التطبيق. تبقى الإحصاءات متوقفة إلى أن تسمح بها، ولا يُرسل شيء إلى PostHog قبل ذلك: يسألك التطبيق مرة واحدة، ويمكنك تغيير اختيارك في أي وقت من الإعدادات ← الخصوصية.
## 8. التحديثات
لا يسأل التطبيق أي خادم عمّا إذا كان التحديث مطلوبًا. تصل الإصدارات الجديدة من التطبيق عبر Google Play أو App Store.
## 9. الرسائل التي ترسلها من التطبيق
في «الإبلاغ عن مشكلة» و«تواصل معنا» يمكنك أن تكتب لنا رسالة داخل التطبيق. عند الضغط على «إرسال» يُرسَل نصّك، وعنوان بريدك الإلكتروني إن اخترت إضافته، وإصدار التطبيق، وطراز الهاتف وإصدار النظام، ولغة التطبيق، واسم الشاشة التي كنت عليها إلى Sentry (من Functional Software, Inc.، منطقة بيانات الاتحاد الأوروبي) حيث نقرؤها. لا تُحفظ أي صورة ولا لقطة شاشة ولا الموقع ولا عنوان IP. نستخدم الرسالة فقط للرد عليك ولإصلاح التطبيق أو تحسينه، وتُحفظ مدة لا تزيد على 90 يومًا. لا يُرسَل شيء ما لم تضغط على «إرسال». وعند انقطاع الاتصال تنتظر الرسالة على هاتفك وتُرسَل عند عودة الاتصال (البند 2).
## 10. خدمات الأطراف الثالثة
يستخدم التطبيق هذه الخدمات، ولكلٍّ منها سياسة خصوصية خاصة بها: Google AdMob (الإعلانات)، وGoogle Play وApp Store (الشراء)، وSentry (تقارير الأعطال ورسائلك)، وPostHog (الإحصاءات، فقط إذا سمحت بها). لا نبيع بياناتك.
## 11. الأطفال
التطبيق موجّه للمهنيين والطلاب، وليس موجّهًا للأطفال دون 13 عامًا. ولا نجمع عن علم بيانات شخصية من الأطفال.
## 12. حقوقك
لا يوجد في التطبيق حساب، لذلك لا نحتفظ بملف شخصي عنك. يمكنك إيقاف تقارير الأعطال والإحصاءات من الإعدادات ← الخصوصية، وتغيير اختياراتك بشأن الإعلانات من إعدادات التطبيق. وبحسب مكان إقامتك (مثلًا بموجب اللائحة العامة لحماية البيانات GDPR)، قد يحق لك الاطلاع على بياناتك الشخصية أو تصحيحها أو حذفها، والاعتراض على استخدامها، وتقديم شكوى إلى هيئة حماية البيانات. لممارسة هذه الحقوق، راسلنا.
## 13. التغييرات
قد نحدّث هذه السياسة عندما يتغيّر التطبيق. يوضّح التاريخ في الأعلى أحدث إصدار منها.
## 14. التواصل
Vatani Tech (Fardin Vatani)، باكو، أذربيجان. البريد الإلكتروني: {MAIL}''',
    'es': r'''# Política de privacidad de Petro-Rulers
@ Fecha de entrada en vigor: 29 de noviembre de 2026
@ Desarrollador: Vatani Tech (Fardin Vatani), Bakú, Azerbaiyán
## 1. Resumen
Petro-Rulers es una aplicación de herramientas para instalaciones de petróleo y gas, para Android y iPhone: una regla, un transportador y un escáner con la cámara que sugiere el nombre de una válvula o de un equipo. No tiene cuentas de usuario. Las fotos que haces o eliges se examinan en tu teléfono y no se envían a ninguna parte (sección 3). Los informes de fallos anónimos (Sentry) y las estadísticas de uso (PostHog) nos ayudan a corregir y mejorar la app; no contienen nombre, correo, fotos ni nada de lo que escribes, y puedes desactivarlos en Ajustes → Privacidad (secciones 6 y 7). Google AdMob muestra anuncios de banner a quienes no han comprado «Quitar anuncios»; AdMob puede recopilar datos del dispositivo para esos anuncios, con tu consentimiento cuando la ley lo exige, y en iPhone el identificador de publicidad de Apple solo se usa si permites el rastreo (sección 4). Google Play (Android) y la App Store (iPhone) gestionan la compra única y opcional «Quitar anuncios» (sección 5).
## 2. Información guardada en tu dispositivo
La app guarda en el almacenamiento local de tu teléfono:
- tus ajustes: idioma, tema claro u oscuro y tus opciones de privacidad;
- la calibración de la regla, si la calibras: medidas de tu pantalla que permiten a la regla mostrar longitudes reales;
- si compraste «Quitar anuncios», para que la app siga sin anuncios sin conexión;
- tu elección de consentimiento de anuncios, guardada por la herramienta de consentimiento de Google (sección 4);
- el borrador del mensaje que nos estás escribiendo en «Informar de un problema» o «Contacto» (sección 9), con tu dirección de correo si la añadiste, para que no se pierda si sales del formulario o se cierra la app; se borra en cuanto el mensaje se envía o se guarda para enviarlo más tarde;
- los mensajes para nosotros que aún no se han podido enviar (sección 9), por ejemplo sin conexión: como máximo 20 (si hay más, se borran primero los más antiguos), cada uno con su texto, tu dirección de correo si la añadiste y los demás datos que se envían con un mensaje. Cada uno espera hasta enviarse.
Esta información permanece en tu dispositivo, salvo un mensaje en espera, que se envía en cuanto hay conexión. Se elimina cuando borras los datos de la app o la desinstalas. Si la copia de seguridad está activada en tu teléfono, Android o iOS pueden incluir los datos guardados de la app en tu propia copia de seguridad de Google o iCloud; no podemos ver esa copia ni acceder a ella.
## 3. Cámara y fotos
La app usa la cámara solo cuando haces una foto para identificar una válvula o un equipo, y abre una foto de tu galería solo cuando eliges una. La foto la examina un modelo dentro de la app, en tu teléfono. La app guarda su copia de la foto solo hasta terminar de examinarla y después la borra, y no guarda fotos en tu galería. La foto no se envía ni a nosotros ni a nadie más. La regla y el transportador funcionan en el propio teléfono y no envían nada.
## 4. Publicidad (Google AdMob)
Quienes no han comprado «Quitar anuncios» ven anuncios de banner ofrecidos por Google AdMob (Google LLC, o Google Ireland Limited en el EEE, el Reino Unido y Suiza). Para mostrar y medir los anuncios y protegerlos contra el fraude, el software de AdMob de la app puede recopilar y enviar a Google:
- identificadores del dispositivo, como el ID de publicidad de Android o, en iPhone, el identificador de publicidad de Apple (IDFA) si permites el rastreo;
- la dirección IP y la ubicación aproximada que se deduce de ella;
- información del dispositivo y de la app, como el modelo, el sistema operativo, el idioma y la versión de la app;
- interacciones con los anuncios, como anuncios vistos y tocados, y datos de diagnóstico.
En el Espacio Económico Europeo, el Reino Unido y Suiza, la app muestra el formulario de consentimiento de Google antes de cargar cualquier anuncio. Puedes elegir si Google puede usar tus datos para anuncios personalizados y cambiar tu elección en cualquier momento en los Ajustes de la app. Si no das tu consentimiento, Google puede seguir mostrando anuncios no personalizados o limitados. En iPhone, la app muestra también el mensaje de Apple «¿Permitir rastreo?»; si eliges «Pedir a la app que no rastree», el identificador de publicidad de Apple no se comparte con Google.
Google trata estos datos según sus propias políticas (policies.google.com/privacy). Nosotros no recibimos estos datos sobre ti; AdMob solo nos da totales, como el número de anuncios mostrados y los ingresos. Tus fotos nunca se comparten con AdMob.
## 5. La compra «Quitar anuncios» (Google Play y App Store)
«Quitar anuncios» es una compra única y opcional. En Android se hace con la facturación de Google Play; en iPhone, con la App Store de Apple. Google o Apple procesa el pago según sus propias condiciones y política de privacidad. Nunca recibimos los datos de tu tarjeta ni de tu pago: Google nos da un registro de cada pedido (como el número de pedido, la fecha, el producto, el precio y el país) y Apple solo nos da informes de ventas. La app guarda en tu teléfono solo si los anuncios están quitados y comprueba con Google Play o la App Store si la compra sigue siendo válida.
## 6. Informes de fallos
Si la app se cierra o encuentra un error grave, se envía un informe técnico a Sentry (Functional Software, Inc., región de datos de la UE): qué falló y en qué parte del código, la versión de la app, el modelo del teléfono y la versión del sistema, junto con un número aleatorio para esta instalación. No contiene nombre, correo, fotos, dirección IP ni ubicación. Los informes se conservan 90 días y solo se usan para corregir problemas. Puedes desactivarlos en Ajustes → Privacidad.
## 7. Estadísticas de uso anónimas
Si permites las estadísticas, la app cuenta qué páginas se abren y el idioma de la app, y envía estos recuentos a PostHog (PostHog Inc., EU Cloud) con un número aleatorio para esta instalación. El software de PostHog de la app añade a cada recuento datos técnicos del teléfono: el fabricante y el modelo del dispositivo, la versión del sistema, el tamaño de la pantalla, el idioma y la zona horaria configurados en el teléfono, el operador de telefonía móvil, el tipo de conexión (Wi-Fi, datos móviles o Bluetooth), la versión de la app, si la app funciona en un emulador, si se instaló desde una tienda de apps y, en iPhone, si es una versión de prueba de TestFlight. También cuenta cuándo la app se instala, se actualiza, se abre y pasa a segundo plano. La app nunca envía nombres, correos, fotos ni nada de lo que escribes. A partir de la dirección de internet (dirección IP) de la conexión, PostHog deduce una región aproximada (país y ciudad, no tu posición exacta); la dirección en sí no se guarda. Solo usamos los recuentos para mejorar la app. Las estadísticas están desactivadas hasta que las permitas, y hasta entonces no se envía nada a PostHog: la app pregunta una sola vez y puedes cambiar tu elección en cualquier momento en Ajustes → Privacidad.
## 8. Actualizaciones
La app no pregunta a ningún servidor si hace falta una actualización. Las nuevas versiones de la app llegan a través de Google Play o la App Store.
## 9. Mensajes que envías desde la app
En «Informar de un problema» y «Contacto» puedes escribirnos un mensaje dentro de la app. Al pulsar Enviar, tu texto, tu dirección de correo si decides añadirla, la versión de la app, el modelo del teléfono y la versión del sistema, el idioma de la app y el nombre de la pantalla en la que estabas se envían a Sentry (Functional Software, Inc., región de datos de la UE), donde los leemos. No se guarda ninguna foto, captura de pantalla, ubicación ni dirección IP. Usamos el mensaje solo para responderte y para corregir o mejorar la app, y se conserva como máximo 90 días. No se envía nada si no pulsas Enviar. Sin conexión, el mensaje espera en tu teléfono y se envía cuando vuelve la conexión (sección 2).
## 10. Servicios de terceros
La app usa estos servicios, cada uno según su propia política de privacidad: Google AdMob (anuncios), Google Play y la App Store (la compra), Sentry (informes de fallos y tus mensajes) y PostHog (estadísticas, solo si las permites). No vendemos tus datos.
## 11. Menores
La app está pensada para profesionales y estudiantes, y no está dirigida a menores de 13 años. No recopilamos a sabiendas datos personales de menores.
## 12. Tus derechos
La app no tiene cuentas de usuario, así que no guardamos ningún perfil tuyo. Puedes desactivar los informes de fallos y las estadísticas en Ajustes → Privacidad y cambiar tus opciones de anuncios en los Ajustes de la app. Según dónde vivas (por ejemplo, con el RGPD), puedes tener derecho a acceder a tus datos personales, corregirlos o eliminarlos, a oponerte a su uso y a reclamar ante tu autoridad de protección de datos. Para ejercer estos derechos, escríbenos.
## 13. Cambios
Podemos actualizar esta política cuando cambie la app. La fecha de arriba indica la versión más reciente.
## 14. Contacto
Vatani Tech (Fardin Vatani), Bakú, Azerbaiyán. Correo: {MAIL}''',
    'fr': r'''# Politique de confidentialité de Petro-Rulers
@ Date d’entrée en vigueur : 29 novembre 2026
@ Développeur : Vatani Tech (Fardin Vatani), Bakou, Azerbaïdjan
## 1. Résumé
Petro-Rulers est une application d’outils pour les sites pétroliers et gaziers, sur Android et iPhone : une règle, un rapporteur et un scanner avec l’appareil photo qui propose le nom d’une vanne ou d’un équipement. Elle n’utilise aucun compte. Les photos que vous prenez ou choisissez sont examinées sur votre téléphone et ne sont envoyées nulle part (section 3). Les rapports de plantage anonymes (Sentry) et les statistiques d’utilisation (PostHog) nous aident à corriger et à améliorer l’app ; ils ne contiennent ni nom, ni e-mail, ni photo, ni rien de ce que vous saisissez, et vous pouvez les désactiver dans Paramètres → Confidentialité (sections 6 et 7). Google AdMob affiche des bannières publicitaires aux utilisateurs qui n’ont pas acheté « Supprimer les pubs » ; AdMob peut collecter des données de l’appareil pour ces publicités, avec votre consentement lorsque la loi l’exige, et sur iPhone l’identifiant publicitaire d’Apple n’est utilisé que si vous autorisez le suivi (section 4). Google Play (Android) et l’App Store (iPhone) gèrent l’achat unique et facultatif « Supprimer les pubs » (section 5).
## 2. Informations enregistrées sur votre appareil
L’app enregistre dans la mémoire locale de votre téléphone :
- vos réglages : langue, thème clair ou sombre et vos choix de confidentialité ;
- l’étalonnage de la règle, si vous l’étalonnez : des mesures de votre écran qui permettent à la règle d’afficher les vraies longueurs ;
- le fait que vous avez acheté « Supprimer les pubs », pour que l’app reste sans pubs hors connexion ;
- votre choix de consentement publicitaire, enregistré par l’outil de consentement de Google (section 4) ;
- le brouillon du message que vous nous écrivez dans « Signaler un problème » ou « Contact » (section 9), avec votre adresse e-mail si vous l’avez ajoutée, pour qu’il ne soit pas perdu si vous quittez le formulaire ou si l’app se ferme ; il est supprimé dès que le message est envoyé ou enregistré pour être envoyé plus tard ;
- les messages pour nous qui n’ont pas encore pu être envoyés (section 9), par exemple sans connexion : 20 au maximum (au-delà, les plus anciens sont supprimés en premier), chacun avec son texte, votre adresse e-mail si vous l’avez ajoutée et les autres données envoyées avec un message. Chacun attend d’être envoyé.
Ces informations restent sur votre appareil, sauf un message en attente, qui est envoyé dès qu’une connexion est disponible. Elles sont supprimées lorsque vous effacez les données de l’app ou la désinstallez. Si la sauvegarde est activée sur votre téléphone, Android ou iOS peut inclure les données enregistrées par l’app dans votre propre sauvegarde Google ou iCloud ; nous ne pouvons ni la voir ni y accéder.
## 3. Appareil photo et photos
L’app utilise l’appareil photo uniquement lorsque vous prenez une photo pour identifier une vanne ou un équipement, et n’ouvre une photo de votre galerie que lorsque vous en choisissez une. La photo est examinée par un modèle intégré à l’app, sur votre téléphone. L’app ne garde sa copie de la photo que jusqu’à la fin de l’examen, puis la supprime, et elle n’enregistre pas de photos dans votre galerie. La photo n’est envoyée ni à nous ni à personne d’autre. La règle et le rapporteur fonctionnent sur le téléphone lui-même et n’envoient rien.
## 4. Publicité (Google AdMob)
Les utilisateurs qui n’ont pas acheté « Supprimer les pubs » voient des bannières fournies par Google AdMob (Google LLC, ou Google Ireland Limited dans l’EEE, au Royaume-Uni et en Suisse). Pour afficher et mesurer les publicités et les protéger contre la fraude, le logiciel AdMob de l’app peut collecter et transmettre à Google :
- des identifiants de l’appareil, comme l’identifiant publicitaire Android ou, sur iPhone, l’identifiant publicitaire d’Apple (IDFA) si vous autorisez le suivi ;
- l’adresse IP et la position approximative qui en est déduite ;
- des informations sur l’appareil et l’app, comme le modèle, le système d’exploitation, la langue et la version de l’app ;
- les interactions avec les publicités, comme les publicités vues et touchées, et des données de diagnostic.
Dans l’Espace économique européen, au Royaume-Uni et en Suisse, l’app affiche le formulaire de consentement de Google avant de charger toute publicité. Vous pouvez choisir si Google peut utiliser vos données pour des publicités personnalisées, et modifier ce choix à tout moment dans les Paramètres de l’app. Sans consentement, Google peut tout de même afficher des publicités non personnalisées ou limitées. Sur iPhone, l’app affiche aussi le message d’Apple « Autoriser le suivi ? » ; si vous choisissez « Demander à l’app de ne pas suivre », l’identifiant publicitaire d’Apple n’est pas partagé avec Google.
Google traite ces données selon ses propres règles (policies.google.com/privacy). Nous ne recevons pas ces données vous concernant ; AdMob ne nous fournit que des totaux, comme le nombre de publicités affichées et les revenus. Vos photos ne sont jamais partagées avec AdMob.
## 5. L’achat « Supprimer les pubs » (Google Play et App Store)
« Supprimer les pubs » est un achat unique et facultatif. Sur Android, il passe par la facturation Google Play ; sur iPhone, par l’App Store d’Apple. Google ou Apple traite le paiement selon ses propres conditions et sa politique de confidentialité. Nous ne recevons jamais vos données de carte ou de paiement : Google nous fournit un relevé de chaque commande (comme le numéro de commande, la date, le produit, le prix et le pays) et Apple ne nous fournit que des rapports de ventes. L’app n’enregistre sur votre téléphone que le fait que les pubs sont supprimées, et vérifie auprès de Google Play ou de l’App Store que l’achat est toujours valide.
## 6. Rapports de plantage
Si l’app se ferme ou rencontre une erreur grave, un rapport technique est envoyé à Sentry (Functional Software, Inc., région de données UE) : ce qui s’est passé et à quel endroit du code, la version de l’app, le modèle du téléphone et la version du système, avec un numéro aléatoire propre à cette installation. Il ne contient ni nom, ni e-mail, ni photo, ni adresse IP, ni localisation. Les rapports sont conservés 90 jours et servent uniquement à corriger les problèmes. Vous pouvez les désactiver dans Paramètres → Confidentialité.
## 7. Statistiques d’utilisation anonymes
Si vous autorisez les statistiques, l’app compte les pages ouvertes et la langue de l’app, et envoie ces comptages à PostHog (PostHog Inc., EU Cloud) sous un numéro aléatoire propre à cette installation. Le logiciel PostHog de l’app ajoute à chaque comptage des informations techniques sur le téléphone : le fabricant et le modèle de l’appareil, la version du système, la taille de l’écran, la langue et le fuseau horaire réglés sur le téléphone, l’opérateur mobile, le type de connexion (Wi-Fi, données mobiles ou Bluetooth), la version de l’app, le fait que l’app fonctionne ou non sur un émulateur, le fait qu’elle ait été installée ou non depuis une boutique d’applications et, sur iPhone, le fait qu’elle soit ou non une version de test issue de TestFlight. Il compte aussi quand l’app est installée, mise à jour, ouverte et mise en arrière-plan. L’app n’envoie jamais de noms, d’e-mails, de photos ni rien de ce que vous saisissez. À partir de l’adresse internet (adresse IP) de la connexion, PostHog déduit une région approximative (pays et ville, pas votre position exacte) ; l’adresse elle-même n’est pas conservée. Nous utilisons ces comptages uniquement pour améliorer l’app. Les statistiques sont désactivées tant que vous ne les autorisez pas, et rien n’est envoyé à PostHog avant : l’app pose la question une seule fois et vous pouvez modifier votre choix à tout moment dans Paramètres → Confidentialité.
## 8. Mises à jour
L’app ne demande à aucun serveur si une mise à jour est nécessaire. Les nouvelles versions de l’app arrivent par Google Play ou l’App Store.
## 9. Messages que vous envoyez depuis l’app
Dans « Signaler un problème » et « Contact », vous pouvez nous écrire un message dans l’app. Lorsque vous appuyez sur Envoyer, votre texte, votre adresse e-mail si vous choisissez de l’ajouter, la version de l’app, le modèle du téléphone et la version du système, la langue de l’app et le nom de l’écran où vous étiez sont envoyés à Sentry (Functional Software, Inc., région de données UE), où nous les lisons. Aucune photo, capture d’écran, localisation ni adresse IP n’est conservée. Nous utilisons le message uniquement pour vous répondre et pour corriger ou améliorer l’app ; il est conservé 90 jours au maximum. Rien n’est envoyé tant que vous n’appuyez pas sur Envoyer. Sans connexion, le message attend sur votre téléphone et part au retour de la connexion (section 2).
## 10. Services tiers
L’app utilise ces services, chacun selon sa propre politique de confidentialité : Google AdMob (publicités), Google Play et l’App Store (l’achat), Sentry (rapports de plantage et vos messages) et PostHog (statistiques, seulement si vous les autorisez). Nous ne vendons pas vos données.
## 11. Enfants
L’app s’adresse aux professionnels et aux étudiants, et non aux enfants de moins de 13 ans. Nous ne collectons pas sciemment de données personnelles auprès d’enfants.
## 12. Vos droits
L’app n’utilise aucun compte : nous ne détenons donc aucun profil vous concernant. Vous pouvez désactiver les rapports de plantage et les statistiques dans Paramètres → Confidentialité et modifier vos choix publicitaires dans les Paramètres de l’app. Selon l’endroit où vous vivez (par exemple en vertu du RGPD), vous pouvez avoir le droit d’accéder à vos données personnelles, de les rectifier ou de les faire supprimer, de vous opposer à leur utilisation et de déposer une réclamation auprès de votre autorité de protection des données. Pour exercer ces droits, écrivez-nous.
## 13. Modifications
Nous pouvons mettre à jour cette politique lorsque l’app change. La date indiquée en haut correspond à la dernière version.
## 14. Contact
Vatani Tech (Fardin Vatani), Bakou, Azerbaïdjan. E-mail : {MAIL}''',
    'zh': r'''# Petro-Rulers 隐私政策
@ 生效日期：2026 年 11 月 29 日
@ 开发者：Vatani Tech（Fardin Vatani），阿塞拜疆巴库
## 1. 概要
Petro-Rulers 是一款面向油气现场的工具应用，支持 Android 和 iPhone：包括直尺、量角器，以及可根据照片给出阀门或设备名称建议的相机扫描器。应用没有账号。您拍摄或选择的照片在您的手机上分析，不会发送到任何地方（见第 3 节）。匿名崩溃报告（Sentry）和使用统计（PostHog）帮助我们修复和改进应用；其中不含姓名、电子邮件、照片或您输入的任何内容，您可以在“设置 → 隐私”中关闭它们（见第 6、7 节）。Google AdMob 向未购买“去除广告”的用户显示横幅广告；AdMob 可能为这些广告收集设备数据，在法律要求时会先征得您的同意；在 iPhone 上，只有在您允许跟踪时才会使用 Apple 的广告标识符（见第 4 节）。Google Play（Android）和 App Store（iPhone）处理可选的一次性“去除广告”购买（见第 5 节）。
## 2. 保存在您设备上的信息
应用会在手机的本地存储中保存以下内容：
- 您的设置：语言、浅色或深色主题，以及您的隐私选择；
- 尺子的校准（如果您校准过尺子）：让尺子显示真实长度所需的屏幕测量值；
- 您是否已购买“去除广告”，以便离线时也不显示广告；
- 您的广告同意选择，由 Google 的同意工具保存（见第 4 节）；
- 您正在“报告问题”或“联系我们”中给我们写的留言草稿（见第 9 节），以及您填写的电子邮件地址（如有）：保存草稿是为了在您离开该页面或应用关闭时内容不会丢失；留言一经发送或保存待稍后发送，草稿即被删除；
- 尚未能发送给我们的留言（见第 9 节），例如在没有网络时：最多 20 条（超出时先删除最早的留言），每条包括留言内容、您填写的电子邮件地址（如有）以及随留言发送的其他信息。每条留言会一直保存到发送为止。
这些信息保存在您的设备上；只有等待发送的留言会在有网络时立即发送。当您清除应用数据或卸载应用时，这些信息会被删除。如果您的手机开启了备份，Android 或 iOS 可能会将应用保存的数据包含在您自己的 Google 或 iCloud 备份中；我们无法查看或访问该备份。
## 3. 相机和照片
只有在您拍照以识别阀门或设备时，应用才会使用相机；只有在您自己选择照片时，应用才会打开相册中的照片。照片由应用内置的模型在您的手机上分析。应用只在分析完成之前保留它的照片副本，随后即将其删除；应用也不会把照片保存到您的相册中。照片不会发送给我们或任何其他人。直尺和量角器在手机本身上运行，不发送任何内容。
## 4. 广告（Google AdMob）
未购买“去除广告”的用户会看到由 Google AdMob（Google LLC；在欧洲经济区、英国和瑞士为 Google Ireland Limited）提供的横幅广告。为了展示、衡量广告并防止欺诈，应用中的 AdMob 软件可能会收集以下数据并发送给 Google：
- 设备标识符，例如 Android 广告 ID；在 iPhone 上，如果您允许跟踪，则为 Apple 的广告标识符（IDFA）；
- IP 地址及据此推断的大致位置；
- 设备和应用信息，例如型号、操作系统、语言和应用版本；
- 广告互动，例如浏览和点击的广告，以及诊断数据。
在欧洲经济区、英国和瑞士，应用会在加载任何广告之前显示 Google 的同意表单。您可以选择 Google 是否可以使用您的数据投放个性化广告，并可随时在应用的设置中更改选择。在未获同意的情况下，Google 仍可能显示非个性化或有限广告。在 iPhone 上，应用还会显示 Apple 的“允许跟踪？”提示；如果您选择“要求 App 不跟踪”，Apple 的广告标识符不会与 Google 共享。
Google 依据其自身政策处理这些数据（policies.google.com/privacy）。我们不会收到关于您的这些数据；AdMob 只向我们提供汇总数据，例如广告展示次数和收入。您的照片绝不会与 AdMob 共享。
## 5. “去除广告”购买（Google Play 和 App Store）
“去除广告”是一项可选的一次性购买。在 Android 上通过 Google Play 结算完成，在 iPhone 上通过 Apple 的 App Store 完成。Google 或 Apple 依据其自身条款和隐私政策处理付款。我们绝不会收到您的银行卡或付款信息：Google 向我们提供每笔订单的记录（例如订单号、日期、产品、价格和国家/地区），Apple 只向我们提供销售报告。应用只在您的手机上保存是否已去除广告，并向 Google Play 或 App Store 核实购买是否仍然有效。
## 6. 崩溃报告
如果应用崩溃或遇到严重错误，会向 Sentry（Functional Software, Inc.，欧盟数据区域）发送一份技术报告：出了什么问题、发生在应用代码的哪个位置、应用版本、手机型号和系统版本，以及本次安装的一个随机编号。报告不包含姓名、电子邮件、照片、IP 地址或位置。报告保存 90 天，仅用于修复问题。您可以在“设置 → 隐私”中关闭此功能。
## 7. 匿名使用统计
如果您允许统计，应用会统计打开了哪些页面以及应用所设置的语言，并以本次安装的一个随机编号将这些计数发送到 PostHog（PostHog Inc.，EU Cloud）。应用中的 PostHog 软件会为每条计数附加手机的技术信息：设备制造商和型号、系统版本、屏幕尺寸、手机上设置的语言和时区、移动网络运营商、连接方式（Wi-Fi、移动数据或蓝牙）、应用版本、应用是否在模拟器上运行、是否从应用商店安装，以及在 iPhone 上是否为 TestFlight 测试版。它还会记录应用的安装、更新、打开和转入后台。应用从不发送姓名、电子邮件、照片或您输入的任何内容。PostHog 会根据连接的网络地址（IP 地址）推断大致地区（国家和城市，而非您的精确位置）；地址本身不会被保存。我们仅将这些计数用于改进应用。在您允许之前，统计功能处于关闭状态，也不会向 PostHog 发送任何内容：应用只会询问一次，您可以随时在“设置 → 隐私”中更改选择。
## 8. 更新
应用不会向任何服务器查询是否需要更新。应用的新版本通过 Google Play 或 App Store 提供。
## 9. 您在应用内发送的留言
在“报告问题”和“联系我们”中，您可以直接在应用内给我们留言。当您点按“发送”时，您的留言内容、您选择填写的电子邮件地址、应用版本、手机型号和系统版本、应用语言以及您当时所在页面的名称会发送到 Sentry（Functional Software, Inc.，欧盟数据区域），我们在那里阅读这些留言。不会保存照片、截图、位置或 IP 地址。留言仅用于回复您以及修复或改进应用，最多保存 90 天。只有在您点按“发送”后才会发送。没有网络时，留言会保存在您的手机上，待恢复连接后再发送（见第 2 节）。
## 10. 第三方服务
应用使用以下服务，各自适用其隐私政策：Google AdMob（广告）、Google Play 和 App Store（购买）、Sentry（崩溃报告和您的留言）以及 PostHog（统计，仅在您允许时）。我们不出售您的数据。
## 11. 儿童
本应用面向从业人员和学生，不针对 13 岁以下的儿童。我们不会在知情的情况下收集儿童的个人数据。
## 12. 您的权利
应用没有账号，因此我们不保存关于您的个人资料。您可以在“设置 → 隐私”中关闭崩溃报告和统计，并在应用的设置中更改广告选择。根据您所在的地区（例如依据 GDPR），您可能有权访问、更正或删除关于您的个人数据，反对其使用，并向数据保护机构投诉。如需行使这些权利，请写信给我们。
## 13. 变更
应用发生变化时，我们可能会更新本政策。顶部的日期表示最新版本。
## 14. 联系方式
Vatani Tech（Fardin Vatani），阿塞拜疆巴库。电子邮件：{MAIL}''',
})

SOLO_DOCS['petro-rulers']['terms'].update({
    'ar': r'''# Petro-Rulers – شروط الاستخدام
باستخدامك Petro-Rulers فإنك توافق على هذه الشروط. وهي قصيرة ومكتوبة بلغة بسيطة.
## 1. نتائج تقريبية
يقيس Petro-Rulers باستخدام شاشة هاتفك ومستشعراته ويقترح أسماء من الصور. النتائج تقريبية وقد تخطئ الكاميرا. لا تستخدمها أبدًا بدلًا من الأدوات المناسبة أو مهندس مؤهّل أو المعايير الرسمية أو إجراءات شركتك. تستخدم النتائج على مسؤوليتك الخاصة.
## 2. لا ضمان
يُقدَّم التطبيق «كما هو» دون أي ضمان. وفي الحدود التي يسمح بها القانون، لا يتحمّل المطوّر أي مسؤولية عن أي خسارة أو ضرر ناتج عن استخدامه.
## 3. المشتريات والإعلانات
التطبيق مجاني ويعرض إعلانات. «إزالة الإعلانات» عملية شراء لمرة واحدة تتم عبر Google Play أو App Store وفق شروطهما؛ ويمكنك استعادتها عبر «استعادة الشراء».
## 4. المحتوى
النصوص والرسومات والبيانات في التطبيق ملك للمطوّر أو لأصحابها. يمكنك مشاركة لقطات الشاشة والنتائج للاستخدام الشخصي غير التجاري.
## 5. التغييرات والتواصل
قد تتغيّر هذه الشروط مع الإصدارات الجديدة من التطبيق. للأسئلة: استخدم «تواصل معنا» في التطبيق. للخصوصية: راجع «سياسة الخصوصية».
@ آخر تحديث: 27 نوفمبر 2026''',
    'es': r'''# Petro-Rulers – Condiciones de uso
Al usar Petro-Rulers aceptas estas condiciones. Son breves y están escritas en lenguaje sencillo.
## 1. Resultados aproximados
Petro-Rulers mide con la pantalla y los sensores de tu teléfono y sugiere nombres a partir de fotos. Los resultados son aproximados y la cámara puede equivocarse. Nunca los uses en lugar de instrumentos adecuados, un ingeniero cualificado, normas oficiales o los procedimientos de tu empresa. Usas los resultados bajo tu propio riesgo.
## 2. Sin garantía
La app se ofrece «tal cual», sin ninguna garantía. En la medida en que la ley lo permita, el desarrollador no se hace responsable de ninguna pérdida o daño derivado de su uso.
## 3. Compras y anuncios
La app es gratuita y muestra anuncios. «Quitar anuncios» es una compra única gestionada por Google Play o la App Store según sus condiciones; recupérala con «Restaurar compra».
## 4. Contenido
Los textos, dibujos y datos de la app pertenecen al desarrollador o a sus propietarios. Puedes compartir capturas de pantalla y resultados para uso personal y no comercial.
## 5. Cambios y contacto
Estas condiciones pueden cambiar con nuevas versiones de la app. Preguntas: usa «Contacto» en la app. Privacidad: consulta la «Política de privacidad».
@ Última actualización: 27 de noviembre de 2026''',
    'fr': r'''# Petro-Rulers – Conditions d’utilisation
En utilisant Petro-Rulers, vous acceptez ces conditions. Elles sont courtes et rédigées simplement.
## 1. Résultats approximatifs
Petro-Rulers mesure avec l’écran et les capteurs de votre téléphone et propose des noms à partir de photos. Les résultats sont approximatifs et la caméra peut se tromper. Ne les utilisez jamais à la place de vrais instruments, d’un ingénieur qualifié, des normes officielles ou des procédures de votre entreprise. Vous utilisez les résultats à vos propres risques.
## 2. Aucune garantie
L’app est fournie « telle quelle », sans aucune garantie. Dans les limites permises par la loi, le développeur n’est pas responsable des pertes ou dommages résultant de son utilisation.
## 3. Achats et publicités
L’app est gratuite et affiche des publicités. « Supprimer les pubs » est un achat unique géré par Google Play ou l’App Store selon leurs conditions ; récupérez-le avec « Restaurer l’achat ».
## 4. Contenu
Les textes, dessins et données de l’app appartiennent au développeur ou à leurs propriétaires. Vous pouvez partager des captures d’écran et des résultats pour un usage personnel et non commercial.
## 5. Modifications et contact
Ces conditions peuvent changer avec les nouvelles versions de l’app. Questions : utilisez « Contact » dans l’app. Confidentialité : voir la « Politique de confidentialité ».
@ Dernière mise à jour : 27 novembre 2026''',
    'zh': r'''# Petro-Rulers – 使用条款
使用 Petro-Rulers 即表示你同意这些条款。条款简短，用通俗的语言写成。
## 1. 结果仅为近似值
Petro-Rulers 利用手机的屏幕和传感器进行测量，并根据照片给出名称建议。结果仅为近似值，相机也可能识别错误。切勿用它们代替专业仪器、合格的工程人员、官方标准或贵公司的作业程序。使用这些结果的风险由你自行承担。
## 2. 不提供担保
本应用按“现状”提供，不附带任何担保。在法律允许的范围内，开发者不对因使用本应用造成的任何损失或损害承担责任。
## 3. 购买与广告
本应用免费并显示广告。“去除广告”是一次性购买，由 Google Play 或 App Store 按其条款处理；可通过“恢复购买”恢复。
## 4. 内容
应用中的文字、图示和数据归开发者或其各自所有者所有。你可以出于个人、非商业用途分享截图和结果。
## 5. 变更与联系
这些条款可能随应用的新版本而变化。如有问题：请使用应用中的“联系我们”。隐私：请参阅“隐私政策”。
@ 最后更新：2026 年 11 月 27 日''',
})
for _kind in ('privacy', 'terms'):
    assert list(SOLO_DOCS['petro-rulers'][_kind]) == list(LANGS) + list(MORE_LANGS), \
        ('solo_texts_more.py: Petro-Rulers needs its', _kind, 'in all seven languages')


# ------------------------------------------------------------- Geo-Rulers
# What Geo-Rulers' texts say differently from Petro-Rulers' (after the
# name), per language: (Petro-Rulers' text, Geo-Rulers' text).
GR_PRIV = {
'en': [
  ('a tool app for oil and gas sites', 'a tool app for geology and mining'),
  ('suggests the name of a valve or a piece of equipment', 'suggests the name of a rock or a mineral'),
  ('to identify a valve or a piece of equipment', 'to identify a rock or a mineral'),
],
'az': [
  ('neft-qaz sahələri üçün Android və iPhone alət tətbiqidir', 'geologiya və dağ-mədən işi üçün Android və iPhone alət tətbiqidir'),
  ('siyirtmənin və ya avadanlığın adını təklif edən kamera skaneri', 'süxurun və ya mineralın adını təklif edən kamera skaneri'),
  ('siz siyirtməni və ya avadanlığı tanımaq üçün', 'siz süxuru və ya mineralı tanımaq üçün'),
],
'ru': [
  ('приложение-инструмент для нефтегазовых объектов', 'приложение-инструмент для геологии и горного дела'),
  ('который подсказывает название арматуры или оборудования', 'который подсказывает название породы или минерала'),
  ('чтобы определить арматуру или оборудование', 'чтобы определить породу или минерал'),
],
'ar': [
  ('تطبيق أدوات لمواقع النفط والغاز', 'تطبيق أدوات للجيولوجيا والتعدين'),
  ('يقترح اسم الصمام أو قطعة المعدات', 'يقترح اسم الصخر أو المعدن'),
  ('للتعرّف على صمام أو قطعة معدات', 'للتعرّف على صخر أو معدن'),
],
'es': [
  ('una aplicación de herramientas para instalaciones de petróleo y gas', 'una aplicación de herramientas para geología y minería'),
  ('sugiere el nombre de una válvula o de un equipo', 'sugiere el nombre de una roca o de un mineral'),
  ('para identificar una válvula o un equipo', 'para identificar una roca o un mineral'),
],
'fr': [
  ('une application d’outils pour les sites pétroliers et gaziers', 'une application d’outils pour la géologie et les mines'),
  ('propose le nom d’une vanne ou d’un équipement', 'propose le nom d’une roche ou d’un minéral'),
  ('pour identifier une vanne ou un équipement', 'pour identifier une roche ou un minéral'),
],
'zh': [
  ('面向油气现场的工具应用', '面向地质与采矿领域的工具应用'),
  ('可根据照片给出阀门或设备名称建议的相机扫描器', '可根据照片给出岩石或矿物名称建议的相机扫描器'),
  ('拍照以识别阀门或设备时', '拍照以识别岩石或矿物时'),
],
}
# The terms: Geo-Rulers' app says "geologist" where Petro-Rulers' says "engineer".
GR_TERMS = {
    'en': [('a qualified engineer', 'a qualified geologist')],
    'az': [('ixtisaslı mühəndisin', 'ixtisaslı geoloqun')],
    'ru': [('квалифицированного инженера', 'квалифицированного геолога')],
    'ar': [('مهندس مؤهّل', 'جيولوجي مؤهّل')],
    'es': [('un ingeniero cualificado', 'un geólogo cualificado')],
    'fr': [('d’un ingénieur qualifié', 'd’un géologue qualifié')],
    'zh': [('合格的工程人员', '合格的地质人员')],
}
# Words of the oil and gas app that must not be left in Geo-Rulers' texts.
GR_NOT = {
    'en': ('valve', 'equipment', 'oil and gas', 'engineer'),
    'az': ('siyirtm', 'avadanl', 'neft', 'mühəndis'),
    'ru': ('арматур', 'оборудован', 'нефт', 'инженер'),
    'ar': ('صمام', 'معدات', 'النفط', 'مهندس'),
    'es': ('válvula', 'equipo', 'petróleo', 'ingenier'),
    'fr': ('vanne', 'équipement', 'pétrol', 'ingénieur'),
    'zh': ('阀门', '油气', '工程人员'),
}


def geo_rulers_text(kind, l):
    """Geo-Rulers' privacy policy or terms in language l: Petro-Rulers' with
    the name and the pairs above changed."""
    text = SOLO_DOCS['petro-rulers'][kind][l].replace('Petro-Rulers', 'Geo-Rulers')
    for x, y in (GR_PRIV if kind == 'privacy' else GR_TERMS)[l]:
        assert text.count(x) == 1, ('solo_texts_more.py: not found exactly once', kind, l, x[:60], text.count(x))
        text = text.replace(x, y)
    left = [w for w in GR_NOT[l] if w in text.lower()]
    assert not left and 'Petro' not in text, ('solo_texts_more.py: add a Geo-Rulers pair for', kind, l, left)
    return text


SOLO_DOCS['geo-rulers'] = {kind: {l: geo_rulers_text(kind, l) for l in SOLO_DOCS['petro-rulers'][kind]}
                           for kind in ('privacy', 'terms')}
