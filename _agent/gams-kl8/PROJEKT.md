### ПРОЕКТ: подготовка уроков 8 класс
**Школа и класс:** GAMS – Gebrüder-Asam-Mittelschule Ingolstadt · Katholische Religionslehre · 8. Jahrgangsstufe (Regelklasse R8), zwei Lerngruppen · Donnerstag · Gruppe 1: 1./2. Stunde, Gruppe 2: 3./4. Stunde (Schulbeginn 7:55) · je Gruppe eine Doppelstunde (2 × 45 Min.), reale Arbeitszeit deutlich kürzer (Reserve ca. 10–13 Min. einplanen) · Lehrkraft: Hermann Stumpf, Religionslehrkraft i. K. (Bistum Eichstätt)

---

**1. Инструкции проекта — дословно**

Контекст: Я — Religionslehrkraft i. K. (Bistum Eichstätt), преподаю католическую религию в Gebrüder-Asam-Mittelschule Ingolstadt (GAMS), 8 класс, две группы, по четвергам (Gruppe 1 — 1./2. Stunde, Gruppe 2 — 3./4. Stunde). Основа — LehrplanPLUS Bayern, Mittelschule, Kath. Religionslehre, Jgst. 8. В классах католики, протестанты и православные; бывают проблемы с дисциплиной и вниманием.

Годовой план: перед подготовкой урока сверяться с Jahresplanung_KR8_Mittelschule_2026-2027_aktualisiert.docx (дата, Sequenz, Baustein 1/2, различия Gruppe 1/2 из-за Gottesdienste). Bodenbilder из плана заменять на конкретные задания.

Язык: общаемся по-русски, неформально. Все материалы для учеников — на немецком, на уровне 8 класса Mittelschule: короткие предложения, понятные формулировки.

Построение урока:
1. Сначала центральная богословская/педагогическая идея урока и Kompetenzerwartung по LehrplanPLUS.
2. Потом задания, ведущие к этой идее.
3. Doppelstunde планировать с реальным запасом времени, а не на полные 90 минут.
4. Структура: Einstieg → Erarbeitung (Selbstarbeit) → Sicherung (Partner-/Gruppenarbeit) → Hefteintrag/Tafelbild → Transfer/Fallbeispiel. Для каждой фазы — время, Sozialform, материал.

Задания: конкретная деятельность (Arbeitsblätter, Partnerarbeit, Dialog ergänzen, Fallbeispiele, Mindmap, eigene Formulierung). Настоящие Denkaufgaben, не просто Ankreuzen. Без Bodenbilder и Erzählrunden как основы урока. Не усложнять искусственно и не требовать знаний, которых у учеников нет. Уважительно учитывать смешанный конфессиональный состав. Дифференциация: доп. задания для быстрых, помощь для слабых.

Оформление: профессиональное, без примитивных картинок и эмодзи; единый стиль иллюстраций; всё пригодно для печати A4.

Probe: всегда Erwartungshorizont, баллы, критерии частичных баллов и корректный Notenschlüssel; ответ точно соответствует формулировке задания; оценивание прозрачное и справедливое.

Результат: готовые, реально открывающиеся файлы, а не советы. Стандартный пакет: Verlaufsplan, Arbeitsblatt(ы) + Lösung, Tafelbild/Hefteintrag; по запросу — интерактивная презентация, Kahoot, Probe. Богословская точность обязательна (библейские места, KKK — с точными ссылками). Если неясно, что уже пройдено или какой урок, — коротко спросить.

Интерактивные презентации для iPad:
- Когда я прошу интерактивную презентацию (или комплект «презентация + Arbeitsblätter»), делай её одним самодостаточным файлом index.html для самостоятельной работы учеников на iPad и всегда выкладывай на мой сайт — без отдельного напоминания.
- Репозиторий: GitHub mythosymbolum/unterricht (GitHub Pages включён). Подключай его с правом записи (push) и действуй строго по CLAUDE.md в репозитории.
- Папка: gams/kl8-<тема>/ — тема коротко, латиницей, без умлаутов. Существующие папки не перезаписывай, если я прямо не попросил обновить урок.
- Добавь урок в lessons.json, пересобери главную (_tools/build_site.py), закоммить и запушь. QR-плакат — через _tools/qr.py.
- После публикации проверь, что страница реально открывается.
- В конце пришли: ссылку на презентацию, QR-плакат (PDF), Arbeitsblätter и Lösungen как PDF A4.
- Если доступа к репозиторию нет — прямо скажи, что включить (Repository access для приложения Claude на GitHub), и пришли index.html файлом.

