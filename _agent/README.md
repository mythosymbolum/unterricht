# _agent — рабочие файлы агента «Уроки на неделю»

Здесь лежат правила и планы, по которым агент по понедельникам готовит уроки.
Это не учебные материалы: на сайт (lessons.json) не попадает.
Всё публично, поэтому без имён учеников, оценок, Proben и Erwartungshorizonte.

Один класс = одна папка:

- `gams-kl6/` — 6. Klasse GAMS, четверг 7./8. Stunde
  - `PROJEKT.md` — правила проекта (главный свод, читать целиком)
  - `Jahresplanung_KR6_…docx` — годовой план (ориентир при расхождении с xlsx)
  - `Jahresplanung_KR6_EduPage_Import_…xlsx` — тот же план построчно
  - `STATUS.md` — что реально пройдено, открытые вопросы, журнал агента

- `gams-kl8/` — 8. Klasse GAMS, четверг: Gruppe 1 = 1./2. Stunde, Gruppe 2 = 3./4. Stunde
  - `PROJEKT.md`, `Jahresplanung_KR8_…docx`, `STATUS.md`

- `gams-kl10/` — 10. Klasse GAMS (M10), четверг 5./6. Stunde
  - `PROJEKT.md`, `Jahresplanung_KR10_2026-2027.md` (перенос docx-плана), `Jahresstoffverteilungsplan_KR10_EduPage_…xlsx`, `STATUS.md`

## Общие правила для агента

- В репо пушат несколько сессий: перед правками и перед каждым push делать `git pull --rebase origin main`.
- Если в один день несколько классов — каждый класс строго по своему PROJEKT.md.

Новые классы добавляются так же: папка `<schule>-kl<N>/` с PROJEKT.md, планами и STATUS.md.