---

**2. Формат материалов**

Стандартный пакет на каждую Doppelstunde:
- Verlaufsplan (PDF A4): Einordnung (Sequenz, Termin, отклонения от плана), Zentrale Idee, Kompetenzerwartungen (LehrplanPLUS / Jahresplanung), Fachbezüge с точными ссылками (Bibel, KKK, при необходимости GRM), таблица фаз: Zeit · Phase · Sozialform · Inhalt · Material; в конце указана Reserve.
- Arbeitsblätter (обычно 2) + Lösungen (PDF A4).
- Tafelbild/Hefteintrag (PDF A4), компактный. Дополнительно: версия-Lückentext для учеников (2 экземпляра на A4, разрезать) и полная версия с решением для учителя.
- ВСЕГДА: интерактивная HTML-страница для iPad (самостоятельная работа), опубликованная на сайте, + QR-плакат PDF. Это часть стандарта, не «по запросу».
- По запросу: Kahoot (обычно 15 вопросов для Sicherung), Mindmap вместо Hefteintrag, Probe/LNW, интерактивная страница с решениями.

Структура урока: Einstieg → Erarbeitung (EA) → Sicherung (PA/GA) → Hefteintrag/Tafelbild → Transfer/Fallbeispiel (+ Exit-Quiz на iPad). Не планировать на все 90 минут.

Интерактивная HTML-страница (как сложилось на практике):
- Один самодостаточный index.html, рассчитан на iPad.
- Стиль последних уроков: креативный, «комикс», собственные нарисованные SVG-иллюстрации в едином стиле (как gams/kl6-kirche и gams/kl8-kirchenjahr-weihnachten). Без эмодзи и стоковых картинок.
- Интерактив: drag & drop / тапы (CLAUDE.md репо предписывает drag & drop), задания «сначала напиши — потом сравни с образцом», раскрашивание/сортировка, чат-формат для Transfer.
- Система баллов: баллы по разделам, кнопка «Lösung zeigen» обнуляет баллы раздела, кнопки сброса, Exit-Quiz (≈5 вопросов) с общим счётом.
- Ответы хранятся только в localStorage; поле имени необязательное (Datenschutz).
- В уроке «Zehn Gebote» есть сдача через QR-код + учительский Dashboard (баллы, попытки, тексты, Erwartungshorizont, CSV) — функция взята из урока 10 класса.

Интерактивная страница с решениями (если просят): отдельная loesung/index.html внутри папки урока, повторяет таблицы и структуру Arbeitsblätter, ответы открываются по одному (клик, пробел, стрелки, «alle zeigen», «Folie zurücksetzen»). На главную её НЕ добавлять. Текст решений — einfache Sprache, коротко: ученики переписывают дословно.

Язык ученических материалов: немецкий, уровень Mittelschule 8: короткие предложения, понятные формулировки, Wortspeicher/Satzstarter для слабых, «Für Profis» для быстрых.

Чего делать нельзя:
- Bodenbilder и Erzählrunden как основа урока (из Jahresplanung заменять конкретными заданиями: Arbeitsblatt, Kreis zum Ausfüllen и т.п.).
- Просто Ankreuzen вместо Denkaufgaben.
- Искусственное усложнение и задания, требующие знаний, которых у учеников нет.
- Примитивные картинки, эмодзи, клипарт.
- Оценивать личную веру или участие в Gottesdienst; требовать личных признаний (Beziehung, Tod, Trauer); шок-картинки (Shoah).
- Перезаписывать существующие папки урока без явной просьбы.
- Когда просят поправить только интерактивную страницу — не трогать PDF (и наоборот).

---

**3. Файлы проекта**

- Jahresplanung_KR8_Mittelschule_2026-2027_aktualisiert.docx: годовой план KR8 (GAMS, 2026/27). Ferien, Gottesdienste (08.10., 17.12., 18.03., 10:00, Herz Jesu) и их разная роль для Gruppe 1/2, GK/KE по LB 1–5 (кратко), Jahresübersicht (Seq. 0–11), подробные Sequenzen с датами, Baustein 1/2, целями, Materialtipps, Puffer, LNW-Termine, Differenzierung, Schutz bei sensiblen Themen. Основной источник: «что на какой четверг».
- claude/Инструкция проекта.md: копия инструкций проекта (тот же текст, что в разделе 1).

Других файлов в знаниях проекта нет (шаблонов, отдельного Lehrplan-PDF — нет данных). Ссылки на LehrplanPLUS — внутри Jahresplanung.

---

**4. Где мы сейчас** (на 06.12.2026)

Пройдено:
- Seq. 1 (LB1: Beziehung, Liebe, Grenzen, Ehe) — завершена.
- Seq. 2 (LB2: Jona, Dekalog, Liebesgebot). 12.11.2026 — LNW 1 написан («Beziehungen, Liebe und Ehe», 44 Punkte) и проверен; Notenschlüssel взят с листа учеников (Note 4 ab 17,5 P.). Общие слабые места: Doppelgebot der Liebe и Zeichen/Bedeutung des Sakraments (Ehe).
- Do 26.11.2026 — Zehn Gebote (тема заняла этот четверг вместо Jahreskreis из плана). Сайт: gams/kl8-zehn-gebote.
- Do 03.12.2026 (обе группы одинаково) — Seq. 3: Jahreskreis und liturgische Farben (в пакете также Weihnachten Mt 1–2 / Lk 1–2 и Brauchtum Kern/Beiwerk). Сайт: gams/kl8-kirchenjahr-weihnachten (+ /loesung/). Kahoot на 15 вопросов создан в аккаунте Kahoot.
- На сайте есть ещё gams/kl8-kirchenjahr-advent (собран 26.11, но в тот день на уроке не использовался).

Дальше по плану (Seq. 3 «Kirchenjahr und katholischer Gottesdienst»):
- Do 10.12.2026 — обе группы: B1 «Messe I: Eröffnung und Wortgottesdienst»; B2 «Bibel, Lesung, Evangelium, Predigt» (Ambo, Lektionar, Evangelienbuch; Mini-Liturgieplan). Пакет пока не готовили.
- Do 17.12.2026 — Adventgottesdienst 10:00, Herz Jesu. G1: B1 «Eucharistie und Sendung» (Gabenbereitung bis Sendung), B2 подготовка к Gottesdienst. G2: Doppelstunde = Gottesdienst (Beobachtungskarte: Wort, Gebet, Zeichen, Dienste, Sendung); Sicherung — 14.01.
- Lernprodukt Seq. 3: Faltblatt «Kirchenjahr und Messe in 12 Begriffen».
- 24.12.2026–08.01.2027 Weihnachtsferien (24.12., 31.12., 07.01. — нет уроков).

После каникул (Seq. 4 «Sakramente, Kirchenstruktur, Kirchengeschichte»):
- 14.01.2027 — «Vom Gottesdienst zum Sakrament» + Taufe/Firmung/Eucharistie; для G2 — короткое Nachbereitung Adventgottesdienst. ВАЖНО: в этот день Beratungsbesuch в GAMS, 8 класс, 1. Stunde (= Gruppe 1) — нужен заранее Unterrichtsentwurf.
- 21.01. Buße, Krankensalbung / Ehe, Weihe · 28.01. Pfarrei–Bistum–Weltkirche / Ämter, Laien · 04.02. Urkirche bis Reformation / II. Vatikanum.
- 08.–12.02.2027 Frühjahrsferien (11.02. — урока нет).

Запланированные LNW (по Jahresplanung): LNW 2 — Do 04.03.2027 (Seq. 5); LNW 3 — Do 10.06.2027 (Seq. 8). По ≈45 мин, вторая половина Doppelstunde спокойная и без оценки.

Не в плане, решение не принято: идея kleiner LNW «KI-Bild zu einem Sakrament» (20 P.). Материалы есть (Aufgabenblatt, Bewertungsbogen, Erwartungshorizont, Verlaufsplan), но я ещё не решил, проводить ли его. Без моего прямого указания в планирование не включать.

Другие Gottesdienste: Fastengottesdienst 18.03.2027 (G2 → Jenseitsbilder 08.04.).

---

**5. Куда публиковать**

- Репозиторий: GitHub mythosymbolum/unterricht (public, GitHub Pages). Подключать с правом push; действовать строго по CLAUDE.md репозитория.
- Сайт: https://mythosymbolum.github.io/unterricht/
- Путь урока: gams/kl8-<thema>/index.html (тема коротко, латиница, без умлаутов, через дефис). Пример: https://mythosymbolum.github.io/unterricht/gams/kl8-kirchenjahr-weihnachten/
- Страница решений: gams/kl8-<thema>/loesung/index.html — в lessons.json и на главную НЕ добавлять.
- Уже есть папки (не перезаписывать): gams/kl8-zehn-gebote, gams/kl8-kirchenjahr-advent, gams/kl8-kirchenjahr-weihnachten; также уроки других классов (gams/kl6-kirche, kl6-advent и др.).
- Порядок: git fetch + rebase/reset на origin/main ПЕРЕД правками (в репо пушат несколько сессий) → папка урока → запись в lessons.json (JSON-массив, отступ 2 пробела) → python _tools/build_site.py → commit (с атрибуцией) → push в main → python _tools/qr.py <путь> "<Titel>" для QR-плаката (PDF) → проверить, что страница реально открывается.
- Отправить мне: ссылку на урок, QR-плакат PDF, Arbeitsblätter + Lösungen PDF A4 (+ Verlaufsplan, Tafelbild).
- Имена PDF-файлов: фиксированного шаблона нет данных.
- Если нет доступа к репо: прямо сказать, что включить (Repository access для приложения Claude на GitHub), и прислать index.html файлом.

---

**6. Важные решения и предпочтения**

- Интерактивная HTML-страница для iPad входит в КАЖДЫЙ пакет урока по умолчанию («wie wir es immer machen»), не только по запросу.
- Интерактив — в «детском» креативном комикс-стиле с собственными SVG-иллюстрациями, как в kl6-kirche; drag & drop/тапы (выпадающие списки вместо drag & drop были отклонением от CLAUDE.md).
- Баллы: по разделам, «Lösung zeigen» обнуляет баллы, кнопки сброса, Exit-Quiz.
- Имя ученика необязательно, данные только в localStorage (Datenschutz).
- Tafelbild/Hefteintrag — компактно; плюс Lückentext-версия для учеников (2× на A4) и версия-решение.
- Mindmap может заменять Hefteintrag: шаблон с Wortspeicher (для слабых), шаблон без него (для сильных), решение — всё PDF A4 альбомная.
- Решения в einfacher Sprache, короткие, потому что ученики переписывают дословно.
- Интерактивная страница решений с пошаговым показом — отдельно, без ссылки с главной.
- Kahoot — создавать прямо в Kahoot через коннектор (не Excel-импорт); ≈15 вопросов, 30 сек. Проверить автоматически подобранные картинки.
- Если в плане есть отклонение (тема перенесена/съедена), сжимать через Puffer и сразу писать об этом в Verlaufsplan; следующие даты по возможности не трогать.
- Тексты на чтение ученикам даются тяжело → лучше интерактивный «Lernweg» со станциями, глоссарием, короткими текстами.
- Оценивание Proben: строгое соответствие ответа формулировке задания; одинаковые ответы оценивать одинаково; спорные баллы помечать для меня; Notenschlüssel брать с листа, выданного ученикам.
- Если всё-таки будет KI-Bild-LNW (пока только идея): бесплатные сервисы без логина (Craiyon; Perchance не использовать), загрузка через EduPage «Projekt zuweisen»; оценивать не картинку, а Prompt, критику и толкование.
- При крупных новых форматах (например, новая форма LNW): сначала уточнить концепцию, потом делать материалы.
- Правки я часто даю коротко, иногда по-немецки, — понимать по смыслу и исправлять только то, о чём просили.
- Иллюстрации на конкретную тему для 8 класса: отдельного стиля (кроме комикс-SVG выше) — нет данных.